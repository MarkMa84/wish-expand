#!/usr/bin/env python3
"""wish-expand 硬校验测试（收窄到 3D HTML 后）。"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
SCRIPTS = os.path.join(SKILL_DIR, "scripts")


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(SCRIPTS, filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


prefs = _load("prefs", "prefs.py")
validate_output = _load("validate_output", "validate_output.py")


def run_prefs(*argv, path=None):
    cmd = [sys.executable, os.path.join(SCRIPTS, "prefs.py")]
    if path:
        cmd += ["--path", path]
    cmd += list(argv)
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.stdout, proc.returncode


def make_result(**kw):
    out = {
        "original_wish": "做一个旋转滑梯主题的儿童水上乐园 3D HTML 场景，明快卡通色彩",
        "mode": "auto",
        "tool_type": "3d_html",
        "prompt": "做一个旋转滑梯主题的儿童水上乐园 3D HTML 场景，明快卡通色彩；先写宏观架构和唯一主焦点……",
        "additions": [
            {"what": "主次", "source_type": "builtin_template", "source_ref": "内置规则 R28"},
            {"what": "风格", "source_type": "personal_pref", "source_ref": "p_ab12cd34 3D HTML 默认用明快鲜艳风格"},
        ],
        "applied_preferences": [{"id": "p_ab12cd34", "rule": "3D HTML 默认用明快鲜艳风格"}],
    }
    out.update(kw)
    return out


class SchemaTests(unittest.TestCase):
    def test_3d_html_valid(self):
        self.assertEqual(validate_output.validate(make_result()), [])

    def test_general_type_valid(self):
        r = make_result(tool_type="general", original_wish="帮我写一封请假邮件",
                        prompt="帮我写一封请假邮件；目标：……")
        self.assertEqual(validate_output.validate(r), [])

    def test_other_tool_type_rejected(self):
        for t in ("image", "code", "model_test"):
            r = make_result(tool_type=t)
            self.assertTrue(any("tool_type" in e for e in validate_output.validate(r)), t)

    def test_bad_output(self):
        bad = make_result()
        bad["prompt"] = ""
        bad["additions"] = [{"what": "x", "source_type": "magic", "source_ref": ""}]
        bad["applied_preferences"] = None
        errs = validate_output.validate(bad)
        self.assertTrue(errs)
        self.assertTrue(any("applied_preferences" in e for e in errs))
        self.assertTrue(any("source_type" in e for e in errs))

    def test_no_execution_fields(self):
        bad = make_result()
        bad["execution_status"] = "done"
        self.assertTrue(any("执行" in e for e in validate_output.validate(bad)))

    def test_choice_words_and_original_or(self):
        r = make_result(prompt="场景风格可选写实或动漫")
        self.assertTrue(any("确定稿" in e for e in validate_output.validate(r)))
        r2 = make_result(prompt="用户原话「A 或 B」保留；只给一份确定稿")
        self.assertEqual(validate_output.validate(r2), [])

    def test_retry_at_most_once(self):
        calls = []
        good = make_result()

        def flaky():
            calls.append(1)
            return make_result(prompt="") if len(calls) == 1 else good

        _, errs = validate_output.validate_with_retry(flaky, max_retries=1)
        self.assertEqual(errs, [])
        self.assertEqual(len(calls), 2)


class PrefsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(delete=False)
        self.tmp.close()
        os.unlink(self.tmp.name)
        self.path = self.tmp.name

    def tearDown(self):
        for p in (self.path, self.path + ".bak"):
            try:
                os.unlink(p)
            except OSError:
                pass

    def test_success_hint_once(self):
        for _ in range(4):
            out, code = run_prefs("success", path=self.path)
            self.assertEqual(code, 0)
            self.assertFalse(json.loads(out)["hint_needed"])
        out, _ = run_prefs("success", path=self.path)
        self.assertTrue(json.loads(out)["hint_needed"])
        out, _ = run_prefs("success", path=self.path)
        self.assertFalse(json.loads(out)["hint_needed"])

    def test_add_view_clear_keeps_counter(self):
        out, code = run_prefs("add-pref", "--category", "style", "--scope", "3d_html",
                              "--rule", "默认用写实材质", "--source", "explicit_remember",
                              "--evidence", "用户说以后都用", path=self.path)
        self.assertEqual(code, 0)
        run_prefs("success", path=self.path)
        out, code = run_prefs("view", path=self.path)
        self.assertEqual(code, 0)
        self.assertIn("默认用写实材质", out)
        out, code = run_prefs("clear-prefs", path=self.path)
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["layer1_count_kept"] == 1)
        self.assertTrue(json.loads(out)["hint_shown_kept"] is False)
        out, _ = run_prefs("view", path=self.path)
        self.assertIn("暂无", out)

    def test_prefs_schema_has_window_fields(self):
        with open(os.path.join(SKILL_DIR, "schema", "preferences_state.schema.json"), encoding="utf-8") as fh:
            s = fh.read()
        for k in ("interactive_rounds", "extract_count"):
            self.assertIn(k, s)

    def test_feedback_candidate_keeps_evidence(self):
        out, code = run_prefs("correct", "--category", "constraint", "--scope", "3d_html",
                              "--rule", "连接件必须实体搭接",
                              "--evidence", "横梁两端没搭上斜腿", path=self.path)
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["candidates"][0]["count"], 1)
        self.assertEqual(data["candidates"][0]["evidence"], "横梁两端没搭上斜腿")
        out, code = run_prefs("load", path=self.path)
        self.assertEqual(code, 0)
        self.assertIn("横梁两端没搭上斜腿", out)


class DocsTests(unittest.TestCase):
    def test_scope_is_3d_html_focus_but_not_only(self):
        skill = open(os.path.join(SKILL_DIR, "SKILL.md"), encoding="utf-8").read()
        self.assertIn("3D HTML", skill)
        self.assertIn("包括但不限于", skill)
        self.assertIn('"tool_type": "3d_html | general"', skill)
        self.assertLess(skill.count("\n"), 500)
        self.assertNotIn("范围只此一类", skill)
        self.assertNotIn("只支持 3D HTML", skill)
        self.assertEqual(skill.count("- **R25 迭代修正"), 1)
        for banned in ("画图/写码/测模型", "~/bin/websearch", "tavily", "search_chain", "model_profiles.md"):
            self.assertNotIn(banned, skill, banned)

    def test_no_private_local_dependencies_in_public_files(self):
        root = os.path.dirname(SKILL_DIR)
        with tempfile.TemporaryDirectory(prefix="wish-expand-public-") as tmp:
            public_root = os.path.join(tmp, "public")
            shutil.copytree(
                root, public_root,
                ignore=shutil.ignore_patterns(".git", "tests", "__pycache__"),
            )
            for dirpath, _, files in os.walk(public_root):
                for name in files:
                    if not name.endswith((".md", ".py", ".json")):
                        continue
                    text = open(os.path.join(dirpath, name), encoding="utf-8").read()
                    for banned in ("~/bin/websearch", "search_chain", "tavily", "firecrawl", "192.168.", "macmini", "WorkBuddy"):
                        self.assertNotIn(banned, text, "%s contains %s" % (name, banned))

    def test_templates_are_3d_html_only(self):
        t = open(os.path.join(SKILL_DIR, "references", "expand_templates.md"), encoding="utf-8").read()
        self.assertIn("tool_type=3d_html", t)
        self.assertNotIn("## 2. 写码", t)
        self.assertNotIn("tool_type=image", t)
        self.assertNotIn("tool_type=model_test", t)

    def test_two_stages_and_feedback_invite(self):
        skill = open(os.path.join(SKILL_DIR, "SKILL.md"), encoding="utf-8").read()
        self.assertIn("两个阶段（不是两种模式）", skill)
        self.assertIn("阶段一·先出一版", skill)
        self.assertIn("交付后主动邀请反馈", skill)
        self.assertIn("不会描述也没关系", skill)
        self.assertIn("用户反馈必进候选", skill)

    def test_scene_word_expansion_rule(self):
        skill = open(os.path.join(SKILL_DIR, "SKILL.md"), encoding="utf-8").read()
        self.assertIn("R22–R45", skill)
        self.assertIn("R44 场景词展开", skill)
        self.assertIn("R45 主体拆解", skill)
        self.assertIn("旋转滑梯为主题的儿童水上乐园", skill)
        t = open(os.path.join(SKILL_DIR, "references", "expand_templates.md"), encoding="utf-8").read()
        self.assertIn("R44", t)

    def test_default_style_is_vivid_and_scene_agnostic(self):
        skill = open(os.path.join(SKILL_DIR, "SKILL.md"), encoding="utf-8").read()
        template = open(os.path.join(SKILL_DIR, "references", "expand_templates.md"), encoding="utf-8").read()
        detail = open(os.path.join(SKILL_DIR, "references", "detail_expansion.md"), encoding="utf-8").read()
        self.assertIn("默认明快、鲜艳、讨喜、强对比", skill)
        self.assertIn("默认明快、鲜艳、讨喜、强对比", template)
        for term in ("雨" + "夜", "便" + "利" + "店", "雨" + "丝", "积" + "水"):
            self.assertNotIn(term, skill, term)
            self.assertNotIn(term, template, term)
            self.assertNotIn(term, detail, term)


if __name__ == "__main__":
    unittest.main(verbosity=2)
