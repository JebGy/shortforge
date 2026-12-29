"""ApexVideoEngine - check geometrico (Chromium), render paralelo, mux, ffprobe y qa_sheet."""
import os, json, subprocess, shutil
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright

EVAL_JS = """() => {
 const rect = el => { const b = el.getBoundingClientRect(); return {l:b.left, t:b.top, r:b.right, b:b.bottom}; };
 const out = {cards: [], chars: [], sub: null, cta: []};
 document.querySelectorAll('.pop-card, .mod-switch-card').forEach(el => {
   if (getComputedStyle(el).display === 'none' || el.offsetParent === null) return;
   const r = rect(el); r.id = el.id; r.text = (el.textContent || '').trim().slice(0, 30);
   r.overflow = el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1; out.cards.push(r);
 });
 ['char-main', 'char-advisor', 'cd-char', 'st-char', 'st-adv', 'rs-cop', 'rs-cop-bubble', 'wc-mech', 'wc-status-pill', 'xs-elf-bub', 'xs-santa-store', 'ge-seller-wrap', 'ge-client-bub', 'ge-sync-ui', 'ge-sync-shelf', 'ts-duel-a', 'ts-duel-b', 'ts-vs', 'ca-main-wrap', 'ca-p-helper', 'ca-p-guest', 'ca-audit-ui', 'ca-audit-right', 'qr-main-wrap', 'qr-c-buyer', 'qr-race-top', 'qr-race-bot', 'qr-ui', 'qr-buyer-ok', 'pg-main-wrap', 'pg-chat1', 'pg-chat2', 'pg-board-ui', 'pg-board-dog', 'pg-pick-bub', 'sb-main-wrap', 'sb-col-a', 'sb-col-b', 'sb-col-c', 'sb-ui', 'sb-win-box', 'lc-carlos', 'lc-pepe', 'lc-rosa', 'lc-b1', 'lc-b2', 'lc-b3', 'lc-ok-ui', 'lc-ok-right', 'xd-jefe', 'xd-cm', 'xd-b1', 'xd-b2', 'xd-carlos', 'xd-pepe', 'xd-rosa', 'bt-owner', 'bt-b1', 'ms-cajero', 'ms-cliente', 'ms-b1', 'ms-b2'].forEach(id => { const el = document.getElementById(id); if (!el) return;
   const grp = el.closest('.prefab-group'); if (grp && getComputedStyle(grp).display === 'none') return;
   if (parseFloat(el.getAttribute('opacity') || '1') < 0.5) return; const r = rect(el); if (r.r - r.l < 2 || r.b - r.t < 2) return; r.id = id; out.chars.push(r); });
 const sb = document.getElementById('subtitle-box'); if (sb && sb.textContent.trim()) out.sub = rect(sb);
 if (document.getElementById('scene-cta').classList.contains('active')) {
   ['cta-lockup', 'cta-input', 'cta-card', 'cta-btn', 'cta-url', 'cta-pill'].forEach(id => { const el = document.getElementById(id); if (el) { const r = rect(el); r.id = id; out.cta.push(r); } });
 }
 return out; }"""


def _hit(a, b, m=0):
    return a["l"] < b["r"] - m and a["r"] > b["l"] + m and a["t"] < b["b"] - m and a["b"] > b["t"] + m


def _url(html_path):
    return "file:///" + html_path.replace("\\", "/")


def check_geometry(html_path, frames, preview_dir=None):
    issues = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        page = br.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(_url(html_path), wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        for label, f in frames:
            page.evaluate(f"window.renderFrame({f}, {{nocam:true}})")
            r = page.evaluate(EVAL_JS)
            t = f / 30
            tag = f"{label}@{t:.1f}s"
            for c in r["cards"]:
                nm = f"{c['id']} '{c['text']}'"
                if c["l"] < 24 or c["r"] > 1056 or c["t"] < 0:
                    issues.append(f"OUT_OF_BOUNDS {tag}: {nm} x=[{c['l']:.0f},{c['r']:.0f}]")
                if c["overflow"]:
                    issues.append(f"TEXT_OVERFLOW {tag}: {nm} (acorta el texto o usa menos tarjetas)")
                for ch in r["chars"]:
                    if _hit(c, ch):
                        issues.append(f"OVERLAP {tag}: {nm} vs {ch['id']}")
                if r["sub"] and _hit(c, r["sub"]):
                    issues.append(f"OVERLAP {tag}: {nm} vs subtitulos")
            cs = r["cards"]
            for i in range(len(cs)):
                for j in range(i + 1, len(cs)):
                    if _hit(cs[i], cs[j], 2):
                        issues.append(f"OVERLAP {tag}: {cs[i]['id']} vs {cs[j]['id']}")
            for c in r["cta"]:
                if c["l"] < 24 or c["r"] > 1056:
                    issues.append(f"OUT_OF_BOUNDS {tag}: {c['id']} x=[{c['l']:.0f},{c['r']:.0f}]")
            if preview_dir:
                os.makedirs(preview_dir, exist_ok=True)
                page.evaluate(f"window.renderFrame({f})")
                page.screenshot(type="jpeg", quality=88, path=os.path.join(preview_dir, f"{label}_f{f:04d}.jpg"))
        br.close()
    return issues


def _render_chunk(args):
    html_path, a, b, out_dir = args
    os.makedirs(out_dir, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()
        page = br.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(_url(html_path), wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        for f in range(a, b):
            page.evaluate(f"window.renderFrame({f})")
            page.screenshot(type="jpeg", quality=95, path=os.path.join(out_dir, f"f_{f:05d}.jpg"))
        br.close()
    return b - a


def render_frames(html_path, frames_dir, total, workers=4):
    if os.path.isdir(frames_dir):
        shutil.rmtree(frames_dir)
    step = (total + workers - 1) // workers
    tasks = [(html_path, i * step, min(total, (i + 1) * step), frames_dir) for i in range(workers) if i * step < total]
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return sum(ex.map(_render_chunk, tasks))


def mux(frames_dir, audio_m4a, out_mp4):
    if audio_m4a:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", os.path.join(frames_dir, "f_%05d.jpg"), "-i", audio_m4a,
                        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest",
                        "-movflags", "+faststart", out_mp4], check=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", os.path.join(frames_dir, "f_%05d.jpg"),
                        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-an",
                        "-movflags", "+faststart", out_mp4], check=True)


def probe(mp4):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", mp4],
                                  capture_output=True, text=True, check=True).stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), {})
    num, den = v["r_frame_rate"].split("/")
    return {"w": v["width"], "h": v["height"], "fps": round(int(num) / int(den)), "frames": int(v.get("nb_read_frames", 0)),
            "dur": float(j["format"]["duration"]), "mb": int(j["format"]["size"]) / 1048576, "audio": a.get("codec_name", "none"),
            "ar": a.get("sample_rate", "?")}


def qa_sheet(mp4, out_jpg, nframes):
    step = max(1, nframes // 24)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp4, "-vf", f"select='not(mod(n,{step}))',scale=270:480,tile=6x4",
                    "-frames:v", "1", "-update", "1", out_jpg], check=True)
