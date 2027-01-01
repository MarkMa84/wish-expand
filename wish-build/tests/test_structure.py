import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


class WishBuildStructureTests(unittest.TestCase):
    def test_single_entry_has_prompt_and_build_modes(self):
        text = open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8").read()
        for phrase in (
            "一个入口，两段路",
            "prompt 模式（默认）",
            "build 模式（轻）",
            "references/expand/SKILL.md",
            "锁下限，不锁上限",
            "先想清",
            "主体完整",
            "默认视角",
            "不写 plan",
            "不套固定主体清单",
            "不要求 `window.__WISH_AUDIT__`",
            "不强制多视角",
            "场景支撑只要有个样",
            "已退役",
            "没有浏览器或截图能力",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("先按 wish-expand 的规则", text)

    def test_expand_rules_are_bundled(self):
        nested = os.path.join(ROOT, "references", "expand", "SKILL.md")
        self.assertTrue(os.path.exists(nested), "expand 规则必须随 wish-build 打包")
        self.assertIn("R44 场景词展开", open(nested, encoding="utf-8").read())

    def test_selfcheck_has_semantic_contract_and_loop(self):
        text = open(os.path.join(ROOT, "references", "selfcheck.md"), encoding="utf-8").read()
        for phrase in ("window.__WISH_AUDIT__", "支撑落地", "路径落位", "可选的结构自检", "未验证"):
            self.assertIn(phrase, text)

    def test_public_snapshot_has_no_private_paths(self):
        for dirpath, _, files in os.walk(ROOT):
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
