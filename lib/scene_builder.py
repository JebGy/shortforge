"""ApexVideoEngine - ensambla scene.html desde spec + timeline + plantilla."""
import json
from . import props_scenes as ps
from . import prefabs as pf


def _norm_stage(spec):
    st = spec.get("stage", {})

    def d(v, default):
        if v is None:
            return {"type": default}
        return {"type": v} if isinstance(v, str) else dict(v)
    out = {
        "prefab": st.get("prefab", "counter"),
        "header": st.get("header", ""), "header_bg": st.get("header_bg", "#1e293b"), "header_fg": st.get("header_fg", "#cdff2a"),
        "right_widget": st.get("right_widget", "clock"),
        "left_wall": d(st.get("left_wall"), "none"), "desk_left": d(st.get("desk_left"), "none"), "desk_right": d(st.get("desk_right"), "none"),
    }
    warns = []
    for key, sub in (("right_widget", out["right_widget"]), ("left_wall", out["left_wall"]["type"]),
                     ("desk_left", out["desk_left"]["type"]), ("desk_right", out["desk_right"]["type"])):
        if sub not in ps.KNOWN[key]:
            warns.append(f"stage.{key}='{sub}' no soportado ({'/'.join(ps.KNOWN[key])}) -> none")
            if key == "right_widget":
                out["right_widget"] = "none"
            else:
                out[key] = {"type": "none"}
    return out, warns


def build_html(spec, data, template_path, out_html):
    stage, warns = _norm_stage(spec)
    chars = spec.get("characters", {})
    main_opts = chars.get("main", {})
    adv = chars.get("advisor")
    main_x = 430 if adv else 540
    lw = stage["left_wall"]
    names = (lw.get("rows") or []) if lw["type"] == "branches" else []
    names = (names + ["LOCAL 1", "LOCAL 2", "LOCAL 3"]) if lw["type"] == "branches" and len(names) < 3 else names
    used_prefabs = []
    for tm in data.get("tomas", []):
        p = tm.get("prefab", "counter")
        if p not in used_prefabs:
            used_prefabs.append(p)
    if not used_prefabs:
        used_prefabs = ["counter"]
    prefab_svgs = "\n".join(pf.render_prefab(p, stage, main_opts, main_x, bool(adv)) for p in used_prefabs)
    svg = "\n".join([
        '<svg viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg" style="overflow:visible">',
        ps.defs(),
        '<rect id="wall" x="-460" y="-460" width="2000" height="2840" fill="url(#wallWarm)"/>',
        '<rect id="red-wash" x="-460" y="-460" width="2000" height="2840" fill="#dc2626" opacity="0"/>',
        prefab_svgs,
        "</svg>",
    ])
    hud_svg = "\n".join([
        '<svg viewBox="0 0 1080 300" width="1080" height="300" xmlns="http://www.w3.org/2000/svg">',
        ps.header(stage["header"], stage["header_bg"], stage["header_fg"]) if stage["header"] else "",
        ps.right_widget(stage["right_widget"]),
        "</svg>",
    ])
    cta = spec.get("cta", {})
    kw = cta.get("keyword", "BALANCE")
    cta_html = f'''<div style="position:absolute; top:200px; left:65px; right:65px; display:flex; flex-direction:column; align-items:center; text-align:center;">
<div id="cta-lockup" style="display:flex; align-items:center; gap:24px;">
<svg width="80" height="80" viewBox="0 0 100 100"><rect x="6" y="6" width="42" height="42" rx="4" fill="#cdff2a"/><path d="M52 6 H94 V94 H6 V52 H52 Z" fill="#fefefe"/></svg>
<span style="font-size:44px; font-weight:700; color:#fefefe; text-align:left; line-height:1;">Apex<br>Corp</span>
<span style="width:4px; height:64px; background:#282830;"></span>
<div style="width:74px; height:74px; border-radius:18px; background:#131316; border:4px solid #cdff2a; color:#cdff2a; display:flex; align-items:center; justify-content:center; font-size:44px; font-weight:800;">B</div>
<span style="font-size:48px; font-weight:700; color:#fefefe;">Apex <span style="color:#cdff2a;">Balance</span></span></div>
<div id="cta-input" style="margin-top:80px; width:100%; background:#fefefe; border-radius:999px; padding:22px 34px; display:flex; align-items:center; justify-content:space-between; box-shadow:0 20px 50px rgba(0,0,0,0.45);">
<div style="display:flex; align-items:center; gap:16px;"><span style="width:44px; height:44px; border-radius:50%; background:#0a2e0e; color:#cdff2a; display:flex; align-items:center; justify-content:center;"><svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z"/></svg></span>
<span id="cta-typed" style="color:#131313; font-size:40px; font-weight:800; letter-spacing:0.04em;">Comenta...</span></div>
<span id="cta-heart" style="display:flex; align-items:center; color:#ef4444; opacity:0;"><svg width="38" height="38" viewBox="0 0 24 24" fill="currentColor"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg></span></div>
<div id="cta-card" class="glass-card" style="margin-top:54px; width:100%; padding:52px 44px; border-color:#cdff2a; box-shadow:0 0 60px rgba(205,255,42,0.16);">
<div id="cta-pill" style="display:inline-block; background:#5b2aff; color:#fefefe; padding:10px 24px; border-radius:999px; font-size:24px; font-weight:700; letter-spacing:0.05em;">{ps.esc(cta.get("pill", "REGALO · IMPLEMENTACIÓN EN VIVO"))}</div>
<div id="cta-url" class="mono" style="color:#fefefe; font-size:46px; font-weight:800; margin-top:26px;">{ps.esc(cta.get("url", "balance.apexcorpsac.com"))}</div>
<div class="body-font" style="color:#a1a1aa; font-size:25px; margin-top:14px;">{ps.esc(cta.get("subtitle", ""))}</div>
<div id="cta-btn" style="margin-top:38px; background:#cdff2a; color:#131313; border-radius:22px; padding:30px 44px; font-size:42px; font-weight:800; box-shadow:0 16px 40px rgba(205,255,42,0.3);">{ps.esc(cta.get("button", "Videollamada Gratis 30 min →"))}</div></div></div>'''
    js = dict(data)
    js["stage"] = {"right_widget": stage["right_widget"], "left_wall": lw["type"], "desk_left": stage["desk_left"]["type"],
                   "desk_right": stage["desk_right"]["type"], "branch_names": (names + ["LOCAL 1", "LOCAL 2", "LOCAL 3"])[:3]}
    js["has_advisor"] = bool(adv)
    js["main_x"] = main_x
    js["used_prefabs"] = used_prefabs
    js["cta"] = {"keyword": kw}
    tpl = open(template_path, encoding="utf-8").read()
    out = (tpl.replace("__STAGE_SVG__", svg)
              .replace("__HUD_SVG__", hud_svg)
              .replace("__CTA_HTML__", cta_html)
              .replace("__DATA__", json.dumps(js, ensure_ascii=False)))
    open(out_html, "w", encoding="utf-8").write(out)
    return warns
