"""ApexVideoEngine - registro, selector automatico y generadores SVG de prefabs de escena."""
from . import characters as ch
from . import props_scenes as ps

PREFABS = ("counter", "chaos_desk", "call_live", "ui_focus", "split_screen", "studio")

INTENT_MAP = {
    "store": "counter",
    "hook": "counter",
    "counter": "counter",
    "chaos": "chaos_desk",
    "overwhelm": "chaos_desk",
    "excel": "chaos_desk",
    "error": "chaos_desk",
    "call": "call_live",
    "demo": "call_live",
    "meeting": "call_live",
    "advisor_call": "call_live",
    "ui": "ui_focus",
    "pos_demo": "ui_focus",
    "app": "ui_focus",
    "product": "ui_focus",
    "compare": "split_screen",
    "before_after": "split_screen",
    "split": "split_screen",
    "studio": "studio",
    "full_body": "studio",
    "showcase": "studio",
}


def resolve_prefab(toma_spec, prev_prefab, stage_default="counter"):
    """Selecciona el prefab de la toma: explicito > intent > herencia > default del stage."""
    warns = []
    if "prefab" in toma_spec:
        pf = toma_spec["prefab"]
        if pf not in PREFABS:
            warns.append(f"prefab '{pf}' desconocido ({'/'.join(PREFABS)}) -> {prev_prefab}")
            return prev_prefab, warns
        return pf, warns
    if "intent" in toma_spec:
        key = str(toma_spec["intent"]).strip().lower()
        if key in INTENT_MAP:
            return INTENT_MAP[key], warns
        warns.append(f"intent '{key}' sin mapeo -> {prev_prefab}")
    return prev_prefab or (stage_default if stage_default in PREFABS else "counter"), warns


def render_counter(stage, main_opts, main_x, has_advisor):
    lw = stage["left_wall"]
    return "\n".join([
        '<g id="prefab-counter" class="prefab-group">',
        ps.left_wall(lw),
        ch.main_char(main_opts, main_x),
        ch.advisor_char() if has_advisor else "",
        ps.counter(),
        ps.desk_left(stage["desk_left"]["type"]),
        ps.desk_right(stage["desk_right"]["type"]),
        "</g>",
    ])


def render_chaos_desk(stage, main_opts):
    return "\n".join([
        '<g id="prefab-chaos_desk" class="prefab-group" style="display:none">',
        # Hojas y desorden en fondo
        '<g transform="translate(80,660) rotate(-9)"><rect width="170" height="210" rx="10" fill="#fef2f2" stroke="#131313" stroke-width="6"/>'
        '<line x1="22" y1="45" x2="148" y2="45" stroke="#94a3b8" stroke-width="6"/><line x1="22" y1="80" x2="148" y2="80" stroke="#94a3b8" stroke-width="6"/>'
        '<text x="85" y="142" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#dc2626" text-anchor="middle">#REF!</text></g>',
        '<g transform="translate(815,650) rotate(11)"><rect width="175" height="215" rx="10" fill="#fffbeb" stroke="#131313" stroke-width="6"/>'
        '<line x1="22" y1="50" x2="152" y2="50" stroke="#94a3b8" stroke-width="6"/><line x1="22" y1="88" x2="132" y2="88" stroke="#94a3b8" stroke-width="6"/>'
        '<text x="87" y="152" font-family="JetBrains Mono" font-size="26" font-weight="800" fill="#dc2626" text-anchor="middle">ERROR</text></g>',
        ch.main_char(main_opts, 540, 815, group_id="cd-char", face_prefix="cdm"),
        # Escritorio oscuro amplio
        '<rect x="-460" y="1065" width="2000" height="1180" fill="#1e293b" stroke="#131313" stroke-width="9"/>',
        '<rect x="-460" y="1065" width="2000" height="44" fill="#334155" stroke="#131313" stroke-width="9"/>',
        # Laptop roja de error en primer plano centro-izquierda
        '<g transform="translate(150,875)">'
        '<rect x="28" y="0" width="320" height="190" rx="16" fill="#0f172a" stroke="#131313" stroke-width="8"/>'
        '<rect x="44" y="16" width="288" height="156" rx="10" fill="#450a0a"/>'
        '<text id="cd-t1" x="188" y="84" font-family="JetBrains Mono" font-size="30" font-weight="800" fill="#f87171" text-anchor="middle">#VALUE! ❌</text>'
        '<text id="cd-t2" x="188" y="132" font-family="JetBrains Mono" font-size="21" font-weight="700" fill="#fecaca" text-anchor="middle">TABLAS ROTAS</text>'
        '<path d="M8 192 L368 192 L392 224 L-16 224 Z" fill="#475569" stroke="#131313" stroke-width="8" stroke-linejoin="round"/></g>',
        # Pila de papeles + calculadora derecha
        '<g transform="translate(650,945)">'
        '<rect x="0" y="40" width="220" height="72" rx="10" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
        '<rect x="14" y="-8" width="210" height="58" rx="10" fill="#fee2e2" stroke="#131313" stroke-width="6"/>'
        '<text x="119" y="29" font-family="JetBrains Mono" font-size="20" font-weight="800" fill="#b91c1c" text-anchor="middle">CUADERNO ❌</text>'
        '<rect x="210" y="-18" width="110" height="142" rx="14" fill="#334155" stroke="#131313" stroke-width="7"/>'
        '<rect x="226" y="0" width="78" height="34" rx="6" fill="#991b1b"/><text x="265" y="24" font-family="JetBrains Mono" font-size="18" font-weight="800" fill="#fecaca" text-anchor="middle">ERR</text>'
        '<circle cx="242" cy="64" r="9" fill="#cbd5e1"/><circle cx="268" cy="64" r="9" fill="#cbd5e1"/><circle cx="292" cy="64" r="9" fill="#ef4444"/>'
        '<circle cx="242" cy="96" r="9" fill="#cbd5e1"/><circle cx="268" cy="96" r="9" fill="#cbd5e1"/><circle cx="292" cy="96" r="9" fill="#ef4444"/></g>',
        "</g>",
    ])


def render_call_live(stage, main_opts):
    return "\n".join([
        '<g id="prefab-call_live" class="prefab-group" style="display:none">',
        # Marco externo videollamada
        '<rect x="74" y="565" width="932" height="900" rx="34" fill="#0e0e11" stroke="#131313" stroke-width="10"/>',
        # Ventana superior: Asesor ApexCorp
        '<clipPath id="cl-top-clip"><rect x="96" y="588" width="888" height="414" rx="22"/></clipPath>',
        '<rect x="96" y="588" width="888" height="414" rx="22" fill="#0a2e0e" stroke="#cdff2a" stroke-width="6"/>',
        '<g clip-path="url(#cl-top-clip)">',
        ch.advisor_char(540, 775, group_id="cl-adv", tab_id="cl-adv-tab", scale=1.08, opacity=1, full_body=False),
        "</g>",
        '<rect x="116" y="606" width="268" height="46" rx="23" fill="#131318" stroke="#cdff2a" stroke-width="3"/>',
        '<circle cx="140" cy="629" r="8" fill="#27c93f"/>',
        '<text id="cl-live-txt" x="262" y="637" font-family="JetBrains Mono" font-size="19" font-weight="800" fill="#cdff2a" text-anchor="middle">DEMO 30:00 · VIVO</text>',
        # Ventana inferior: Dueno + progreso
        '<clipPath id="cl-bot-clip"><rect x="96" y="1024" width="888" height="418" rx="22"/></clipPath>',
        '<rect x="96" y="1024" width="888" height="418" rx="22" fill="#fef3c7" stroke="#131313" stroke-width="6"/>',
        '<g clip-path="url(#cl-bot-clip)">',
        ch.main_char(main_opts, 540, 1215, group_id="cl-char", face_prefix="clm", scale=1.04, full_body=False),
        "</g>",
        '<rect x="116" y="1364" width="848" height="68" rx="16" fill="#131318" stroke="#cdff2a" stroke-width="4"/>',
        '<text id="cl-status" x="540" y="1408" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#cdff2a" text-anchor="middle">1. NEGOCIO ✓   2. MÓDULOS ✓   3. EN VIVO</text>',
        "</g>",
    ])


def render_ui_focus(stage):
    return "\n".join([
        '<g id="prefab-ui_focus" class="prefab-group" style="display:none">',
        # Tablet / POS gigante en el centro
        '<rect x="74" y="575" width="932" height="870" rx="36" fill="#131316" stroke="#cdff2a" stroke-width="8"/>',
        '<rect x="102" y="604" width="876" height="812" rx="24" fill="#18181f" stroke="#282834" stroke-width="4"/>',
        # Barra superior app
        '<rect x="102" y="604" width="876" height="84" rx="24" fill="#0a2e0e"/>',
        '<text x="140" y="657" font-family="Space Grotesk" font-size="30" font-weight="700" fill="#cdff2a">Apex Balance · POS</text>',
        '<rect x="650" y="622" width="300" height="48" rx="24" fill="#cdff2a"/>',
        '<text id="uf-badge" x="800" y="654" font-family="JetBrains Mono" font-size="21" font-weight="800" fill="#131313" text-anchor="middle">SIN FÓRMULAS ✓</text>',
        # Columnas POS: Izquierda productos, Derecha cobro
        '<rect id="uf-item1" x="132" y="720" width="390" height="122" rx="18" fill="#1e293b" stroke="#27c93f" stroke-width="5"/>',
        '<text x="166" y="772" font-family="Space Grotesk" font-size="28" font-weight="700" fill="#fefefe">📦 Producto 1</text>',
        '<text x="166" y="814" font-family="JetBrains Mono" font-size="24" font-weight="700" fill="#cdff2a">S/ 15.00 · STOCK OK</text>',
        '<rect id="uf-item2" x="132" y="866" width="390" height="122" rx="18" fill="#1e293b" stroke="#475569" stroke-width="4"/>',
        '<text x="166" y="918" font-family="Space Grotesk" font-size="28" font-weight="700" fill="#fefefe">🧴 Producto 2</text>',
        '<text x="166" y="960" font-family="JetBrains Mono" font-size="24" font-weight="700" fill="#cbd5e1">S/ 10.00 · STOCK OK</text>',
        '<rect x="132" y="1012" width="390" height="148" rx="18" fill="#0f172a" stroke="#334155" stroke-width="4"/>',
        '<text x="327" y="1074" font-family="Space Grotesk" font-size="26" font-weight="700" fill="#94a3b8" text-anchor="middle">MÓDULOS ACTIVOS</text>',
        '<text id="uf-mods" x="327" y="1124" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#27c93f" text-anchor="middle">POS ✓  CAJA ✓  SUNAT ✓</text>',
        # Derecha: Total + Boton Cobrar
        '<rect x="550" y="720" width="396" height="440" rx="22" fill="#0f172a" stroke="#334155" stroke-width="5"/>',
        '<text x="748" y="782" font-family="JetBrains Mono" font-size="24" font-weight="700" fill="#94a3b8" text-anchor="middle">TOTAL A COBRAR</text>',
        '<text id="uf-total" x="748" y="876" font-family="Space Grotesk" font-size="68" font-weight="700" fill="#fefefe" text-anchor="middle">S/ 25.00</text>',
        '<rect x="584" y="920" width="328" height="64" rx="14" fill="#1e293b" stroke="#27c93f" stroke-width="3"/>',
        '<text id="uf-pay" x="748" y="961" font-family="JetBrains Mono" font-size="23" font-weight="800" fill="#cdff2a" text-anchor="middle">EFECTIVO / YAPE ✓</text>',
        '<rect id="uf-btn" x="584" y="1016" width="328" height="110" rx="20" fill="#cdff2a" stroke="#131313" stroke-width="6"/>',
        '<text id="uf-btn-txt" x="748" y="1082" font-family="Space Grotesk" font-size="29" font-weight="700" fill="#131313" text-anchor="middle">COBRAR EN 1 CLICK</text>',
        # Cursor animado en esquina del boton
        '<circle id="uf-tap" cx="888" cy="1104" r="18" fill="rgba(255,255,255,0.45)" stroke="#fefefe" stroke-width="5"/>',
        # Barra inferior estado
        '<rect x="132" y="1194" width="814" height="180" rx="20" fill="#0a2e0e" stroke="#27c93f" stroke-width="5"/>',
        '<text id="uf-msg" x="539" y="1272" font-family="Space Grotesk" font-size="34" font-weight="700" fill="#cdff2a" text-anchor="middle">✓ EN VIVO DESDE EL DÍA 1</text>',
        '<text id="uf-sub" x="539" y="1326" font-family="JetBrains Mono" font-size="24" font-weight="700" fill="#fefefe" text-anchor="middle">SIN TABLAS · SIN EXCEL · BOLETA LISTA</text>',
        "</g>",
    ])


def render_split_screen(stage, main_opts):
    return "\n".join([
        '<g id="prefab-split_screen" class="prefab-group" style="display:none">',
        # Mitad superior: ANTES (Frio / Caos)
        '<rect x="74" y="565" width="932" height="418" rx="28" fill="#191f2d" stroke="#ef4444" stroke-width="7"/>',
        '<rect x="108" y="592" width="380" height="54" rx="14" fill="#991b1b"/>',
        '<text x="298" y="628" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fefefe" text-anchor="middle">❌ ANTES · SIN SISTEMA</text>',
        '<text id="sp-top-txt" x="380" y="760" font-family="Space Grotesk" font-size="42" font-weight="700" fill="#fecaca" text-anchor="middle">NOCHES EN EXCEL ❌</text>',
        '<text id="sp-top-sub" x="380" y="822" font-family="JetBrains Mono" font-size="25" font-weight="700" fill="#f87171" text-anchor="middle">#REF! · CUADERNOS TACHADOS</text>',
        '<rect x="690" y="618" width="276" height="320" rx="18" fill="#450a0a" stroke="#ef4444" stroke-width="5"/>',
        '<text x="828" y="772" font-family="JetBrains Mono" font-size="44" font-weight="800" fill="#f87171" text-anchor="middle">ERROR</text>',
        '<text x="828" y="832" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#fecaca" text-anchor="middle">MIL FÓRMULAS</text>',
        # Divisor VS
        '<line x1="74" y1="1008" x2="1006" y2="1008" stroke="#cdff2a" stroke-width="8"/>',
        '<circle cx="540" cy="1008" r="38" fill="#cdff2a" stroke="#131313" stroke-width="7"/>',
        '<text x="540" y="1019" font-family="Space Grotesk" font-size="28" font-weight="800" fill="#131313" text-anchor="middle">VS</text>',
        # Mitad inferior: HOY (Apex Balance)
        '<rect x="74" y="1032" width="932" height="422" rx="28" fill="#0a2e0e" stroke="#cdff2a" stroke-width="7"/>',
        '<rect x="108" y="1058" width="410" height="54" rx="14" fill="#cdff2a"/>',
        '<text x="313" y="1094" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#131313" text-anchor="middle">✓ HOY · APEX BALANCE</text>',
        '<text id="sp-bot-txt" x="370" y="1228" font-family="Space Grotesk" font-size="40" font-weight="700" fill="#fefefe" text-anchor="middle">COMO USAR TU CELULAR</text>',
        '<text id="sp-bot-sub" x="370" y="1290" font-family="JetBrains Mono" font-size="25" font-weight="700" fill="#cdff2a" text-anchor="middle">COBRAS EN SEGUNDOS ✓</text>',
        '<clipPath id="sp-bot-clip"><rect x="690" y="1062" width="286" height="360" rx="20"/></clipPath>',
        '<rect x="690" y="1062" width="286" height="360" rx="20" fill="#fef3c7" stroke="#27c93f" stroke-width="5"/>',
        '<g clip-path="url(#sp-bot-clip)">',
        ch.main_char(main_opts, 833, 1265, group_id="sp-char", face_prefix="spm", scale=0.92, full_body=False),
        "</g>",
        "</g>",
    ])


def render_studio(stage, main_opts, has_advisor):
    mx = 420 if has_advisor else 540
    return "\n".join([
        '<g id="prefab-studio" class="prefab-group" style="display:none">',
        # Piso limpio de estudio con marcas sutiles de perspectiva para mostrar caminata y sombra
        '<rect x="-460" y="1210" width="2000" height="1030" fill="#e2e8f0" stroke="#131313" stroke-width="8"/>',
        '<rect x="-460" y="1210" width="2000" height="22" fill="#cbd5e1"/>',
        '<g id="studio-grid" stroke="#94a3b8" stroke-width="5" opacity="0.45">'
        '<line x1="-200" y1="1275" x2="1280" y2="1275"/>'
        '<line x1="-200" y1="1365" x2="1280" y2="1365"/>'
        '<line x1="120" y1="1210" x2="-40" y2="1520"/>'
        '<line x1="390" y1="1210" x2="310" y2="1520"/>'
        '<line x1="690" y1="1210" x2="770" y2="1520"/>'
        '<line x1="960" y1="1210" x2="1120" y2="1520"/>'
        '</g>',
        # Marca de piso movil para percibir avance al caminar
        '<g id="studio-ticks" fill="#64748b" opacity="0.55">'
        '<rect x="60" y="1296" width="84" height="12" rx="6"/>'
        '<rect x="340" y="1296" width="84" height="12" rx="6"/>'
        '<rect x="620" y="1296" width="84" height="12" rx="6"/>'
        '<rect x="900" y="1296" width="84" height="12" rx="6"/>'
        '<rect x="1180" y="1296" width="84" height="12" rx="6"/>'
        '</g>',
        ch.main_char(main_opts, mx, 855, group_id="st-char", face_prefix="stm", scale=1.08, full_body=True),
        ch.advisor_char(815, 890, group_id="st-adv", tab_id="st-adv-tab", scale=1.0, opacity=0, full_body=True) if has_advisor else "",
        "</g>",
    ])


def render_prefab(name, stage, main_opts, main_x, has_advisor):
    if name == "counter":
        return render_counter(stage, main_opts, main_x, has_advisor)
    if name == "chaos_desk":
        return render_chaos_desk(stage, main_opts)
    if name == "call_live":
        return render_call_live(stage, main_opts)
    if name == "ui_focus":
        return render_ui_focus(stage)
    if name == "split_screen":
        return render_split_screen(stage, main_opts)
    if name == "studio":
        return render_studio(stage, main_opts, has_advisor)
    return ""
