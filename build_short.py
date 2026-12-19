"""ApexVideoEngine - CLI. spec.json + audio.mp3  ->  MP4 vertical 1080x1920 (voz, musica, SFX, subtitulos, End Card).

Uso:
  python engine/build_short.py --spec engine/specs/minimarket.json --audio ruta/audio.mp3
  python engine/build_short.py --batch engine/specs            (cada spec trae su campo "audio")
Flags: --check-only  --force  --keep-frames  --previews
"""
import os, sys, json, time, argparse, glob, shutil

ENGINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ENGINE)
ROOT = os.path.dirname(ENGINE) if os.path.basename(ENGINE).lower() == "engine" else os.path.join(ENGINE, "out")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

from lib import audio_pipeline as ap, timeline as tl, scene_builder as sb, validator_render as vr  # noqa: E402


def build(spec_path, audio_arg=None, check_only=False, force=False, keep_frames=False, previews=False, silent=False, dur_arg=None):
    spec = json.load(open(spec_path, encoding="utf-8"))
    out_dir = os.path.join(ROOT, spec["out_dir"]); work = os.path.join(out_dir, "_engine")
    os.makedirs(work, exist_ok=True)
    stem = os.path.splitext(spec.get("filename", "video.mp4"))[0]
    out_mp4 = os.path.join(out_dir, spec.get("filename", "video.mp4"))

    if silent:
        dur = float(dur_arg or spec.get("duration", 18.0))
        tokens = tl.tokenize(spec["canonical_script"])
        n = max(1, len(tokens))
        span = dur / n
        for i, tok in enumerate(tokens):
            tok["s"] = round(i * span, 3)
            tok["e"] = round((i + 1) * span, 3)
        print(f"[1/5] SILENT_MODE (sin audio, dur={dur:.2f}s, {len(tokens)} tokens)")
    else:
        audio = audio_arg or spec.get("audio")
        if not audio:
            raise SystemExit("ERROR: falta --audio o spec['audio']")
        audio = audio if os.path.isabs(audio) else os.path.abspath(audio)
        if not os.path.exists(audio):
            raise SystemExit(f"ERROR: audio no existe: {audio}")
        dur = ap.probe_duration(audio)
        # 1) Whisper + alineacion con el guion canonico
        words, model, cached, secs = ap.transcribe(audio, work, spec.get("whisper_model", "small"))
        tokens = tl.tokenize(spec["canonical_script"])
        matched, interp = tl.align(tokens, words, dur)
        print(f"[1/5] WHISPER_OK ({model}, {'cache' if cached else f'{secs:.1f}s'}) -> {matched}/{len(tokens)} words matched (interpolated={interp})")
        if matched < 0.6 * len(tokens):
            print("  WARN: menos de 60% de coincidencia; revisa que canonical_script sea el texto realmente hablado")

    # 2) timeline
    data, sfx, segs, geo, warns = tl.compile_timeline(spec, tokens, dur)
    html_path = os.path.join(work, "scene.html")
    warns += sb.build_html(spec, data, os.path.join(ENGINE, "templates", "short_base.html"), html_path)
    print(f"[2/5] TIMELINE_OK ({len(data['tomas'])} tomas, {len(data['cards'])} cards, {len(data['switches'])} switches, cta@{data['cta_start']:.2f}s)")
    for w in warns:
        print("  WARN:", w)

    # 3) audio
    if silent:
        m = {"m4a": None}
        print("[3/5] AUDIO_SKIP (modo silencioso)")
    else:
        m = ap.build_mix(audio, work, segs, sfx)
        print(f"[3/5] AUDIO_OK (dur={m['dur']:.2f}s, peak={m['peak']:.2f}, clip={m['clip']}, max_silence={m['max_silence']:.2f}s)")
        if m["clip"] > 0 or m["peak"] >= 0.99:
            print("  WARN: audio al limite (peak/clip)")

    # 4) geometria
    issues = vr.check_geometry(html_path, geo, os.path.join(work, "preview") if previews else None)
    print(f"[4/5] GEOMETRY_{'OK' if not issues else 'FAIL'} (checked={len(geo)} frames, issues={len(issues)})")
    for i in issues[:12]:
        print("  ", i)
    if issues and not force:
        print("ABORT: corrige el spec.json (o usa --force).")
        return 2
    if check_only:
        print("CHECK_ONLY: sin render.")
        return 0

    # 5) render + mux + qa
    total = int(dur * 30) + 3
    t0 = time.time()
    frames_dir = os.path.join(work, "frames")
    vr.render_frames(html_path, frames_dir, total)
    vr.mux(frames_dir, m["m4a"], out_mp4)
    info = vr.probe(out_mp4)
    qa = os.path.join(out_dir, stem + "-qa.jpg")
    vr.qa_sheet(out_mp4, qa, info["frames"])
    if not keep_frames:
        shutil.rmtree(frames_dir, ignore_errors=True)
    print(f"[5/5] MP4_OK ({info['w']}x{info['h']}, {info['fps']}fps, {info['frames']}f, {info['dur']:.2f}s, {info['mb']:.1f}MB, audio={info['audio']}/{info['ar']}Hz, render={time.time() - t0:.0f}s) -> {out_mp4}")
    print(f"QA_SHEET -> {qa}")
    return 0


def main():
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("--spec"); ap_.add_argument("--audio"); ap_.add_argument("--batch")
    ap_.add_argument("--check-only", action="store_true"); ap_.add_argument("--force", action="store_true")
    ap_.add_argument("--keep-frames", action="store_true"); ap_.add_argument("--previews", action="store_true")
    ap_.add_argument("--silent", action="store_true"); ap_.add_argument("--dur", type=float)
    a = ap_.parse_args()
    if a.batch:
        rc = 0
        for sp in sorted(glob.glob(os.path.join(a.batch, "*.json"))):
            print(f"\n=== {os.path.basename(sp)} ===")
            try:
                rc |= build(sp, None, a.check_only, a.force, a.keep_frames, a.previews, a.silent, a.dur)
            except SystemExit as e:
                print(e); rc |= 1
            except Exception as e:
                print("ERROR:", repr(e)); rc |= 1
        sys.exit(rc)
    if not a.spec:
        ap_.error("usa --spec o --batch")
    sys.exit(build(a.spec, a.audio, a.check_only, a.force, a.keep_frames, a.previews, a.silent, a.dur))


if __name__ == "__main__":
    main()
