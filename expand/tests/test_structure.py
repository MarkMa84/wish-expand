import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXPAND = os.path.dirname(HERE)


class ExpandSkillTests(unittest.TestCase):
    def test_expand_is_prompt_only(self):
        text = open(os.path.join(EXPAND, "SKILL.md"), encoding="utf-8").read()
        for phrase in (
            "name: expand",
            "Expand · 许愿扩写",
            "只做 prompt 层",
            "references/expand/SKILL.md",
            "不打开浏览器",
            "不要输出固定栏目的 plan/施工图",
            "不再维护 build-light / Expand Plus 流程",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("expand-plus", text)

    def test_expand_rules_are_bundled(self):
        nested = os.path.join(EXPAND, "references", "expand", "SKILL.md")
        self.assertTrue(os.path.exists(nested), "expand 规则必须随技能打包: %s" % nested)
        self.assertIn("R44 场景词展开", open(nested, encoding="utf-8").read())

    def test_public_snapshot_has_no_private_paths(self):
        for dirpath, _, files in os.walk(EXPAND):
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
