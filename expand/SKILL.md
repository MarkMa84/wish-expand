---
name: expand
description: 许愿扩写（Expand）：把一句模糊愿望扩成可直接粘贴的 prompt（重点单文件 3D HTML / Three.js），只出 prompt，不执行、不生成 HTML。适合云端或强模型、以及只想先拿提示词的场景。
user-invocable: true
---

# Expand · 许愿扩写

把一句模糊愿望，扩成一份**可直接粘贴给 AI 使用**的 prompt。

**只做 prompt 层**：不打开浏览器、不写 HTML、不执行目标工具、不建项目。要成品，就把产出的 prompt 直接交给模型执行；本 skill 不再附加 build 流程。

## 怎么用

1. 读取 `references/expand/SKILL.md`，按其中完整规则扩写。
2. 输出可直接粘贴的 prompt（+ 用户要的清单）；包含主体拆解和验收要点，但**不要输出固定栏目的 plan/施工图**。
3. 交付后主动邀请用户反馈；用户回应后再校准。

默认视觉取向：明快、鲜艳、讨喜、强对比、可略偏卡通；用户明确要高级/极简时按 expand 规则里的偏好处理。

## 边界

- 适合 3D HTML / Three.js 单文件场景，也支持用户自定义的目标类型；不主动扩展能力清单。
- 不联网、不依赖本机私有工具；只用用户原话、已存偏好和包内规则/模板。
- 偏好只落本机 `~/.wish-expand/preferences.jsonl`，不上传、不建服务。
- 不修改 prompt-master，不建准项目，不走 runner。
- 不再维护 build-light / Expand Plus 流程；经验是：给模型主体和场景的铺垫，比追加施工与自检规则更有效。
