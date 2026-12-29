"""ApexVideoEngine - guion canonico <-> Whisper, subtitulos, y compilacion spec -> timeline (tomas, prefabs, camara, cards, sfx)."""
import re, math, copy, difflib, unicodedata
from . import prefabs as pf

CARD_STYLES = ("dark_gold", "red_alert", "red_dark", "amber_dark", "red_solid", "green_neon", "green_check",
               "neon_solid", "dark_white", "ok_solid", "purple", "follow_off")
STICKY = ("mood", "wall", "desk_left", "desk_right_count", "badge", "wall_state", "advisor_in", "advisor_tab",
          "phone", "cost_tag", "main_face")
SHOTS = ("wide", "medium", "closeup_main", "closeup_advisor", "closeup_prop", "dutch_tense", "hero_ui")
CAM_MOVES = ("auto", "static", "push_in", "pull_out", "whip_pan", "shake", "cut")
ANIMS = ("auto", "idle", "walk_side", "head_hold", "shock_jump", "point_up", "check_phone", "carry_box", "present_open", "shrug", "dance_wave", "typing_panic")


def norm(s):
    s = unicodedata.normalize("NFKD", str(s).lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s)


def tokenize(sentences):
    toks = []
    for si, sent in enumerate(sentences):
        for raw in sent.split():
            n = norm(raw)
            if n:
                toks.append({"w": raw, "n": n, "sent": si})
    return toks


def _merge_dotted(words):
    out = []
    for w in words:
        if out and w["w"].startswith(".") and len(w["w"]) > 1:
            out[-1]["w"] += w["w"]; out[-1]["e"] = w["e"]
        else:
            out.append(dict(w))
    return out


def align(tokens, words, dur):
    """Rellena s/e en cada token canonico. Devuelve (matched, interpolated)."""
    wh = [w for w in _merge_dotted(words) if norm(w["w"])]
    a = [t["n"] for t in tokens]
    b = [norm(w["w"]) for w in wh]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    matched = interp = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                tokens[i1 + k]["s"] = wh[j1 + k]["s"]; tokens[i1 + k]["e"] = wh[j1 + k]["e"]; matched += 1
        elif tag in ("replace", "delete"):
            if j2 > j1:
                s, e = wh[j1]["s"], wh[j2 - 1]["e"]
            else:
                s = wh[j1 - 1]["e"] if j1 > 0 else 0.0
                e = wh[j1]["s"] if j1 < len(wh) else dur
            e = max(e, s + 0.12 * (i2 - i1))
            total = sum(len(a[k]) + 1 for k in range(i1, i2)); cur = s
            for k in range(i1, i2):
                span = (e - s) * (len(a[k]) + 1) / total
                tokens[k]["s"] = round(cur, 3); tokens[k]["e"] = round(cur + span, 3); cur += span; interp += 1
    prev = 0.0
    for t in tokens:
        t["s"] = max(t.get("s", prev), prev); t["e"] = max(t.get("e", t["s"] + 0.04), t["s"] + 0.04); prev = t["s"]
    return matched, interp


def subtitle_chunks(tokens):
    chunks, cur = [], []
    for i, t in enumerate(tokens):
        cur.append({"w": t["w"], "s": t["s"], "e": t["e"]})
        nxt = tokens[i + 1] if i + 1 < len(tokens) else None
        gap = (nxt["s"] - t["e"]) if nxt else 99.0
        if len(cur) >= 3 or t["w"].endswith((".", ",", "?", "!")) or gap > 0.25 or len(t["w"]) > 14 or nxt is None:
            chunks.append({"start": cur[0]["s"], "end": round(cur[-1]["e"] + min(0.18, max(0.04, gap * 0.5)), 3), "words": cur})
            cur = []
    return chunks


def _layout_cards(items, top, bottom=544, gap=14):
    n = len(items)
    if not n:
        return
    h = int(min(104, (bottom - top - gap * (n - 1)) // n))
    font = min(36, int(h * 0.36))
    for i, it in enumerate(items):
        f = font
        est = len(it["text"]) * 0.6 * f
        if est > 850:
            f = max(18, int(850 / (len(it["text"]) * 0.6)))
        it.update({"left": 85, "w": 910, "top": top + i * (h + gap), "h": h, "font": f})


_BANNED_HOOK0 = ("apex balance", "apexbalance", "apexcorp", "plan pro", "demo", "gratis", "sistema")
_BANNED_FILLER1 = ("quedate", "mira hasta el final")


def _check_playbook(spec, tokens, tomas, cards, switches, sfx, dur, silent):
    warns = []
    sents = spec.get("canonical_script", [])
    if sents:
        s0_words = [t for t in tokens if t["sent"] == 0]
        if len(s0_words) > 12:
            warns.append(f"[PLAYBOOK] sentence[0] tiene {len(s0_words)} palabras (max 12 para evitar caida en 3-4s)")
        s0_low = unicodedata.normalize("NFKD", sents[0].lower())
        s0_low = "".join(c for c in s0_low if not unicodedata.combining(c))
        for kw in _BANNED_HOOK0:
            if kw in s0_low:
                warns.append(f"[PLAYBOOK] sentence[0] menciona '{kw}' en 0-2.5s")
    if len(sents) > 1:
        s1_low = unicodedata.normalize("NFKD", sents[1].lower())
        s1_low = "".join(c for c in s1_low if not unicodedata.combining(c))
        for kw in _BANNED_FILLER1:
            if kw in s1_low:
                warns.append(f"[PLAYBOOK] sentence[1] contiene muletilla '{kw}'")
    if not silent:
        if dur > 33.5:
            warns.append(f"[PLAYBOOK] dur={dur:.1f}s > 32s objetivo")
        if len(tokens) > 85:
            warns.append(f"[PLAYBOOK] {len(tokens)} palabras > 82 objetivo")
    if tomas:
        t0_tm = tomas[0]
        if t0_tm["mood"] != "tense":
            warns.append(f"[PLAYBOOK] tomas[0].mood='{t0_tm['mood']}' (se recomienda 'tense')")
        c0 = [c["t"] for c in cards if c["id"].startswith("c0_")]
        if not c0 or min(c0) > 0.9:
            warns.append("[PLAYBOOK] tomas[0] sin card temprana (<= 0.9s)")
        if not any(e["t"] <= 1.15 and e["type"] != "pop" for e in sfx):
            warns.append("[PLAYBOOK] tomas[0] sin SFX de impacto temprano (<= 1.1s)")
    if len(tomas) > 1:
        t1_tm = tomas[1]
        if not silent and t1_tm["t0"] > 3.2:
            warns.append(f"[PLAYBOOK] tomas[1] inicia a {t1_tm['t0']:.2f}s (> 3.2s)")
        if t1_tm["prefab"] == tomas[0]["prefab"] and t1_tm["shot"] == tomas[0]["shot"] and t1_tm["cam_move"] != "cut":
            warns.append("[PLAYBOOK] tomas[1] repite prefab y shot de tomas[0] (cambia encuadre antes de 4s)")
    for idx, tm in enumerate(tomas):
        if not silent and idx < len(tomas) - 1 and (tm["t1"] - tm["t0"]) > 4.6:
            has_mid = any(tm["t0"] + 1.0 <= it["t"] <= tm["t1"] - 0.8 for it in cards if it["id"].startswith(f"c{idx}_"))
            has_sw = any(tm["t0"] + 1.0 <= s["t_on"] <= tm["t1"] - 0.8 for s in switches if s["id"].startswith(f"s{idx}_"))
            if not has_mid and not has_sw:
                warns.append(f"[PLAYBOOK] toma[{idx}] dura {tm['t1'] - tm['t0']:.1f}s (> 4.5s) sin card/switch intermedio")
    return warns


def compile_timeline(spec, tokens, dur):
    W = []  # warnings
    sentences = spec["canonical_script"]
    ns = len(sentences)
    sent_s = [None] * ns; sent_e = [None] * ns
    for t in tokens:
        si = t["sent"]
        if sent_s[si] is None:
            sent_s[si] = t["s"]
        sent_e[si] = t["e"]
    for i in range(ns):
        if sent_s[i] is None:
            sent_s[i] = sent_e[i - 1] if i else 0.0; sent_e[i] = sent_s[i]

    def find_word(word, si=None, after=0.0):
        wn = norm(word)
        for t in tokens:
            if si is not None and t["sent"] != si:
                continue
            if t["s"] >= after - 0.05 and (t["n"] == wn or (len(wn) > 3 and wn in t["n"])):
                return t["s"]
        return None

    def find_phrase(phrase):
        pn = [norm(x) for x in phrase.split() if norm(x)]
        for i in range(len(tokens) - len(pn) + 1):
            if all(tokens[i + k]["n"] == pn[k] for k in range(len(pn))):
                return tokens[i]["s"]
        return None

    cta = spec.get("cta", {})
    tomas_spec = spec["tomas"]
    last = ns - 1
    start_word = cta.get("start_word") or next((t.get("end_card_phrase") for t in tomas_spec if t.get("end_card_phrase")), None) or "comenta"
    cta_start = find_word(start_word, last)
    if cta_start is None:
        cta_start = sent_s[last] + 0.5 * (sent_e[last] - sent_s[last]); W.append(f"CTA start_word '{start_word}' no hallada; usando mitad de la ultima frase")
    cta_start = min(cta_start, dur - 1.2)

    stage = spec.get("stage", {})
    init_boxes = int((stage.get("desk_right") or {}).get("initial", 1)) if isinstance(stage.get("desk_right"), dict) else 1
    sticky = dict(mood="clean", wall="warm", desk_left=[], desk_right_count=init_boxes, badge=None, wall_state={},
                  advisor_in=False, advisor_tab="APEX BALANCE ✓", phone=None, cost_tag="", main_face="shock")
    cur_prefab = stage.get("prefab", "counter")
    if cur_prefab not in pf.PREFABS:
        W.append(f"stage.prefab='{cur_prefab}' desconocido -> counter"); cur_prefab = "counter"
    timer = None
    tomas = []
    for i, ts in enumerate(tomas_spec):
        if i == 0:
            t0 = 0.0
        elif "match_phrase" in ts:
            t0 = find_phrase(ts["match_phrase"])
            if t0 is None:
                raise ValueError(f"toma[{i}] match_phrase no encontrada: {ts['match_phrase']}")
        elif "at_sentence" in ts:
            t0 = sent_s[int(ts["at_sentence"])] + float(ts.get("offset", 0))
        elif "t_start" in ts:
            t0 = float(ts["t_start"])
        else:
            raise ValueError(f"toma[{i}] necesita at_sentence | match_phrase | t_start")
        if tomas:
            t0 = max(t0, tomas[-1]["t0"] + 0.3)
        if t0 >= cta_start - 0.2:
            W.append(f"toma[{i}] empieza >= inicio End Card ({t0:.2f}s); descartada"); continue
        for k in STICKY:
            if k in ts:
                sticky[k] = ts[k]
        if "timer" in ts:
            tm = ts["timer"]
            timer = {"t0": t0 + float(tm.get("delay", 0)), "over": float(tm.get("over", 1.5)), "to": float(tm.get("to", 3.0))}
        cur_prefab, pwarns = pf.resolve_prefab(ts, cur_prefab, stage.get("prefab", "counter"))
        W.extend(f"toma[{i}] {w}" for w in pwarns)
        snap = copy.deepcopy(sticky)
        mood = snap["mood"]
        mf = snap["main_face"]
        faces = [[t0, mf]] if isinstance(mf, str) else [[t0 + float(o), f] for o, f in mf]
        shot = ts.get("shot")
        if shot and shot not in SHOTS:
            W.append(f"toma[{i}] shot '{shot}' desconocido -> wide"); shot = "wide"
        cam_move = ts.get("cam_move", "auto")
        if cam_move not in CAM_MOVES:
            W.append(f"toma[{i}] cam_move '{cam_move}' desconocido -> auto"); cam_move = "auto"
        raw_anim = ts.get("anim", ts.get("pose", "auto"))
        if isinstance(raw_anim, str):
            if raw_anim not in ANIMS:
                W.append(f"toma[{i}] anim '{raw_anim}' desconocida -> auto"); raw_anim = "auto"
            anims = [[t0, raw_anim]]
        else:
            anims = []
            for o, an in raw_anim:
                if an not in ANIMS:
                    W.append(f"toma[{i}] anim '{an}' desconocida -> idle"); an = "idle"
                anims.append([t0 + float(o), an])
        tomas.append({
            "i": i, "t0": t0, "t1": None, "mood": mood, "wall": snap["wall"], "red_pulse": bool(ts.get("red_pulse", False)),
            "faces": faces, "anims": anims, "talk_demo": bool(ts.get("talk_demo", False)),
            "advisor_in": bool(snap["advisor_in"]), "advisor_tab": snap["advisor_tab"],
            "desk_left": snap["desk_left"], "desk_tone": ts.get("desk_tone") or ("bad" if mood == "tense" else "ok"),
            "desk_right_count": int(snap["desk_right_count"]), "badge": snap["badge"], "wall_state": snap["wall_state"],
            "phone": snap["phone"], "cost_tag": snap["cost_tag"], "timer": copy.deepcopy(timer),
            "prefab": cur_prefab, "shot": shot, "cam_move": cam_move,
            "prefab_data": {k: ts[k] for k in ("chaos", "call", "ui", "split", "road", "workshop", "xmas", "gift", "stores", "audit", "quote", "pet", "bid", "ledger", "dinner", "beach", "shop") if k in ts},
            "cam": ts.get("cam") or ([1.06, 1.0] if not tomas else ([1.03, 1.09] if mood == "tense" else [1.0, 1.04])),
            "_spec": ts,
        })
    for j, tm in enumerate(tomas):
        tm["t1"] = tomas[j + 1]["t0"] if j + 1 < len(tomas) else cta_start

    cards, switches, sfx = [], [], []
    pops = [740, 820, 900, 960]
    advisor_enter = None
    for ti, tm in enumerate(tomas):
        ts = tm["_spec"]
        if tm["advisor_in"] and advisor_enter is None:
            advisor_enter = tm["t0"]
            sfx.append({"t": tm["t0"], "type": "whoosh"})
        items = []
        for ci, c in enumerate(ts.get("cards", [])):
            if "at_word" in c:
                tc = find_word(c["at_word"], ts.get("at_sentence"), tm["t0"])
                tc = tc if tc is not None else tm["t0"] + 0.25 + 1.4 * ci
            else:
                tc = tm["t0"] + float(c.get("delay", 0.25 + 1.4 * ci))
            st = c.get("style", "dark_white")
            if st not in CARD_STYLES:
                W.append(f"toma[{tm['i']}] estilo '{st}' desconocido -> dark_white"); st = "dark_white"
            items.append({"id": f"c{ti}_{ci}", "text": c["text"], "style": st, "t": tc, "t1": tm["t1"], "kind": "card"})
        if ts.get("follow_pill"):
            tf = tm["t0"] + float(ts.get("follow_at", 0.15))
            items.append({"id": f"c{ti}_f", "text": "🔔 + Seguir para más casos", "style": "follow_off", "t": tf, "t1": tm["t1"],
                          "kind": "follow", "flip": max(tf + 0.35, cta_start - 0.45)})
            sfx.append({"t": tf, "type": "pop", "pitch": 900}); sfx.append({"t": max(tf + 0.35, cta_start - 0.45), "type": "pop", "pitch": 960})
        sw_list = ts.get("switches", [])
        top = 268 + (math.ceil(len(sw_list) / 2) * 102 if sw_list else 0)
        _layout_cards(items, top)
        for it in items:
            if it["h"] < 44:
                W.append(f"toma[{tm['i']}] demasiadas tarjetas (h={it['h']})")
            cards.append(it)
            if it["kind"] == "card":
                sfx.append({"t": it["t"], "type": "pop", "pitch": pops[(len(cards) - 1) % 4]})
        for si, sw in enumerate(sw_list):
            t_on = tm["t0"] + float(sw.get("on_at", 1.0 + si))
            switches.append({"id": f"s{ti}_{si}", "label": sw["label"], "t_show": tm["t0"], "t_on": t_on, "t1": tm["t1"],
                             "left": 85 if si % 2 == 0 else 555, "top": 268 + (si // 2) * 102, "w": 440, "h": 88})
            sfx.append({"t": t_on, "type": "pop", "pitch": 760 + 80 * si})
        for e in ts.get("sfx", []):
            te = tm["t0"] + float(e.get("at", 0))
            if "at_word" in e:
                tw = find_word(e["at_word"], ts.get("at_sentence"), tm["t0"])
                te = tw if tw is not None else te
            sfx.append({"t": te, "type": e["type"], **{k: v for k, v in e.items() if k in ("step", "pitch")}})
    sfx.append({"t": cta_start, "type": "whoosh"})
    sfx.append({"t": cta_start + 0.3, "type": "pop", "pitch": 960})

    # segmentos de musica fusionados por mood (la End Card siempre 'uplift')
    segs = [[tm["t0"], tm["t1"], tm["mood"]] for tm in tomas]
    segs.append([cta_start, dur, "uplift"])
    merged = []
    for s in segs:
        if merged and merged[-1][2] == s[2]:
            merged[-1][1] = s[1]
        else:
            merged.append(list(s))

    # frames de verificacion geometrica: 1 por toma (cuando ya aparecieron todas las cards) + End Card
    geo = []
    for tm in tomas:
        ts_ = [c["t"] for c in cards if c["id"].startswith(f"c{tomas.index(tm)}_")]
        ts_ += [s["t_on"] for s in switches if s["id"].startswith(f"s{tomas.index(tm)}_")]
        tt = (max(ts_) + 0.45) if ts_ else tm["t0"] + 0.4
        tt = min(max(tt, tm["t0"] + 0.25), tm["t1"] - 0.04)
        geo.append((f"toma{tm['i']}", int(tt * 30)))
    typed_done = cta_start + 0.25 + len(cta.get("keyword", "")) * 0.09 + 0.6
    geo.append(("cta", int(min(typed_done, dur - 0.05) * 30)))

    W.extend(_check_playbook(spec, tokens, tomas, cards, switches, sfx, dur, silent=bool(dur <= 18.5 and len(tokens) > 55)))
    for tm in tomas:
        tm.pop("_spec")
    data = {
        "fps": 30, "total": dur, "cta_start": cta_start, "tomas": tomas, "cards": cards, "switches": switches,
        "advisor_enter": advisor_enter if advisor_enter is not None else 1e9,
        "subs": subtitle_chunks(tokens), "sent_start": sent_s,
    }
    return data, sfx, merged, geo, W
