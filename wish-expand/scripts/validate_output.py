#!/usr/bin/env python3
"""wish-expand 输出硬校验（需求 R10/R11/R19/R21，requirement_final v5）。

校验扩写结果 JSON 的形状与必填：原话、模式、工具类型、prompt、补项清单（来源可溯、
多数留痕格式）、applied_preferences、可选 notice；禁止出现执行类字段；
R19：prompt 只给一份确定稿，扫描「或/可选/均可/两套/二选一」式选择词；
R21：additions 的 majority 留痕须符合「前N多数 n/N」格式，内置模板项禁止带（防编造）。
只用标准库。

用法：
  python3 validate_output.py result.json     # exit 0 通过 / 1 不通过（逐条列错误）
  python3 validate_output.py --selftest      # 内置样例自检
"""
import json
import re
import sys

TOOL_TYPES = ("image", "code", "model_test")
MODES = ("auto", "interactive")
SOURCE_TYPES = ("search", "general_default", "builtin_template", "personal_pref")
ALLOWED_KEYS = {"original_wish", "mode", "tool_type", "prompt", "additions",
                "applied_preferences", "notice"}
# R11：输出结果里不含执行状态/结果/错误这类执行字段（skill 不执行）
FORBIDDEN_KEY_MARKERS = ("execution", "executor", "tool_call", "run_result",
                         "exec_status", "generation_result")
# R21：多数留痕格式「前N多数 n/N」（如「前5多数 4/5」）
MAJORITY_RE = re.compile(r"^前\d+多数 \d+/\d+$")
# R19：一份确定稿，prompt 里不得出现的选择词（「或许/或多或少」不误伤）
CHOICE_TOKENS = ("可选", "均可", "两套", "二选一")


def find_choice_words(text):
    """R19：扫描 prompt 里的选择词，返回命中列表（空 = 一份确定稿）。"""
    masked = text.replace("或多或少", "").replace("或许", "")
    hits = [token for token in CHOICE_TOKENS if token in masked]
    if "或" in masked:
        hits.append("或")
    return hits


def validate(result):
    """返回错误列表；空列表 = 通过。"""
    errors = []
    if not isinstance(result, dict):
        return ["结果必须是 JSON 对象"]

    for key in result:
        lowered = key.lower()
        if any(marker in lowered for marker in FORBIDDEN_KEY_MARKERS):
            errors.append("含执行类字段 %r：本 skill 只产 prompt，输出不得带执行状态/结果/错误" % key)
        if key not in ALLOWED_KEYS:
            errors.append("未知字段 %r（允许：%s）" % (key, sorted(ALLOWED_KEYS)))

    wish = result.get("original_wish")
    if not isinstance(wish, str) or not wish.strip():
        errors.append("original_wish 必须是非空字符串（用户原话，一字不改）")

    if result.get("mode") not in MODES:
        errors.append("mode 必须是 %s 之一" % list(MODES))
    if result.get("tool_type") not in TOOL_TYPES:
        errors.append("tool_type 必须是 %s 之一" % list(TOOL_TYPES))

    prompt = result.get("prompt")
    if not isinstance(prompt, str) or not prompt.strip():
        errors.append("prompt 必须是非空字符串（可直接粘贴的扩写结果）")
    elif find_choice_words(prompt):
        errors.append("prompt 必须是一份确定稿（R19），发现选择词：%s"
                      % "、".join(find_choice_words(prompt)))

    additions = result.get("additions")
    if not isinstance(additions, list):
        errors.append("additions 必须是列表（可为空）")
        additions = []
    for i, item in enumerate(additions):
        where = "additions[%d]" % i
        if not isinstance(item, dict):
            errors.append("%s 必须是对象" % where)
            continue
        what = item.get("what")
        if not isinstance(what, str) or not what.strip():
            errors.append("%s.what 非空（补了什么维度）" % where)
        source_type = item.get("source_type")
        if source_type not in SOURCE_TYPES:
            errors.append("%s.source_type 必须是 %s 之一" % (where, list(SOURCE_TYPES)))
        source_ref = item.get("source_ref")
        if not isinstance(source_ref, str) or not source_ref.strip():
            errors.append("%s.source_ref 非空（搜索URL/标题、通用默认、内置模板或偏好 id+rule）" % where)
        if source_type == "personal_pref" and (not isinstance(source_ref, str) or not source_ref.strip()):
            errors.append("%s 来自个人偏好时必须带偏好 id/rule" % where)
        if "majority" in item:
            majority = item["majority"]
            if not isinstance(majority, str) or not MAJORITY_RE.match(majority):
                errors.append("%s.majority 留痕格式必须是「前N多数 n/N」（如「前5多数 4/5」，R21）" % where)
            if source_type == "builtin_template":
                errors.append("%s 退回内置模板时不得带 majority（R21：不编造多数留痕，标「未联网/内置模板」即可）" % where)

    applied = result.get("applied_preferences")
    if applied is None:
        errors.append("applied_preferences 必须存在（没有偏好时用空列表，不得缺字段）")
    elif not isinstance(applied, list):
        errors.append("applied_preferences 必须是列表")
    else:
        for i, item in enumerate(applied):
            where = "applied_preferences[%d]" % i
            if not isinstance(item, dict) or not isinstance(item.get("id"), str) \
                    or not item["id"].strip() or not isinstance(item.get("rule"), str) \
                    or not item["rule"].strip():
                errors.append("%s 必须含非空 id 与 rule" % where)

    notice = result.get("notice")
    if notice is not None and not isinstance(notice, str):
        errors.append("notice 可选，但若存在必须是字符串")

    return errors


def validate_with_retry(build_result, max_retries=1):
    """R11：校验失败最多自动重试 1 次，再失败明确报错。

    build_result: 无参函数，每次调用产出一个新的结果 dict（重试时重新产出）。
    返回 (result, errors)：errors 为空 = 通过；否则为最终错误列表。
    """
    result = build_result()
    errors = validate(result)
    attempts = 0
    while errors and attempts < max_retries:
        attempts += 1
        result = build_result()
        errors = validate(result)
    return result, errors


def _selftest():
    good = {
        "original_wish": "鹈鹕骑自行车",
        "mode": "auto",
        "tool_type": "image",
        "prompt": "一只鹈鹕骑着老式自行车……（扩写后）",
        "additions": [
            {"what": "环境", "source_type": "search", "source_ref": "https://example.com/guide",
             "majority": "前5多数 4/5"},
            {"what": "风格", "source_type": "personal_pref", "source_ref": "p_ab12cd34 画图默认用写实风格"},
        ],
        "applied_preferences": [{"id": "p_ab12cd34", "rule": "画图默认用写实风格"}],
    }
    bad = dict(good)
    bad["prompt"] = ""
    bad["additions"] = [{"what": "x", "source_type": "magic", "source_ref": ""}]
    bad["applied_preferences"] = None
    bad["execution_status"] = "done"

    assert validate(good) == [], validate(good)
    bad_errors = validate(bad)
    assert bad_errors, "坏输出必须报错"
    # R19：prompt 带选择词 → 不是一份确定稿，必须报错
    choice = dict(good)
    choice["prompt"] = "一只鹈鹕骑自行车，风格写实或动漫均可"
    assert any("确定稿" in e for e in validate(choice)), validate(choice)
    assert find_choice_words("或许多少细节") == [], "或许/或多或少不误伤"
    # R21：majority 留痕格式错 → 报错；内置模板带 majority（编造留痕）→ 报错
    bad_majority = dict(good)
    bad_majority["additions"] = [{"what": "风格", "source_type": "search",
                                  "source_ref": "https://example.com/guide", "majority": "多数 4/5"}]
    assert any("majority" in e for e in validate(bad_majority)), validate(bad_majority)
    fake_majority = dict(good)
    fake_majority["additions"] = [{"what": "风格", "source_type": "builtin_template",
                                   "source_ref": "内置模板", "majority": "前5多数 4/5"}]
    assert any("majority" in e for e in validate(fake_majority)), validate(fake_majority)
    result, errors = validate_with_retry(lambda: bad, max_retries=1)
    assert errors, "重试后仍坏必须报错"
    calls = []

    def flaky():
        calls.append(1)
        return good if len(calls) > 1 else bad
    _, errors2 = validate_with_retry(flaky, max_retries=1)
    assert errors2 == [] and len(calls) == 2, (errors2, calls)
    print("selftest ok：好样本通过；坏样本明确报错；选择词/留痕格式/兜底编造留痕均拦截；重试至多 1 次")
    return 0


def main(argv):
    if len(argv) >= 2 and argv[1] == "--selftest":
        return _selftest()
    if len(argv) != 2:
        print("用法：validate_output.py <result.json> | --selftest", file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as fh:
            result = json.load(fh)
    except (OSError, ValueError) as exc:
        print("读取失败：%s" % exc, file=sys.stderr)
        return 1
    errors = validate(result)
    if errors:
        print("校验不通过（%d 条）：" % len(errors))
        for err in errors:
            print("  -", err)
        return 1
    print("校验通过")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
