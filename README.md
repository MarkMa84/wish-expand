# Expand · 许愿扩写

**Expand** 把一句 3D HTML 愿望扩成可直接粘贴的 prompt。它只做铺垫：把主体、入口、场景和验收要点说清楚，然后交给模型自己执行。

> English: [README.en.md](README.en.md) ｜ 给 AI agent 的复刻步骤：[AGENT.md](AGENT.md)

## 适合谁

- 云端或强模型：拿 Expand 的 prompt 自己去生成，稳定性更好
- 本地或较弱模型：同样先拿 prompt，再交给模型执行；不再附加 build 流程
- 只想先拿提示词的人：直接得到可粘贴的 prompt

## 特性

- **只出 prompt**：不打开浏览器、不写 HTML、不执行目标工具；到 prompt 为止
- **主体先立住**：先拆主体，再补场景；主体要细，场景支撑只要有个样
- **物理底线写进 prompt**：支撑、连接、同轴、路径、穿插作为提示词里的约束，不做额外验收系统
- **不写 plan**：不要固定栏目的 plan/施工图，不要求 `__WISH_AUDIT__`，不强制多视角
- **规则随包携带**：完整 Expand 规则、模板和脚本随 skill 打包
- **默认明快鲜艳**：用户没指定风格时，优先明快、鲜艳、讨喜、强对比、略偏卡通

## 运行环境

| 项 | 要求 |
|---|---|
| 宿主 | 支持 Agent Skills 的 AI 工具（DSH 已验证） |
| 执行 | 不需要浏览器或代码执行环境 |
| Python（可选） | 3.9+；仅本地校验/偏好脚本需要 |
| 目标 | 当前覆盖单文件 Three.js 3D HTML |

## 30 秒上手

```bash
git clone <本仓地址> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/expand ~/.dsh/skills/expand
```

> 做一个旋转滑梯主题的儿童水上乐园 3D HTML 场景，明快卡通色彩，给我 prompt。

## 接口

| 入口 | 说明 |
|---|---|
| `expand/SKILL.md` | Expand 入口：只出 prompt |
| `expand/references/expand/SKILL.md` | 完整 Expand 扩写规则 |
| `expand/references/expand/references/` | 扩写模板、细节、互动与偏好规则 |
| `expand/references/expand/scripts/validate_output.py` | prompt 输出结构校验（可选） |
| `expand/references/expand/scripts/prefs.py` | 本地偏好查看/更新 |

## 配置

| 变量 | 默认 | 说明 |
|---|---|---|
| `WISH_EXPAND_PREFS` | `~/.wish-expand/preferences.jsonl` | Expand 的本地偏好文件（沿用兼容路径） |

偏好只存在本机，不上传、不建服务。

## 目录

```
README.md / README.en.md            说明（中/英）
AGENT.md                            给 AI agent 的复刻与维护步骤
expand/SKILL.md                     Expand 入口：只出 prompt
expand/references/expand/           完整扩写规则、模板、脚本与测试
expand/tests/                       结构测试
```

## 边界

- 当前只做单文件 Three.js 3D HTML；用户指定技术/格式/已有入口时按用户。
- 只产 prompt，不执行目标工具；不建准项目、不走 runner。
- `expand-plus` / build-light 已退役。实验结论：对本地模型，expand 的铺垫已经足够；再加施工与自检规则反而拖慢、干扰生成。
- 测试覆盖结构和硬规则，不代表语义效果评测。

---

作者：MarkMa84（中国） · https://github.com/MarkMa84

许可：Apache-2.0（见 [LICENSE](LICENSE)）
