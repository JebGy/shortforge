"""ApexVideoEngine - personajes SVG parametrizables (cara unificada shock|stress|happy)."""

SKIN = "#efb385"

PRESETS = {
    "dueno":   dict(body="apron",  shirt="#fefefe", apron="#0f766e", hair="#334155", mustache=True,  hat=None,   bob=False),
    "duena":   dict(body="collar", shirt="#2563eb", apron=None,      hair="#271c16", mustache=False, hat=None,   bob=True),
    "pollero": dict(body="apron",  shirt="#fefefe", apron="#dc2626", hair="#334155", mustache=False, hat="chef", bob=False),
    "cajero":  dict(body="collar", shirt="#1e3a8a", apron=None,      hair="#1c1917", mustache=False, hat=None,   bob=False),
}


def _shade(hexcol, f=0.72):
    h = hexcol.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


def main_char(opts, x=430, y=815, group_id="char-main", face_prefix="m", scale=1.0):
    p = dict(PRESETS.get(opts.get("preset", "dueno"), PRESETS["dueno"]))
    for k in ("shirt", "apron", "hair", "mustache", "hat", "body", "skin", "hat_color", "bob"):
        if k in opts:
            p[k] = opts[k]
    if "cap" in opts:
        p["hat"] = "cap"; p["hat_color"] = opts["cap"]
    skin = p.get("skin", SKIN); hair = p["hair"]; shirt = p["shirt"]
    hat = p.get("hat"); hat_color = p.get("hat_color", "#fefefe")
    tr = f"translate({x},{y})" + (f" scale({scale})" if scale != 1.0 else "")
    s = [f'<g id="{group_id}" transform="{tr}">']
    if p.get("bob"):
        s.append(f'<rect x="-102" y="-120" width="204" height="122" rx="50" fill="{hair}" stroke="#131313" stroke-width="8"/>')
    if p.get("body", "apron") == "apron":
        apron = p.get("apron") or "#0f766e"
        s.append(f'<rect x="-116" y="22" width="232" height="250" rx="44" fill="{shirt}" stroke="#131313" stroke-width="9"/>')
        s.append(f'<rect x="-86" y="34" width="172" height="236" rx="16" fill="{apron}" stroke="#131313" stroke-width="8"/>')
        s.append(f'<rect x="-42" y="138" width="84" height="56" rx="10" fill="{_shade(apron)}" stroke="#131313" stroke-width="6"/>')
    else:
        s.append(f'<rect x="-116" y="22" width="232" height="250" rx="44" fill="{shirt}" stroke="#131313" stroke-width="9"/>')
        s.append('<polygon points="-38,22 38,22 0,98" fill="#fefefe" stroke="#131313" stroke-width="6"/>')
        if not p.get("bob"):
            s.append(f'<rect x="38" y="88" width="44" height="50" rx="8" fill="{_shade(shirt)}" stroke="#131313" stroke-width="5"/>')
    s.append(f'<circle cx="-90" cy="-64" r="20" fill="{skin}" stroke="#131313" stroke-width="8"/>')
    s.append(f'<circle cx="90" cy="-64" r="20" fill="{skin}" stroke="#131313" stroke-width="8"/>')
    s.append(f'<circle cx="0" cy="-68" r="88" fill="{skin}" stroke="#131313" stroke-width="9"/>')
    if hat == "chef":
        s.append('<path d="M-84 -105 C-96 -175 -35 -195 0 -185 C35 -195 96 -175 84 -105 Z" fill="#fefefe" stroke="#131313" stroke-width="8"/>')
        s.append('<rect x="-82" y="-114" width="164" height="28" rx="8" fill="#f1f5f9" stroke="#131313" stroke-width="7"/>')
    elif hat == "cap":
        s.append(f'<path d="M-88 -100 Q-90 -178 0 -178 Q90 -178 88 -100 Z" fill="{hat_color}" stroke="#131313" stroke-width="8"/>')
        s.append(f'<path d="M-92 -104 L92 -104 L108 -94 L-92 -94 Z" fill="{_shade(hat_color, 0.85)}" stroke="#131313" stroke-width="6"/>')
    else:
        s.append(f'<path d="M-88 -84 Q-68 -172 0 -168 Q68 -172 88 -84 Q42 -120 0 -114 Q-42 -120 -88 -84 Z" fill="{hair}" stroke="#131313" stroke-width="8"/>')
    s.append('<ellipse cx="-50" cy="-42" rx="16" ry="9" fill="#f87171" opacity="0.42"/>')
    s.append('<ellipse cx="50" cy="-42" rx="16" ry="9" fill="#f87171" opacity="0.42"/>')
    # --- caras
    s.append(f'''<g id="{face_prefix}-shock"><circle cx="-32" cy="-76" r="17" fill="#fefefe" stroke="#131313" stroke-width="6"/><circle cx="-32" cy="-76" r="7" fill="#131313"/>
<circle cx="32" cy="-76" r="17" fill="#fefefe" stroke="#131313" stroke-width="6"/><circle cx="32" cy="-76" r="7" fill="#131313"/><ellipse cx="0" cy="-24" rx="18" ry="20" fill="#131313"/></g>''')
    s.append(f'''<g id="{face_prefix}-stress" opacity="0"><path d="M-44 -86 L-20 -74 L-44 -62" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44 -86 L20 -74 L44 -62" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M-26 -22 Q0 -38 26 -22" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round"/>
<path d="M-112 -94 Q-126 -68 -112 -60 Q-98 -68 -112 -94 Z" fill="#38bdf8" stroke="#131313" stroke-width="5"/>
<path d="M110 -106 Q122 -84 110 -76 Q98 -84 110 -106 Z" fill="#38bdf8" stroke="#131313" stroke-width="5"/></g>''')
    s.append(f'''<g id="{face_prefix}-happy" opacity="0"><path d="M-42 -78 Q-30 -92 -18 -78" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round"/>
<path d="M18 -78 Q30 -92 42 -78" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round"/>
<path d="M-24 -30 Q0 -8 24 -30 Z" fill="#131313" stroke="#131313" stroke-width="5"/></g>''')
    if p.get("mustache"):
        s.append(f'<path d="M-24 -48 Q-11 -56 0 -50 Q11 -56 24 -48" fill="none" stroke="{hair}" stroke-width="7" stroke-linecap="round"/>')
    s.append("</g>")
    return "\n".join(s)


def advisor_char(x=815, y=825, group_id="char-advisor", tab_id="adv-tab-txt", scale=1.0, opacity=0):
    tr = f"translate({x},{y})" + (f" scale({scale})" if scale != 1.0 else "")
    return f'''<g id="{group_id}" transform="{tr}" opacity="{opacity}">
<rect x="-112" y="20" width="224" height="245" rx="44" fill="#0a2e0e" stroke="#131313" stroke-width="9"/>
<polygon points="-32,20 32,20 0,88" fill="#cdff2a" stroke="#131313" stroke-width="5"/>
<rect x="42" y="88" width="28" height="28" rx="4" fill="#fefefe" stroke="#131313" stroke-width="4"/>
<rect x="44" y="90" width="12" height="12" fill="#cdff2a"/>
<circle cx="-86" cy="-64" r="19" fill="#e6b085" stroke="#131313" stroke-width="8"/>
<circle cx="86" cy="-64" r="19" fill="#e6b085" stroke="#131313" stroke-width="8"/>
<circle cx="0" cy="-68" r="84" fill="#e6b085" stroke="#131313" stroke-width="9"/>
<path d="M-82 -86 Q-62 -160 0 -156 Q62 -160 82 -86 Q34 -120 0 -114 Q-36 -120 -82 -86 Z" fill="#1f1612" stroke="#131313" stroke-width="8"/>
<rect x="-54" y="-88" width="42" height="32" rx="10" fill="rgba(255,255,255,0.22)" stroke="#131313" stroke-width="6"/>
<rect x="12" y="-88" width="42" height="32" rx="10" fill="rgba(255,255,255,0.22)" stroke="#131313" stroke-width="6"/>
<line x1="-12" y1="-74" x2="12" y2="-74" stroke="#131313" stroke-width="6"/>
<circle cx="-33" cy="-72" r="6" fill="#131313"/><circle cx="33" cy="-72" r="6" fill="#131313"/>
<path d="M-24 -36 Q0 -14 24 -36" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>
<g transform="translate(-145,115)"><rect x="0" y="0" width="220" height="135" rx="18" fill="#131313" stroke="#cdff2a" stroke-width="6"/>
<text x="110" y="45" font-family="Space Grotesk" font-size="24" font-weight="700" fill="#cdff2a" text-anchor="middle">Apex Balance</text>
<rect x="16" y="64" width="188" height="44" rx="10" fill="#0a2e0e" stroke="#27c93f" stroke-width="3"/>
<text id="{tab_id}" x="110" y="93" font-family="JetBrains Mono" font-size="19" font-weight="700" fill="#fefefe" text-anchor="middle">APEX BALANCE ✓</text></g>
</g>'''
