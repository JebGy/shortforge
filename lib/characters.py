"""ApexVideoEngine - personajes SVG articulados con extremidades (cara unificada shock|stress|happy)."""

SKIN = "#efb385"

PRESETS = {
    "dueno":   dict(body="apron",  shirt="#fefefe", apron="#0f766e", hair="#334155", pants="#1e293b", mustache=True,  hat=None,   bob=False),
    "duena":   dict(body="collar", shirt="#2563eb", apron=None,      hair="#271c16", pants="#1e293b", mustache=False, hat=None,   bob=True),
    "pollero": dict(body="apron",  shirt="#fefefe", apron="#dc2626", hair="#334155", pants="#1f2937", mustache=False, hat="chef", bob=False),
    "cajero":  dict(body="collar", shirt="#1e3a8a", apron=None,      hair="#1c1917", pants="#0f172a", mustache=False, hat=None,   bob=False),
    # Don Pepe: camisa celeste a rayas, mandil blanco con chapa, tupe oscuro, orejas grandes, cejas gruesas
    "don_pepe": dict(body="apron", shirt="#7dd3fc", apron="#f8fafc", hair="#2b1d16", pants="#334155", mustache=False, hat=None, bob=False,
                     skin="#e3a572", stripes="#0ea5e9", big_ears=True, quiff=True, brows=True, nose=True, tag="DON PEPE"),
    "dona_rosa": dict(body="collar", shirt="#be185d", apron=None, hair="#3b2417", pants="#1e293b", mustache=False, hat=None, bob=True, brows=True),
    # CM IA: Community Manager IA de ApexCorp con hoodie tech, headset y lentes cian
    "cm_ia": dict(body="collar", shirt="#0f172a", apron=None, hair="#1e293b", pants="#09090b", mustache=False, hat=None, bob=False,
                 skin="#e0f2fe", brows=True, headset=True, glasses=True, cm_badge="CM · IA"),
    "jefe": dict(body="collar", shirt="#18181b", apron=None, hair="#0f172a", pants="#09090b", mustache=False, hat=None, bob=False,
                 skin="#efb385", brows=True, quiff=True, cm_badge="JEFE"),
}


def _shade(hexcol, f=0.72):
    h = hexcol.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


def _legs_svg(prefix, pants="#1e293b"):
    shoe = "#27272a"
    sole = "#e2e8f0"
    shin_col = _shade(pants, 0.88)
    parts = [
        f'<ellipse id="{prefix}-shadow" cx="0" cy="434" rx="112" ry="19" fill="#131313" opacity="0.20"/>',
    ]
    for side, hx in (("l", -52), ("r", 52)):
        parts.append(
            f'<g id="{prefix}-leg-{side}" transform="translate({hx},250)">'
            f'<rect x="-24" y="-8" width="48" height="100" rx="22" fill="{pants}" stroke="#131313" stroke-width="8"/>'
            f'<g id="{prefix}-shin-{side}" transform="translate(0,82)">'
            f'<rect x="-21" y="-10" width="42" height="92" rx="19" fill="{shin_col}" stroke="#131313" stroke-width="8"/>'
            f'<path d="M-28 80 Q-28 58 0 58 Q30 58 36 78 Q36 94 26 94 L-26 94 Q-32 94 -28 80 Z" fill="{shoe}" stroke="#131313" stroke-width="7" stroke-linejoin="round"/>'
            f'<line x1="-22" y1="87" x2="28" y2="87" stroke="{sole}" stroke-width="4" stroke-linecap="round"/>'
            f'</g></g>'
        )
    return "\n".join(parts)


def _arm_svg(prefix, side, sx, sleeve, skin, stripes=None):
    st = ""
    if stripes:
        st = (f'<clipPath id="{prefix}-sc-{side}"><rect x="-24" y="-22" width="48" height="106" rx="24"/></clipPath>'
              f'<g clip-path="url(#{prefix}-sc-{side})">'
              + "".join(f'<rect x="-26" y="{-14 + i * 22}" width="52" height="10" fill="{stripes}" opacity="0.85"/>' for i in range(5))
              + '</g>')
    return (
        f'<g id="{prefix}-arm-{side}" transform="translate({sx},66)">'
        f'<rect x="-24" y="-22" width="48" height="106" rx="24" fill="{_shade(sleeve, 0.94)}" stroke="#131313" stroke-width="8"/>'
        f'{st}'
        f'<g id="{prefix}-fore-{side}" transform="translate(0,74)">'
        f'<rect x="-19" y="-16" width="38" height="90" rx="19" fill="{skin}" stroke="#131313" stroke-width="7"/>'
        f'<circle cx="0" cy="72" r="21" fill="{skin}" stroke="#131313" stroke-width="7"/>'
        f'</g></g>'
    )


def _props_svg(prefix):
    return (
        f'<g id="{prefix}-prop-phone" transform="translate(-14,96)" opacity="0">'
        f'<rect x="0" y="0" width="60" height="96" rx="12" fill="#0f172a" stroke="#131313" stroke-width="6"/>'
        f'<rect x="7" y="11" width="46" height="72" rx="6" fill="#38bdf8"/>'
        f'<rect x="13" y="22" width="34" height="10" rx="4" fill="#fefefe" opacity="0.9"/>'
        f'<rect x="13" y="38" width="24" height="8" rx="4" fill="#cdff2a"/>'
        f'<rect x="13" y="54" width="34" height="18" rx="5" fill="#0ea5e9"/>'
        f'</g>'
        f'<g id="{prefix}-prop-box" transform="translate(-68,94)" opacity="0">'
        f'<rect x="0" y="0" width="136" height="110" rx="12" fill="#d97706" stroke="#131313" stroke-width="7"/>'
        f'<line x1="0" y1="30" x2="136" y2="30" stroke="#131313" stroke-width="6"/>'
        f'<rect x="50" y="0" width="36" height="30" fill="#fde68a" stroke="#131313" stroke-width="4"/>'
        f'<rect x="42" y="52" width="52" height="28" rx="5" fill="#fef3c7" stroke="#131313" stroke-width="4"/>'
        f'</g>'
    )


def main_char(opts, x=430, y=815, group_id="char-main", face_prefix="m", scale=1.0, full_body=True):
    p = dict(PRESETS.get(opts.get("preset", "dueno"), PRESETS["dueno"]))
    for k in ("shirt", "apron", "hair", "pants", "mustache", "hat", "body", "skin", "hat_color", "bob", "stripes", "big_ears", "quiff", "brows", "nose", "tag", "headset", "glasses", "cm_badge"):
        if k in opts:
            p[k] = opts[k]
    if "cap" in opts:
        p["hat"] = "cap"; p["hat_color"] = opts["cap"]
    skin = p.get("skin", SKIN); hair = p["hair"]; shirt = p["shirt"]; pants = p.get("pants", "#1e293b")
    hat = p.get("hat"); hat_color = p.get("hat_color", "#fefefe")
    tr = f"translate({x},{y})" + (f" scale({scale})" if scale != 1.0 else "")
    s = [f'<g id="{group_id}" transform="{tr}" data-rig="{face_prefix}">']
    s.append(f'<g id="{face_prefix}-root">')
    if full_body:
        s.append(_legs_svg(face_prefix, pants))
    s.append(f'<g id="{face_prefix}-upper">')
    # Torso
    if p.get("body", "apron") == "apron":
        apron = p.get("apron") or "#0f766e"
        s.append(f'<rect x="-116" y="22" width="232" height="250" rx="44" fill="{shirt}" stroke="#131313" stroke-width="9"/>')
        if p.get("stripes"):
            s.append(f'<clipPath id="{face_prefix}-tclip"><rect x="-116" y="22" width="232" height="250" rx="44"/></clipPath><g clip-path="url(#{face_prefix}-tclip)">'
                     + "".join(f'<rect x="-120" y="{28 + i * 24}" width="240" height="11" fill="{p["stripes"]}" opacity="0.85"/>' for i in range(10)) + '</g>')
        s.append(f'<rect x="-86" y="34" width="172" height="236" rx="16" fill="{apron}" stroke="#131313" stroke-width="8"/>')
        s.append(f'<rect x="-42" y="138" width="84" height="56" rx="10" fill="{_shade(apron)}" stroke="#131313" stroke-width="6"/>')
        if p.get("tag"):
            s.append(f'<rect x="-62" y="72" width="124" height="38" rx="19" fill="#0ea5e9" stroke="#131313" stroke-width="6"/>')
            s.append(f'<text x="0" y="99" font-family="Space Grotesk" font-size="22" font-weight="800" fill="#fefefe" text-anchor="middle">{p["tag"]}</text>')
    else:
        s.append(f'<rect x="-116" y="22" width="232" height="250" rx="44" fill="{shirt}" stroke="#131313" stroke-width="9"/>')
        s.append('<polygon points="-38,22 38,22 0,98" fill="#fefefe" stroke="#131313" stroke-width="6"/>')
        if not p.get("bob"):
            s.append(f'<rect x="38" y="88" width="44" height="50" rx="8" fill="{_shade(shirt)}" stroke="#131313" stroke-width="5"/>')
        if p.get("cm_badge"):
            s.append('<rect x="-78" y="152" width="156" height="44" rx="14" fill="#cdff2a" stroke="#131313" stroke-width="6"/>')
            s.append(f'<text x="0" y="182" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#131313" text-anchor="middle">{p["cm_badge"]}</text>')
    # Cabeza articulada
    s.append(f'<g id="{face_prefix}-head">')
    if p.get("bob"):
        s.append(f'<rect x="-102" y="-120" width="204" height="122" rx="50" fill="{hair}" stroke="#131313" stroke-width="8"/>')
    if p.get("big_ears"):
        for ex in (-98, 98):
            s.append(f'<ellipse cx="{ex}" cy="-64" rx="27" ry="34" fill="{skin}" stroke="#131313" stroke-width="8"/>')
            s.append(f'<path d="M{ex - 8 if ex < 0 else ex + 8} -78 Q{ex} -62 {ex - 8 if ex < 0 else ex + 8} -48" fill="none" stroke="#131313" stroke-width="5" stroke-linecap="round" opacity="0.55"/>')
    else:
        s.append(f'<circle cx="-90" cy="-64" r="20" fill="{skin}" stroke="#131313" stroke-width="8"/>')
        s.append(f'<circle cx="90" cy="-64" r="20" fill="{skin}" stroke="#131313" stroke-width="8"/>')
    s.append(f'<circle cx="0" cy="-68" r="88" fill="{skin}" stroke="#131313" stroke-width="9"/>')
    if hat == "chef":
        s.append('<path d="M-84 -105 C-96 -175 -35 -195 0 -185 C35 -195 96 -175 84 -105 Z" fill="#fefefe" stroke="#131313" stroke-width="8"/>')
        s.append('<rect x="-82" y="-114" width="164" height="28" rx="8" fill="#f1f5f9" stroke="#131313" stroke-width="7"/>')
    elif hat == "cap":
        s.append(f'<path d="M-88 -100 Q-90 -178 0 -178 Q90 -178 88 -100 Z" fill="{hat_color}" stroke="#131313" stroke-width="8"/>')
        s.append(f'<path d="M-92 -104 L92 -104 L108 -94 L-92 -94 Z" fill="{_shade(hat_color, 0.85)}" stroke="#131313" stroke-width="6"/>')
    elif hat == "santa":
        s.append('<path d="M-86 -102 Q-42 -204 52 -186 L88 -112 Z" fill="#dc2626" stroke="#131313" stroke-width="8"/>')
        s.append('<rect x="-92" y="-116" width="184" height="30" rx="15" fill="#fefefe" stroke="#131313" stroke-width="7"/>')
        s.append('<circle cx="80" cy="-150" r="21" fill="#fefefe" stroke="#131313" stroke-width="7"/>')
    elif p.get("quiff"):
        s.append(f'<path d="M-90 -80 Q-102 -150 -40 -184 Q18 -208 74 -172 Q102 -140 90 -80 Q58 -112 6 -108 Q-44 -112 -90 -80 Z" fill="{hair}" stroke="#131313" stroke-width="8"/>')
        s.append(f'<path d="M-70 -150 Q-20 -186 38 -170" fill="none" stroke="#6b4a35" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
        for sx in (-84, 84):
            s.append(f'<rect x="{sx - 7}" y="-100" width="14" height="40" rx="7" fill="{hair}"/>')
    else:
        s.append(f'<path d="M-88 -84 Q-68 -172 0 -168 Q68 -172 88 -84 Q42 -120 0 -114 Q-42 -120 -88 -84 Z" fill="{hair}" stroke="#131313" stroke-width="8"/>')
    if p.get("brows"):
        s.append(f'<path d="M-52 -104 Q-32 -114 -12 -104" fill="none" stroke="{hair}" stroke-width="11" stroke-linecap="round"/>')
        s.append(f'<path d="M12 -104 Q32 -114 52 -104" fill="none" stroke="{hair}" stroke-width="11" stroke-linecap="round"/>')
    if p.get("nose"):
        s.append(f'<path d="M-4 -66 Q-26 -44 -4 -38 Q12 -36 12 -48" fill="{_shade(skin, 0.94)}" stroke="#131313" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append('<ellipse cx="-50" cy="-42" rx="16" ry="9" fill="#f87171" opacity="0.42"/>')
    s.append('<ellipse cx="50" cy="-42" rx="16" ry="9" fill="#f87171" opacity="0.42"/>')
    # Caras
    s.append(f'''<g id="{face_prefix}-shock"><circle cx="-32" cy="-76" r="17" fill="#fefefe" stroke="#131313" stroke-width="6"/><circle cx="-32" cy="-76" r="7" fill="#131313"/>
<circle cx="32" cy="-76" r="17" fill="#fefefe" stroke="#131313" stroke-width="6"/><circle cx="32" cy="-76" r="7" fill="#131313"/><ellipse id="{face_prefix}-m-shock" cx="0" cy="-24" rx="18" ry="20" fill="#131313"/></g>''')
    s.append(f'''<g id="{face_prefix}-stress" opacity="0"><path d="M-44 -86 L-20 -74 L-44 -62" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44 -86 L20 -74 L44 -62" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M-26 -22 Q0 -38 26 -22" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round"/>
<path d="M-112 -94 Q-126 -68 -112 -60 Q-98 -68 -112 -94 Z" fill="#38bdf8" stroke="#131313" stroke-width="5"/>
<path d="M110 -106 Q122 -84 110 -76 Q98 -84 110 -106 Z" fill="#38bdf8" stroke="#131313" stroke-width="5"/></g>''')
    s.append(f'''<g id="{face_prefix}-happy" opacity="0"><path d="M-42 -78 Q-30 -92 -18 -78" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round"/>
<path d="M18 -78 Q30 -92 42 -78" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round"/>
<path d="M-24 -30 Q0 -8 24 -30 Z" fill="#131313" stroke="#131313" stroke-width="5"/></g>''')
    # Parpadeo deterministico (cubre ojos en shock)
    s.append(
        f'<g id="{face_prefix}-blink" opacity="0">'
        f'<circle cx="-32" cy="-76" r="19" fill="{skin}"/>'
        f'<circle cx="32" cy="-76" r="19" fill="{skin}"/>'
        f'<path d="M-48 -76 Q-32 -68 -16 -76" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M16 -76 Q32 -68 48 -76" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        f'</g>'
    )
    # Boca hablada (talk_lip) - activa cuando habla en shock o happy
    s.append(
        f'<ellipse id="{face_prefix}-talk" cx="0" cy="-24" rx="14" ry="8" fill="#131313" stroke="#131313" stroke-width="4" opacity="0"/>'
    )
    if p.get("mustache"):
        s.append(f'<path d="M-24 -48 Q-11 -56 0 -50 Q11 -56 24 -48" fill="none" stroke="{hair}" stroke-width="7" stroke-linecap="round"/>')
    if p.get("glasses"):
        s.append('<rect x="-60" y="-98" width="54" height="42" rx="12" fill="#38bdf8" fill-opacity="0.18" stroke="#38bdf8" stroke-width="6"/>')
        s.append('<rect x="6" y="-98" width="54" height="42" rx="12" fill="#38bdf8" fill-opacity="0.18" stroke="#38bdf8" stroke-width="6"/>')
        s.append('<line x1="-6" y1="-78" x2="6" y2="-78" stroke="#38bdf8" stroke-width="6"/>')
    if p.get("headset"):
        s.append('<path d="M-92 -72 Q-92 -176 0 -176 Q92 -176 92 -72" fill="none" stroke="#cdff2a" stroke-width="10" stroke-linecap="round"/>')
        s.append('<rect x="-106" y="-94" width="24" height="52" rx="10" fill="#1e293b" stroke="#cdff2a" stroke-width="5"/>')
        s.append('<rect x="82" y="-94" width="24" height="52" rx="10" fill="#1e293b" stroke="#cdff2a" stroke-width="5"/>')
        s.append('<path d="M92 -50 Q86 -16 32 -16" fill="none" stroke="#131313" stroke-width="6" stroke-linecap="round"/>')
        s.append('<circle cx="28" cy="-16" r="8" fill="#cdff2a" stroke="#131313" stroke-width="4"/>')
    s.append("</g>")  # /head
    # Props en manos (visibles segun pose)
    s.append(_props_svg(face_prefix))
    # Brazos articulados
    s.append(_arm_svg(face_prefix, "l", -110, shirt, skin, p.get("stripes")))
    s.append(_arm_svg(face_prefix, "r", 110, shirt, skin, p.get("stripes")))
    s.append("</g></g></g>")  # /upper /root /group_id
    return "\n".join(s)


def advisor_char(x=815, y=825, group_id="char-advisor", tab_id="adv-tab-txt", scale=1.0, opacity=0, full_body=True):
    pre = "adv" if group_id == "char-advisor" else ("stadv" if group_id == "st-adv" else "cladv")
    skin = "#e6b085"
    jacket = "#0a2e0e"
    tr = f"translate({x},{y})" + (f" scale({scale})" if scale != 1.0 else "")
    legs = _legs_svg(pre, "#18181b") if full_body else ""
    return f'''<g id="{group_id}" transform="{tr}" opacity="{opacity}" data-adv-rig="{pre}">
<g id="{pre}-root">
{legs}
<g id="{pre}-upper">
<rect x="-112" y="20" width="224" height="245" rx="44" fill="{jacket}" stroke="#131313" stroke-width="9"/>
<polygon points="-32,20 32,20 0,88" fill="#cdff2a" stroke="#131313" stroke-width="5"/>
<rect x="42" y="88" width="28" height="28" rx="4" fill="#fefefe" stroke="#131313" stroke-width="4"/>
<rect x="44" y="90" width="12" height="12" fill="#cdff2a"/>
<g id="{pre}-head">
<circle cx="-86" cy="-64" r="19" fill="{skin}" stroke="#131313" stroke-width="8"/>
<circle cx="86" cy="-64" r="19" fill="{skin}" stroke="#131313" stroke-width="8"/>
<circle cx="0" cy="-68" r="84" fill="{skin}" stroke="#131313" stroke-width="9"/>
<path d="M-82 -86 Q-62 -160 0 -156 Q62 -160 82 -86 Q34 -120 0 -114 Q-36 -120 -82 -86 Z" fill="#1f1612" stroke="#131313" stroke-width="8"/>
<rect x="-54" y="-88" width="42" height="32" rx="10" fill="rgba(255,255,255,0.22)" stroke="#131313" stroke-width="6"/>
<rect x="12" y="-88" width="42" height="32" rx="10" fill="rgba(255,255,255,0.22)" stroke="#131313" stroke-width="6"/>
<line x1="-12" y1="-74" x2="12" y2="-74" stroke="#131313" stroke-width="6"/>
<circle cx="-33" cy="-72" r="6" fill="#131313"/><circle cx="33" cy="-72" r="6" fill="#131313"/>
<g id="{pre}-blink" opacity="0">
<rect x="-48" y="-82" width="30" height="20" rx="6" fill="{skin}"/>
<rect x="18" y="-82" width="30" height="20" rx="6" fill="{skin}"/>
<line x1="-45" y1="-72" x2="-21" y2="-72" stroke="#131313" stroke-width="5" stroke-linecap="round"/>
<line x1="21" y1="-72" x2="45" y2="-72" stroke="#131313" stroke-width="5" stroke-linecap="round"/>
</g>
<path d="M-24 -36 Q0 -14 24 -36" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>
</g>
{_arm_svg(pre, "l", -106, jacket, skin)}
{_arm_svg(pre, "r", 106, jacket, skin)}
<g transform="translate(-145,115)"><rect x="0" y="0" width="220" height="135" rx="18" fill="#131313" stroke="#cdff2a" stroke-width="6"/>
<text x="110" y="45" font-family="Space Grotesk" font-size="24" font-weight="700" fill="#cdff2a" text-anchor="middle">Apex Balance</text>
<rect x="16" y="64" width="188" height="44" rx="10" fill="#0a2e0e" stroke="#27c93f" stroke-width="3"/>
<text id="{tab_id}" x="110" y="93" font-family="JetBrains Mono" font-size="19" font-weight="700" fill="#fefefe" text-anchor="middle">APEX BALANCE ✓</text></g>
</g></g></g>'''
