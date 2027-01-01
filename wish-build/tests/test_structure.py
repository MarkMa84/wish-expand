import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


class WishBuildStructureTests(unittest.TestCase):
    def test_skill_keeps_lightweight_build_loop(self):
        text = open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8").read()
        for phrase in (
            "主动 build + expand + verify",
            "最多 3 轮",
            "R44",
            "已退役",
            "没有浏览器/截图能力时",
            "wish-expand",
        ):
            self.assertIn(phrase, text)

    def test_selfcheck_has_semantic_contract_and_loop(self):
        text = open(os.path.join(ROOT, "references", "selfcheck.md"), encoding="utf-8").read()
        for phrase in ("window.__WISH_AUDIT__", "支撑落地", "路径落位", "最多 3 轮", "未验证"):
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
