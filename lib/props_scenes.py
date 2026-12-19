"""ApexVideoEngine - fondos y props de mostrador (SVG). IDs consumidos por templates/short_base.html."""
import html

KNOWN = {
    "right_widget": ("clock", "badge", "timer", "none"),
    "left_wall": ("shelf", "branches", "files", "oven", "none"),
    "desk_left": ("pos", "laptop", "none"),
    "desk_right": ("boxes", "phone", "plate", "none"),
}


def esc(s):
    return html.escape(str(s), quote=True)


def defs():
    return '''<defs>
<linearGradient id="wallWarm" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#fdf3dc"/><stop offset="100%" stop-color="#efd5a7"/></linearGradient>
<linearGradient id="wallCold" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#191f2d"/><stop offset="100%" stop-color="#283042"/></linearGradient>
</defs>'''


def header(text, bg="#1e293b", fg="#cdff2a"):
    w = int(min(560, max(300, 120 + len(text) * 27)))
    return (f'<g transform="translate(80,115)"><rect x="0" y="0" width="{w}" height="106" rx="22" fill="{bg}" stroke="#131313" stroke-width="8"/>'
            f'<text x="{w // 2}" y="69" font-family="Space Grotesk" font-size="44" font-weight="800" fill="{fg}" text-anchor="middle">{esc(text)}</text></g>')


def right_widget(kind):
    if kind == "clock":
        return '''<g id="rw-clock" transform="translate(905,178)"><circle cx="0" cy="0" r="82" fill="#fef3c7" stroke="#131313" stroke-width="8"/>
<line x1="0" y1="0" x2="0" y2="-46" stroke="#131313" stroke-width="8" stroke-linecap="round"/>
<line id="clock-hand" x1="0" y1="0" x2="44" y2="18" stroke="#dc2626" stroke-width="7" stroke-linecap="round"/><circle cx="0" cy="0" r="8" fill="#131313"/></g>'''
    if kind == "badge":
        return '''<g transform="translate(905,168)"><circle id="rw-bg" cx="0" cy="0" r="82" fill="#0a2e0e" stroke="#131313" stroke-width="8"/>
<text id="rw-ico" x="0" y="-2" font-family="Space Grotesk" font-size="44" font-weight="800" fill="#cdff2a" text-anchor="middle"></text>
<text id="rw-lbl" x="0" y="42" font-family="JetBrains Mono" font-size="21" font-weight="800" fill="#cdff2a" text-anchor="middle"></text></g>'''
    if kind == "timer":
        return '''<g transform="translate(905,178)"><circle id="rw-bg" cx="0" cy="0" r="82" fill="#0a2e0e" stroke="#131313" stroke-width="8"/>
<text id="rw-timer" x="0" y="14" font-family="JetBrains Mono" font-size="38" font-weight="800" fill="#cdff2a" text-anchor="middle">0.0s</text></g>'''
    return ""


def _shelf():
    return '''<g transform="translate(55,555)"><rect x="0" y="0" width="220" height="270" rx="20" fill="#334155" stroke="#131313" stroke-width="8"/>
<rect x="18" y="20" width="184" height="230" rx="12" fill="#e0f2fe" stroke="#131313" stroke-width="5"/>
<line x1="20" y1="100" x2="200" y2="100" stroke="#64748b" stroke-width="5"/><line x1="20" y1="180" x2="200" y2="180" stroke="#64748b" stroke-width="5"/>
<g id="shelf-r0"><rect x="34" y="42" width="28" height="52" rx="8" fill="#ef4444" stroke="#131313" stroke-width="4"/><rect x="74" y="42" width="28" height="52" rx="8" fill="#eab308" stroke="#131313" stroke-width="4"/>
<rect x="114" y="42" width="28" height="52" rx="8" fill="#22c55e" stroke="#131313" stroke-width="4"/><rect x="154" y="42" width="28" height="52" rx="8" fill="#ef4444" stroke="#131313" stroke-width="4"/></g>
<g id="shelf-r1"><rect x="40" y="118" width="32" height="56" rx="8" fill="#f59e0b" stroke="#131313" stroke-width="4"/><rect x="92" y="118" width="32" height="56" rx="8" fill="#facc15" stroke="#131313" stroke-width="4"/>
<rect x="144" y="118" width="32" height="56" rx="8" fill="#f59e0b" stroke="#131313" stroke-width="4"/></g>
<g id="shelf-r2"><rect x="36" y="194" width="64" height="44" rx="8" fill="#3b82f6" stroke="#131313" stroke-width="4"/><rect x="116" y="194" width="64" height="44" rx="8" fill="#ec4899" stroke="#131313" stroke-width="4"/></g></g>'''


def _branches(names):
    out = ['<g transform="translate(55,560)"><rect x="0" y="0" width="220" height="232" rx="18" fill="#1e293b" stroke="#131313" stroke-width="7"/>']
    for i in range(3):
        y = 20 + i * 68
        out.append(f'<g id="br-{i}"><rect id="br-r{i}" x="18" y="{y}" width="184" height="54" rx="10" fill="#334155" stroke="#64748b" stroke-width="4"/>'
                   f'<text id="br-t{i}" x="110" y="{y + 35}" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cbd5e1" text-anchor="middle">{esc(names[i])}</text></g>')
    out.append("</g>")
    return "".join(out)


def _files(rows):
    rows = (list(rows) + ["SUNAT", "EXCEL", "COT-2026"])[:3] if not rows else (list(rows) + ["", "", ""])[:3]
    out = ['<g transform="translate(55,565)"><rect x="0" y="0" width="220" height="230" rx="18" fill="#334155" stroke="#131313" stroke-width="7"/>']
    for i, r in enumerate(rows):
        y = 24 + i * 68
        last = i == 2
        out.append(f'<rect x="20" y="{y}" width="180" height="52" rx="10" fill="{"#0a2e0e" if last else "#475569"}" stroke="{"#cdff2a" if last else "#131313"}" stroke-width="{4 if last else 5}"/>'
                   f'<text x="110" y="{y + 34}" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="{"#cdff2a" if last else "#cbd5e1"}" text-anchor="middle">{esc(r)}</text>')
    out.append("</g>")
    return "".join(out)


def _oven():
    return '''<g transform="translate(55,520)"><rect x="0" y="0" width="230" height="310" rx="24" fill="#334155" stroke="#131313" stroke-width="8"/>
<rect x="22" y="28" width="186" height="200" rx="14" fill="#7c2d12" stroke="#131313" stroke-width="6"/><rect x="26" y="34" width="178" height="188" rx="10" fill="#f97316" opacity="0.45"/>
<line x1="24" y1="100" x2="206" y2="100" stroke="#cbd5e1" stroke-width="6"/>
<g id="spit-1" transform="translate(115,100)"><ellipse cx="-34" cy="0" rx="26" ry="18" fill="#b45309" stroke="#131313" stroke-width="5"/><ellipse cx="34" cy="0" rx="26" ry="18" fill="#b45309" stroke="#131313" stroke-width="5"/></g>
<line x1="24" y1="175" x2="206" y2="175" stroke="#cbd5e1" stroke-width="6"/>
<g id="spit-2" transform="translate(115,175)"><ellipse cx="-34" cy="0" rx="26" ry="18" fill="#9a3412" stroke="#131313" stroke-width="5"/><ellipse cx="34" cy="0" rx="26" ry="18" fill="#9a3412" stroke="#131313" stroke-width="5"/></g>
<circle cx="70" cy="268" r="14" fill="#ef4444" stroke="#131313" stroke-width="4"/><circle cx="115" cy="268" r="14" fill="#facc15" stroke="#131313" stroke-width="4"/><circle cx="160" cy="268" r="14" fill="#27c93f" stroke="#131313" stroke-width="4"/></g>'''


def left_wall(lw):
    t = lw.get("type", "none")
    if t == "shelf":
        return _shelf()
    if t == "branches":
        return _branches((lw.get("rows") or []) + ["LOCAL 1", "LOCAL 2", "LOCAL 3"])
    if t == "files":
        return _files(lw.get("rows") or [])
    if t == "oven":
        return _oven()
    return ""


def counter():
    return '''<rect x="-460" y="1065" width="2000" height="1180" fill="#7c2d12" stroke="#131313" stroke-width="9"/>
<rect x="-460" y="1065" width="2000" height="44" fill="#d97706" stroke="#131313" stroke-width="9"/>'''


def desk_left(kind):
    if kind == "pos":
        return '''<g transform="translate(76,875)"><rect x="10" y="68" width="245" height="122" rx="16" fill="#475569" stroke="#131313" stroke-width="8"/>
<rect x="34" y="0" width="194" height="78" rx="12" fill="#1e293b" stroke="#131313" stroke-width="7"/>
<text id="dl-t1" x="131" y="49" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#27c93f" text-anchor="middle"></text>
<rect x="36" y="130" width="194" height="38" rx="8" fill="#94a3b8" stroke="#131313" stroke-width="6"/></g>'''
    if kind == "laptop":
        return '''<g transform="translate(72,895)"><rect x="24" y="0" width="224" height="145" rx="14" fill="#1e293b" stroke="#131313" stroke-width="7"/>
<rect id="dl-scr" x="38" y="14" width="196" height="114" rx="8" fill="#1e293b"/>
<text id="dl-t1" x="136" y="62" font-family="JetBrains Mono" font-size="23" font-weight="800" fill="#27c93f" text-anchor="middle"></text>
<text id="dl-t2" x="136" y="98" font-family="JetBrains Mono" font-size="19" font-weight="700" fill="#cbd5e1" text-anchor="middle"></text>
<path d="M6 146 L266 146 L282 174 L-10 174 Z" fill="#64748b" stroke="#131313" stroke-width="7" stroke-linejoin="round"/></g>'''
    return ""


def desk_right(kind):
    if kind == "boxes":
        return '''<g transform="translate(556,976)">
<g id="box0"><rect x="0" y="0" width="96" height="88" rx="10" fill="#d97706" stroke="#131313" stroke-width="6"/><line x1="0" y1="26" x2="96" y2="26" stroke="#131313" stroke-width="5"/>
<rect x="30" y="42" width="36" height="22" rx="4" fill="#fef3c7" stroke="#131313" stroke-width="3"/></g>
<g id="box1" transform="translate(8,-80)"><rect x="0" y="0" width="84" height="78" rx="10" fill="#b45309" stroke="#131313" stroke-width="6"/><line x1="0" y1="22" x2="84" y2="22" stroke="#131313" stroke-width="5"/>
<rect x="24" y="34" width="36" height="20" rx="4" fill="#fef3c7" stroke="#131313" stroke-width="3"/></g>
<g id="box2" transform="translate(-4,-152)"><rect x="0" y="0" width="76" height="70" rx="10" fill="#f59e0b" stroke="#131313" stroke-width="6"/><line x1="0" y1="20" x2="76" y2="20" stroke="#131313" stroke-width="5"/></g>
<g id="cost-tag" transform="translate(2,-62)" opacity="0"><rect x="0" y="0" width="92" height="54" rx="10" fill="#dc2626" stroke="#131313" stroke-width="5"/>
<text id="cost-tag-t" x="46" y="36" font-family="JetBrains Mono" font-size="21" font-weight="800" fill="#fefefe" text-anchor="middle"></text></g></g>'''
    if kind == "phone":
        return '''<g id="phone" transform="translate(562,932)"><rect x="0" y="0" width="94" height="158" rx="16" fill="#0f172a" stroke="#131313" stroke-width="7"/>
<rect id="ph-scr" x="10" y="16" width="74" height="122" rx="8" fill="#1e293b"/>
<text id="ph-ico" x="47" y="68" font-family="Space Grotesk" font-size="34" text-anchor="middle"></text>
<text id="ph-lbl" x="47" y="108" font-family="JetBrains Mono" font-size="16" font-weight="800" fill="#fefefe" text-anchor="middle"></text>
<path id="ph-r1" d="M-15 24 Q-26 52 -15 80" fill="none" stroke="#ef4444" stroke-width="6" stroke-linecap="round" opacity="0"/>
<path id="ph-r2" d="M109 24 Q120 52 109 80" fill="none" stroke="#ef4444" stroke-width="6" stroke-linecap="round" opacity="0"/></g>'''
    if kind == "plate":
        return '''<g transform="translate(550,1020)"><ellipse cx="0" cy="24" rx="122" ry="30" fill="#fefefe" stroke="#131313" stroke-width="7"/><ellipse cx="0" cy="18" rx="95" ry="20" fill="#e2e8f0"/>
<rect x="-58" y="-12" width="14" height="38" rx="4" transform="rotate(-14 -58 -12)" fill="#facc15" stroke="#131313" stroke-width="4"/>
<rect x="-38" y="-18" width="14" height="42" rx="4" transform="rotate(8 -38 -18)" fill="#fde047" stroke="#131313" stroke-width="4"/>
<ellipse cx="32" cy="-2" rx="46" ry="26" fill="#b45309" stroke="#131313" stroke-width="6"/><path d="M64 2 L92 -12" stroke="#fef3c7" stroke-width="11" stroke-linecap="round"/>
<circle cx="94" cy="-14" r="9" fill="#fef3c7" stroke="#131313" stroke-width="4"/></g>'''
    return ""
