# Agent 复刻与维护步骤

1. 只有一个 skill 目录 `wish-expand/`；规则、模板、脚本、测试都在里面，不再拆 local/cloud 两份。
2. 修改后运行：
   ```bash
   python3 wish-expand/tests/test_hard_checks.py
   python3 wish-expand/scripts/validate_output.py --selftest
   ```
3. 模型档位由 R24 自动判断，不问用户；原则同一套，显式程度按模型容量调。
4. 新增规则：同步更新 `SKILL.md`、`references/`，必要时加测试；写通用原则，不绑定具体场景或内部版本代号。
5. 偏好状态在 `~/.wish-expand/preferences.jsonl`；测试用 `WISH_EXPAND_PREFS` 指向临时文件，别污染真实状态。
6. 对外发布前检查：无 token/密钥、无内网地址、无本机绝对路径、无内部代号；LICENSE 保留 Apache-2.0。
