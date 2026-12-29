"""ApexVideoEngine - registro, selector automatico y generadores SVG de prefabs de escena."""
from . import characters as ch
from . import props_scenes as ps

PREFABS = ("counter", "chaos_desk", "call_live", "ui_focus", "split_screen", "studio", "road_stop", "workshop_crane", "xmas_story", "gift_exchange", "two_stores", "cash_audit", "quote_race", "pet_grooming", "supplier_bidding", "ledger_chase", "xmas_dinner", "beach_trip", "modern_shop")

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
    "road": "road_stop",
    "truck": "road_stop",
    "police": "road_stop",
    "route": "road_stop",
    "workshop": "workshop_crane",
    "crane": "workshop_crane",
    "mechanic": "workshop_crane",
    "taller": "workshop_crane",
    "xmas": "xmas_story",
    "santa": "xmas_story",
    "navidad": "xmas_story",
    "sleigh": "xmas_story",
    "gift": "gift_exchange",
    "exchange": "gift_exchange",
    "return": "gift_exchange",
    "cambio": "gift_exchange",
    "devolucion": "gift_exchange",
    "two_stores": "two_stores",
    "duel": "two_stores",
    "tiendas": "two_stores",
    "versus": "two_stores",
    "audit": "cash_audit",
    "cash_audit": "cash_audit",
    "sobrante": "cash_audit",
    "arqueo": "cash_audit",
    "quote": "quote_race",
    "quote_race": "quote_race",
    "race": "quote_race",
    "cotiza": "quote_race",
    "cotizacion": "quote_race",
    "pet": "pet_grooming",
    "grooming": "pet_grooming",
    "vet": "pet_grooming",
    "mascotas": "pet_grooming",
    "bid": "supplier_bidding",
    "bidding": "supplier_bidding",
    "supplier_bidding": "supplier_bidding",
    "subasta": "supplier_bidding",
    "compras": "supplier_bidding",
    "ledger": "ledger_chase",
    "fiado": "ledger_chase",
    "fiados": "ledger_chase",
    "deuda": "ledger_chase",
    "cobranza": "ledger_chase",
    "cena": "xmas_dinner",
    "paneton": "xmas_dinner",
    "gracias": "xmas_dinner",
    "beach": "beach_trip",
    "playa": "beach_trip",
    "viaje": "beach_trip",
    "shop": "modern_shop",
    "tienda_nueva": "modern_shop",
    "rebaja": "modern_shop",
}


def resolve_prefab(toma_spec, prev_prefab, stage_default="counter"):
    """Selecciona el prefab de la toma: explicito >intent >herencia >default del stage."""
    warns = []
    if "prefab" in toma_spec:
        pf = toma_spec["prefab"]
        if pf not in PREFABS:
            warns.append(f"prefab '{pf}' desconocido ({'/'.join(PREFABS)}) ->{prev_prefab}")
            return prev_prefab, warns
        return pf, warns
    if "intent" in toma_spec:
        key = str(toma_spec["intent"]).strip().lower()
        if key in INTENT_MAP:
            return INTENT_MAP[key], warns
        warns.append(f"intent '{key}' sin mapeo ->{prev_prefab}")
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
        '<text id="cd-t1" x="188" y="84" font-family="JetBrains Mono" font-size="30" font-weight="800" fill="#f87171" text-anchor="middle">#VALUE!</text>'
        '<text id="cd-t2" x="188" y="132" font-family="JetBrains Mono" font-size="21" font-weight="700" fill="#fecaca" text-anchor="middle">TABLAS ROTAS</text>'
        '<path d="M8 192 L368 192 L392 224 L-16 224 Z" fill="#475569" stroke="#131313" stroke-width="8" stroke-linejoin="round"/></g>',
        # Pila de papeles + calculadora derecha
        '<g transform="translate(650,945)">'
        '<rect x="0" y="40" width="220" height="72" rx="10" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
        '<rect x="14" y="-8" width="210" height="58" rx="10" fill="#fee2e2" stroke="#131313" stroke-width="6"/>'
        '<text x="119" y="29" font-family="JetBrains Mono" font-size="20" font-weight="800" fill="#b91c1c" text-anchor="middle">CUADERNO</text>'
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
        '<text x="166" y="772" font-family="Space Grotesk" font-size="28" font-weight="700" fill="#fefefe">Producto 1</text>',
        '<text x="166" y="814" font-family="JetBrains Mono" font-size="24" font-weight="700" fill="#cdff2a">S/ 15.00 · STOCK OK</text>',
        '<rect id="uf-item2" x="132" y="866" width="390" height="122" rx="18" fill="#1e293b" stroke="#475569" stroke-width="4"/>',
        '<text x="166" y="918" font-family="Space Grotesk" font-size="28" font-weight="700" fill="#fefefe">Producto 2</text>',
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
        '<text x="298" y="628" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fefefe" text-anchor="middle">ANTES · SIN SISTEMA</text>',
        '<text id="sp-top-txt" x="380" y="760" font-family="Space Grotesk" font-size="42" font-weight="700" fill="#fecaca" text-anchor="middle">NOCHES EN EXCEL</text>',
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


def render_road_stop(stage, main_opts):
    # Ventana de cabina con Lucho manejando (mini char sincronizado con setFace)
    driver = ch.main_char(main_opts, 452, 992, group_id="rs-driver", face_prefix="rsm", scale=0.46, full_body=False)
    wheel = (
        '<circle cx="0" cy="0" r="46" fill="#0f172a" stroke="#131313" stroke-width="8"/>'
        '<circle cx="0" cy="0" r="22" fill="#94a3b8" stroke="#131313" stroke-width="5"/>'
        '<line x1="-20" y1="0" x2="20" y2="0" stroke="#131313" stroke-width="5"/>'
        '<line x1="0" y1="-20" x2="0" y2="20" stroke="#131313" stroke-width="5"/>'
    )
    return "\n".join([
        '<g id="prefab-road_stop" class="prefab-group" style="display:none">',
        # Horizonte / cerros en parallax
        '<g id="rs-hills" opacity="0.55">'
        '<path d="M-400 1090 Q-180 880 80 1090 T560 1090 T1040 1090 T1520 1090 Z" fill="#0f766e" stroke="#131313" stroke-width="6"/>'
        '<path d="M-240 1090 Q40 940 320 1090 T880 1090 T1440 1090 Z" fill="#115e59" stroke="#131313" stroke-width="5"/>'
        '</g>',
        # Carretera amplia
        '<rect x="-460" y="1085" width="2000" height="12" fill="#f59e0b" stroke="#131313" stroke-width="4"/>',
        '<rect x="-460" y="1097" width="2000" height="1140" fill="#1e293b" stroke="#131313" stroke-width="8"/>',
        '<g id="rs-dashes" fill="#fef08a">'
        '<rect x="-260" y="1225" width="140" height="18" rx="8"/><rect x="40" y="1225" width="140" height="18" rx="8"/>'
        '<rect x="340" y="1225" width="140" height="18" rx="8"/><rect x="640" y="1225" width="140" height="18" rx="8"/>'
        '<rect x="940" y="1225" width="140" height="18" rx="8"/><rect x="1240" y="1225" width="140" height="18" rx="8"/>'
        '</g>',
        # Furgon de reparto con cajas visibles
        '<g id="rs-truck">',
        '<ellipse cx="345" cy="1238" rx="245" ry="22" fill="#09090b" opacity="0.45"/>',
        # Tolva con ventanilla abierta mostrando cajas de mercaderia
        '<rect x="85" y="885" width="320" height="260" rx="24" fill="#f59e0b" stroke="#131313" stroke-width="9"/>',
        '<rect x="108" y="908" width="274" height="162" rx="14" fill="#fef3c7" stroke="#131313" stroke-width="6"/>',
        '<g id="rs-cargo">'
        '<rect x="126" y="982" width="76" height="72" rx="8" fill="#d97706" stroke="#131313" stroke-width="5"/><line x1="126" y1="1004" x2="202" y2="1004" stroke="#131313" stroke-width="4"/>'
        '<rect x="212" y="974" width="78" height="80" rx="8" fill="#b45309" stroke="#131313" stroke-width="5"/><line x1="212" y1="998" x2="290" y2="998" stroke="#131313" stroke-width="4"/>'
        '<rect x="298" y="990" width="68" height="64" rx="8" fill="#d97706" stroke="#131313" stroke-width="5"/>'
        '<rect x="164" y="920" width="74" height="62" rx="8" fill="#f59e0b" stroke="#131313" stroke-width="5"/>'
        '</g>',
        # Cartel lateral en tolva
        '<rect x="116" y="1082" width="258" height="44" rx="10" fill="#131318" stroke="#cdff2a" stroke-width="4"/>',
        '<text id="rs-truck-msg" x="245" y="1112" font-family="JetBrains Mono" font-size="20" font-weight="800" fill="#cdff2a" text-anchor="middle">MERCADERÍA</text>',
        # Cabina delantera con ventana abierta
        '<path d="M405 928 H522 Q575 928 598 1004 L608 1145 H405 Z" fill="#facc15" stroke="#131313" stroke-width="9" stroke-linejoin="round"/>',
        '<clipPath id="rs-win-clip"><path d="M420 946 H518 Q556 946 572 1018 H420 Z"/></clipPath>',
        '<path d="M420 946 H518 Q556 946 572 1018 H420 Z" fill="#bae6fd" stroke="#131313" stroke-width="6"/>',
        '<g clip-path="url(#rs-win-clip)">', driver, '</g>',
        '<rect x="425" y="1058" width="44" height="12" rx="6" fill="#131313"/>',
        '<rect x="594" y="1074" width="22" height="32" rx="6" fill="#fef08a" stroke="#131313" stroke-width="5"/>',
        # Llantas giratorias
        f'<g id="rs-w1" transform="translate(185,1178)">{wheel}</g>',
        f'<g id="rs-w2" transform="translate(515,1178)">{wheel}</g>',
        '</g>',
        # Policia / Control en ruta (derecha)
        '<g id="rs-cop" transform="translate(835,965)" opacity="0">',
        '<ellipse cx="0" cy="285" rx="88" ry="16" fill="#09090b" opacity="0.45"/>',
        # Poste con circulina policial detras/al lado del control
        '<rect x="82" y="-120" width="14" height="395" rx="6" fill="#475569" stroke="#131313" stroke-width="5"/>',
        '<rect x="54" y="-146" width="70" height="34" rx="10" fill="#0f172a" stroke="#131313" stroke-width="5"/>',
        '<circle id="rs-siren-r" cx="72" cy="-129" r="11" fill="#ef4444"/>',
        '<circle id="rs-siren-b" cx="106" cy="-129" r="11" fill="#3b82f6"/>',
        # Piernas policiales
        '<rect x="-42" y="135" width="36" height="145" rx="14" fill="#1e3a8a" stroke="#131313" stroke-width="7"/>',
        '<rect x="6" y="135" width="36" height="145" rx="14" fill="#1e3a8a" stroke="#131313" stroke-width="7"/>',
        '<rect x="-48" y="264" width="44" height="22" rx="8" fill="#0f172a" stroke="#131313" stroke-width="5"/>',
        '<rect x="4" y="264" width="44" height="22" rx="8" fill="#0f172a" stroke="#131313" stroke-width="5"/>',
        # Torso uniforme + chaleco reflectivo neon
        '<rect x="-64" y="-2" width="128" height="150" rx="28" fill="#1e3a8a" stroke="#131313" stroke-width="8"/>',
        '<rect x="-52" y="14" width="104" height="118" rx="16" fill="#cdff2a" stroke="#131313" stroke-width="6"/>',
        '<rect x="-52" y="64" width="104" height="16" fill="#0f172a" opacity="0.25"/>',
        # Brazo izquierdo levantado con paleta ALTO / PASE
        '<g id="rs-cop-arm" transform="translate(-62,22) rotate(42)">',
        '<rect x="-18" y="-110" width="34" height="118" rx="16" fill="#1e3a8a" stroke="#131313" stroke-width="7"/>',
        '<rect x="-4" y="-182" width="12" height="72" rx="4" fill="#475569" stroke="#131313" stroke-width="4"/>',
        '<circle id="rs-sign-bg" cx="2" cy="-206" r="40" fill="#dc2626" stroke="#131313" stroke-width="6"/>',
        '<text id="rs-sign-txt" x="2" y="-198" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fefefe" text-anchor="middle">ALTO</text>',
        '</g>',
        # Brazo derecho en cintura
        '<rect x="60" y="18" width="32" height="96" rx="16" fill="#1e3a8a" stroke="#131313" stroke-width="7"/>',
        # Cabeza + gorra policial + lentes oscuros
        '<circle cx="0" cy="-64" r="64" fill="#efb385" stroke="#131313" stroke-width="8"/>',
        '<path d="M-64 -92 Q-64 -148 0 -148 Q64 -148 64 -92 Z" fill="#1e3a8a" stroke="#131313" stroke-width="7"/>',
        '<rect x="-72" y="-96" width="144" height="18" rx="6" fill="#0f172a" stroke="#131313" stroke-width="5"/>',
        '<circle cx="0" cy="-118" r="10" fill="#facc15" stroke="#131313" stroke-width="3"/>',
        '<rect x="-42" y="-78" width="34" height="22" rx="6" fill="#0f172a" stroke="#131313" stroke-width="4"/>',
        '<rect x="8" y="-78" width="34" height="22" rx="6" fill="#0f172a" stroke="#131313" stroke-width="4"/>',
        '<line x1="-8" y1="-68" x2="8" y2="-68" stroke="#131313" stroke-width="4"/>',
        '<path d="M-18 -34 H18" stroke="#131313" stroke-width="6" stroke-linecap="round"/>',
        # Globo de dialogo sobre el policia
        '<g id="rs-cop-bubble" transform="translate(-85,-340)">',
        '<rect id="rs-bub-bg" x="-110" y="0" width="310" height="82" rx="22" fill="#450a0a" stroke="#ef4444" stroke-width="6"/>',
        '<text id="rs-cop-txt" x="45" y="51" font-family="Space Grotesk" font-size="30" font-weight="700" fill="#fefefe" text-anchor="middle">! ¿SU GUÍA?</text>',
        '</g>',
        '</g>',
        "</g>",
    ])


def render_workshop_crane(stage, main_opts):
    mech_opts = dict(main_opts)
    mech_opts.setdefault("preset", "dueno")
    mech_opts.setdefault("shirt", "#1d4ed8")
    mech_opts.setdefault("apron", "#1e3a8a")
    mech_opts.setdefault("cap", "#facc15")
    mech = ch.main_char(mech_opts, 248, 860, group_id="wc-mech", face_prefix="wcm", scale=0.86, full_body=True)
    wheel = (
        '<circle cx="0" cy="0" r="46" fill="#0f172a" stroke="#131313" stroke-width="8"/>'
        '<circle cx="0" cy="0" r="22" fill="#94a3b8" stroke="#131313" stroke-width="5"/>'
        '<circle cx="0" cy="0" r="7" fill="#131313"/>'
    )
    return "\n".join([
        '<g id="prefab-workshop_crane" class="prefab-group" style="display:none">',
        # Tablero de herramientas en pared del taller
        '<g transform="translate(72,620)"><rect width="190" height="170" rx="16" fill="#334155" stroke="#131313" stroke-width="7"/>'
        '<rect x="14" y="14" width="162" height="142" rx="10" fill="#1e293b"/>'
        '<rect x="34" y="34" width="16" height="96" rx="6" fill="#cbd5e1" stroke="#131313" stroke-width="4"/>'
        '<circle cx="42" cy="36" r="14" fill="#cbd5e1" stroke="#131313" stroke-width="4"/>'
        '<rect x="84" y="38" width="14" height="88" rx="4" fill="#f59e0b" stroke="#131313" stroke-width="4"/>'
        '<rect x="87" y="96" width="8" height="36" fill="#94a3b8"/>'
        '<rect x="128" y="36" width="26" height="62" rx="6" fill="#ef4444" stroke="#131313" stroke-width="4"/>'
        '<rect x="128" y="106" width="26" height="24" rx="5" fill="#cdff2a" stroke="#131313" stroke-width="4"/></g>',
        # Piso de concreto + franja de seguridad de taller
        '<rect x="-460" y="1192" width="2000" height="22" fill="#facc15" stroke="#131313" stroke-width="6"/>',
        '<rect x="-460" y="1214" width="2000" height="1040" fill="#334155" stroke="#131313" stroke-width="8"/>',
        # Camion Grua (centro-derecha)
        '<g id="wc-crane">',
        '<ellipse cx="705" cy="1238" rx="285" ry="22" fill="#09090b" opacity="0.40"/>',
        # Brazo articulado de grua hidraulica + gancho
        '<g id="wc-boom" transform="translate(650,965)">'
        '<rect x="-32" y="-26" width="64" height="68" rx="10" fill="#dc2626" stroke="#131313" stroke-width="7"/>'
        '<g transform="rotate(-32)">'
        '<rect x="-20" y="-275" width="44" height="285" rx="14" fill="#f59e0b" stroke="#131313" stroke-width="8"/>'
        '<line x1="0" y1="-245" x2="0" y2="-35" stroke="#fef08a" stroke-width="6" stroke-dasharray="18 14"/>'
        '</g>'
        '<g id="wc-hook" transform="translate(144,-234)">'
        '<line x1="0" y1="0" x2="0" y2="105" stroke="#131313" stroke-width="7"/>'
        '<rect x="-22" y="98" width="44" height="30" rx="8" fill="#facc15" stroke="#131313" stroke-width="5"/>'
        '<path d="M-4 128 Q-18 156 8 162 Q24 162 20 146" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>'
        '</g></g>',
        # Plataforma y chasis pesado
        '<rect x="520" y="995" width="445" height="120" rx="18" fill="#ea580c" stroke="#131313" stroke-width="9"/>',
        '<rect x="546" y="1020" width="230" height="58" rx="10" fill="#131318" stroke="#cdff2a" stroke-width="4"/>',
        '<text id="wc-crane-txt" x="661" y="1057" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">GRÚA #04</text>',
        # Cabina delantera izquierda con trompa de motor y capo abierto
        '<path d="M362 1032 H404 L434 925 H535 V1115 H362 Z" fill="#facc15" stroke="#131313" stroke-width="9" stroke-linejoin="round"/>',
        '<polygon points="442,944 518,944 518,1008 424,1008" fill="#bae6fd" stroke="#131313" stroke-width="5"/>',
        '<rect x="354" y="1064" width="20" height="30" rx="5" fill="#fef08a" stroke="#131313" stroke-width="4"/>',
        # Capo delantero sobre la trompa (hinge derecho en 408,1032)
        '<path id="wc-hood" d="M360 1032 L412 1032" stroke="#131313" stroke-width="11" stroke-linecap="round"/>',
        # Humo de averia saliendo de la trompa/motor
        '<g id="wc-smoke" opacity="1">'
        '<circle cx="375" cy="988" r="22" fill="#94a3b8" stroke="#475569" stroke-width="4" opacity="0.75"/>'
        '<circle cx="395" cy="946" r="28" fill="#cbd5e1" stroke="#475569" stroke-width="4" opacity="0.7"/>'
        '<circle cx="372" cy="900" r="20" fill="#e2e8f0" stroke="#475569" stroke-width="4" opacity="0.6"/>'
        '</g>',
        # 3 Llantas de camion
        f'<g transform="translate(470,1148)">{wheel}</g>',
        f'<g transform="translate(765,1148)">{wheel}</g>',
        f'<g transform="translate(888,1148)">{wheel}</g>',
        '</g>',
        # Cartel flotante estado maquina sobre la cabina
        '<g id="wc-status-pill" transform="translate(525,620)">'
        '<rect id="wc-pill-bg" x="0" y="0" width="380" height="78" rx="22" fill="#450a0a" stroke="#ef4444" stroke-width="6"/>'
        '<text id="wc-pill-txt" x="190" y="49" font-family="Space Grotesk" font-size="30" font-weight="700" fill="#fefefe" text-anchor="middle">! GRÚA VARADA</text>'
        '</g>',
        # Mecanico a la izquierda junto al motor + llave inglesa (solo visible en modo repair)
        mech,
        '<g id="wc-wrench" transform="translate(335,1012)" opacity="0">'
        '<rect x="-8" y="-68" width="16" height="84" rx="7" fill="#cbd5e1" stroke="#131313" stroke-width="5"/>'
        '<path d="M-20 -72 A22 22 0 1 1 20 -72 L10 -56 L-10 -56 Z" fill="#e2e8f0" stroke="#131313" stroke-width="5"/>'
        '</g>',
        "</g>",
    ])


def _santa_svg(group_id, x, y, scale=0.86):
    return (
        f'<g id="{group_id}" transform="translate({x},{y}) scale({scale})">'
        '<rect x="-106" y="20" width="212" height="238" rx="44" fill="#dc2626" stroke="#131313" stroke-width="9"/>'
        '<rect x="-26" y="22" width="52" height="232" fill="#fefefe" stroke="#131313" stroke-width="5"/>'
        '<rect x="-104" y="138" width="208" height="32" fill="#131313"/>'
        '<rect x="-28" y="132" width="56" height="44" rx="8" fill="#facc15" stroke="#131313" stroke-width="6"/>'
        '<circle cx="-84" cy="-64" r="19" fill="#efb385" stroke="#131313" stroke-width="8"/>'
        '<circle cx="84" cy="-64" r="19" fill="#efb385" stroke="#131313" stroke-width="8"/>'
        '<circle cx="0" cy="-68" r="84" fill="#efb385" stroke="#131313" stroke-width="9"/>'
        # Barba blanca esponjosa + bigote
        '<path d="M-82 -40 Q-90 48 0 64 Q90 48 82 -40 Q42 -18 0 -22 Q-42 -18 -82 -40 Z" fill="#fefefe" stroke="#131313" stroke-width="8"/>'
        '<path d="M-38 -36 Q-14 -48 0 -38 Q14 -48 38 -36" fill="none" stroke="#e2e8f0" stroke-width="11" stroke-linecap="round"/>'
        # Ojos expresivos
        '<circle cx="-30" cy="-78" r="14" fill="#fefefe" stroke="#131313" stroke-width="5"/><circle cx="-30" cy="-78" r="6" fill="#131313"/>'
        '<circle cx="30" cy="-78" r="14" fill="#fefefe" stroke="#131313" stroke-width="5"/><circle cx="30" cy="-78" r="6" fill="#131313"/>'
        # Gorro de Papa Noel
        '<path d="M-84 -98 Q-45 -198 46 -184 L86 -112 Z" fill="#dc2626" stroke="#131313" stroke-width="8"/>'
        '<rect x="-92" y="-114" width="184" height="32" rx="16" fill="#fefefe" stroke="#131313" stroke-width="7"/>'
        '<circle cx="78" cy="-148" r="22" fill="#fefefe" stroke="#131313" stroke-width="7"/>'
        '</g>'
    )


def _elf_svg(group_id, x, y, scale=0.78):
    return (
        f'<g id="{group_id}" transform="translate({x},{y}) scale({scale})">'
        '<rect x="-86" y="24" width="172" height="218" rx="36" fill="#16a34a" stroke="#131313" stroke-width="9"/>'
        '<polygon points="-38,24 0,68 38,24" fill="#dc2626" stroke="#131313" stroke-width="6"/>'
        '<rect x="-84" y="132" width="168" height="26" fill="#131313"/>'
        '<circle cx="-86" cy="-64" r="18" fill="#efb385" stroke="#131313" stroke-width="7"/>'
        '<polygon points="-98,-72 -128,-90 -90,-48" fill="#efb385" stroke="#131313" stroke-width="6"/>'
        '<polygon points="98,-72 128,-90 90,-48" fill="#efb385" stroke="#131313" stroke-width="6"/>'
        '<circle cx="0" cy="-68" r="78" fill="#efb385" stroke="#131313" stroke-width="9"/>'
        # Lentes de duende contador
        '<rect x="-50" y="-86" width="38" height="28" rx="9" fill="#fefefe" opacity="0.6" stroke="#131313" stroke-width="5"/>'
        '<rect x="12" y="-86" width="38" height="28" rx="9" fill="#fefefe" opacity="0.6" stroke="#131313" stroke-width="5"/>'
        '<line x1="-12" y1="-72" x2="12" y2="-72" stroke="#131313" stroke-width="5"/>'
        '<circle cx="-31" cy="-72" r="6" fill="#131313"/><circle cx="31" cy="-72" r="6" fill="#131313"/>'
        '<path d="M-20 -30 Q0 -42 20 -30" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        # Gorro verde con cascabel
        '<path d="M-78 -98 L0 -204 L78 -98 Z" fill="#15803d" stroke="#131313" stroke-width="8" stroke-linejoin="round"/>'
        '<rect x="-86" y="-114" width="172" height="28" rx="14" fill="#dc2626" stroke="#131313" stroke-width="7"/>'
        '<circle cx="0" cy="-208" r="18" fill="#facc15" stroke="#131313" stroke-width="6"/>'
        # Celular revisando SIRE en mano izquierda
        '<rect x="-126" y="72" width="58" height="94" rx="12" fill="#0f172a" stroke="#131313" stroke-width="6"/>'
        '<rect id="xs-elf-scr" x="-119" y="82" width="44" height="72" rx="6" fill="#ef4444"/>'
        '</g>'
    )


def _reindeer_svg(rx, ry, rudolph=False):
    nose = "#ef4444" if rudolph else "#131313"
    return (
        f'<g transform="translate({rx},{ry})">'
        # Astas doradas
        '<path d="M18 -56 L28 -108 M24 -84 L46 -94 M22 -74 L4 -88" stroke="#facc15" stroke-width="7" stroke-linecap="round"/>'
        # Piernas galopando
        '<rect x="-46" y="34" width="16" height="58" rx="7" transform="rotate(24 -38 34)" fill="#78350f" stroke="#131313" stroke-width="5"/>'
        '<rect x="26" y="34" width="16" height="58" rx="7" transform="rotate(-28 34 34)" fill="#78350f" stroke="#131313" stroke-width="5"/>'
        # Cuerpo + collar rojo cascabel
        '<ellipse cx="-4" cy="12" rx="54" ry="34" fill="#92400e" stroke="#131313" stroke-width="7"/>'
        '<rect x="18" y="-22" width="18" height="52" rx="8" fill="#dc2626" stroke="#131313" stroke-width="4"/>'
        # Cabeza + hocico + nariz roja brillante
        '<circle cx="44" cy="-34" r="30" fill="#b45309" stroke="#131313" stroke-width="7"/>'
        '<circle cx="52" cy="-42" r="6" fill="#131313"/>'
        f'<circle cx="74" cy="-30" r="11" fill="{nose}" stroke="#131313" stroke-width="4"/>'
        '</g>'
    )


def render_xmas_story(stage, main_opts):
    seller_opts = dict(main_opts); seller_opts.setdefault("preset", "dueno")
    seller = ch.main_char(seller_opts, 235, 895, group_id="xs-seller", face_prefix="xsm", scale=0.80, full_body=False)
    snow = "".join(
        f'<circle cx="{85 + (i * 113) % 930}" cy="{180 + (i * 179) % 920}" r="{6 + (i % 3) * 3}" fill="#fefefe" opacity="0.82"/>'
        for i in range(18)
    )
    return "\n".join([
        '<g id="prefab-xmas_story" class="prefab-group" style="display:none">',
        # --- SUBESCENA A: Noche navideña + Trineo + Renos + Tienda exterior
        '<g id="xs-sleigh-view">',
        '<rect x="-460" y="-460" width="2000" height="2840" fill="#0f172a"/>',
        '<circle cx="880" cy="480" r="78" fill="#fef08a" opacity="0.9"/>',
        f'<g id="xs-snow">{snow}</g>',
        # Colinas nevadas + pinos
        '<path d="M-400 1240 Q120 1120 640 1240 T1520 1240 V2200 H-400 Z" fill="#e2e8f0" stroke="#131313" stroke-width="8"/>',
        '<polygon points="90,1180 155,980 220,1180" fill="#15803d" stroke="#131313" stroke-width="6"/>',
        '<polygon points="180,1200 235,1030 290,1200" fill="#166534" stroke="#131313" stroke-width="6"/>',
        # Tienda navideña a la derecha
        '<g transform="translate(705,875)">'
        '<rect x="0" y="50" width="305" height="290" rx="16" fill="#fef3c7" stroke="#131313" stroke-width="8"/>'
        '<path d="M-18 56 L152 -28 L322 56 Z" fill="#dc2626" stroke="#131313" stroke-width="8" stroke-linejoin="round"/>'
        '<rect x="34" y="138" width="128" height="106" rx="10" fill="#fde047" stroke="#131313" stroke-width="6"/>'
        '<rect x="192" y="148" width="84" height="186" rx="8" fill="#7c2d12" stroke="#131313" stroke-width="6"/>'
        '<rect x="52" y="68" width="200" height="48" rx="10" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>'
        '<text x="152" y="100" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#cdff2a" text-anchor="middle">TIENDA</text>'
        '</g>',
        # Trineo + Saco + Papa Noel + 2 Renos volando
        '<g id="xs-rig">',
        # Riendas
        '<line x1="295" y1="815" x2="590" y2="795" stroke="#facc15" stroke-width="5"/>',
        _reindeer_svg(445, 815, rudolph=False),
        _reindeer_svg(595, 795, rudolph=True),
        # Saco gigante atras en el trineo
        '<ellipse cx="145" cy="795" rx="68" ry="64" fill="#b45309" stroke="#131313" stroke-width="7"/>',
        '<rect x="122" y="722" width="48" height="32" rx="6" fill="#2563eb" stroke="#131313" stroke-width="5"/>',
        '<clipPath id="xs-sleigh-clip"><rect x="70" y="600" width="270" height="225"/></clipPath>',
        f'<g clip-path="url(#xs-sleigh-clip)">{_santa_svg("xs-santa-sleigh", 232, 790, 0.56)}</g>',
        # Cuerpo del trineo + patines dorados
        '<path d="M72 805 H315 Q348 805 352 848 L334 892 H92 Z" fill="#dc2626" stroke="#131313" stroke-width="8" stroke-linejoin="round"/>',
        '<path d="M68 914 H348 Q376 914 382 886" fill="none" stroke="#facc15" stroke-width="11" stroke-linecap="round"/>',
        '</g>',
        '<g id="xs-sleigh-banner" transform="translate(150,1275)">'
        '<rect id="xs-ban-bg" x="0" y="0" width="780" height="82" rx="22" fill="#131318" stroke="#cdff2a" stroke-width="6"/>'
        '<text id="xs-ban-txt" x="390" y="52" font-family="Space Grotesk" font-size="31" font-weight="700" fill="#cdff2a" text-anchor="middle">PAPÁ NOEL VA DE COMPRAS</text>'
        '</g>',
        '</g>',
        # --- SUBESCENA B: Dentro de la tienda navideña (Vendedor + Santa + Duende Contador)
        '<g id="xs-store-view" style="display:none">',
        # Arbolito de Navidad esquina izquierda
        '<g transform="translate(55,700)">'
        '<polygon points="75,20 12,185 138,185" fill="#15803d" stroke="#131313" stroke-width="6"/>'
        '<polygon points="75,105 4,295 146,295" fill="#166534" stroke="#131313" stroke-width="6"/>'
        '<polygon points="75,195 -4,410 154,410" fill="#14532d" stroke="#131313" stroke-width="6"/>'
        '<circle cx="75" cy="14" r="18" fill="#facc15" stroke="#131313" stroke-width="5"/>'
        '<circle cx="52" cy="160" r="10" fill="#ef4444"/><circle cx="96" cy="245" r="10" fill="#cdff2a"/><circle cx="48" cy="340" r="10" fill="#facc15"/>'
        '</g>',
        seller,
        # Mostrador navideño
        '<rect x="-460" y="1085" width="2000" height="1140" fill="#7c2d12" stroke="#131313" stroke-width="9"/>',
        '<rect x="-460" y="1085" width="2000" height="44" fill="#d97706" stroke="#131313" stroke-width="9"/>',
        # Documento en mostrador (Papel tachado vs Factura SUNAT OK)
        '<g id="xs-doc" transform="translate(135,980)">'
        '<rect id="xs-doc-bg" x="0" y="0" width="210" height="96" rx="14" fill="#450a0a" stroke="#ef4444" stroke-width="6"/>'
        '<text id="xs-doc-t1" x="105" y="44" font-family="JetBrains Mono" font-size="23" font-weight="800" fill="#fecaca" text-anchor="middle">PAPEL</text>'
        '<text id="xs-doc-t2" x="105" y="76" font-family="JetBrains Mono" font-size="18" font-weight="700" fill="#f87171" text-anchor="middle">A FIN DE MES</text>'
        '</g>',
        # Papa Noel comprador con saco gigante
        '<ellipse cx="395" cy="1072" rx="62" ry="50" fill="#b45309" stroke="#131313" stroke-width="6"/>',
        '<text x="395" y="1080" font-family="JetBrains Mono" font-size="20" font-weight="800" fill="#fef08a" text-anchor="middle">S/ 15K</text>',
        _santa_svg("xs-santa-store", 560, 915, 0.84),
        # Duende contador entrando por la derecha con celular
        _elf_svg("xs-elf", 850, 935, 0.78),
        '<g id="xs-elf-bub" transform="translate(570,605)">'
        '<rect id="xs-eb-bg" x="0" y="0" width="445" height="86" rx="22" fill="#450a0a" stroke="#ef4444" stroke-width="6"/>'
        '<text id="xs-eb-txt" x="222" y="54" font-family="Space Grotesk" font-size="29" font-weight="700" fill="#fefefe" text-anchor="middle">¡NO FIGURA EN EL SIRE!</text>'
        '</g>',
        '</g>',
        "</g>",
    ])


def _gift_client_svg(group_id, x, y, scale=0.84):
    return (
        f'<g id="{group_id}" transform="translate({x},{y}) scale({scale})">'
        '<rect x="-88" y="24" width="176" height="225" rx="38" fill="#1d4ed8" stroke="#131313" stroke-width="9"/>'
        '<path d="M-66 26 Q0 62 66 26 L56 64 Q0 92 -56 64 Z" fill="#dc2626" stroke="#131313" stroke-width="6"/>'
        '<rect x="18" y="48" width="28" height="72" rx="8" fill="#b91c1c" stroke="#131313" stroke-width="5"/>'
        '<circle cx="-86" cy="-64" r="19" fill="#efb385" stroke="#131313" stroke-width="7"/>'
        '<circle cx="86" cy="-64" r="19" fill="#efb385" stroke="#131313" stroke-width="7"/>'
        '<circle cx="0" cy="-68" r="82" fill="#efb385" stroke="#131313" stroke-width="9"/>'
        '<path d="M-82 -88 Q-58 -164 0 -158 Q58 -164 82 -88 Q36 -118 0 -114 Q-36 -118 -82 -88 Z" fill="#1f1612" stroke="#131313" stroke-width="8"/>'
        # Gorro navideno cliente
        '<path d="M-76 -112 Q-26 -196 58 -178 L80 -116 Z" fill="#dc2626" stroke="#131313" stroke-width="7"/>'
        '<rect x="-82" y="-124" width="164" height="26" rx="13" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
        '<circle cx="72" cy="-148" r="18" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
        # Cara incomoda vs feliz
        '<g id="ge-cl-awkward">'
        '<circle cx="-30" cy="-74" r="14" fill="#fefefe" stroke="#131313" stroke-width="5"/><circle cx="-26" cy="-74" r="6" fill="#131313"/>'
        '<circle cx="30" cy="-74" r="14" fill="#fefefe" stroke="#131313" stroke-width="5"/><circle cx="34" cy="-74" r="6" fill="#131313"/>'
        '<path d="M-24 -32 Q-10 -22 0 -32 Q10 -40 24 -30" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M74 -102 Q86 -80 74 -72 Q62 -80 74 -102 Z" fill="#38bdf8" stroke="#131313" stroke-width="4"/>'
        '</g>'
        '<g id="ge-cl-happy" opacity="0">'
        '<path d="M-40 -78 Q-28 -92 -16 -78" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M16 -78 Q28 -92 40 -78" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M-24 -34 Q0 -12 24 -34 Z" fill="#131313" stroke="#131313" stroke-width="5"/>'
        '</g>'
        # Brazos + chompa mini o caja nueva
        '<g id="ge-cl-tiny">'
        '<rect x="-152" y="42" width="128" height="114" rx="18" fill="#16a34a" stroke="#131313" stroke-width="7"/>'
        '<rect x="-182" y="44" width="38" height="58" rx="12" fill="#15803d" stroke="#131313" stroke-width="6"/>'
        '<rect x="-32" y="44" width="38" height="58" rx="12" fill="#15803d" stroke="#131313" stroke-width="6"/>'
        '<text x="-88" y="108" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fef08a" text-anchor="middle">TALLA S</text>'
        '</g>'
        '<g id="ge-cl-newbox" opacity="0" transform="translate(-156,66)">'
        '<rect x="0" y="0" width="142" height="112" rx="14" fill="#16a34a" stroke="#131313" stroke-width="7"/>'
        '<rect x="60" y="0" width="22" height="112" fill="#facc15" stroke="#131313" stroke-width="4"/>'
        '<rect x="0" y="42" width="142" height="22" fill="#facc15" stroke="#131313" stroke-width="4"/>'
        '<rect x="10" y="28" width="122" height="44" rx="8" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>'
        '<text id="ge-newbox-txt" x="71" y="57" font-family="JetBrains Mono" font-size="18" font-weight="800" fill="#cdff2a" text-anchor="middle">XL · OK ✓</text>'
        '</g>'
        '</g>'
    )


def render_gift_exchange(stage, main_opts):
    seller_opts = dict(main_opts); seller_opts.setdefault("preset", "dueno")
    seller = ch.main_char(seller_opts, 0, 0, group_id="ge-seller", face_prefix="gem", scale=1.0, full_body=False)
    lights = "".join(
        f'<circle cx="{90 + i * 112}" cy="{572 + (i % 2) * 14}" r="11" fill="{("#ef4444", "#facc15", "#22c55e", "#38bdf8")[i % 4]}" stroke="#131313" stroke-width="4"/>'
        for i in range(9)
    )
    return "\n".join([
        '<g id="prefab-gift_exchange" class="prefab-group" style="display:none">',
        # --- SUBESCENA A: Hook 25-26 dic + caja gigante vibrante + boleta
        '<g id="ge-hook-view">',
        '<path d="M40 562 Q540 598 1040 562" fill="none" stroke="#131313" stroke-width="5"/>',
        lights,
        # Arbolito navideno izquierda
        '<g transform="translate(65,730)">'
        '<polygon points="85,20 15,175 155,175" fill="#15803d" stroke="#131313" stroke-width="6"/>'
        '<polygon points="85,95 6,285 164,285" fill="#166534" stroke="#131313" stroke-width="6"/>'
        '<polygon points="85,180 -4,395 174,395" fill="#14532d" stroke="#131313" stroke-width="6"/>'
        '<circle cx="85" cy="14" r="18" fill="#facc15" stroke="#131313" stroke-width="5"/>'
        '<circle cx="62" cy="145" r="10" fill="#ef4444"/><circle cx="108" cy="230" r="10" fill="#cdff2a"/><circle cx="56" cy="330" r="10" fill="#facc15"/>'
        '</g>',
        # Calendario 25-26 derecha
        '<g transform="translate(715,635)">'
        '<rect x="0" y="0" width="280" height="205" rx="22" fill="#fefefe" stroke="#131313" stroke-width="8"/>'
        '<rect x="0" y="0" width="280" height="62" rx="22" fill="#dc2626" stroke="#131313" stroke-width="8"/>'
        '<text id="ge-cal-top" x="140" y="43" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#fefefe" text-anchor="middle">DICIEMBRE</text>'
        '<text id="ge-cal-big" x="140" y="132" font-family="JetBrains Mono" font-size="54" font-weight="800" fill="#131313" text-anchor="middle">25 - 26</text>'
        '<text id="ge-cal-sub" x="140" y="178" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#dc2626" text-anchor="middle">POST-NAVIDAD</text>'
        '</g>',
        # Mostrador base hook
        '<rect x="-460" y="1125" width="2000" height="1100" fill="#7c2d12" stroke="#131313" stroke-width="9"/>',
        '<rect x="-460" y="1125" width="2000" height="44" fill="#d97706" stroke="#131313" stroke-width="9"/>',
        # Caja regalo gigante animada en centro
        '<g id="ge-hook-box" transform="translate(530,965)">'
        '<ellipse cx="0" cy="155" rx="195" ry="24" fill="#131313" opacity="0.22"/>'
        '<rect x="-175" y="-130" width="350" height="270" rx="22" fill="#dc2626" stroke="#131313" stroke-width="9"/>'
        '<rect x="-195" y="-158" width="390" height="62" rx="16" fill="#ef4444" stroke="#131313" stroke-width="9"/>'
        '<rect x="-26" y="-158" width="52" height="298" fill="#facc15" stroke="#131313" stroke-width="6"/>'
        '<rect x="-175" y="-20" width="350" height="46" fill="#facc15" stroke="#131313" stroke-width="6"/>'
        '<path d="M-8 -158 C-76 -238 -116 -170 -20 -158 C-86 -170 -86 -246 -8 -158 Z" fill="#facc15" stroke="#131313" stroke-width="6"/>'
        '<path d="M8 -158 C76 -238 116 -170 20 -158 C86 -170 86 -246 8 -158 Z" fill="#facc15" stroke="#131313" stroke-width="6"/>'
        '<rect x="-112" y="18" width="224" height="64" rx="14" fill="#0f172a" stroke="#fef08a" stroke-width="5"/>'
        '<text id="ge-box-lbl" x="0" y="60" font-family="JetBrains Mono" font-size="30" font-weight="800" fill="#fef08a" text-anchor="middle">TALLA M</text>'
        # Boleta colgando
        '<g transform="translate(155,-45) rotate(8)">'
        '<rect x="0" y="0" width="168" height="190" rx="12" fill="#fefefe" stroke="#131313" stroke-width="7"/>'
        '<rect x="18" y="20" width="132" height="40" rx="8" fill="#0a2e0e"/>'
        '<text id="ge-tag-top" x="84" y="47" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">BOLETA OK</text>'
        '<line x1="22" y1="84" x2="146" y2="84" stroke="#94a3b8" stroke-width="6"/>'
        '<line x1="22" y1="112" x2="122" y2="112" stroke="#94a3b8" stroke-width="6"/>'
        '<text id="ge-tag-bot" x="84" y="158" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#131313" text-anchor="middle">B001-0412</text>'
        '</g></g></g>',
        # --- SUBESCENA B: Puerta de regreso / Cambio feliz (fondo + cliente + caja abierta)
        '<g id="ge-return-view" style="display:none">',
        # Puerta tienda derecha con campanilla
        '<g transform="translate(755,675)">'
        '<rect x="0" y="0" width="245" height="425" rx="16" fill="#0f172a" stroke="#131313" stroke-width="8"/>'
        '<rect x="22" y="26" width="201" height="235" rx="10" fill="#bae6fd" stroke="#131313" stroke-width="5"/>'
        '<text x="122" y="148" font-family="Space Grotesk" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">ABIERTO</text>'
        '<circle id="ge-door-bell" cx="122" cy="-10" r="22" fill="#facc15" stroke="#131313" stroke-width="6"/>'
        '</g>',
        '<rect x="-460" y="1095" width="2000" height="1130" fill="#7c2d12" stroke="#131313" stroke-width="9"/>',
        '<rect x="-460" y="1095" width="2000" height="44" fill="#d97706" stroke="#131313" stroke-width="9"/>',
        # Caja abierta sobre mostrador (en return_door)
        '<g id="ge-open-box" transform="translate(365,980)">'
        '<rect x="0" y="34" width="160" height="92" rx="12" fill="#dc2626" stroke="#131313" stroke-width="7"/>'
        '<rect x="66" y="34" width="28" height="92" fill="#facc15" stroke="#131313" stroke-width="4"/>'
        '<rect x="-12" y="10" width="168" height="30" rx="8" transform="rotate(-18 0 25)" fill="#ef4444" stroke="#131313" stroke-width="6"/>'
        '</g>',
        _gift_client_svg("ge-client", 730, 905, 0.86),
        '<g id="ge-client-bub" transform="translate(505,580)">'
        '<rect id="ge-cb-bg" x="0" y="0" width="505" height="84" rx="22" fill="#131318" stroke="#facc15" stroke-width="6"/>'
        '<text id="ge-cb-txt" x="252" y="53" font-family="Space Grotesk" font-size="29" font-weight="700" fill="#fefefe" text-anchor="middle">¡MI SOBRINO YA CRECIÓ!</text>'
        '</g></g>',
        # --- SUBESCENA C: Panico con cuaderno tachado y tallas volando
        '<g id="ge-panic-view" style="display:none">',
        '<g transform="translate(80,665) rotate(-10)">'
        '<rect width="165" height="190" rx="12" fill="#fef2f2" stroke="#131313" stroke-width="6"/>'
        '<text x="82" y="75" font-family="JetBrains Mono" font-size="30" font-weight="800" fill="#dc2626" text-anchor="middle">TALLA S?</text>'
        '<text x="82" y="135" font-family="JetBrains Mono" font-size="26" font-weight="800" fill="#dc2626" text-anchor="middle">STOCK ??</text></g>',
        '<g transform="translate(825,660) rotate(11)">'
        '<rect width="170" height="190" rx="12" fill="#fffbeb" stroke="#131313" stroke-width="6"/>'
        '<text x="85" y="75" font-family="JetBrains Mono" font-size="30" font-weight="800" fill="#dc2626" text-anchor="middle">TALLA M?</text>'
        '<text x="85" y="135" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#b91c1c" text-anchor="middle">SUNAT ??</text></g>',
        '<rect x="-460" y="1075" width="2000" height="1150" fill="#1e293b" stroke="#131313" stroke-width="9"/>',
        '<rect x="-460" y="1075" width="2000" height="44" fill="#334155" stroke="#131313" stroke-width="9"/>',
        # Cuaderno tachado en primer plano izq
        '<g transform="translate(105,895)">'
        '<rect x="0" y="0" width="295" height="205" rx="16" fill="#fefefe" stroke="#131313" stroke-width="8"/>'
        '<rect x="0" y="0" width="38" height="205" rx="10" fill="#dc2626" stroke="#131313" stroke-width="6"/>'
        '<text x="166" y="64" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#131313" text-anchor="middle">BOLETA #041</text>'
        '<line x1="58" y1="54" x2="275" y2="54" stroke="#dc2626" stroke-width="9"/>'
        '<text x="166" y="122" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#dc2626" text-anchor="middle">TACHADO</text>'
        '<text x="166" y="168" font-family="JetBrains Mono" font-size="21" font-weight="700" fill="#b91c1c" text-anchor="middle">INVENTARIO ROTO</text>'
        '</g>',
        # Comprobante tributario rojo derecha
        '<g transform="translate(715,915)">'
        '<rect x="0" y="0" width="285" height="175" rx="18" fill="#450a0a" stroke="#ef4444" stroke-width="7"/>'
        '<text x="142" y="66" font-family="JetBrains Mono" font-size="28" font-weight="800" fill="#fecaca" text-anchor="middle">SUNAT</text>'
        '<text x="142" y="114" font-family="JetBrains Mono" font-size="21" font-weight="700" fill="#f87171" text-anchor="middle">BOLETA SIGUE VIVA</text>'
        '<text x="142" y="148" font-family="JetBrains Mono" font-size="19" font-weight="700" fill="#fca5a5" text-anchor="middle">PAGAS IMPUESTO DE MÁS</text>'
        '</g></g>',
        # --- Personaje vendedor compartido (movido via JS segun sub-escena, evitando IDs duplicados)
        f'<g id="ge-seller-wrap" transform="translate(260,895) scale(0.84)">{seller}</g>',
        # --- SUBESCENA D: UI /notas-credito + Estante Kardex +1 sincronizado
        '<g id="ge-sync-view" style="display:none">',
        # Panel izquierdo: /notas-credito
        '<g id="ge-sync-ui" transform="translate(65,580)">'
        '<rect x="0" y="0" width="555" height="760" rx="30" fill="#131318" stroke="#cdff2a" stroke-width="8"/>'
        '<rect x="18" y="18" width="519" height="82" rx="20" fill="#0a2e0e"/>'
        '<text x="277" y="70" font-family="Space Grotesk" font-size="29" font-weight="700" fill="#cdff2a" text-anchor="middle">Apex Balance · /notas-credito</text>'
        '<rect x="28" y="124" width="499" height="104" rx="16" fill="#1e293b" stroke="#475569" stroke-width="4"/>'
        '<text x="52" y="168" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#94a3b8">BOLETA AFECTADA</text>'
        '<text x="52" y="208" font-family="JetBrains Mono" font-size="27" font-weight="800" fill="#fefefe">B001-0412 · S/ 120.00</text>'
        '<rect x="28" y="250" width="499" height="104" rx="16" fill="#1e293b" stroke="#27c93f" stroke-width="4"/>'
        '<text x="52" y="294" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#94a3b8">MOTIVO CATÁLOGO 09</text>'
        '<text x="52" y="334" font-family="Space Grotesk" font-size="26" font-weight="700" fill="#cdff2a">✓ 07 Devolución por ítem</text>'
        '<rect x="28" y="376" width="499" height="114" rx="18" fill="#0f172a" stroke="#334155" stroke-width="4"/>'
        '<text x="52" y="422" font-family="Space Grotesk" font-size="26" font-weight="700" fill="#fefefe">Chompa Navidad · Talla M</text>'
        '<text x="52" y="464" font-family="JetBrains Mono" font-size="23" font-weight="800" fill="#27c93f">RETORNA +1 AL KARDEX ✓</text>'
        '<g id="ge-nc-btn" transform="translate(28,518)">'
        '<rect x="0" y="0" width="499" height="92" rx="20" fill="#cdff2a" stroke="#131313" stroke-width="6"/>'
        '<text x="249" y="57" font-family="Space Grotesk" font-size="31" font-weight="800" fill="#131313" text-anchor="middle">EMITIR NC ANTE SUNAT ✓</text>'
        '</g>'
        '<rect x="28" y="636" width="499" height="94" rx="16" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text id="ge-nc-status" x="277" y="693" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#cdff2a" text-anchor="middle">✓ ACEPTADA · XML + CDR OK</text>'
        '</g>',
        # Estante Kardex derecho
        '<g id="ge-sync-shelf" transform="translate(650,580)">'
        '<rect x="0" y="0" width="365" height="760" rx="28" fill="#1e293b" stroke="#131313" stroke-width="8"/>'
        '<rect x="18" y="18" width="329" height="76" rx="16" fill="#0f172a"/>'
        '<text x="182" y="66" font-family="Space Grotesk" font-size="28" font-weight="800" fill="#cdff2a" text-anchor="middle">ESTANTE KARDEX</text>'
        '<rect x="24" y="122" width="317" height="145" rx="16" fill="#334155" stroke="#475569" stroke-width="4"/>'
        '<text x="48" y="182" font-family="Space Grotesk" font-size="28" font-weight="700" fill="#fefefe">TALLA S</text>'
        '<text x="48" y="228" font-family="JetBrains Mono" font-size="24" font-weight="700" fill="#cbd5e1">STOCK: 4 UNDS</text>'
        '<rect id="ge-m-slot" x="24" y="294" width="317" height="175" rx="18" fill="#0a2e0e" stroke="#cdff2a" stroke-width="6"/>'
        '<text x="48" y="346" font-family="Space Grotesk" font-size="29" font-weight="800" fill="#fefefe">TALLA M</text>'
        '<text id="ge-m-cnt" x="44" y="394" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#cdff2a">STOCK: 2 → 3</text>'
        '<text x="48" y="438" font-family="JetBrains Mono" font-size="21" font-weight="800" fill="#27c93f">+1 AUTOMÁTICO</text>'
        '<rect x="24" y="496" width="317" height="145" rx="16" fill="#334155" stroke="#475569" stroke-width="4"/>'
        '<text x="48" y="556" font-family="Space Grotesk" font-size="28" font-weight="700" fill="#fefefe">TALLA XL</text>'
        '<text x="48" y="602" font-family="JetBrains Mono" font-size="24" font-weight="700" fill="#cbd5e1">STOCK: 6 UNDS</text>'
        '<rect x="24" y="664" width="317" height="68" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="182" y="707" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">SIN DESCUADRES ✓</text>'
        # Caja M animada volando al estante
        '<g id="ge-fly-box" transform="translate(-80,350)">'
        '<rect x="0" y="0" width="96" height="82" rx="12" fill="#dc2626" stroke="#131313" stroke-width="6"/>'
        '<rect x="38" y="0" width="20" height="82" fill="#facc15" stroke="#131313" stroke-width="3"/>'
        '<text x="48" y="50" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fefefe" text-anchor="middle">+1 M</text>'
        '</g></g></g>',
        "</g>",
    ])


def _store_b_char(x, y, scale=0.68):
    return (
        f'<g id="ts-owner-b" transform="translate({x},{y}) scale({scale})">'
        '<g id="ts-ob-body">'
        '<rect x="-112" y="22" width="224" height="220" rx="42" fill="#0f766e" stroke="#131313" stroke-width="9"/>'
        '<polygon points="-36,22 36,22 0,92" fill="#cdff2a" stroke="#131313" stroke-width="6"/>'
        '<circle cx="-86" cy="-64" r="19" fill="#efb385" stroke="#131313" stroke-width="8"/>'
        '<circle cx="86" cy="-64" r="19" fill="#efb385" stroke="#131313" stroke-width="8"/>'
        '<circle cx="0" cy="-68" r="84" fill="#efb385" stroke="#131313" stroke-width="9"/>'
        '<path d="M-84 -86 Q-62 -164 0 -160 Q62 -164 84 -86 Q38 -118 0 -114 Q-38 -118 -84 -86 Z" fill="#1f1612" stroke="#131313" stroke-width="8"/>'
        '<path d="M-80 -106 Q-36 -196 48 -180 L78 -112 Z" fill="#16a34a" stroke="#131313" stroke-width="7"/>'
        '<rect x="-86" y="-118" width="172" height="26" rx="13" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
        '<circle cx="70" cy="-148" r="18" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
        '<ellipse cx="-48" cy="-42" rx="15" ry="8" fill="#f87171" opacity="0.4"/>'
        '<ellipse cx="48" cy="-42" rx="15" ry="8" fill="#f87171" opacity="0.4"/>'
        '<path d="M-42 -78 Q-30 -92 -18 -78" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round"/>'
        '<path d="M18 -78 Q30 -92 42 -78" fill="none" stroke="#131313" stroke-width="8" stroke-linecap="round"/>'
        '<path d="M-24 -30 Q0 -8 24 -30 Z" fill="#131313" stroke="#131313" stroke-width="5"/>'
        '</g></g>'
    )


def render_two_stores(stage, main_opts):
    owner_opts = dict(main_opts); owner_opts.setdefault("preset", "dueno")
    owner_a = ch.main_char(owner_opts, 291, 955, group_id="ts-owner-a", face_prefix="tsm", scale=0.68, full_body=False)
    stripes_a = "".join(
        f'<rect x="{18 + i * 70}" y="18" width="35" height="58" rx="6" fill="{"#dc2626" if i % 2 == 0 else "#fefefe"}" stroke="#131313" stroke-width="4"/>'
        for i in range(6)
    )
    stripes_b = "".join(
        f'<rect x="{18 + i * 70}" y="18" width="35" height="58" rx="6" fill="{"#0a2e0e" if i % 2 == 0 else "#cdff2a"}" stroke="#131313" stroke-width="4"/>'
        for i in range(6)
    )
    return "\n".join([
        '<g id="prefab-two_stores" class="prefab-group" style="display:none">',
        # --- TIENDA A (Izquierda)
        '<g id="ts-duel-a" transform="translate(64,580)">'
        '<rect id="ts-a-card" x="0" y="0" width="454" height="780" rx="28" fill="#fef3c7" stroke="#131313" stroke-width="8"/>',
        stripes_a,
        '<rect x="24" y="92" width="406" height="62" rx="14" fill="#991b1b" stroke="#131313" stroke-width="5"/>',
        '<text x="227" y="133" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#fef08a" text-anchor="middle">TIENDA A</text>',
        '<rect x="24" y="168" width="406" height="54" rx="12" fill="#0f172a"/>',
        '<text id="ts-a-sales" x="227" y="203" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fefefe" text-anchor="middle">VENTAS: S/ 20,000</text>',
        '<clipPath id="ts-clip-a"><rect x="84" y="802" width="414" height="315" rx="18"/></clipPath>',
        '</g>',
        '<g clip-path="url(#ts-clip-a)">',
        owner_a,
        '</g>',
        # Mostrador y estado dinamico Tienda A
        '<g id="ts-a-foot" transform="translate(64,1095)">'
        '<rect x="0" y="0" width="454" height="265" rx="26" fill="#7c2d12" stroke="#131313" stroke-width="8"/>',
        '<rect x="0" y="0" width="454" height="28" fill="#d97706" stroke="#131313" stroke-width="6"/>',
        '<rect id="ts-a-box1" x="22" y="48" width="410" height="58" rx="12" fill="#1e293b" stroke="#facc15" stroke-width="4"/>',
        '<text id="ts-a-t1" x="227" y="86" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fef08a" text-anchor="middle">COLA LLENA</text>',
        '<rect id="ts-a-box2" x="22" y="118" width="410" height="58" rx="12" fill="#450a0a" stroke="#ef4444" stroke-width="4"/>',
        '<text id="ts-a-t2" x="227" y="156" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fecaca" text-anchor="middle">¿CUÁNTO QUEDÓ?</text>',
        '<rect id="ts-a-box3" x="22" y="188" width="410" height="58" rx="12" fill="#450a0a" stroke="#ef4444" stroke-width="4"/>',
        '<text id="ts-a-t3" x="227" y="226" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#f87171" text-anchor="middle">CUADERNO Y PAPEL</text>',
        '</g>',
        # --- TIENDA B (Derecha)
        '<g id="ts-duel-b" transform="translate(562,580)">'
        '<rect id="ts-b-card" x="0" y="0" width="454" height="780" rx="28" fill="#fef3c7" stroke="#131313" stroke-width="8"/>',
        stripes_b,
        '<rect x="24" y="92" width="406" height="62" rx="14" fill="#0a2e0e" stroke="#131313" stroke-width="5"/>',
        '<text x="227" y="133" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#cdff2a" text-anchor="middle">TIENDA B</text>',
        '<rect x="24" y="168" width="406" height="54" rx="12" fill="#0f172a"/>',
        '<text id="ts-b-sales" x="227" y="203" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#cdff2a" text-anchor="middle">VENTAS: S/ 20,000</text>',
        '<clipPath id="ts-clip-b"><rect x="582" y="802" width="414" height="315" rx="18"/></clipPath>',
        '</g>',
        '<g clip-path="url(#ts-clip-b)">',
        _store_b_char(789, 955, 0.68),
        '</g>',
        # Mostrador y estado dinamico Tienda B
        '<g id="ts-b-foot" transform="translate(562,1095)">'
        '<rect x="0" y="0" width="454" height="265" rx="26" fill="#0f172a" stroke="#131313" stroke-width="8"/>',
        '<rect x="0" y="0" width="454" height="28" fill="#27c93f" stroke="#131313" stroke-width="6"/>',
        '<rect id="ts-b-box1" x="22" y="48" width="410" height="58" rx="12" fill="#1e293b" stroke="#27c93f" stroke-width="4"/>',
        '<text id="ts-b-t1" x="227" y="86" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fefefe" text-anchor="middle">COLA LLENA</text>',
        '<rect id="ts-b-box2" x="22" y="118" width="410" height="58" rx="12" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>',
        '<text id="ts-b-t2" x="227" y="156" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">APEX BALANCE ✓</text>',
        '<rect id="ts-b-box3" x="22" y="188" width="410" height="58" rx="12" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>',
        '<text id="ts-b-t3" x="227" y="226" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">ORDEN TOTAL ✓</text>',
        '</g>',
        # --- Centro VS
        '<g id="ts-vs" transform="translate(540,945)">'
        '<circle cx="0" cy="0" r="46" fill="#cdff2a" stroke="#131313" stroke-width="8"/>'
        '<text x="0" y="12" font-family="Space Grotesk" font-size="32" font-weight="800" fill="#131313" text-anchor="middle">VS</text>'
        '</g>',
        "</g>",
    ])


def _mini_person(gid, x, y, scale, shirt, hat_col, scarf=False, carry=False, happy=True, box_lbl=" -1"):
    hat = (
        f'<path d="M-74 -110 Q-26 -196 58 -178 L78 -114 Z" fill="{hat_col}" stroke="#131313" stroke-width="7"/>'
        '<rect x="-80" y="-122" width="160" height="24" rx="12" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
        '<circle cx="70" cy="-148" r="17" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
    ) if hat_col else '<path d="M-80 -88 Q-58 -164 0 -158 Q58 -164 80 -88 Q36 -118 0 -114 Q-36 -118 -80 -88 Z" fill="#1f1612" stroke="#131313" stroke-width="8"/>'
    face = (
        '<path d="M-40 -78 Q-28 -92 -16 -78" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M16 -78 Q28 -92 40 -78" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M-24 -32 Q0 -10 24 -32 Z" fill="#131313" stroke="#131313" stroke-width="5"/>'
    ) if happy else (
        '<circle cx="-30" cy="-76" r="14" fill="#fefefe" stroke="#131313" stroke-width="5"/><circle cx="-27" cy="-76" r="6" fill="#131313"/>'
        '<circle cx="30" cy="-76" r="14" fill="#fefefe" stroke="#131313" stroke-width="5"/><circle cx="33" cy="-76" r="6" fill="#131313"/>'
        '<ellipse cx="0" cy="-28" rx="15" ry="12" fill="#131313"/>'
    )
    sc = '<path d="M-64 26 Q0 58 64 26 L54 62 Q0 88 -54 62 Z" fill="#dc2626" stroke="#131313" stroke-width="6"/>' if scarf else ""
    arms = (
        '<rect x="-136" y="-54" width="44" height="104" rx="22" transform="rotate(-24 -114 26)" fill="#efb385" stroke="#131313" stroke-width="7"/>'
        '<rect x="92" y="-54" width="44" height="104" rx="22" transform="rotate(24 114 26)" fill="#efb385" stroke="#131313" stroke-width="7"/>'
    ) if not carry else (
        '<rect x="18" y="42" width="124" height="104" rx="14" fill="#d97706" stroke="#131313" stroke-width="7"/>'
        '<line x1="18" y1="74" x2="142" y2="74" stroke="#131313" stroke-width="5"/>'
        f'<text x="80" y="120" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fefefe" text-anchor="middle">{box_lbl}</text>'
    )
    return (
        f'<g id="{gid}" transform="translate({x},{y}) scale({scale})">'
        f'<rect x="-86" y="22" width="172" height="220" rx="38" fill="{shirt}" stroke="#131313" stroke-width="9"/>'
        f'{sc}{arms}'
        '<circle cx="-84" cy="-64" r="18" fill="#efb385" stroke="#131313" stroke-width="7"/>'
        '<circle cx="84" cy="-64" r="18" fill="#efb385" stroke="#131313" stroke-width="7"/>'
        '<circle cx="0" cy="-68" r="80" fill="#efb385" stroke="#131313" stroke-width="9"/>'
        f'{hat}{face}</g>'
    )


def render_cash_audit(stage, main_opts):
    m_opts = dict(main_opts); m_opts.setdefault("preset", "dueno")
    shared_main = ch.main_char(m_opts, 0, 0, group_id="ca-main", face_prefix="cam", scale=1.0, full_body=True)
    bills = "".join(
        f'<g transform="translate({120 + i * 165},{560 + (i % 3) * 75}) rotate({-14 + (i % 3) * 14})">'
        '<rect x="0" y="0" width="112" height="58" rx="10" fill="#16a34a" stroke="#131313" stroke-width="5"/>'
        '<rect x="10" y="8" width="92" height="42" rx="6" fill="#22c55e" stroke="#131313" stroke-width="3"/>'
        '<text x="56" y="37" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fef08a" text-anchor="middle">S/ 50</text></g>'
        for i in range(6)
    )
    return "\n".join([
        '<g id="prefab-cash_audit" class="prefab-group" style="display:none">',
        # --- SUBESCENA A: Fiesta 3 personajes + lluvia de billetes + gaveta +S/ 50
        '<g id="ca-party-view">',
        f'<g id="ca-rain">{bills}</g>',
        _mini_person("ca-p-helper", 205, 895, 0.70, "#16a34a", "#dc2626", scarf=False, carry=False, happy=True),
        _mini_person("ca-p-guest", 875, 895, 0.70, "#2563eb", None, scarf=True, carry=False, happy=True),
        '</g>',
        # --- SUBESCENA B: Fuga en vivo (Cliente + Ayudante metiendo billete saltando POS)
        '<g id="ca-leak-view" style="display:none">',
        # Alerta POS saltado arriba derecha
        '<g transform="translate(650,580)">'
        '<rect x="0" y="0" width="360" height="82" rx="18" fill="#450a0a" stroke="#ef4444" stroke-width="6"/>'
        '<text x="180" y="52" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fecaca" text-anchor="middle">POS: SIN REGISTRAR</text>'
        '</g>',
        _mini_person("ca-l-helper", 515, 905, 0.72, "#16a34a", "#dc2626", scarf=False, carry=False, happy=False),
        _mini_person("ca-l-client", 835, 900, 0.74, "#2563eb", None, scarf=True, carry=True, happy=False),
        '</g>',
        # --- SUBESCENA C: Inventario desapareciendo + lupa roja
        '<g id="ca-ghost-view" style="display:none">',
        '<g transform="translate(68,610)">'
        '<rect x="0" y="0" width="245" height="395" rx="22" fill="#1e293b" stroke="#131313" stroke-width="7"/>'
        '<rect x="20" y="20" width="205" height="105" rx="14" fill="#334155" stroke="#475569" stroke-width="4"/>'
        '<text x="122" y="82" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fefefe" text-anchor="middle">CAJA 1 ✓</text>'
        '<rect id="ca-miss-box" x="20" y="145" width="205" height="112" rx="14" fill="#450a0a" stroke="#ef4444" stroke-width="5" stroke-dasharray="12 8"/>'
        '<text x="122" y="196" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#f87171" text-anchor="middle">-1 FALTA</text>'
        '<text x="122" y="232" font-family="JetBrains Mono" font-size="18" font-weight="700" fill="#fecaca" text-anchor="middle">SIN BOLETA</text>'
        '<rect x="20" y="275" width="205" height="98" rx="14" fill="#334155" stroke="#475569" stroke-width="4"/>'
        '<text x="122" y="332" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fefefe" text-anchor="middle">CAJA 3 ✓</text>'
        '</g>',
        '<g transform="translate(730,860)">'
        '<rect x="0" y="0" width="275" height="190" rx="18" fill="#450a0a" stroke="#ef4444" stroke-width="7"/>'
        '<text x="137" y="64" font-family="JetBrains Mono" font-size="28" font-weight="800" fill="#fecaca" text-anchor="middle">STOCK: ???</text>'
        '<text x="137" y="114" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#f87171" text-anchor="middle">MAÑANA QUIERES</text>'
        '<text x="137" y="148" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fef08a" text-anchor="middle">REPONER Y NO HAY</text>'
        '</g>',
        '<g id="ca-loupe" transform="translate(230,770)">'
        '<circle cx="0" cy="0" r="68" fill="rgba(239,68,68,0.16)" stroke="#ef4444" stroke-width="10"/>'
        '<line x1="48" y1="48" x2="108" y2="108" stroke="#131313" stroke-width="16" stroke-linecap="round"/>'
        '</g></g>',
        # --- Personaje principal compartido (cuerpo entero / mostrador)
        f'<g id="ca-main-wrap" transform="translate(540,845) scale(0.84)">{shared_main}</g>',
        # --- Mostrador comun para party / leak / ghost
        '<g id="ca-desk">'
        '<rect x="-460" y="1095" width="2000" height="1130" fill="#7c2d12" stroke="#131313" stroke-width="9"/>'
        '<rect x="-460" y="1095" width="2000" height="44" fill="#d97706" stroke="#131313" stroke-width="9"/>'
        # POS apagado en leak
        '<g id="ca-pos-ignored" transform="translate(88,975)">'
        '<rect x="0" y="0" width="185" height="118" rx="14" fill="#0f172a" stroke="#ef4444" stroke-width="6"/>'
        '<text x="92" y="52" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#f87171" text-anchor="middle">POS</text>'
        '<text x="92" y="88" font-family="JetBrains Mono" font-size="20" font-weight="700" fill="#fecaca" text-anchor="middle">0 CLICS</text>'
        '</g>'
        # Gaveta abierta centro
        '<g id="ca-drawer" transform="translate(365,1030)">'
        '<rect x="0" y="0" width="350" height="118" rx="16" fill="#1e293b" stroke="#cdff2a" stroke-width="7"/>'
        '<rect x="20" y="18" width="310" height="82" rx="10" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text id="ca-drawer-txt" x="175" y="70" font-family="JetBrains Mono" font-size="30" font-weight="800" fill="#cdff2a" text-anchor="middle">+S/ 50 SOBRA</text>'
        '</g>'
        # Billete cayendo directo a gaveta en leak
        '<g id="ca-bill-drop" transform="translate(480,930)" opacity="0">'
        '<rect x="0" y="0" width="118" height="58" rx="10" fill="#16a34a" stroke="#131313" stroke-width="5"/>'
        '<text x="59" y="38" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fef08a" text-anchor="middle">S/ 50 ↓</text>'
        '</g></g>',
        # --- SUBESCENA D: Arqueo Real /caja con Asesor + Dueno + Cajero
        '<g id="ca-audit-view" style="display:none">',
        '<g id="ca-audit-ui" transform="translate(64,580)">'
        '<rect x="0" y="0" width="560" height="760" rx="30" fill="#131318" stroke="#cdff2a" stroke-width="8"/>'
        '<rect x="18" y="18" width="524" height="82" rx="20" fill="#0a2e0e"/>'
        '<text x="280" y="70" font-family="Space Grotesk" font-size="29" font-weight="700" fill="#cdff2a" text-anchor="middle">Apex Balance · Arqueo /caja</text>'
        '<rect x="28" y="126" width="504" height="104" rx="16" fill="#1e293b" stroke="#475569" stroke-width="4"/>'
        '<text x="52" y="168" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#94a3b8">VENTAS REGISTRADAS EN POS</text>'
        '<text x="52" y="210" font-family="JetBrains Mono" font-size="29" font-weight="800" fill="#fefefe">S/ 850.00 · KARDEX -1 ✓</text>'
        '<rect x="28" y="252" width="504" height="104" rx="16" fill="#1e293b" stroke="#27c93f" stroke-width="4"/>'
        '<text x="52" y="294" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#94a3b8">EFECTIVO CONTADO EN GAVETA</text>'
        '<text x="52" y="336" font-family="JetBrains Mono" font-size="29" font-weight="800" fill="#cdff2a">S/ 850.00 ✓</text>'
        '<rect x="28" y="382" width="504" height="148" rx="20" fill="#0a2e0e" stroke="#cdff2a" stroke-width="6"/>'
        '<text x="280" y="440" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#94a3b8" text-anchor="middle">DIFERENCIA DE TURNO</text>'
        '<text x="280" y="502" font-family="Space Grotesk" font-size="48" font-weight="800" fill="#cdff2a" text-anchor="middle">S/ 0.00 CUADRADO ✓</text>'
        '<rect x="28" y="562" width="504" height="164" rx="18" fill="#0f172a" stroke="#27c93f" stroke-width="4"/>'
        '<text x="280" y="632" font-family="Space Grotesk" font-size="30" font-weight="700" fill="#fefefe" text-anchor="middle">✓ CADA VENTA DESCUENTA STOCK</text>'
        '<text x="280" y="684" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#27c93f" text-anchor="middle">SIN SOBRANTES FALSOS NI MERMAS</text>'
        '</g>',
        '<g id="ca-audit-right" transform="translate(656,580)">'
        '<rect x="0" y="0" width="360" height="760" rx="28" fill="#fef3c7" stroke="#cdff2a" stroke-width="7"/>'
        '<rect x="18" y="18" width="324" height="64" rx="14" fill="#0a2e0e"/>'
        '<text x="180" y="59" font-family="Space Grotesk" font-size="25" font-weight="800" fill="#cdff2a" text-anchor="middle">EQUIPO EN VIVO ✓</text>'
        '<clipPath id="ca-r-clip"><rect x="18" y="96" width="324" height="390" rx="18"/></clipPath>'
        '<g clip-path="url(#ca-r-clip)">',
        _mini_person("ca-r-caj", 102, 295, 0.52, "#2563eb", "#dc2626", scarf=False, carry=False, happy=True),
        ch.advisor_char(238, 295, group_id="ca-r-adv", tab_id="ca-adv-tab", scale=0.52, opacity=1, full_body=False),
        '</g>'
        '<rect x="22" y="510" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="180" y="551" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">ARQUEO EN VIVO ✓</text>'
        '<rect x="22" y="592" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="180" y="633" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">KARDEX AL DÍA ✓</text>'
        '<rect x="22" y="674" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>'
        '<text x="180" y="715" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">SOL POR SOL ✓</text>'
        '</g></g>',
        "</g>",
    ])


def _buyer_svg(gid, x, y, scale=0.78, happy=False):
    face = (
        '<path d="M-38 -78 Q-26 -90 -14 -78" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M14 -78 Q26 -90 38 -78" fill="none" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M-22 -32 Q0 -12 22 -32 Z" fill="#131313" stroke="#131313" stroke-width="5"/>'
    ) if happy else (
        '<circle cx="-28" cy="-76" r="13" fill="#fefefe" stroke="#131313" stroke-width="5"/><circle cx="-26" cy="-76" r="5" fill="#131313"/>'
        '<circle cx="28" cy="-76" r="13" fill="#fefefe" stroke="#131313" stroke-width="5"/><circle cx="30" cy="-76" r="5" fill="#131313"/>'
        '<line x1="-18" y1="-32" x2="18" y2="-32" stroke="#131313" stroke-width="7" stroke-linecap="round"/>'
    )
    return (
        f'<g id="{gid}" transform="translate({x},{y}) scale({scale})">'
        '<rect x="-92" y="22" width="184" height="226" rx="38" fill="#0f172a" stroke="#131313" stroke-width="9"/>'
        '<polygon points="-32,22 32,22 0,92" fill="#fefefe" stroke="#131313" stroke-width="5"/>'
        '<polygon points="-9,54 9,54 14,148 0,168 -14,148" fill="#dc2626" stroke="#131313" stroke-width="4"/>'
        '<circle cx="-86" cy="-64" r="18" fill="#efb385" stroke="#131313" stroke-width="7"/>'
        '<circle cx="86" cy="-64" r="18" fill="#efb385" stroke="#131313" stroke-width="7"/>'
        '<circle cx="0" cy="-68" r="80" fill="#efb385" stroke="#131313" stroke-width="9"/>'
        '<path d="M-80 -88 Q-58 -164 0 -158 Q58 -164 80 -88 Q36 -118 0 -114 Q-36 -118 -80 -88 Z" fill="#334155" stroke="#131313" stroke-width="8"/>'
        # Celular en mano izquierda
        '<rect x="-126" y="68" width="54" height="86" rx="11" fill="#1e293b" stroke="#cdff2a" stroke-width="5"/>'
        '<rect x="-118" y="78" width="38" height="64" rx="6" fill="#22c55e"/>'
        f'{face}</g>'
    )


def render_quote_race(stage, main_opts):
    m_opts = dict(main_opts); m_opts.setdefault("preset", "dueno")
    shared_main = ch.main_char(m_opts, 0, 0, group_id="qr-main", face_prefix="qrm", scale=1.0, full_body=True)
    return "\n".join([
        '<g id="prefab-quote_race" class="prefab-group" style="display:none">',
        # --- SUBESCENA A: Llamada urgente 30 regalos vs Excel
        '<g id="qr-call-view">',
        '<g transform="translate(64,580)">'
        '<rect x="0" y="0" width="445" height="760" rx="28" fill="#fef2f2" stroke="#ef4444" stroke-width="7"/>'
        '<rect x="20" y="20" width="405" height="58" rx="14" fill="#991b1b"/>'
        '<text x="222" y="58" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#fefefe" text-anchor="middle">TÚ EN EXCEL</text>'
        '</g>',
        '<rect x="92" y="1145" width="390" height="150" rx="16" fill="#1e293b" stroke="#131313" stroke-width="6"/>'
        '<text x="287" y="1210" font-family="JetBrains Mono" font-size="26" font-weight="800" fill="#f87171" text-anchor="middle">RUC A MANO...</text>'
        '<text x="287" y="1256" font-family="JetBrains Mono" font-size="21" font-weight="700" fill="#fecaca" text-anchor="middle">18:40 MIN BUSCANDO</text>',
        # Regalos apilados + Gerente derecha
        '<g id="qr-c-buyer" transform="translate(566,580)">'
        '<rect x="0" y="0" width="450" height="760" rx="28" fill="#0f172a" stroke="#facc15" stroke-width="7"/>'
        '<rect x="20" y="20" width="410" height="58" rx="14" fill="#facc15"/>'
        '<text x="225" y="58" font-family="Space Grotesk" font-size="26" font-weight="800" fill="#131313" text-anchor="middle">EMPRESA URGENTE</text>'
        + _buyer_svg("qr-cb-guy", 225, 345, 0.88, happy=False) +
        '<rect x="26" y="555" width="398" height="84" rx="16" fill="#1e293b" stroke="#facc15" stroke-width="4"/>'
        '<text x="225" y="607" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fef08a" text-anchor="middle">30 REGALOS PARA MAÑANA</text>'
        '<rect x="26" y="655" width="398" height="76" rx="14" fill="#450a0a" stroke="#ef4444" stroke-width="4"/>'
        '<text x="225" y="702" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fecaca" text-anchor="middle">⏰ ¡LO NECESITO HOY!</text>'
        '</g></g>',
        # --- SUBESCENA B: Carrera 4 personajes (Excel atascado vs PDF volador a Gerente)
        '<g id="qr-race-view" style="display:none">',
        '<g id="qr-race-top" transform="translate(64,575)">'
        '<rect x="0" y="0" width="952" height="365" rx="28" fill="#191f2d" stroke="#ef4444" stroke-width="7"/>'
        '<rect x="24" y="22" width="360" height="52" rx="14" fill="#991b1b"/>'
        '<text x="204" y="57" font-family="JetBrains Mono" font-size="23" font-weight="800" fill="#fefefe" text-anchor="middle">EXCEL · RUC A MANO</text>'
        + _mini_person("qr-r-help", 115, 195, 0.56, "#475569", None, scarf=False, carry=True, happy=False)
        + _mini_person("qr-r-you", 275, 195, 0.56, "#0f766e", "#dc2626", scarf=False, carry=False, happy=False) +
        '<rect x="430" y="105" width="486" height="92" rx="16" fill="#450a0a" stroke="#ef4444" stroke-width="5"/>'
        '<text x="673" y="146" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#f87171" text-anchor="middle">#REF! · COPIANDO PRECIOS</text>'
        '<text x="673" y="180" font-family="JetBrains Mono" font-size="20" font-weight="700" fill="#fecaca" text-anchor="middle">SIN PROFORMA TODAVÍA</text>'
        '<rect x="430" y="224" width="486" height="38" rx="19" fill="#334155"/>'
        '<rect id="qr-bar-slow" x="430" y="224" width="95" height="38" rx="19" fill="#ef4444"/>'
        '<text x="673" y="302" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#f87171" text-anchor="middle">AVANCE: 18% · LENTO</text>'
        '</g>',
        '<g id="qr-race-bot" transform="translate(64,968)">'
        '<rect x="0" y="0" width="952" height="385" rx="28" fill="#0a2e0e" stroke="#cdff2a" stroke-width="7"/>'
        '<rect x="24" y="22" width="460" height="52" rx="14" fill="#cdff2a"/>'
        '<text x="254" y="57" font-family="JetBrains Mono" font-size="23" font-weight="800" fill="#131313" text-anchor="middle">APEX BALANCE · PDF AL TOQUE</text>'
        + _mini_person("qr-r-fast", 145, 200, 0.58, "#16a34a", None, scarf=False, carry=False, happy=True)
        + _buyer_svg("qr-r-buyer", 825, 205, 0.58, happy=True) +
        '<rect x="245" y="260" width="465" height="38" rx="19" fill="#1e293b"/>'
        '<rect id="qr-bar-fast" x="245" y="260" width="465" height="38" rx="19" fill="#27c93f"/>'
        '<text id="qr-fast-lbl" x="477" y="338" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#cdff2a" text-anchor="middle">100% · ¡APROBADO POR WHATSAPP! ✓</text>'
        # PDF volando directo al comprador
        '<g id="qr-pdf-fly" transform="translate(260,125)">'
        '<rect x="0" y="0" width="134" height="86" rx="14" fill="#fefefe" stroke="#cdff2a" stroke-width="5"/>'
        '<rect x="12" y="12" width="110" height="30" rx="7" fill="#dc2626"/>'
        '<text x="67" y="34" font-family="JetBrains Mono" font-size="19" font-weight="800" fill="#fefefe" text-anchor="middle">PDF ✓</text>'
        '<text x="67" y="70" font-family="JetBrains Mono" font-size="17" font-weight="800" fill="#131313" text-anchor="middle">COT-2026</text>'
        '</g></g></g>',
        # --- SUBESCENA C: Cliente se va con cajas al competidor
        '<g id="qr-lost-view" style="display:none">',
        '<rect x="-460" y="1095" width="2000" height="1130" fill="#1e293b" stroke="#131313" stroke-width="9"/>',
        '<g transform="translate(88,1135)"><rect width="285" height="118" rx="16" fill="#450a0a" stroke="#ef4444" stroke-width="6"/>'
        '<text x="142" y="54" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#fecaca" text-anchor="middle">EXCEL VACÍO</text>'
        '<text x="142" y="90" font-family="JetBrains Mono" font-size="20" font-weight="700" fill="#f87171" text-anchor="middle">SIN VENTA</text></g>',
        '<g id="qr-lost-buyer" transform="translate(760,915)">'
        + _buyer_svg("qr-lb-guy", 0, 0, 0.80, happy=True) +
        '<rect x="-155" y="45" width="136" height="106" rx="14" fill="#d97706" stroke="#131313" stroke-width="6"/>'
        '<text x="-87" y="108" font-family="JetBrains Mono" font-size="21" font-weight="800" fill="#fef08a" text-anchor="middle">30 UNDS ✓</text>'
        '</g>',
        '<g transform="translate(555,585)"><rect width="450" height="84" rx="20" fill="#0a2e0e" stroke="#cdff2a" stroke-width="6"/>'
        '<text x="225" y="53" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#cdff2a" text-anchor="middle">COMPRÓ AL PRIMERO FORMAL</text></g>',
        '</g>',
        # --- Personaje principal compartido (para call_view izq y lost_view izq)
        f'<g id="qr-main-wrap" transform="translate(285,840) scale(0.76)">{shared_main}</g>',
        # --- SUBESCENA D: UI /cotizaciones ->Factura 1 clic + Gerente feliz
        '<g id="qr-pdf-view" style="display:none">',
        '<g id="qr-ui" transform="translate(64,580)">'
        '<rect x="0" y="0" width="560" height="760" rx="30" fill="#131318" stroke="#cdff2a" stroke-width="8"/>'
        '<rect x="18" y="18" width="524" height="82" rx="20" fill="#0a2e0e"/>'
        '<text x="280" y="70" font-family="Space Grotesk" font-size="29" font-weight="700" fill="#cdff2a" text-anchor="middle">Apex Balance · /cotizaciones</text>'
        '<rect x="28" y="126" width="504" height="104" rx="16" fill="#1e293b" stroke="#27c93f" stroke-width="4"/>'
        '<text x="52" y="168" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#94a3b8">RUC JALADO DE SUNAT ✓</text>'
        '<text x="52" y="210" font-family="JetBrains Mono" font-size="27" font-weight="800" fill="#fefefe">20601234561 · EMPRESA S.A.C.</text>'
        '<rect x="28" y="252" width="504" height="104" rx="16" fill="#1e293b" stroke="#475569" stroke-width="4"/>'
        '<text x="52" y="294" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#94a3b8">PROFORMA FORMAL · PDF</text>'
        '<text x="52" y="336" font-family="Space Grotesk" font-size="26" font-weight="700" fill="#cdff2a">30 Regalos · S/ o USD ✓</text>'
        '<g id="qr-fac-btn" transform="translate(28,386)">'
        '<rect x="0" y="0" width="504" height="108" rx="20" fill="#cdff2a" stroke="#131313" stroke-width="6"/>'
        '<text x="252" y="66" font-family="Space Grotesk" font-size="31" font-weight="800" fill="#131313" text-anchor="middle">EMITIR FACTURA EN 1 CLIC ✓</text>'
        '</g>'
        '<rect x="28" y="524" width="504" height="202" rx="18" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="280" y="608" font-family="Space Grotesk" font-size="31" font-weight="800" fill="#cdff2a" text-anchor="middle">✓ PDF ENVIADO Y FACTURADA</text>'
        '<text x="280" y="664" font-family="JetBrains Mono" font-size="23" font-weight="700" fill="#fefefe" text-anchor="middle">VENTA CERRADA ANTES DEL 24 ✓</text>'
        '</g>',
        '<g id="qr-buyer-ok" transform="translate(656,580)">'
        '<rect x="0" y="0" width="360" height="760" rx="28" fill="#fef3c7" stroke="#cdff2a" stroke-width="7"/>'
        '<rect x="18" y="18" width="324" height="64" rx="14" fill="#0a2e0e"/>'
        '<text x="180" y="59" font-family="Space Grotesk" font-size="25" font-weight="800" fill="#cdff2a" text-anchor="middle">CLIENTE FELIZ ✓</text>'
        + _buyer_svg("qr-ok-guy", 180, 290, 0.84, happy=True) +
        '<rect x="22" y="510" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="180" y="551" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">RUC EN 1 SEGUNDO ✓</text>'
        '<rect x="22" y="592" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="180" y="633" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">PDF WHATSAPP ✓</text>'
        '<rect x="22" y="674" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>'
        '<text x="180" y="715" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">FACTURA SUNAT ✓</text>'
        '</g></g>',
        "</g>",
    ])


def _dog_svg(gid, x, y, scale=0.85, fur="#d97706", ear="#92400e", bow=True, happy=True, foam=False):
    eyes = (
        '<path d="M-26 -18 Q-18 -28 -10 -18" fill="none" stroke="#131313" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M10 -18 Q18 -28 26 -18" fill="none" stroke="#131313" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-12 6 Q0 20 12 6" fill="none" stroke="#131313" stroke-width="5" stroke-linecap="round"/>'
    ) if happy else (
        '<circle cx="-18" cy="-18" r="9" fill="#fefefe" stroke="#131313" stroke-width="4"/><circle cx="-18" cy="-18" r="4" fill="#131313"/>'
        '<circle cx="18" cy="-18" r="9" fill="#fefefe" stroke="#131313" stroke-width="4"/><circle cx="18" cy="-18" r="4" fill="#131313"/>'
        '<ellipse cx="0" cy="10" rx="8" ry="6" fill="#131313"/>'
    )
    f_cap = (
        '<circle cx="-22" cy="-54" r="16" fill="#fefefe" stroke="#131313" stroke-width="4"/>'
        '<circle cx="2" cy="-60" r="19" fill="#fefefe" stroke="#131313" stroke-width="4"/>'
        '<circle cx="24" cy="-52" r="15" fill="#fefefe" stroke="#131313" stroke-width="4"/>'
    ) if foam else ""
    r_bow = (
        '<polygon points="-16,32 0,40 -16,48" fill="#dc2626" stroke="#131313" stroke-width="4"/>'
        '<polygon points="16,32 0,40 16,48" fill="#dc2626" stroke="#131313" stroke-width="4"/>'
        '<circle cx="0" cy="40" r="7" fill="#facc15" stroke="#131313" stroke-width="3"/>'
    ) if bow else ""
    return (
        f'<g id="{gid}" transform="translate({x},{y}) scale({scale})">'
        f'<ellipse cx="0" cy="64" rx="46" ry="44" fill="{fur}" stroke="#131313" stroke-width="7"/>'
        f'<ellipse cx="-48" cy="-8" rx="18" ry="36" transform="rotate(14 -48 -8)" fill="{ear}" stroke="#131313" stroke-width="6"/>'
        f'<ellipse cx="48" cy="-8" rx="18" ry="36" transform="rotate(-14 48 -8)" fill="{ear}" stroke="#131313" stroke-width="6"/>'
        f'<circle cx="0" cy="-12" r="46" fill="{fur}" stroke="#131313" stroke-width="7"/>'
        '<ellipse cx="0" cy="4" rx="22" ry="16" fill="#fef3c7" stroke="#131313" stroke-width="4"/>'
        '<ellipse cx="0" cy="-3" rx="9" ry="6" fill="#131313"/>'
        f'{eyes}{f_cap}<rect x="-32" y="30" width="64" height="14" rx="7" fill="#dc2626" stroke="#131313" stroke-width="4"/>{r_bow}</g>'
    )


def render_pet_grooming(stage, main_opts):
    m_opts = dict(main_opts); m_opts.setdefault("preset", "dueno")
    groomer = ch.main_char(m_opts, 0, 0, group_id="pg-main", face_prefix="pgm", scale=1.0, full_body=True)
    bubbles = "".join(
        f'<circle cx="{380 + (i * 58) % 310}" cy="{835 - (i * 44) % 160}" r="{12 + (i % 3) * 6}" fill="#fefefe" stroke="#38bdf8" stroke-width="4" opacity="0.9"/>'
        for i in range(9)
    )
    return "\n".join([
        '<g id="prefab-pet_grooming" class="prefab-group" style="display:none">',
        # --- SUBESCENA A: Tina con espuma + burbujas WhatsApp
        '<g id="pg-tub-view">',
        '<g id="pg-chat1" transform="translate(515,575)">'
        '<rect width="485" height="74" rx="20" fill="#131318" stroke="#22c55e" stroke-width="5"/>'
        '<text x="242" y="47" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#fefefe" text-anchor="middle">¿YA SALIÓ FIRULAIS?</text></g>',
        '<g id="pg-chat2" transform="translate(555,665)">'
        '<rect width="445" height="70" rx="20" fill="#131318" stroke="#facc15" stroke-width="5"/>'
        '<text x="222" y="44" font-family="Space Grotesk" font-size="25" font-weight="800" fill="#fef08a" text-anchor="middle">¿CUÁNTO FALTA? ⏰</text></g>',
        # Tina + Firulais + Luna esperando
        '<g id="pg-bubbles">' + bubbles + '</g>',
        _dog_svg("pg-dog-tub", 545, 920, 1.08, fur="#d97706", ear="#78350f", bow=False, happy=False, foam=True),
        '<g transform="translate(365,945)">'
        '<path d="M0 0 H360 L330 140 Q320 165 285 165 H75 Q40 165 30 140 Z" fill="#fefefe" stroke="#131313" stroke-width="8" stroke-linejoin="round"/>'
        '<rect x="-14" y="-12" width="388" height="28" rx="14" fill="#bae6fd" stroke="#131313" stroke-width="7"/>'
        '<text x="180" y="92" font-family="JetBrains Mono" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">FIRULAIS</text>'
        '</g>',
        _dog_svg("pg-dog-wait", 875, 975, 0.84, fur="#fef3c7", ear="#b45309", bow=True, happy=False, foam=False),
        '</g>',
        # --- SUBESCENA B: Caos de papel con 2 duenos confundidos
        '<g id="pg-mix-view" style="display:none">',
        _mini_person("pg-m-o1", 155, 895, 0.70, "#2563eb", "#dc2626", scarf=False, carry=False, happy=False),
        _dog_svg("pg-m-d1", 210, 995, 0.64, fur="#d97706", ear="#78350f", bow=False, happy=False, foam=False),
        _mini_person("pg-m-o2", 925, 895, 0.70, "#16a34a", None, scarf=True, carry=False, happy=False),
        _dog_svg("pg-m-d2", 865, 995, 0.64, fur="#fef3c7", ear="#b45309", bow=True, happy=False, foam=False),
        '<g transform="translate(335,585)"><rect width="410" height="78" rx="20" fill="#450a0a" stroke="#ef4444" stroke-width="6"/>'
        '<text x="205" y="49" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#fecaca" text-anchor="middle">¿BAÑO O CORTE?</text></g>',
        '</g>',
        # --- Groomer compartido
        f'<g id="pg-main-wrap" transform="translate(205,865) scale(0.76)">{groomer}</g>',
        # --- Piso / Mostrador inferior comun
        '<g id="pg-floor">'
        '<rect x="-460" y="1095" width="2000" height="1130" fill="#0f766e" stroke="#131313" stroke-width="9"/>'
        '<rect x="-460" y="1095" width="2000" height="40" fill="#14b8a6" stroke="#131313" stroke-width="8"/>'
        '<g id="pg-mix-banner" transform="translate(135,1155)" style="display:none">'
        '<rect width="810" height="82" rx="18" fill="#450a0a" stroke="#ef4444" stroke-width="6"/>'
        '<text x="405" y="52" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#fecaca" text-anchor="middle">ALERGIAS ??? · TURNOS CRUZADOS</text></g>'
        '</g>',
        # --- SUBESCENA C: Tablero /veterinaria/grooming + Firulais brillante
        '<g id="pg-board-view" style="display:none">',
        '<g id="pg-board-ui" transform="translate(64,580)">'
        '<rect x="0" y="0" width="560" height="760" rx="30" fill="#131318" stroke="#cdff2a" stroke-width="8"/>'
        '<rect x="18" y="18" width="524" height="82" rx="20" fill="#0a2e0e"/>'
        '<text x="280" y="70" font-family="Space Grotesk" font-size="27" font-weight="700" fill="#cdff2a" text-anchor="middle">/veterinaria/grooming</text>'
        '<rect x="28" y="124" width="504" height="106" rx="16" fill="#1e293b" stroke="#27c93f" stroke-width="4"/>'
        '<text x="52" y="168" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#fefefe">Firulais · Baño Navideño</text>'
        '<text x="52" y="208" font-family="JetBrains Mono" font-size="21" font-weight="700" fill="#cdff2a">! Alergia: Shampoo neutro ✓</text>'
        # Cola de 4 estados reales
        '<rect x="28" y="254" width="504" height="130" rx="16" fill="#0f172a" stroke="#334155" stroke-width="4"/>'
        '<text x="52" y="294" font-family="JetBrains Mono" font-size="20" font-weight="700" fill="#94a3b8">COLA EN VIVO</text>'
        '<rect id="pg-st-1" x="46" y="314" width="114" height="48" rx="10" fill="#1e293b" stroke="#27c93f" stroke-width="3"/>'
        '<text x="103" y="345" font-family="JetBrains Mono" font-size="16" font-weight="800" fill="#fefefe" text-anchor="middle">INGRESADO</text>'
        '<rect id="pg-st-2" x="168" y="314" width="114" height="48" rx="10" fill="#1e293b" stroke="#27c93f" stroke-width="3"/>'
        '<text x="225" y="345" font-family="JetBrains Mono" font-size="16" font-weight="800" fill="#fefefe" text-anchor="middle">PROCESO</text>'
        '<rect id="pg-st-3" x="290" y="314" width="102" height="48" rx="10" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>'
        '<text x="341" y="345" font-family="JetBrains Mono" font-size="16" font-weight="800" fill="#cdff2a" text-anchor="middle">LISTO ✓</text>'
        '<rect id="pg-st-4" x="400" y="314" width="116" height="48" rx="10" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>'
        '<text x="458" y="345" font-family="JetBrains Mono" font-size="16" font-weight="800" fill="#cdff2a" text-anchor="middle">ENTREGADO</text>'
        '<rect x="28" y="406" width="504" height="92" rx="16" fill="#1e293b" stroke="#475569" stroke-width="4"/>'
        '<text x="52" y="446" font-family="Space Grotesk" font-size="24" font-weight="700" fill="#fefefe">Luna · Corte · EN PROCESO</text>'
        '<text x="52" y="480" font-family="JetBrains Mono" font-size="20" font-weight="700" fill="#27c93f">Max · Baño · LISTO ✓</text>'
        '<g id="pg-pay-btn" transform="translate(28,522)">'
        '<rect x="0" y="0" width="504" height="98" rx="20" fill="#cdff2a" stroke="#131313" stroke-width="6"/>'
        '<text x="252" y="61" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#131313" text-anchor="middle">COBRAR SERVICIO S/ 65 ✓</text></g>'
        '<rect x="28" y="642" width="504" height="86" rx="16" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="280" y="695" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">✓ SERVICIOS + PET SHOP EN 1 LUGAR</text>'
        '</g>',
        '<g id="pg-board-dog" transform="translate(656,580)">'
        '<rect x="0" y="0" width="360" height="760" rx="28" fill="#fef3c7" stroke="#cdff2a" stroke-width="7"/>'
        '<rect x="18" y="18" width="324" height="64" rx="14" fill="#0a2e0e"/>'
        '<text x="180" y="59" font-family="Space Grotesk" font-size="25" font-weight="800" fill="#cdff2a" text-anchor="middle">FIRULAIS LISTO</text>'
        + _dog_svg("pg-ok-dog", 180, 275, 1.38, fur="#d97706", ear="#78350f", bow=True, happy=True, foam=False) +
        '<rect x="22" y="510" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="180" y="551" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">COLA ORDENADA ✓</text>'
        '<rect x="22" y="592" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="180" y="633" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">HISTORIAL VET ✓</text>'
        '<rect x="22" y="674" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>'
        '<text x="180" y="715" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">COBRO DIRECTO ✓</text>'
        '</g></g>',
        # --- SUBESCENA D: Entrega feliz con tutor y mascota limpia
        '<g id="pg-pick-view" style="display:none">',
        _mini_person("pg-p-owner", 775, 895, 0.78, "#2563eb", "#dc2626", scarf=False, carry=False, happy=True),
        _dog_svg("pg-p-dog", 605, 995, 0.84, fur="#d97706", ear="#78350f", bow=True, happy=True, foam=False),
        '<g id="pg-pick-bub" transform="translate(475,580)">'
        '<rect width="535" height="82" rx="22" fill="#0a2e0e" stroke="#cdff2a" stroke-width="6"/>'
        '<text x="267" y="52" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#cdff2a" text-anchor="middle">¡FIRULAIS LISTO Y COBRADO ✓!</text></g>',
        '</g>',
        "</g>",
    ])


def render_supplier_bidding(stage, main_opts):
    m_opts = dict(main_opts); m_opts.setdefault("preset", "dueno")
    buyer = ch.main_char(m_opts, 0, 0, group_id="sb-main", face_prefix="sbm", scale=1.0, full_body=True)
    return "\n".join([
        '<g id="prefab-supplier_bidding" class="prefab-group" style="display:none">',
        # --- SUBESCENA A: Pago al primero de WhatsApp + plata en la mesa
        '<g id="sb-hook-view">',
        '<g transform="translate(530,585)"><rect width="465" height="78" rx="20" fill="#131318" stroke="#facc15" stroke-width="5"/>'
        '<text x="232" y="49" font-family="Space Grotesk" font-size="26" font-weight="800" fill="#fef08a" text-anchor="middle">PROV. A: S/ 1,200 ¡HOY!</text></g>',
        _mini_person("sb-h-pa", 790, 895, 0.78, "#dc2626", None, scarf=False, carry=True, happy=True, box_lbl=" S/1200"),
        f'<g id="sb-main-wrap" transform="translate(230,855) scale(0.78)">{buyer}</g>',
        '<rect x="-460" y="1095" width="2000" height="1130" fill="#7c2d12" stroke="#131313" stroke-width="9"/>',
        '<rect x="-460" y="1095" width="2000" height="44" fill="#d97706" stroke="#131313" stroke-width="9"/>',
        '<g id="sb-table-cash" transform="translate(365,1010)">'
        '<rect width="340" height="86" rx="16" fill="#0a2e0e" stroke="#facc15" stroke-width="6"/>'
        '<text x="170" y="54" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#facc15" text-anchor="middle">PLATA EN LA MESA</text></g>',
        '</g>',
        # --- SUBESCENA B: Subasta de 3 proveedores lado a lado
        '<g id="sb-three-view" style="display:none">',
        # Proveedor A
        '<g id="sb-col-a" transform="translate(70,580)" opacity="0.62">'
        '<rect x="0" y="0" width="296" height="760" rx="24" fill="#191f2d" stroke="#ef4444" stroke-width="6"/>'
        '<rect x="18" y="18" width="260" height="58" rx="14" fill="#991b1b"/>'
        '<text x="148" y="56" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#fefefe" text-anchor="middle">PROV. A</text>'
        + _mini_person("sb-pa", 148, 225, 0.56, "#dc2626", None, scarf=False, carry=False, happy=False) +
        '<text x="148" y="425" font-family="JetBrains Mono" font-size="38" font-weight="800" fill="#fecaca" text-anchor="middle">S/ 1,200</text>'
        '<rect x="44" y="470" width="208" height="165" rx="14" fill="#0f172a"/>'
        '<rect x="44" y="580" width="208" height="55" rx="12" fill="#ef4444"/>'
        '<text x="148" y="616" font-family="JetBrains Mono" font-size="19" font-weight="800" fill="#fefefe" text-anchor="middle">MARGEN BAJO</text>'
        '<rect x="24" y="665" width="248" height="68" rx="14" fill="#450a0a" stroke="#ef4444" stroke-width="4"/>'
        '<text x="148" y="708" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#f87171" text-anchor="middle">CARO</text>'
        '</g>',
        # Proveedor B
        '<g id="sb-col-b" transform="translate(392,580)" opacity="0.68">'
        '<rect x="0" y="0" width="296" height="760" rx="24" fill="#1e293b" stroke="#f59e0b" stroke-width="6"/>'
        '<rect x="18" y="18" width="260" height="58" rx="14" fill="#b45309"/>'
        '<text x="148" y="56" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#fefefe" text-anchor="middle">PROV. B</text>'
        + _mini_person("sb-pb", 148, 225, 0.56, "#d97706", None, scarf=False, carry=False, happy=False) +
        '<text x="148" y="425" font-family="JetBrains Mono" font-size="38" font-weight="800" fill="#fef08a" text-anchor="middle">S/ 1,050</text>'
        '<rect x="44" y="470" width="208" height="165" rx="14" fill="#0f172a"/>'
        '<rect x="44" y="530" width="208" height="105" rx="12" fill="#f59e0b"/>'
        '<text x="148" y="592" font-family="JetBrains Mono" font-size="19" font-weight="800" fill="#131313" text-anchor="middle">MARGEN MEDIO</text>'
        '<rect x="24" y="665" width="248" height="68" rx="14" fill="#334155" stroke="#f59e0b" stroke-width="4"/>'
        '<text x="148" y="708" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#fef08a" text-anchor="middle">OPCIÓN 2</text>'
        '</g>',
        # Proveedor C (Ganador)
        '<g id="sb-col-c" transform="translate(714,580)">'
        '<rect x="0" y="0" width="296" height="760" rx="24" fill="#0a2e0e" stroke="#cdff2a" stroke-width="8"/>'
        '<rect x="18" y="18" width="260" height="58" rx="14" fill="#cdff2a"/>'
        '<text x="148" y="56" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#131313" text-anchor="middle">PROV. C</text>'
        + _mini_person("sb-pc", 148, 225, 0.56, "#16a34a", None, scarf=False, carry=False, happy=True) +
        '<text x="148" y="425" font-family="JetBrains Mono" font-size="38" font-weight="800" fill="#cdff2a" text-anchor="middle">S/ 920</text>'
        '<rect x="44" y="470" width="208" height="165" rx="14" fill="#0f172a"/>'
        '<rect id="sb-bar-win" x="44" y="475" width="208" height="160" rx="12" fill="#27c93f"/>'
        '<text x="148" y="565" font-family="JetBrains Mono" font-size="21" font-weight="800" fill="#131313" text-anchor="middle">+S/ 280 EXTRA ✓</text>'
        '<rect x="24" y="665" width="248" height="68" rx="14" fill="#cdff2a" stroke="#131313" stroke-width="5"/>'
        '<text x="148" y="708" font-family="Space Grotesk" font-size="25" font-weight="800" fill="#131313" text-anchor="middle">GANADOR ✓</text>'
        '</g></g>',
        # --- SUBESCENA C: /crm/cotizaciones enlazado directo a compra y almacen
        '<g id="sb-order-view" style="display:none">',
        '<g id="sb-ui" transform="translate(64,580)">'
        '<rect x="0" y="0" width="560" height="760" rx="30" fill="#131318" stroke="#cdff2a" stroke-width="8"/>'
        '<rect x="18" y="18" width="524" height="82" rx="20" fill="#0a2e0e"/>'
        '<text x="280" y="70" font-family="Space Grotesk" font-size="27" font-weight="700" fill="#cdff2a" text-anchor="middle">Apex Balance · /crm/cotizaciones</text>'
        '<rect x="28" y="126" width="504" height="104" rx="16" fill="#1e293b" stroke="#475569" stroke-width="4"/>'
        '<text x="52" y="168" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#94a3b8">TAREA DE ABASTECIMIENTO</text>'
        '<text x="52" y="210" font-family="Space Grotesk" font-size="27" font-weight="800" fill="#fefefe">✓ 3 Cotizaciones comparadas</text>'
        '<rect x="28" y="254" width="504" height="114" rx="16" fill="#0a2e0e" stroke="#27c93f" stroke-width="5"/>'
        '<text x="52" y="298" font-family="JetBrains Mono" font-size="23" font-weight="800" fill="#cdff2a">GANADOR: PROV. C (S/ 920)</text>'
        '<text x="52" y="344" font-family="JetBrains Mono" font-size="22" font-weight="700" fill="#27c93f">MARGEN ESTIMADO: +S/ 280 ✓</text>'
        '<g id="sb-buy-btn" transform="translate(28,398)">'
        '<rect x="0" y="0" width="504" height="106" rx="20" fill="#cdff2a" stroke="#131313" stroke-width="6"/>'
        '<text x="252" y="65" font-family="Space Grotesk" font-size="29" font-weight="800" fill="#131313" text-anchor="middle">ENLAZAR COMPRA A ALMACÉN ✓</text></g>'
        '<rect x="28" y="534" width="504" height="192" rx="18" fill="#0f172a" stroke="#27c93f" stroke-width="4"/>'
        '<text x="280" y="612" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#cdff2a" text-anchor="middle">✓ RECIBIDO EN ALMACÉN</text>'
        '<text x="280" y="668" font-family="JetBrains Mono" font-size="19" font-weight="700" fill="#fefefe" text-anchor="middle">COMPRA REGISTRADA SIN PERDER MARGEN</text>'
        '</g>',
        '<g id="sb-win-box" transform="translate(656,580)">'
        '<rect x="0" y="0" width="360" height="760" rx="28" fill="#fef3c7" stroke="#cdff2a" stroke-width="7"/>'
        '<rect x="18" y="18" width="324" height="64" rx="14" fill="#0a2e0e"/>'
        '<text x="180" y="59" font-family="Space Grotesk" font-size="25" font-weight="800" fill="#cdff2a" text-anchor="middle">ENTREGA ALMACÉN ✓</text>'
        + _mini_person("sb-ord-pc", 180, 290, 0.80, "#16a34a", None, scarf=False, carry=True, happy=True, box_lbl=" OK ✓") +
        '<rect x="22" y="510" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="180" y="551" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">3 OPCIONES ✓</text>'
        '<rect x="22" y="592" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
        '<text x="180" y="633" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">MEJOR MARGEN ✓</text>'
        '<rect x="22" y="674" width="316" height="66" rx="14" fill="#0a2e0e" stroke="#cdff2a" stroke-width="4"/>'
        '<text x="180" y="715" font-family="JetBrains Mono" font-size="22" font-weight="800" fill="#cdff2a" text-anchor="middle">EN ALMACÉN ✓</text>'
        '</g></g>',
        "</g>",
    ])


def _lc_bubble(gid):
    return (
        f'<g id="{gid}" opacity="0"><rect x="-165" y="0" width="330" height="92" rx="22" fill="#fefefe" stroke="#131313" stroke-width="7"/>'
        f'<path d="M-24 90 L0 124 L22 90 Z" fill="#fefefe" stroke="#131313" stroke-width="7" stroke-linejoin="round"/>'
        f'<rect x="-20" y="86" width="40" height="10" fill="#fefefe"/>'
        f'<text id="{gid}-t" x="0" y="57" font-family="Space Grotesk" font-size="26" font-weight="800" fill="#131313" text-anchor="middle"></text></g>'
    )


def render_ledger_chase(stage, main_opts):
    """Carlos T2: cuaderno de fiados. Cast: Carlos (main), Don Pepe, Dona Rosa, proveedor, asesor ApexCorp."""
    m_opts = dict(main_opts); m_opts.setdefault("preset", "dueno")
    carlos = ch.main_char(m_opts, 0, 0, group_id="lc-carlos-rig", face_prefix="lcm", scale=1.0, full_body=False)
    pepe = ch.main_char({"preset": "don_pepe"}, 0, 0, group_id="lc-pepe-rig", face_prefix="lpp", scale=1.0, full_body=False)
    rosa = ch.main_char({"preset": "dona_rosa"}, 0, 0, group_id="lc-rosa-rig", face_prefix="lrr", scale=1.0, full_body=False)
    T = 'font-family="JetBrains Mono" font-weight="800"'
    lines = "".join(f'<line x1="22" y1="{44 + i * 26}" x2="158" y2="{44 + i * 26}" stroke="#93c5fd" stroke-width="2"/>' for i in range(4))
    scribbles = "".join(
        f'<path d="M{30 + (i % 2) * 14} {60 + i * 42} q18 -16 36 0 t36 0 t30 0" fill="none" stroke="#475569" stroke-width="4"/>'
        for i in range(5))
    rows = "".join(
        f'<g transform="translate(28,{150 + i * 128})"><rect x="0" y="0" width="504" height="112" rx="16" fill="#1e293b" stroke="#475569" stroke-width="4" id="lc-ok-box{i}"/>'
        f'<text id="lc-ok-n{i}" x="22" y="42" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#fefefe"></text>'
        f'<text id="lc-ok-s{i}" x="482" y="42" {T} font-size="28" fill="#cdff2a" text-anchor="end"></text>'
        f'<text id="lc-ok-d{i}" x="22" y="88" {T} font-size="22" fill="#94a3b8"></text></g>' for i in range(3))
    return "\n".join([
        '<g id="prefab-ledger_chase" class="prefab-group" style="display:none">',
        # --- vistas de fondo por modo
        '<g id="lc-fight-view"><text id="lc-anger" x="905" y="850" font-size="86" text-anchor="middle"></text></g>',
        '<g id="lc-queue-view"><g transform="translate(540,1255)"><rect x="-440" y="-34" width="880" height="68" rx="16" fill="#1e293b" stroke="#facc15" stroke-width="5"/>'
        f'<text id="lc-q-txt" x="0" y="12" {T} font-size="28" fill="#fef08a" text-anchor="middle">12 CLIENTES DEBEN</text></g></g>',
        '<g id="lc-torn-view"><g id="lc-page" transform="translate(540,930) rotate(-4)">'
        '<path d="M-190 -150 L170 -150 L186 -112 L168 -78 L190 -40 L166 0 L188 40 L170 82 L184 120 L-190 120 Z" fill="#fefce8" stroke="#131313" stroke-width="7" stroke-linejoin="round"/>'
        '<text x="-160" y="-100" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#7f1d1d">PEPE ____ ???</text>'
        '<text x="-160" y="-40" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#7f1d1d">ROSA ____ ???</text>'
        '<text x="-160" y="20" font-family="Space Grotesk" font-size="30" font-weight="800" fill="#7f1d1d">PLIN? ____ ???</text>'
        '<path d="M-168 62 L120 62" stroke="#dc2626" stroke-width="8" stroke-linecap="round"/><path d="M-120 90 L-20 36" stroke="#dc2626" stroke-width="6" stroke-linecap="round"/>'
        '</g></g>',
        '<g id="lc-supplier-view">' + _mini_person("lc-prov", 840, 990, 0.80, "#f59e0b", None, scarf=False, carry=True, happy=False, box_lbl="S/ 2,500")
        + '<g id="lc-prov-b" transform="translate(840,640)"><rect x="-165" y="0" width="330" height="92" rx="22" fill="#450a0a" stroke="#ef4444" stroke-width="7"/>'
        f'<text id="lc-prov-t" x="0" y="57" font-family="Space Grotesk" font-size="26" font-weight="800" fill="#fecaca" text-anchor="middle">PROVEEDOR ESPERA ...</text></g></g>',
        '<g id="lc-sum-view">'
        + "".join(
            f'<g id="lc-note{i}" transform="translate({x},{y})"><rect x="0" y="0" width="190" height="88" rx="10" fill="#fefce8" stroke="#131313" stroke-width="6"/>'
            f'<text id="lc-note{i}-t" x="95" y="58" {T} font-size="34" fill="#7f1d1d" text-anchor="middle">{v}</text></g>'
            for i, (x, y, v) in enumerate([(50, 760, "3,410"), (70, 900, "3,380"), (840, 800, "3,455"), (820, 940, "3,290")]))
        + f'<text id="lc-neq" x="540" y="700" {T} font-size="120" fill="#ef4444" text-anchor="middle" stroke="#131313" stroke-width="5">≠</text></g>',
        '<g id="lc-paid-view"><g id="lc-bill" transform="translate(760,900)"><rect x="0" y="0" width="150" height="72" rx="12" fill="#16a34a" stroke="#131313" stroke-width="6"/>'
        f'<text id="lc-bill-t" x="75" y="47" {T} font-size="28" fill="#fef08a" text-anchor="middle">+S/ 480</text></g></g>',
        # --- personajes (envueltos para reposicionar por modo)
        f'<g id="lc-carlos" transform="translate(250,985) scale(0.8)">{carlos}</g>',
        f'<g id="lc-rosa" transform="translate(880,1000) scale(0.62)">{rosa}</g>',
        f'<g id="lc-pepe" transform="translate(830,985) scale(0.8)">{pepe}</g>',
        # --- mostrador + cuaderno
        '<g id="lc-counter"><rect x="-460" y="1150" width="2000" height="900" fill="#7c2d12" stroke="#131313" stroke-width="9"/>'
        '<rect x="-460" y="1150" width="2000" height="40" fill="#d97706" stroke="#131313" stroke-width="9"/>'
        '<g id="lc-book" transform="translate(540,1125) rotate(-3)">'
        '<rect x="-190" y="-70" width="380" height="140" rx="12" fill="#1e3a8a" stroke="#131313" stroke-width="7"/>'
        '<rect x="-178" y="-60" width="170" height="120" rx="6" fill="#fefce8" stroke="#131313" stroke-width="4"/>'
        '<rect x="8" y="-60" width="170" height="120" rx="6" fill="#fefce8" stroke="#131313" stroke-width="4"/>'
        f'<g transform="translate(-178,-60)">{lines}</g><g transform="translate(8,-60)">{lines}</g>'
        f'<g transform="translate(-178,-60) scale(0.9)">{scribbles}</g>'
        f'<text id="lc-bk-t" x="93" y="10" {T} font-size="24" fill="#b91c1c" text-anchor="middle">DEBEN: ???</text></g>'
        '</g>',
        # --- globos de dialogo
        _lc_bubble("lc-b1"), _lc_bubble("lc-b2"), _lc_bubble("lc-b3"),
        # --- vista UI /creditos (Parte 2)
        '<g id="lc-ok-view" style="display:none">'
        '<g id="lc-ok-ui" transform="translate(64,580)"><rect x="0" y="0" width="560" height="860" rx="30" fill="#131318" stroke="#cdff2a" stroke-width="8"/>'
        '<rect x="18" y="18" width="524" height="82" rx="20" fill="#0a2e0e"/>'
        '<text x="280" y="70" font-family="Space Grotesk" font-size="29" font-weight="700" fill="#cdff2a" text-anchor="middle">Apex Balance · Créditos /creditos</text>'
        + rows +
        '<rect x="28" y="548" width="504" height="150" rx="20" fill="#0a2e0e" stroke="#cdff2a" stroke-width="6"/>'
        f'<text x="280" y="598" {T} font-size="24" fill="#94a3b8" text-anchor="middle">TOTAL POR COBRAR</text>'
        '<text id="lc-ok-total" x="280" y="668" font-family="Space Grotesk" font-size="56" font-weight="800" fill="#cdff2a" text-anchor="middle">S/ 3,400 ✓</text>'
        '<rect x="28" y="722" width="504" height="100" rx="16" fill="#0f172a" stroke="#27c93f" stroke-width="4"/>'
        '<text id="lc-ok-msg" x="280" y="784" font-family="Space Grotesk" font-size="30" font-weight="700" fill="#fefefe" text-anchor="middle">✓ ABONOS PLIN / YAPE / EFECTIVO</text></g>'
        '<g id="lc-ok-right" transform="translate(656,580)"><rect x="0" y="0" width="360" height="860" rx="28" fill="#fef3c7" stroke="#cdff2a" stroke-width="7"/>'
        '<rect x="18" y="18" width="324" height="64" rx="14" fill="#0a2e0e"/>'
        '<text x="180" y="59" font-family="Space Grotesk" font-size="25" font-weight="800" fill="#cdff2a" text-anchor="middle">EQUIPO EN VIVO ✓</text>'
        '<clipPath id="lc-r-clip"><rect x="18" y="96" width="324" height="410" rx="18"/></clipPath><g clip-path="url(#lc-r-clip)">'
        + _mini_person("lc-r-car", 102, 310, 0.56, "#0f766e", None, scarf=False, carry=False, happy=True)
        + ch.advisor_char(238, 310, group_id="lc-r-adv", tab_id="lc-adv-tab", scale=0.54, opacity=1, full_body=False)
        + '</g>'
        + "".join(
            f'<rect x="22" y="{530 + i * 100}" width="316" height="82" rx="14" fill="#0a2e0e" stroke="#27c93f" stroke-width="4"/>'
            f'<text id="lc-ok-p{i}" x="180" y="{582 + i * 100}" {T} font-size="22" fill="#cdff2a" text-anchor="middle"></text>' for i in range(3))
        + '</g></g>',
        '</g>',
    ])


def render_xmas_dinner(stage, main_opts):
    """Sketch CM IA + Jefe + cena navideña de panetón con todos los personajes."""
    cm = ch.main_char({"preset": "cm_ia"}, 0, 0, group_id="xd-cm-rig", face_prefix="xdm", scale=1.0, full_body=False)
    jefe = ch.main_char({"preset": "jefe"}, 0, 0, group_id="xd-jefe-rig", face_prefix="xdj", scale=1.0, full_body=False)
    carlos = ch.main_char({"preset": "dueno", "hat": "santa"}, 0, 0, group_id="xd-car-rig", face_prefix="xdc", scale=1.0, full_body=False)
    pepe = ch.main_char({"preset": "don_pepe"}, 0, 0, group_id="xd-pepe-rig", face_prefix="xdp", scale=1.0, full_body=False)
    rosa = ch.main_char({"preset": "dona_rosa"}, 0, 0, group_id="xd-rosa-rig", face_prefix="xdr", scale=1.0, full_body=False)
    tree = (
        '<g transform="translate(155,950) scale(0.76)">'
        '<rect x="-24" y="95" width="48" height="65" fill="#7c2d12" stroke="#131313" stroke-width="7"/>'
        '<polygon points="0,-220 -90,-85 90,-85" fill="#15803d" stroke="#131313" stroke-width="8" stroke-linejoin="round"/>'
        '<polygon points="0,-145 -112,-5 112,-5" fill="#16a34a" stroke="#131313" stroke-width="8" stroke-linejoin="round"/>'
        '<polygon points="0,-75 -134,100 134,100" fill="#15803d" stroke="#131313" stroke-width="8" stroke-linejoin="round"/>'
        '<polygon points="0,-265 11,-236 42,-236 16,-218 25,-188 0,-206 -25,-188 -16,-218 -42,-236 -11,-236" fill="#facc15" stroke="#131313" stroke-width="6"/>'
        '</g>'
    )
    paneton = (
        '<g id="xd-paneton" transform="translate(540,1088)">'
        '<rect x="-82" y="-34" width="164" height="106" rx="16" fill="#b45309" stroke="#131313" stroke-width="7"/>'
        '<path d="M-86 -26 Q-75 -78 0 -78 Q75 -78 86 -26 Z" fill="#92400e" stroke="#131313" stroke-width="7"/>'
        '<circle cx="-30" cy="-48" r="7" fill="#451a03"/><circle cx="18" cy="-54" r="6" fill="#dc2626"/><circle cx="42" cy="-40" r="6" fill="#16a34a"/>'
        '<rect x="-66" y="-8" width="132" height="58" rx="10" fill="#dc2626" stroke="#facc15" stroke-width="4"/>'
        '<text x="0" y="29" font-family="Space Grotesk" font-size="23" font-weight="800" fill="#fef08a" text-anchor="middle">PANETÓN</text>'
        '</g>'
        '<g transform="translate(340,1115)"><rect x="0" y="0" width="54" height="58" rx="10" fill="#dc2626" stroke="#131313" stroke-width="5"/><path d="M54 14 Q74 14 74 30 Q74 46 54 46" fill="none" stroke="#131313" stroke-width="6"/><text x="27" y="38" font-size="22" text-anchor="middle"></text></g>'
        '<g transform="translate(690,1115)"><rect x="0" y="0" width="54" height="58" rx="10" fill="#16a34a" stroke="#131313" stroke-width="5"/><path d="M54 14 Q74 14 74 30 Q74 46 54 46" fill="none" stroke="#131313" stroke-width="6"/><text x="27" y="38" font-size="22" text-anchor="middle"></text></g>'
    )
    return "\n".join([
        '<g id="prefab-xmas_dinner" class="prefab-group" style="display:none">',
        f'<g id="xd-tree">{tree}</g>',
        # Globos en modo dialogo
        '<g id="xd-like-badge" transform="translate(540,700)" opacity="0">'
        '<rect x="-150" y="-44" width="300" height="88" rx="44" fill="#0a2e0e" stroke="#cdff2a" stroke-width="7"/>'
        '<text x="0" y="13" font-family="Space Grotesk" font-size="38" font-weight="800" fill="#cdff2a" text-anchor="middle">❤ 10 LIKES ✓</text></g>',
        # Personajes (reubicados dinamicamente)
        f'<g id="xd-carlos" transform="translate(150,990) scale(0.62)" opacity="0">{carlos}</g>',
        f'<g id="xd-pepe" transform="translate(345,980) scale(0.60)" opacity="0">{pepe}</g>',
        f'<g id="xd-rosa" transform="translate(930,990) scale(0.62)" opacity="0">{rosa}</g>',
        f'<g id="xd-jefe" transform="translate(275,985) scale(0.80)">{jefe}</g>',
        f'<g id="xd-cm" transform="translate(805,985) scale(0.80)">{cm}</g>',
        # Mesa festiva + mantel navideño
        '<g id="xd-table"><rect x="-460" y="1150" width="2000" height="900" fill="#7c2d12" stroke="#131313" stroke-width="9"/>'
        '<rect x="-460" y="1150" width="2000" height="44" fill="#dc2626" stroke="#131313" stroke-width="8"/>'
        '<rect x="-460" y="1186" width="2000" height="14" fill="#facc15" stroke="#131313" stroke-width="4"/>'
        f'<g id="xd-feast" opacity="0">{paneton}</g></g>',
        _lc_bubble("xd-b1"), _lc_bubble("xd-b2"),
        '</g>',
    ])


def render_beach_trip(stage, main_opts):
    """Escena de playa con olas, palmera, sombrilla y dueno llamando a su tienda."""
    m_opts = dict(main_opts); m_opts.setdefault("preset", "dueno")
    owner = ch.main_char(m_opts, 0, 0, group_id="bt-owner-rig", face_prefix="btm", scale=1.0, full_body=True)
    palm = (
        '<g id="bt-palm" transform="translate(135,1120)">'
        '<path d="M0 160 Q-28 -60 18 -340" fill="none" stroke="#92400e" stroke-width="34" stroke-linecap="round"/>'
        '<path d="M18 -340 Q-120 -390 -175 -290 Q-80 -320 18 -340 Z" fill="#15803d" stroke="#131313" stroke-width="6"/>'
        '<path d="M18 -340 Q-95 -450 -10 -490 Q20 -410 18 -340 Z" fill="#16a34a" stroke="#131313" stroke-width="6"/>'
        '<path d="M18 -340 Q145 -430 195 -320 Q95 -345 18 -340 Z" fill="#15803d" stroke="#131313" stroke-width="6"/>'
        '<path d="M18 -340 Q135 -310 155 -210 Q75 -270 18 -340 Z" fill="#22c55e" stroke="#131313" stroke-width="6"/>'
        '</g>'
    )
    umbrella = (
        '<g transform="translate(885,930)">'
        '<line x1="0" y1="-100" x2="25" y2="330" stroke="#78350f" stroke-width="14" stroke-linecap="round"/>'
        '<path d="M-190 -55 Q0 -215 190 -55 Z" fill="#ef4444" stroke="#131313" stroke-width="8"/>'
        '<path d="M-85 -55 Q0 -205 85 -55 Z" fill="#fefefe" stroke="#131313" stroke-width="6"/>'
        '</g>'
    )
    return "\n".join([
        '<g id="prefab-beach_trip" class="prefab-group" style="display:none">',
        # Cielo soleado y mar
        '<rect x="-460" y="-460" width="2000" height="1450" fill="#38bdf8"/>',
        '<circle id="bt-sun" cx="860" cy="430" r="95" fill="#fde047" stroke="#f59e0b" stroke-width="8"/>',
        '<rect x="-460" y="920" width="2000" height="220" fill="#0284c7" stroke="#131313" stroke-width="7"/>',
        '<path id="bt-wave" d="M-460 1010 Q-200 975 60 1010 T580 1010 T1100 1010 T1620 1010 L1620 1150 L-460 1150 Z" fill="#0ea5e9" opacity="0.85"/>',
        # Arena
        '<path d="M-460 1120 Q540 1070 1540 1120 L1540 2380 L-460 2380 Z" fill="#fde68a" stroke="#131313" stroke-width="8"/>',
        palm,
        umbrella,
        f'<g id="bt-owner" transform="translate(490,935) scale(0.95)">{owner}</g>',
        # Lentes de sol sobre ojos
        '<g id="bt-shades" transform="translate(490,872)">'
        '<rect x="-60" y="-22" width="52" height="32" rx="8" fill="#0f172a" stroke="#fef08a" stroke-width="4"/>'
        '<rect x="8" y="-22" width="52" height="32" rx="8" fill="#0f172a" stroke="#fef08a" stroke-width="4"/>'
        '<line x1="-8" y1="-8" x2="8" y2="-8" stroke="#fef08a" stroke-width="4"/></g>',
        _lc_bubble("bt-b1"),
        '</g>',
    ])


def render_modern_shop(stage, main_opts):
    """Tienda moderna minimalista (vitrina iluminada, mostrador grafito y cajero dando rebajas)."""
    cajero = ch.main_char({"preset": "cajero", "shirt": "#0284c7"}, 0, 0, group_id="ms-caj-rig", face_prefix="msc", scale=1.0, full_body=False)
    cliente = ch.main_char({"preset": "don_pepe"}, 0, 0, group_id="ms-cli-rig", face_prefix="msp", scale=1.0, full_body=False)
    shelf_items = "".join(
        f'<rect x="{35 + i * 105}" y="35" width="76" height="86" rx="10" fill="{c}" stroke="#0f172a" stroke-width="5"/>'
        f'<rect x="{45 + i * 105}" y="95" width="56" height="20" rx="5" fill="#fef08a"/>'
        for i, c in enumerate(["#38bdf8", "#10b981", "#f472b6", "#f59e0b", "#a78bfa", "#38bdf8", "#10b981"])
    )
    return "\n".join([
        '<g id="prefab-modern_shop" class="prefab-group" style="display:none">',
        # Pared showroom oscura con acento esmeralda/cian
        '<rect x="-460" y="-460" width="2000" height="1700" fill="#0f172a"/>',
        '<rect x="70" y="575" width="940" height="255" rx="22" fill="#1e293b" stroke="#38bdf8" stroke-width="6"/>',
        f'<g transform="translate(115,610)">{shelf_items}</g>',
        '<line x1="95" y1="742" x2="985" y2="742" stroke="#10b981" stroke-width="6"/>',
        # Etiqueta descuento flotante
        '<g id="ms-tag" transform="translate(540,775)">'
        '<rect x="-155" y="-34" width="310" height="68" rx="14" fill="#450a0a" stroke="#ef4444" stroke-width="5"/>'
        '<text id="ms-tag-txt" x="0" y="10" font-family="JetBrains Mono" font-size="25" font-weight="800" fill="#fecaca" text-anchor="middle">S/ 50 -> S/ 40 ✗</text></g>',
        # Personajes
        f'<g id="ms-cajero" transform="translate(275,985) scale(0.80)">{cajero}</g>',
        f'<g id="ms-cliente" transform="translate(805,985) scale(0.80)">{cliente}</g>',
        # Mostrador grafito moderno
        '<rect x="-460" y="1150" width="2000" height="900" fill="#1e293b" stroke="#131313" stroke-width="9"/>',
        '<rect x="-460" y="1150" width="2000" height="36" fill="#38bdf8" stroke="#131313" stroke-width="7"/>',
        '<g transform="translate(420,1040)"><rect x="0" y="0" width="240" height="110" rx="14" fill="#09090b" stroke="#10b981" stroke-width="6"/>'
        '<text id="ms-pos-t1" x="120" y="48" font-family="JetBrains Mono" font-size="24" font-weight="800" fill="#cdff2a" text-anchor="middle">REBAJA: -S/ 10</text>'
        '<text id="ms-pos-t2" x="120" y="84" font-family="JetBrains Mono" font-size="20" font-weight="700" fill="#f87171" text-anchor="middle">SIN PERMISO ✗</text></g>',
        _lc_bubble("ms-b1"), _lc_bubble("ms-b2"),
        '</g>',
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
    if name == "road_stop":
        return render_road_stop(stage, main_opts)
    if name == "workshop_crane":
        return render_workshop_crane(stage, main_opts)
    if name == "xmas_story":
        return render_xmas_story(stage, main_opts)
    if name == "gift_exchange":
        return render_gift_exchange(stage, main_opts)
    if name == "two_stores":
        return render_two_stores(stage, main_opts)
    if name == "cash_audit":
        return render_cash_audit(stage, main_opts)
    if name == "quote_race":
        return render_quote_race(stage, main_opts)
    if name == "pet_grooming":
        return render_pet_grooming(stage, main_opts)
    if name == "supplier_bidding":
        return render_supplier_bidding(stage, main_opts)
    if name == "ledger_chase":
        return render_ledger_chase(stage, main_opts)
    if name == "xmas_dinner":
        return render_xmas_dinner(stage, main_opts)
    if name == "beach_trip":
        return render_beach_trip(stage, main_opts)
    if name == "modern_shop":
        return render_modern_shop(stage, main_opts)
    return ""

