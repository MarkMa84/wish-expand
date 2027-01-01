# Agent 复刻与维护步骤

1. 本仓有两套独立 skill：`expand/`（Expand，只出 prompt）和 `expand-plus/`（Expand Plus，expand 后附加 build-light）。不做智能路由，由用户按模型/场景选择。
2. Expand 适合云端/强模型：只扩写，输出 prompt，不执行目标工具；Expand Plus 适合本地/较弱模型：先 Expand，再 build-light，只锁成品下限。
3. 重点打磨 **3D HTML**（用 3D 做网页场景，如 Three.js 单页），能力包括但不限于；不叫 3D 建模，不主动扩展清单。其他类型走通用结构，不硬套 3D/视觉规则。
4. 默认不联网、不依赖本机私有工具或搜索脚本；只用原话、偏好、内置规则与模板。可选联网搜索主建议用 DeepSeek 官方 API（用户/宿主自备 Key），没有凭据就走内置规则。
5. 修改后运行：

   ```bash
   python3 expand-plus/tests/test_structure.py
   python3 expand-plus/references/expand/tests/test_hard_checks.py
   python3 expand-plus/references/expand/scripts/validate_output.py --selftest
   ```

6. 偏好状态在 `~/.wish-expand/preferences.jsonl`（兼容旧路径）；测试用 `WISH_EXPAND_PREFS` 指向临时文件，别污染真实状态。模式只在当前对话，不写文件切层。
7. 两套 skill 的 Expand 规则各带一份，改规则时同步两份：`expand/references/expand/` 与 `expand-plus/references/expand/`。
8. Expand Plus 默认不读 `references/selfcheck.md`、不写 plan、不强制 audit/多视角/轮数；用户明确要结构检查时才看 selfcheck。
9. 对外发布前检查：无 token/密钥、无内网地址、无本机绝对路径、无内部代号、无本地搜索依赖；LICENSE 保留 Apache-2.0。
