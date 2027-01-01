# Agent 复刻与维护步骤

1. 只有一个 skill 目录 `wish-build/`；prompt 模式与 build 模式都在这个入口里，不再拆成两个 skill。原 `wish-expand` 规则已并入 `wish-build/references/expand/`。build 是轻量模式：不写 plan、不强制 audit/多视角/轮数，只守成品底线。
2. 重点打磨 **3D HTML**（用 3D 做网页场景，如 Three.js 单页），能力包括但不限于；不叫 3D 建模，不主动扩展清单。其他类型走通用结构，不硬套 3D/视觉规则。
3. 默认不联网、不依赖任何本机私有工具或搜索脚本；只用原话、偏好、内置规则与模板。可选联网搜索主建议用 DeepSeek 官方 API（用户/宿主自备 Key），没有凭据就走内置规则。
4. 修改后运行：

   ```bash
   python3 wish-build/tests/test_structure.py
   python3 wish-build/references/expand/tests/test_hard_checks.py
   python3 wish-build/references/expand/scripts/validate_output.py --selftest
   ```

5. prompt 模式偏好状态在 `~/.wish-expand/preferences.jsonl`；测试用 `WISH_EXPAND_PREFS` 指向临时文件，别污染真实状态。模式只在当前对话，不写文件切层。
6. 入口判断：没说成品默认 prompt；明确要成品/直接做/结构稳才进轻 build。不要在运行时中途问“要不要继续”。
7. 对外发布前检查：无 token/密钥、无内网地址、无本机绝对路径、无内部代号、无本地搜索依赖；LICENSE 保留 Apache-2.0。
