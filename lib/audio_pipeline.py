"""ApexVideoEngine - audio: Whisper (cached) + mix (voz + musica por mood + SFX) + metricas QA."""
import os, json, hashlib, subprocess, time
import numpy as np
from scipy.io import wavfile
from scipy.signal import sosfilt, butter as sbutter

SR = 44100


def _sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", path],
        capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def transcribe(mp3, work_dir, model_name="small"):
    """Devuelve (words, model_usado, from_cache, segundos). words = [{w,s,e}] planas."""
    os.makedirs(work_dir, exist_ok=True)
    cache = os.path.join(work_dir, "voice_words.json")
    meta_p = os.path.join(work_dir, "voice_words.meta.json")
    sha = _sha1(mp3)
    if os.path.exists(cache) and os.path.exists(meta_p):
        meta = json.load(open(meta_p, encoding="utf-8"))
        if meta.get("sha1") == sha and meta.get("req_model") == model_name:
            return json.load(open(cache, encoding="utf-8")), meta.get("model", model_name), True, 0.0
    t0 = time.time()
    wav = os.path.join(work_dir, "voice16k.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-ac", "1", "-ar", "16000", wav], check=True)
    from faster_whisper import WhisperModel
    used = model_name
    try:
        model = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=4)
    except Exception:
        used = "medium"
        model = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
    segs, _ = model.transcribe(wav, language="es", word_timestamps=True, vad_filter=False,
                               beam_size=5, condition_on_previous_text=False)
    words = []
    for s in segs:
        for w in s.words:
            words.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)})
    json.dump(words, open(cache, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({"sha1": sha, "model": used, "req_model": model_name}, open(meta_p, "w", encoding="utf-8"))
    return words, used, False, time.time() - t0


# ----------------------------------------------------------------------------- mixer
TENSE = [[220.0, 261.63, 329.63], [174.61, 220.00, 261.63], [146.83, 220.00, 293.66], [164.81, 207.65, 246.94]]
UPLIFT = [[261.63, 329.63, 392.00], [196.00, 246.94, 293.66], [220.00, 261.63, 329.63], [174.61, 220.00, 261.63]]
CHIME = [523.25, 659.25, 783.99, 1046.50]


class Mixer:
    def __init__(self, n):
        self.N = n
        self.music = np.zeros((n, 2), dtype=np.float32)
        self.sfx = np.zeros((n, 2), dtype=np.float32)

    # --- sintes basicos
    def note(self, buf, t0, freq, dur_n, amp=0.12, pan=0.0, bright=False):
        i0 = int(t0 * SR); ln = int(dur_n * SR)
        if i0 >= self.N or i0 + ln <= 0:
            return
        i1 = min(self.N, i0 + ln); k0 = max(0, -i0); i0c = max(0, i0)
        tt = np.arange(k0, i1 - i0c + k0, dtype=np.float32) / SR
        sig = np.sin(2 * np.pi * freq * tt) * 0.72 + np.sin(2 * np.pi * freq * 2 * tt) * (0.18 if bright else 0.08)
        if bright:
            sig += np.sin(2 * np.pi * freq * 3 * tt) * 0.05
        sig *= np.minimum(1.0, tt / 0.016) * np.exp(-tt * (2.6 if bright else 3.2)) * amp
        buf[i0c:i1, 0] += sig * np.sqrt(0.5 * (1 - pan))
        buf[i0c:i1, 1] += sig * np.sqrt(0.5 * (1 + pan))

    def pad(self, buf, t0, freqs, dur_c, amp=0.05):
        i0 = int(t0 * SR); ln = int(dur_c * SR)
        if i0 >= self.N or ln <= 0:
            return
        i1 = min(self.N, i0 + ln)
        tt = np.arange(i1 - i0, dtype=np.float32) / SR
        env = np.minimum(1.0, tt / 0.25) * np.minimum(1.0, np.maximum(0.0, (dur_c - tt) / 0.25))
        sl = np.zeros_like(tt); sr = np.zeros_like(tt)
        for idx, f in enumerate(freqs):
            pan = -0.35 if idx % 2 == 0 else 0.35
            w = np.sin(2 * np.pi * f * tt) + 0.15 * np.sin(2 * np.pi * f * 2 * tt)
            sl += w * np.sqrt(0.5 * (1 - pan)); sr += w * np.sqrt(0.5 * (1 + pan))
        buf[i0:i1, 0] += sl * env * amp / len(freqs)
        buf[i0:i1, 1] += sr * env * amp / len(freqs)

    def drum(self, buf, t0, kick=True, amp=0.08):
        i0 = int(t0 * SR); ln = int((0.18 if kick else 0.05) * SR)
        if i0 >= self.N:
            return
        i1 = min(self.N, i0 + ln)
        tt = np.arange(i1 - i0, dtype=np.float32) / SR
        if kick:
            f = 118.0 * np.exp(-tt * 28.0) + 46.0
            s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 16.0) * amp
            buf[i0:i1, 0] += s * 0.707; buf[i0:i1, 1] += s * 0.707
        else:
            rng = np.random.default_rng(int(t0 * 1000))
            nz = rng.standard_normal(len(tt)).astype(np.float32)
            nz = sosfilt(sbutter(2, 6500, btype="high", fs=SR, output="sos"), nz) * np.exp(-tt * 65.0) * amp * 0.45
            buf[i0:i1, 0] += nz * 0.65; buf[i0:i1, 1] += nz * 0.75

    # --- musica por mood
    def music_segment(self, mood, s, e):
        if mood == "clean" or e - s < 0.4:
            return
        tmp = np.zeros_like(self.music)
        if mood == "tense":
            beat, chords, pad_a, kick_a, hat_a, note_a, bright = 60 / 112, TENSE, 0.055, 0.08, 0.0, 0.048, False
        else:
            beat, chords, pad_a, kick_a, hat_a, note_a, bright = 60 / 116, UPLIFT, 0.075, 0.09, 0.055, 0.058, True
        t = s; bar = 0
        while t < e - 0.05:
            ch = chords[bar % 4]
            self.pad(tmp, t, ch, min(beat * 4, e - t), pad_a)
            for b in range(4):
                tb = t + b * beat
                if tb >= e - 0.05:
                    break
                self.drum(tmp, tb, True, kick_a) if b % 2 == 0 else None
                if hat_a and tb + beat * 0.5 < e - 0.05:
                    self.drum(tmp, tb + beat * 0.5, False, hat_a)
                self.note(tmp, tb, ch[b % 3] * 2, 0.36 if bright else 0.30, note_a, -0.3 if b % 2 == 0 else 0.3, bright)
            t += beat * 4; bar += 1
        i0 = max(0, int(s * SR)); i1 = min(self.N, int(e * SR))
        fade = int(0.12 * SR)
        env = np.ones(i1 - i0, dtype=np.float32)
        if len(env) > 2 * fade:
            env[:fade] = np.linspace(0, 1, fade); env[-fade:] = np.linspace(1, 0, fade)
        self.music[i0:i1] += tmp[i0:i1] * env[:, None]

    # --- sfx
    def sfx_event(self, ev):
        ty = ev["type"]; t = float(ev["t"])
        buf = self.sfx
        if ty == "pop":
            self._pop(t, ev.get("pitch", 740.0), 0.15)
        elif ty == "thud":
            i0 = int(t * SR); i1 = min(self.N, i0 + int(0.25 * SR))
            if i0 >= self.N: return
            tt = np.arange(i1 - i0, dtype=np.float32) / SR
            f = 135.0 * np.exp(-tt * 22.0) + 42.0
            s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 12.0) * 0.26
            buf[i0:i1, 0] += s; buf[i0:i1, 1] += s
        elif ty == "whoosh":
            dw = 0.24
            i0 = int(t * SR); i1 = min(self.N, i0 + int(dw * SR))
            if i0 >= self.N: return
            tt = np.arange(i1 - i0, dtype=np.float32) / SR
            rng = np.random.default_rng(int(t * 1000) + 37)
            nz = sosfilt(sbutter(2, [380, 2900], btype="band", fs=SR, output="sos"), rng.standard_normal(len(tt)).astype(np.float32))
            env = np.sin(np.pi * np.minimum(tt / dw, 1.0)) ** 1.4
            buf[i0:i1, 0] += nz * env * 0.2 * np.linspace(0.9, 0.5, len(tt))
            buf[i0:i1, 1] += nz * env * 0.2 * np.linspace(0.5, 0.9, len(tt))
        elif ty == "error_buzz":
            for k, off in enumerate([0.0, 0.12]):
                i0 = int((t + off) * SR); i1 = min(self.N, i0 + int(0.10 * SR))
                if i0 >= self.N: return
                tt = np.arange(i1 - i0, dtype=np.float32) / SR
                f = 210.0 if k == 0 else 175.0
                s = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 1.5 * tt)) * np.exp(-tt * 14.0) * 0.14
                buf[i0:i1, 0] += s; buf[i0:i1, 1] += s
        elif ty == "chime_up":
            self.note(buf, t, CHIME[int(ev.get("step", 1)) % 4], 0.32, 0.17, 0.0, True)
        elif ty == "cash_bell":
            for f, a, d in [(1760, 0.5, 0.45), (2637, 0.4, 0.38), (3520, 0.25, 0.30)]:
                self.note(buf, t, f, d, 0.19 * a, 0.1, True)
        elif ty == "phone_buzz":
            for off in (0.0, 0.16):
                self.note(buf, t + off, 880.0, 0.10, 0.13, -0.15, True)

    def _pop(self, t, pitch, amp):
        i0 = int(t * SR); i1 = min(self.N, i0 + int(0.08 * SR))
        if i0 >= self.N: return
        tt = np.arange(i1 - i0, dtype=np.float32) / SR
        f = pitch * (1.0 + 0.65 * np.exp(-tt * 55.0))
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 42.0) * amp
        self.sfx[i0:i1, 0] += s; self.sfx[i0:i1, 1] += s


def build_mix(mp3, out_dir, segments, sfx_events, name="final_mix"):
    """segments: [(t0,t1,mood)] ya fusionados. Devuelve metricas dict."""
    os.makedirs(out_dir, exist_ok=True)
    vwav = os.path.join(out_dir, "voice_44k.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-ac", "2", "-ar", str(SR), vwav], check=True)
    sr, raw = wavfile.read(vwav)
    voice = raw.astype(np.float32) / 32768.0
    N = len(voice); dur = N / SR
    mono = voice.mean(axis=1)
    rms = np.sqrt(np.mean(mono[np.abs(mono) > 0.01] ** 2))
    voice = voice * (0.19 / max(rms, 1e-5))
    voice = np.tanh(voice * 0.95) / 0.95 * 0.88

    win = int(0.12 * SR)
    env = np.convolve(np.abs(voice.mean(axis=1)), np.ones(win, dtype=np.float32) / win, mode="same")
    vad = np.clip((env - 0.012) / 0.04, 0.0, 1.0)
    k2 = np.ones(int(0.35 * SR), dtype=np.float32) / int(0.35 * SR)
    vad = np.clip(np.convolve(vad, k2, mode="same") * 1.4, 0.0, 1.0)

    mx = Mixer(N)
    prev_mood = None
    for (a, b, mood) in segments:
        s = a + (0.2 if prev_mood and prev_mood != mood else 0.0)
        mx.music_segment(mood, s, b - 0.15)
        prev_mood = mood
    fade = np.ones(N, dtype=np.float32)
    f0 = int((dur - 1.1) * SR)
    fade[f0:] = np.linspace(1.0, 0.0, N - f0, dtype=np.float32)
    mx.music *= ((1.0 - 0.68 * vad) * fade)[:, None]
    for ev in sfx_events:
        if ev["t"] < dur - 0.1:
            mx.sfx_event(ev)

    mix = voice + mx.music * 0.85 + mx.sfx * 0.85
    peak_pre = float(np.max(np.abs(mix)))
    mix = np.tanh(mix * 0.92) / 0.92 * 0.94
    q = (np.clip(mix, -1.0, 1.0) * 32767).astype(np.int16)
    clip = int(np.sum(np.abs(q) >= 32700))
    peak = float(np.max(np.abs(q))) / 32767.0
    out_wav = os.path.join(out_dir, name + ".wav"); out_m4a = os.path.join(out_dir, name + ".m4a")
    wavfile.write(out_wav, SR, q)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", out_wav, "-c:a", "aac", "-b:a", "192k", out_m4a], check=True)

    # silencios muertos dentro del habla (frames 50 ms)
    fr = int(0.05 * SR); n = len(mono) // fr
    lvl = np.sqrt(np.mean(mono[: n * fr].reshape(n, fr) ** 2, axis=1))
    act = np.where(lvl > 0.01)[0]
    max_sil = 0.0
    if len(act):
        run = 0
        for v in lvl[act[0]: act[-1] + 1]:
            run = run + 1 if v <= 0.01 else 0
            max_sil = max(max_sil, run * 0.05)
    return {"dur": dur, "peak": peak, "peak_pre": peak_pre, "clip": clip, "max_silence": max_sil, "m4a": out_m4a, "wav": out_wav}
