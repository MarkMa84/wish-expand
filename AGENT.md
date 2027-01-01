# Agent 复刻与维护步骤

1. 本仓只有一套 skill：`expand/`（Expand），只把愿望扩成 prompt；不再保留 `expand-plus` / build-light。
2. 重点打磨 **3D HTML**（用 3D 做网页场景，如 Three.js 单页），能力包括但不限于；不叫 3D 建模，不主动扩展清单。
3. 默认不联网、不依赖本机私有工具或搜索脚本；只用原话、偏好、内置规则与模板。可选联网搜索主建议用 DeepSeek 官方 API（用户/宿主自备 Key），没有凭据就走内置规则。
4. 修改后运行：

   ```bash
   python3 expand/tests/test_structure.py
   python3 expand/references/expand/tests/test_hard_checks.py
   python3 expand/references/expand/scripts/validate_output.py --selftest
   ```

5. 偏好状态在 `~/.wish-expand/preferences.jsonl`（兼容旧路径）；测试用 `WISH_EXPAND_PREFS` 指向临时文件，别污染真实状态。
6. 只出 prompt；不让模型在 skill 里执行目标工具，不再附加 plan/audit/多视角/轮数等 build 流程。
7. 对外发布前检查：无 token/密钥、无内网地址、无本机绝对路径、无内部代号、无本地搜索依赖；LICENSE 保留 Apache-2.0。
