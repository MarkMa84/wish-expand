# wish-expand / wish-build · 许愿工具集

**Wish Expand** · 给想做 3D HTML 的人用的 prompt 扩写工具：一句模糊愿望，扩成一份可直接粘贴的 3D HTML 制作 prompt。

重点打磨 **3D HTML**（用 3D 做网页场景，例如 Three.js 单页），能力**包括但不限于**；不叫 3D 建模。用户只说一句模糊愿望，wish-expand 在保留原话的前提下，按内置规则补齐关键信息，让 AI 更容易拿到像样的结果；其他类型的愿望走通用结构，不硬套 3D 规则。不主动扩展清单，用户想怎么用，可以自己试。它只产 prompt，不替用户执行目标工具。

同仓附带 **wish-build**：不想看 prompt、直接要成品时用。它内部先按 wish-expand 的规则想全，再主动补齐场景、构建、用几何断言和多视角截图自检，最多 3 轮返工；用户只看最终结果。

> English: [README.en.md](README.en.md) ｜ 给 AI agent 的复刻步骤：[AGENT.md](AGENT.md)

## 适合谁

- **想做 3D HTML 场景**：想用 AI 做一个网页 3D 场景，但说不清画面、结构、交互和验收
- **想复现某个 3D 网页效果**：有一句画面愿望，希望 AI 一次给到更稳的制作提示词
- **有自己习惯**：互动中留下的偏好，切回默认模式后继续复用
- **想直接拿成品**：不想看 prompt 或过程，只要一个能打开的 3D HTML 成品 → 用 wish-build

## 特性

- **重点打磨 3D HTML**：包括但不限于，不主动扩清单；其他类型走通用结构
- **一句愿望就够**：保留原话，补齐 3D HTML 场景需要的关键条件
- **内置场景规则**：场景身份、焦点主次、光色、材质、物理、终饰、稳定性、验收
- **默认明快鲜艳**：未指定风格时优先明快、鲜艳、强对比、略偏卡通；高级/克制只在用户明确要求时启用
- **两级使用**：默认自动扩写，零提问；想校准方向时说「开第二层」
- **越用越懂你**：互动中沉淀的稳定偏好，下次自动带出
- **只产 prompt**：不写可运行工程、不运行代码、不调用模型
- **默认离线、无本地依赖**：不用任何本机私有工具；可选联网搜索主建议用 DeepSeek 官方 API（自备 Key），没配置就用内置规则和模板
- **直接成品入口**：wish-build 负责主动补全、自检和返工；最多 3 轮，失败如实交底

## 运行环境

| 项 | 要求 |
|---|---|
| 宿主 | 支持 Agent Skills 的 AI 工具（DSH 已验证）；wish-build 还需要宿主能运行生成的页面并截图自检 |
| Python | 3.9+ |
| 依赖 | 无第三方 Python 包 |
| 网络 | 默认不需要；可选联网主建议 DeepSeek 官方 API 搜索（自备 Key） |
| 目标 | 重点 3D HTML（网页 3D 场景）；其他类型走通用结构 |

一句话：装进支持 Agent Skills 的工具即可，不用另起服务、不用下模型权重。

## 两种用法怎么选

| | 自动扩写（默认） | 互动校准 |
|---|---|---|
| 什么时候用 | 说一句愿望就想拿 prompt | 方向拿不准，想先对齐再产出 |
| 怎么用 | 直接说愿望 | 说「开第二层」或「交互式智能扩写」 |
| 代价 | 完全不打断；依赖内置规则 | 多几轮互动；能校准、补盲区 |
| 产出 | 直接可粘贴的 3D HTML prompt | 校准后再给 prompt，并记住稳定偏好 |

## 30 秒上手

```bash
git clone <本仓地址> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/wish-expand ~/.dsh/skills/wish-expand
ln -s ~/wish-expand/wish-build ~/.dsh/skills/wish-build
```

只要 prompt，说一句 3D HTML 愿望，例如「做一个旋转滑梯主题的儿童水上乐园 3D HTML 场景，明快卡通色彩」。

要成品，直接对 wish-build 说同一句：它会补场景、构建、自检，最多返工 3 轮，最后只交成品。

## 接口

| 入口 | 说明 |
|---|---|
| `SKILL.md` | 规则与主流程 |
| `references/expand_templates.md` | 3D HTML 专用模板 + 通用结构 |
| `scripts/validate_output.py` | 校验输出结构与硬规则 |
| `scripts/prefs.py` | 查看/更新本地偏好 |
| `wish-build/SKILL.md` | 直接成品流程：想全 → 构建/补全 → 硬自检 → 看图复检 → 最多 3 轮 |
| `wish-build/references/selfcheck.md` | 几何断言、场景标注和颜色/细节复检模板 |

## 配置

| 变量 | 默认 | 说明 |
|---|---|---|
| `WISH_EXPAND_PREFS` | `~/.wish-expand/preferences.jsonl` | 本机偏好文件 |

偏好只存在本机，不上传、不建服务。

## 目录

```
README.md / README.en.md     说明（中/英）
AGENT.md                     给 AI agent 的复刻与维护步骤
wish-expand/SKILL.md         主规则
wish-expand/references/      3D HTML 模板、互动协议、偏好规则、FAQ
wish-expand/scripts/         校验与偏好脚本
wish-expand/schema/          输出与偏好结构
wish-expand/tests/           硬规则/结构测试
wish-build/SKILL.md          直接成品流程（明快、主动补全、自检）
wish-build/references/       几何断言、场景标注、视觉复检
```

## 边界

- 重点做 3D HTML（用 3D 做网页场景）；能力包括但不限于，不叫 3D 建模。其他类型走通用结构，不主动扩展清单。
- 只产 prompt，不执行目标工具，也不替用户拍板。
- 原话优先；只补必要信息，不改目标、不凭空加需求。
- 默认不联网、不依赖本机搜索工具；可选联网主建议 DeepSeek 官方 API 搜索；没有凭据就用内置规则；不编造来源或统计。
- 偏好只存在本机单文件 JSONL；换机器需要自己带走。
- 测试只覆盖结构和硬规则，不代表语义效果评测。
- wish-build 当前只做单文件 Three.js 3D HTML；没有浏览器/截图能力的宿主不能冒充自检通过。
- 旧的 wish-build 四道门/独立判门版与 runner 重叠，已退役；新版不建准项目、不重建 runner。

---

作者：MarkMa84（中国） · https://github.com/MarkMa84

许可：Apache-2.0（见 [LICENSE](LICENSE)）
