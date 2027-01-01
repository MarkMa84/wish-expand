import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
PLUS = os.path.join(REPO, "expand-plus")
EXPAND = os.path.join(REPO, "expand")


class WishTwoSkillTests(unittest.TestCase):
    def test_expand_skill_is_prompt_only(self):
        text = open(os.path.join(EXPAND, "SKILL.md"), encoding="utf-8").read()
        for phrase in (
            "name: expand",
            "Expand · 许愿扩写",
            "只做 prompt 层",
            "references/expand/SKILL.md",
            "不打开浏览器",
            "不要输出固定栏目的 plan/施工图",
        ):
            self.assertIn(phrase, text)

    def test_build_skill_is_expand_then_light_build(self):
        text = open(os.path.join(PLUS, "SKILL.md"), encoding="utf-8").read()
        for phrase in (
            "name: expand-plus",
            "`expand` 的**后续执行版**",
            "先 expand（必走）",
            "references/expand/SKILL.md",
            "build-light",
            "锁下限",
            "不写 plan",
            "不要求 `window.__WISH_AUDIT__`",
            "不强制多视角",
            "不强制固定轮数",
            "同一问题连续两次",
            "没有浏览器或截图能力",
            "不默认读 `references/selfcheck.md`",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("build 模式不需要先读", text)

    def test_expand_rules_are_bundled_in_both(self):
        for base in (PLUS, EXPAND):
            nested = os.path.join(base, "references", "expand", "SKILL.md")
            self.assertTrue(os.path.exists(nested), "expand 规则必须随技能打包: %s" % nested)
            self.assertIn("R44 场景词展开", open(nested, encoding="utf-8").read())

    def test_selfcheck_is_optional(self):
        text = open(os.path.join(PLUS, "references", "selfcheck.md"), encoding="utf-8").read()
        for phrase in ("可选的结构自检", "window.__WISH_AUDIT__", "支撑落地", "路径落位", "未验证"):
            self.assertIn(phrase, text)

    def test_public_snapshot_has_no_private_paths(self):
        for base in (PLUS, EXPAND):
            for dirpath, _, files in os.walk(base):
                if "__pycache__" in dirpath or os.sep + "tests" in dirpath:
                    continue
                for name in files:
                    if not name.endswith((".md", ".py", ".json")):
                        continue
                    text = open(os.path.join(dirpath, name), encoding="utf-8").read()
                    for banned in ("/home/", "192.168.", "WorkBuddy", "macmini"):
                        self.assertNotIn(banned, text, "%s contains %s" % (name, banned))


if __name__ == "__main__":
    unittest.main(verbosity=2)
