# wish-expand · 许愿扩写

**Wish Expand** · 给想做 3D HTML 的人用的 prompt 扩写工具：一句模糊愿望，扩成一份可直接粘贴的 3D HTML 制作 prompt。

重点打磨 **3D HTML**（用 3D 做网页场景，例如 Three.js 单页），能力**包括但不限于**；不叫 3D 建模。用户只说一句模糊愿望，wish-expand 在保留原话的前提下，按内置规则补齐关键信息，让 AI 更容易拿到像样的结果；其他类型的愿望走通用结构，不硬套 3D 规则。不主动扩展清单，用户想怎么用，可以自己试。它只产 prompt，不替用户执行目标工具。

> English: [README.en.md](README.en.md) ｜ 给 AI agent 的复刻步骤：[AGENT.md](AGENT.md)

## 适合谁

- **想做 3D HTML 场景**：想用 AI 做一个网页 3D 场景，但说不清画面、结构、交互和验收
- **想复现某个 3D 网页效果**：有一句画面愿望，希望 AI 一次给到更稳的制作提示词
- **有自己习惯**：互动中留下的偏好，切回默认模式后继续复用

## 特性

- **重点打磨 3D HTML**：包括但不限于，不主动扩清单；其他类型走通用结构
- **一句愿望就够**：保留原话，补齐 3D HTML 场景需要的关键条件
- **内置场景规则**：场景身份、焦点主次、光色、材质、物理、终饰、稳定性、验收
- **两级使用**：默认自动扩写，零提问；想校准方向时说「开第二层」
- **越用越懂你**：互动中沉淀的稳定偏好，下次自动带出
- **只产 prompt**：不写可运行工程、不运行代码、不调用模型
- **默认离线、无本地依赖**：不用任何本机私有工具；可选联网搜索主建议用 DeepSeek 官方 API（自备 Key），没配置就用内置规则和模板

## 运行环境

| 项 | 要求 |
|---|---|
| 宿主 | 支持 Agent Skills 的 AI 工具（DSH 已验证） |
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
```

然后说一句 3D HTML 愿望，例如「做一个雨夜便利店 3D HTML 场景，微缩模型质感」。

## 接口

| 入口 | 说明 |
|---|---|
| `SKILL.md` | 规则与主流程 |
| `references/expand_templates.md` | 3D HTML 专用模板 + 通用结构 |
| `scripts/validate_output.py` | 校验输出结构与硬规则 |
| `scripts/prefs.py` | 查看/更新本地偏好 |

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
```

## 边界

- 重点做 3D HTML（用 3D 做网页场景）；能力包括但不限于，不叫 3D 建模。其他类型走通用结构，不主动扩展清单。
- 只产 prompt，不执行目标工具，也不替用户拍板。
- 原话优先；只补必要信息，不改目标、不凭空加需求。
- 默认不联网、不依赖本机搜索工具；可选联网主建议 DeepSeek 官方 API 搜索；没有凭据就用内置规则；不编造来源或统计。
- 偏好只存在本机单文件 JSONL；换机器需要自己带走。
- 测试只覆盖结构和硬规则，不代表语义效果评测。

---

作者：MarkMa84（中国） · https://github.com/MarkMa84

许可：Apache-2.0（见 [LICENSE](LICENSE)）
