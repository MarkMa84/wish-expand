#!/usr/bin/env python3
"""wish-expand 偏好/状态单文件 JSONL 读写（需求 R6，requirement_final v4）。

文件：~/.wish-expand/preferences.jsonl（单用户单文件，UTF-8 无 BOM，LF）。
行格式：每行一个独立 JSON 对象；type="state" 状态行（1 条，置首）；type="pref" 偏好行（N 条）。
硬上限：MAX_PREFS=50 条、MAX_FILE_BYTES=16384 字节、候选 ≤5 条/30 天、rule/evidence ≤120 字。
容错：坏行跳过、缺字段补默认、BOM/CRLF 可读、原子写、写失败不崩溃。
只用 Python 标准库。
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import tempfile

SCHEMA_VERSION = 1
MAX_PREFS = 50
MAX_FILE_BYTES = 16384
MAX_CANDIDATES = 5
CANDIDATE_TTL_DAYS = 30
RULE_MAX = 120
EVIDENCE_MAX = 120
MAX_LINE_BYTES = 4096
HINT_THRESHOLD = 5  # 固定 5 次，硬编码，不设配置项
INTERACTIVE_EXTRACT_MIN = 5  # 第二层偏好整理窗：5–10 轮
INTERACTIVE_EXTRACT_MAX = 10

MODES = ("auto", "interactive")
SCOPES = ("3d_html", "image", "code", "model_test", "all")
CATEGORIES = ("style", "detail_level", "language", "structure", "constraint", "other")
SOURCES = ("explicit_remember", "repeated_correction", "manual")
SOURCE_STRENGTH = {"explicit_remember": 3, "repeated_correction": 2, "manual": 1}

DEFAULT_REL = os.path.join("~", ".wish-expand", "preferences.jsonl")


def now_iso():
    # 毫秒精度：保证同秒内连续写入也有严格先后，淘汰"最旧优先/最新保留"确定性成立
    return datetime.datetime.now().astimezone().isoformat(timespec="milliseconds")


def default_path():
    return os.environ.get("WISH_EXPAND_PREFS") or os.path.expanduser(DEFAULT_REL)


def norm_rule(rule):
    """规范化规则文本：去首尾空白、合并连续空白、英文不区分大小写（仅用于比较）。"""
    return re.sub(r"\s+", " ", str(rule).strip()).lower()


def _parse_ts(value):
    if not isinstance(value, str) or not value:
        return None
    try:
        return datetime.datetime.fromisoformat(value)
    except ValueError:
        return None


def make_id(category, scope, rule):
    digest = hashlib.sha1(("%s|%s|%s" % (category, scope, norm_rule(rule))).encode("utf-8"))
    return "p_" + digest.hexdigest()[:8]


def default_state():
    return {
        "type": "state",
        "schema": SCHEMA_VERSION,
        "mode": "auto",
        "layer1_count": 0,
        "hint_shown": False,
        "interactive_rounds": 0,
        "extract_count": 0,
        "last_extract_at": "",
        "candidates": [],
        "updated_at": now_iso(),
    }


def _sanitize_candidate(raw, fallback_ts):
    if not isinstance(raw, dict):
        return None
    category = raw.get("category") if raw.get("category") in CATEGORIES else "other"
    scope = raw.get("scope") if raw.get("scope") in SCOPES else "all"
    rule = raw.get("rule")
    if not isinstance(rule, str) or not rule.strip():
        return None
    rule = rule.strip()[:RULE_MAX]
    count = raw.get("count")
    count = count if isinstance(count, int) and not isinstance(count, bool) and count > 0 else 1
    evidence = raw.get("evidence")
    evidence = evidence.strip()[:EVIDENCE_MAX] if isinstance(evidence, str) else ""
    ts = _parse_ts(raw.get("last_seen_at")) or fallback_ts
    return {
        "category": category,
        "rule": rule,
        "scope": scope,
        "count": count,
        "evidence": evidence,
        "last_seen_at": ts.isoformat() if isinstance(ts, datetime.datetime) else now_iso(),
    }


def _candidate_alive(candidate, now=None):
    now = now or datetime.datetime.now().astimezone()
    ts = _parse_ts(candidate.get("last_seen_at"))
    if ts is None:
        return True
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=now.tzinfo)
    return (now - ts).days < CANDIDATE_TTL_DAYS


def load(path=None):
    """读取并规范化。返回 {"state":..., "prefs":[...], "broken_lines":int}。任何损坏都降级不崩溃。"""
    path = path or default_path()
    state, prefs = default_state(), []
    broken = 0
    fallback_ts = datetime.datetime.now().astimezone()
    try:
        if os.path.exists(path):
            fallback_ts = datetime.datetime.fromtimestamp(
                os.path.getmtime(path), datetime.timezone.utc).astimezone()
            with open(path, "rb") as fh:
                raw = fh.read()
            text = raw.decode("utf-8", errors="replace").lstrip("\ufeff")
            last_state = None
            for line in text.splitlines():
                if not line.strip():
                    continue
                if len(line.encode("utf-8")) > MAX_LINE_BYTES:
                    broken += 1
                    continue
                try:
                    obj = json.loads(line)
                except (ValueError, TypeError):
                    broken += 1
                    continue
                if not isinstance(obj, dict) or obj.get("type") not in ("state", "pref"):
                    broken += 1
                    continue
                if obj["type"] == "state":
                    last_state = obj
                else:
                    pref = _sanitize_pref(obj, fallback_ts)
                    if pref is None:
                        broken += 1
                    else:
                        prefs.append(pref)
            if last_state is not None:
                state = _sanitize_state(last_state)
    except OSError:
        broken += 1  # 文件不可读：按空状态降级
    state["candidates"] = _sanitize_candidates(state.get("candidates"), fallback_ts)
    return {"state": state, "prefs": prefs, "broken_lines": broken}


def _sanitize_state(raw):
    state = default_state()
    mode = raw.get("mode")
    state["mode"] = mode if mode in MODES else "auto"
    count = raw.get("layer1_count")
    state["layer1_count"] = count if isinstance(count, int) and not isinstance(count, bool) and count >= 0 else 0
    shown = raw.get("hint_shown")
    state["hint_shown"] = shown if isinstance(shown, bool) else False
    rounds = raw.get("interactive_rounds")
    state["interactive_rounds"] = rounds if isinstance(rounds, int) and not isinstance(rounds, bool) and rounds >= 0 else 0
    extracts = raw.get("extract_count")
    state["extract_count"] = extracts if isinstance(extracts, int) and not isinstance(extracts, bool) and extracts >= 0 else 0
    last = raw.get("last_extract_at")
    state["last_extract_at"] = last if isinstance(last, str) else ""
    state["candidates"] = raw.get("candidates") if isinstance(raw.get("candidates"), list) else []
    ts = _parse_ts(raw.get("updated_at"))
    state["updated_at"] = ts.isoformat() if ts else now_iso()
    return state


def _sanitize_pref(raw, fallback_ts):
    """最低可用条件：非空 rule（≤120，超长截断）＋合法 scope；不满足返回 None（跳过）。"""
    rule = raw.get("rule")
    if not isinstance(rule, str) or not rule.strip():
        return None
    rule = rule.strip()[:RULE_MAX]
    scope = raw.get("scope")
    if scope not in SCOPES:
        return None
    category = raw.get("category") if raw.get("category") in CATEGORIES else "other"
    source = raw.get("source") if raw.get("source") in SOURCES else "manual"
    evidence = raw.get("evidence")
    evidence = evidence.strip()[:EVIDENCE_MAX] if isinstance(evidence, str) and evidence.strip() else ""
    pid = raw.get("id")
    if not isinstance(pid, str) or not pid.strip():
        pid = make_id(category, scope, rule)
    created = _parse_ts(raw.get("created_at")) or fallback_ts
    updated = _parse_ts(raw.get("updated_at")) or fallback_ts
    return {
        "type": "pref",
        "id": pid.strip(),
        "category": category,
        "rule": rule,
        "scope": scope,
        "source": source,
        "evidence": evidence,
        "created_at": created.isoformat(),
        "updated_at": updated.isoformat(),
    }


def _sanitize_candidates(candidates, fallback_ts):
    if not isinstance(candidates, list):
        return []
    alive = []
    for raw in candidates:
        candidate = _sanitize_candidate(raw, fallback_ts)
        if candidate and _candidate_alive(candidate):
            alive.append(candidate)
    alive.sort(key=lambda c: c.get("last_seen_at") or "", reverse=True)
    return alive[:MAX_CANDIDATES]


def _dedup_key(pref):
    return (pref["category"], pref["scope"], norm_rule(pref["rule"]))


def _merge_pref(old, new):
    """重复偏好合并：沿用 old 的 id/created_at，rule 取 new，来源取更强，evidence/updated_at 更新。"""
    merged = dict(old)
    merged["rule"] = new["rule"]
    if SOURCE_STRENGTH.get(new["source"], 1) > SOURCE_STRENGTH.get(old["source"], 1):
        merged["source"] = new["source"]
    if new.get("evidence"):
        merged["evidence"] = new["evidence"]
    merged["updated_at"] = new["updated_at"]
    return merged


def _serialize(state, prefs):
    lines = [json.dumps(state, ensure_ascii=False, separators=(",", ":"))]
    for pref in prefs:
        lines.append(json.dumps(pref, ensure_ascii=False, separators=(",", ":")))
    return ("\n".join(lines) + "\n").encode("utf-8")


def _evict(state, prefs, data):
    """超限淘汰：按 updated_at 最旧优先（并列按 id 字典序）逐条淘汰，直到条数与字节达标。"""
    while prefs and (len(prefs) > MAX_PREFS or len(data) > MAX_FILE_BYTES):
        prefs.sort(key=lambda p: (p.get("updated_at") or "", p.get("id") or ""))
        prefs.pop(0)
        data = _serialize(state, prefs)
    if len(data) > MAX_FILE_BYTES:
        # 极端情况：先清候选、截短 evidence，状态行不丢
        state["candidates"] = []
        for pref in prefs:
            pref["evidence"] = pref["evidence"][:40]
        data = _serialize(state, prefs)
    return prefs, data


def save(state, prefs, path=None):
    """规范化写回：1 条状态行 + N 条偏好行；去重合并→冲突不管（调用方处理）→淘汰→原子替换。"""
    path = path or default_path()
    state = _sanitize_state(state)
    state["updated_at"] = now_iso()
    state["candidates"] = _sanitize_candidates(state.get("candidates"), None)
    # 去重合并（同 category+scope+规范化 rule）
    merged, index = [], {}
    for pref in sorted(prefs, key=lambda p: p.get("updated_at") or ""):
        key = _dedup_key(pref)
        if key in index:
            merged[index[key]] = _merge_pref(merged[index[key]], pref)
        else:
            index[key] = len(merged)
            merged.append(dict(pref))
    prefs, data = _evict(state, merged, _serialize(state, merged))
    directory = os.path.dirname(path) or "."
    try:
        os.makedirs(directory, mode=0o700, exist_ok=True)
        try:
            os.chmod(directory, 0o700)
        except OSError:
            pass
        fd, tmp = tempfile.mkstemp(prefix=".prefs-", dir=directory)
        try:
            with os.fdopen(fd, "wb") as fh:
                fh.write(data)
            os.replace(tmp, path)
        finally:
            if os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except OSError:
                    pass
    except OSError as exc:
        # 原子替换失败 → 降级直接写；再失败 → 不崩溃，交调用方提示
        try:
            with open(path, "wb") as fh:
                fh.write(data)
        except OSError:
            return {"ok": False, "error": str(exc)}
    return {"ok": True, "prefs": len(prefs), "bytes": len(data)}


# ---------------------------------------------------------------- 业务子命令

def cmd_load(args):
    data = load(args.path)
    state = data["state"]
    print(json.dumps({
        "mode": state["mode"],
        "layer1_count": state["layer1_count"],
        "hint_shown": state["hint_shown"],
        "interactive_rounds": state["interactive_rounds"],
        "extract_count": state["extract_count"],
        "last_extract_at": state["last_extract_at"],
        "prefs": data["prefs"],
        "candidates": state["candidates"],
        "broken_lines": data["broken_lines"],
    }, ensure_ascii=False, indent=2))


def cmd_session_start(args):
    """新会话第一次使用：强制回到第一层（mode=auto）。"""
    data = load(args.path)
    state = data["state"]
    state["mode"] = "auto"
    result = save(state, data["prefs"], args.path)
    if not result.get("ok"):
        print(json.dumps({"ok": False, "mode": "auto", "notice": "状态写入失败，本轮按第一层继续"}, ensure_ascii=False))
        return 0
    print(json.dumps({"ok": True, "mode": "auto"}, ensure_ascii=False))
    return 0


def cmd_set_mode(args):
    data = load(args.path)
    state = data["state"]
    state["mode"] = args.mode
    result = save(state, data["prefs"], args.path)
    payload = {"ok": bool(result.get("ok")), "mode": args.mode}
    if not result.get("ok"):
        payload["notice"] = "状态写入失败，本轮按内存态继续"
    print(json.dumps(payload, ensure_ascii=False))
    return 0


def cmd_success(args):
    """第一层成功交付：layer1_count+1；满 5 次且未提示过 → hint_needed=true 并置 hint_shown。"""
    data = load(args.path)
    state = data["state"]
    state["layer1_count"] += 1
    hint_needed = False
    if not state["hint_shown"] and state["layer1_count"] >= HINT_THRESHOLD:
        hint_needed = True
        state["hint_shown"] = True
    result = save(state, data["prefs"], args.path)
    payload = {
        "ok": bool(result.get("ok")),
        "layer1_count": state["layer1_count"],
        "hint_shown": state["hint_shown"],
        "hint_needed": hint_needed,
    }
    if not result.get("ok"):
        payload["notice"] = "状态写入失败，计数本轮未落盘"
    print(json.dumps(payload, ensure_ascii=False))
    return 0



def cmd_interactive_round(args):
    """第二层每完成一轮互动调用：累计轮次，5–10 轮窗口到达时提示整理偏好。"""
    data = load(args.path)
    state = data["state"]
    state["interactive_rounds"] += 1
    rounds = state["interactive_rounds"]
    due = rounds >= INTERACTIVE_EXTRACT_MIN
    urgent = rounds >= INTERACTIVE_EXTRACT_MAX
    result = save(state, data["prefs"], args.path)
    payload = {
        "ok": bool(result.get("ok")),
        "interactive_rounds": rounds,
        "extract_due": due,
        "extract_urgent": urgent,
        "window": [INTERACTIVE_EXTRACT_MIN, INTERACTIVE_EXTRACT_MAX],
    }
    if not result.get("ok"):
        payload["notice"] = "状态写入失败，本轮轮次未落盘"
    print(json.dumps(payload, ensure_ascii=False))
    return 0


def cmd_extract_done(args):
    """完成一次第二层偏好整理：清空窗口计数，记录整理次数/时间。"""
    data = load(args.path)
    state = data["state"]
    rounds = state["interactive_rounds"]
    state["interactive_rounds"] = 0
    state["extract_count"] += 1
    state["last_extract_at"] = now_iso()
    result = save(state, data["prefs"], args.path)
    print(json.dumps({
        "ok": bool(result.get("ok")),
        "rounds_reset": rounds,
        "extract_count": state["extract_count"],
        "last_extract_at": state["last_extract_at"],
    }, ensure_ascii=False))
    return 0

def cmd_hint(args):
    """吐槽/主动开层触发：未提示过 → hint_needed=true 并置 hint_shown。"""
    data = load(args.path)
    state = data["state"]
    hint_needed = not state["hint_shown"]
    if hint_needed:
        state["hint_shown"] = True
    result = save(state, data["prefs"], args.path)
    print(json.dumps({
        "ok": bool(result.get("ok")),
        "trigger": args.trigger,
        "hint_needed": hint_needed,
        "hint_shown": state["hint_shown"],
    }, ensure_ascii=False))
    return 0


def _add_pref(args, source, replace_scope=False, replace_id=None):
    data = load(args.path)
    state = data["state"]
    prefs = data["prefs"]
    rule = args.rule.strip()[:RULE_MAX]
    evidence = (args.evidence or "").strip()[:EVIDENCE_MAX]
    new = {
        "type": "pref",
        "id": args.id or make_id(args.category, args.scope, rule),
        "category": args.category,
        "rule": rule,
        "scope": args.scope,
        "source": source,
        "evidence": evidence,
        "created_at": now_iso(),
        "updated_at": now_iso(),
    }
    replaced = []
    if replace_id:
        replaced = [p for p in prefs if p["id"] == replace_id]
        prefs = [p for p in prefs if p["id"] != replace_id]
    elif replace_scope:
        replaced = [p for p in prefs if p["category"] == args.category and p["scope"] == args.scope]
        prefs = [p for p in prefs if not (p["category"] == args.category and p["scope"] == args.scope)]
    merged_with = None
    key = _dedup_key(new)
    for existing in prefs:
        if _dedup_key(existing) == key:
            merged_with = existing["id"]
            new["id"] = existing["id"]
            new["created_at"] = existing["created_at"]
            if SOURCE_STRENGTH.get(existing["source"], 1) >= SOURCE_STRENGTH.get(new["source"], 1):
                new["source"] = existing["source"]
            if not new["evidence"] and existing.get("evidence"):
                new["evidence"] = existing["evidence"]
            prefs = [p for p in prefs if p["id"] != existing["id"]]
            break
    prefs.append(new)
    result = save(state, prefs, args.path)
    print(json.dumps({
        "ok": bool(result.get("ok")),
        "pref": new,
        "merged_with": merged_with,
        "replaced": [p["id"] for p in replaced],
        "prefs_total": result.get("prefs"),
        "bytes": result.get("bytes"),
    }, ensure_ascii=False))
    return 0


def cmd_add_pref(args):
    return _add_pref(args, args.source)


def cmd_replace_pref(args):
    """冲突更新：新说法推翻旧偏好（--replace-id 指定，或 --same-scope 替换同 category+scope 旧条目）。"""
    return _add_pref(args, args.source, replace_scope=args.same_scope, replace_id=args.replace_id)


def cmd_correct(args):
    """反复纠正计数：第 1 次进候选 count=1；累计 ≥2 升级为长期偏好（repeated_correction）并移除候选。"""
    data = load(args.path)
    state = data["state"]
    prefs = data["prefs"]
    candidates = state["candidates"]
    rule = args.rule.strip()[:RULE_MAX]
    key = (args.category, args.scope, norm_rule(rule))
    hit = None
    for candidate in candidates:
        if (candidate["category"], candidate["scope"], norm_rule(candidate["rule"])) == key:
            hit = candidate
            break
    promoted = None
    if hit is None:
        hit = {"category": args.category, "rule": rule, "scope": args.scope, "count": 0,
               "evidence": (args.evidence or "").strip()[:EVIDENCE_MAX],
               "last_seen_at": now_iso()}
        candidates.append(hit)
    elif args.evidence:
        hit["evidence"] = args.evidence.strip()[:EVIDENCE_MAX]
    hit["count"] += 1
    hit["last_seen_at"] = now_iso()
    if hit["count"] >= 2:
        promoted = {
            "type": "pref",
            "id": make_id(args.category, args.scope, rule),
            "category": args.category,
            "rule": rule,
            "scope": args.scope,
            "source": "repeated_correction",
            "evidence": (args.evidence or "用户反复纠正成同一偏好").strip()[:EVIDENCE_MAX],
            "created_at": now_iso(),
            "updated_at": now_iso(),
        }
        prefs.append(promoted)
        candidates = [c for c in candidates if c is not hit]
        state["candidates"] = candidates
    else:
        state["candidates"] = candidates
    result = save(state, prefs, args.path)
    print(json.dumps({
        "ok": bool(result.get("ok")),
        "count": hit["count"],
        "promoted": promoted,
        "candidates": state["candidates"],
    }, ensure_ascii=False))
    return 0


def cmd_forget(args):
    """忘掉某个偏好/候选：删 pref 行或对应候选。"""
    data = load(args.path)
    state = data["state"]
    prefs = data["prefs"]
    kept = [p for p in prefs if p["id"] != args.id]
    removed_pref = len(kept) != len(prefs)
    candidates = [c for c in state["candidates"]
                  if make_id(c["category"], c["scope"], c["rule"]) != args.id
                  and norm_rule(c["rule"]) != norm_rule(args.id)]
    state["candidates"] = candidates
    result = save(state, kept, args.path)
    print(json.dumps({"ok": bool(result.get("ok")), "removed_pref": removed_pref,
                      "id": args.id}, ensure_ascii=False))
    return 0


def cmd_view(args):
    """查看偏好：人话列出，不写文件。"""
    data = load(args.path)
    if not data["prefs"]:
        print("暂无偏好。第二层互动中留下稳定偏好后，这里会列出来。")
        return 0
    print("当前偏好（%d 条）：" % len(data["prefs"]))
    for pref in sorted(data["prefs"], key=lambda p: p.get("updated_at") or ""):
        print("- [%s] %s（范围：%s，来源：%s，%s）%s" % (
            pref["category"], pref["rule"], pref["scope"], pref["source"],
            (pref.get("updated_at") or "")[:10], "｜依据：" + pref["evidence"] if pref.get("evidence") else ""))
    return 0


def cmd_clear_prefs(args):
    """清空偏好：删全部 pref 行与 candidates，保留 layer1_count/hint_shown。"""
    data = load(args.path)
    state = data["state"]
    state["candidates"] = []
    result = save(state, [], args.path)
    print(json.dumps({
        "ok": bool(result.get("ok")),
        "cleared": True,
        "layer1_count_kept": state["layer1_count"],
        "hint_shown_kept": state["hint_shown"],
    }, ensure_ascii=False))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="wish-expand 偏好/状态 JSONL 读写")
    parser.add_argument("--path", default=None, help="状态文件路径（默认 ~/.wish-expand/preferences.jsonl，可用 WISH_EXPAND_PREFS 覆盖）")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("load", help="读取并输出规范化状态与偏好")
    sub.add_parser("session-start", help="兼容旧接口：强制 mode=auto；当前流程不依赖")

    p = sub.add_parser("set-mode", help="兼容旧接口：切换 mode；当前流程以对话上下文为准")
    p.add_argument("--mode", required=True, choices=MODES)

    sub.add_parser("success", help="第一层成功交付：计数+1，满5次提示")
    sub.add_parser("interactive-round", help="兼容旧接口：累计互动轮次；当前流程不依赖")
    sub.add_parser("extract-done", help="兼容旧接口：清窗口计数；当前流程不依赖")
    p = sub.add_parser("hint", help="吐槽/主动开层触发的开关提示判定")
    p.add_argument("--trigger", required=True, choices=("complaint", "interactive"))

    def pref_args(p, with_source=True):
        p.add_argument("--category", required=True, choices=CATEGORIES)
        p.add_argument("--scope", required=True, choices=SCOPES)
        p.add_argument("--rule", required=True)
        p.add_argument("--evidence", default="")
        p.add_argument("--id", default=None)
        if with_source:
            p.add_argument("--source", default="manual", choices=SOURCES)

    p = sub.add_parser("add-pref", help="写入/更新稳定偏好")
    pref_args(p)

    p = sub.add_parser("replace-pref", help="冲突更新：新说法推翻旧偏好")
    pref_args(p)
    p.add_argument("--replace-id", default=None, help="被推翻的旧偏好 id")
    p.add_argument("--same-scope", action="store_true", help="替换同 category+scope 的旧条目")

    p = sub.add_parser("correct", help="反复纠正计数（≥2 升级长期偏好）")
    p.add_argument("--category", required=True, choices=CATEGORIES)
    p.add_argument("--scope", required=True, choices=SCOPES)
    p.add_argument("--rule", required=True)
    p.add_argument("--evidence", default="")

    p = sub.add_parser("forget", help="忘掉某个偏好/候选")
    p.add_argument("--id", required=True)

    sub.add_parser("view", help="人话查看偏好（不写文件）")
    sub.add_parser("clear-prefs", help="清空偏好与候选，保留计数与提示标记")

    args = parser.parse_args(argv)
    handlers = {
        "load": cmd_load,
        "session-start": cmd_session_start,
        "set-mode": cmd_set_mode,
        "success": cmd_success,
        "interactive-round": cmd_interactive_round,
        "extract-done": cmd_extract_done,
        "hint": cmd_hint,
        "add-pref": cmd_add_pref,
        "replace-pref": cmd_replace_pref,
        "correct": cmd_correct,
        "forget": cmd_forget,
        "view": cmd_view,
        "clear-prefs": cmd_clear_prefs,
    }
    try:
        return handlers[args.command](args)
    except OSError as exc:
        # 读写失败不崩溃：一条简短提示，本轮按无状态继续
        print(json.dumps({"ok": False, "notice": "偏好文件读写失败，本轮按无状态/纯业界均值继续：%s" % exc},
                         ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
