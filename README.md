# Expand / Expand Plus · 许愿扩写与落地

**Expand** 把一句 3D HTML 愿望扩成可直接粘贴的 prompt；**Expand Plus** 在 prompt 后面再附加一层轻量 build-light，适合需要脚手架的本地/较弱模型。

> English: [README.en.md](README.en.md) ｜ 给 AI agent 的复刻步骤：[AGENT.md](AGENT.md)

## 两套怎么选

| | Expand | Expand Plus |
|---|---|---|
| 给谁用 | 云端/强模型，或只想拿 prompt 的人 | 本地/较弱模型，或需要一点执行脚手架的人 |
| 做什么 | 只扩写，输出 prompt | 先按 Expand 扩写，再附加 build-light 并直接构建 |
| 输出 | prompt | 单文件 HTML 成品（+ 最终截图，如果有） |
| 成本 | 低，不执行 | 轻量执行；有浏览器时拍默认图，不强制多轮 |
| 底层规则 | 完整 expand 规则 | 同一份 expand 规则 + 一页 build-light 底线卡 |

**不用智能路由。** 两套分开，用户按模型和场景自己选：云端模型用 `expand`，拿 prompt 自己去做；本地模型用 `expand-plus`。说明里说清楚，比让 skill 猜模型更干净。

## 特性

- **锁下限，不锁上限**：Expand 只管把主体、入口、场景铺垫清楚；Expand Plus 只额外守“能打开、主体完整、默认视角见入口、无明显物理硬伤”。
- **不写 plan**：不要求固定主体清单，不强制 `window.__WISH_AUDIT__`，不强制多视角，不强制固定轮数。
- **按需验证**：有浏览器时拍默认图；没有就交未验证稿并说明，不假装通过。
- **规则随包携带**：完整 Expand 规则、模板和脚本分别随两套技能打包，不依赖另一个 skill 被同时加载。
- **默认明快鲜艳**：用户没指定风格时，优先明快、鲜艳、讨喜、强对比、略偏卡通。

## 运行环境

| 项 | 要求 |
|---|---|
| 宿主 | 支持 Agent Skills 的 AI 工具（DSH 已验证） |
| Expand | 不需要浏览器或执行环境 |
| Expand Plus | 宿主能改文件即可；有浏览器/截图更好，没有只能交未验证稿 |
| Python（可选） | 3.9+；仅 Expand 里的本地校验/偏好脚本需要 |
| 目标 | 当前覆盖单文件 Three.js 3D HTML |

## 30 秒上手

```bash
git clone <本仓地址> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/expand ~/.dsh/skills/expand
ln -s ~/wish-expand/expand-plus ~/.dsh/skills/expand-plus
```

只要 prompt（云端模型用这个）：

> 做一个旋转滑梯主题的儿童水上乐园 3D HTML 场景，明快卡通色彩，给我 prompt。

要成品（本地模型用这个）：

> 做一个旋转滑梯主题的儿童水上乐园 3D HTML 场景，明快卡通色彩，直接做成成品，结构要稳。

## 接口

| 入口 | 说明 |
|---|---|
| `expand/SKILL.md` | Expand：只出 prompt 的入口 |
| `expand-plus/SKILL.md` | Expand Plus：expand → build-light 的入口 |
| `expand/references/expand/SKILL.md` | 完整 Expand 扩写规则（Expand Plus 也带同一份） |
| `expand-plus/references/expand/` | Expand Plus 随包携带的完整 Expand 规则 |
| `expand-plus/references/selfcheck.md` | 可选的结构自检参考；默认不读 |
| `expand/references/expand/scripts/validate_output.py` | prompt 输出结构校验（可选） |
| `expand/references/expand/scripts/prefs.py` | 提示词模式的本地偏好查看/更新 |

## 配置

| 变量 | 默认 | 说明 |
|---|---|---|
| `WISH_EXPAND_PREFS` | `~/.wish-expand/preferences.jsonl` | Expand 的本地偏好文件（沿用兼容路径） |

偏好只存在本机，不上传、不建服务。Expand Plus 不依赖该偏好文件。

## 目录

```
README.md / README.en.md            说明（中/英）
AGENT.md                            给 AI agent 的复刻与维护步骤
expand/SKILL.md                     Expand 入口：只出 prompt
expand/references/expand/           完整扩写规则、模板、脚本与测试
expand-plus/SKILL.md                Expand Plus 入口：expand + build-light
expand-plus/references/expand/      随包携带的完整 Expand 规则
expand-plus/references/selfcheck.md 可选结构自检参考
expand-plus/tests/                  两套技能的结构测试
```

## 边界

- 当前只做单文件 Three.js 3D HTML；用户指定技术/格式/已有入口时按用户。
- Expand 只产 prompt，不执行目标工具；Expand Plus 不建准项目、不走正式 runner 流程。
- 旧的 `wish-expand` 独立 skill 已并入 `expand` / `expand-plus`，不再单独维护。
- 旧的 `wish-build` 四道门/独立判门版与 runner 重叠，已退役。
- Expand Plus 没有浏览器/截图能力时不能冒充自检通过，只能交未验证稿并说明。
- 默认不做固定结构断言；用户明确要求结构检查时再看 `expand-plus/references/selfcheck.md`。
- 测试覆盖结构和硬规则，不代表语义效果评测。

---

作者：MarkMa84（中国） · https://github.com/MarkMa84

许可：Apache-2.0（见 [LICENSE](LICENSE)）
