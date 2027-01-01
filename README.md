# wish-build · 许愿落地

**Wish Build** · 一句 3D HTML 愿望，一个入口两种走法：只想要提示词时，扩写后把 prompt 交给你；要成品时走轻量 build，只守成品下限，不规定施工流程。

> English: [README.en.md](README.en.md) ｜ 给 AI agent 的复刻步骤：[AGENT.md](AGENT.md)

## 适合谁

- **只想先拿 prompt**：对结果要求没那么高，或者想自己拿去别的工具生成
- **想直接拿成品**：不想看提示词和中间过程，只要一个能打开的 3D HTML 成品
- **怕硬伤**：悬空、穿模、错轴、场景空，需要一个能交出去的底线
- **有自己习惯**：提示词模式沿用扩展规则和个人偏好

## 特性

- **一个入口，两种模式**：默认 prompt 模式；明确要成品时进入 build 模式，不再需要两个 skill 互相配合
- **扩写规则随包携带**：原来的 wish-expand 规则与模板已并入 `wish-build/references/expand/`，不依赖另一个 skill 被同时加载
- **主动补全场景**：build 模式会主动补背景、周边、游客/人群、配套和低权重环境，不等用户逐项点名
- **锁下限，不锁上限**：build 只守能打开、主体完整、默认视角见入口、无明显物理硬伤；构图、细节、风格由模型发挥
- **默认明快鲜艳**：用户没指定风格时，优先明快、鲜艳、讨喜、强对比、略偏卡通；高级/克制只在用户明确要求时启用
- **轻 build**：不写 plan、不强制 audit、不强制多视角、不强制固定轮数；看到明显问题才修，同一问题两次没改善就停并如实交底
- **prompt 模式零执行**：只输出 prompt，不生成 HTML、不打开浏览器

## 运行环境

| 项 | 要求 |
|---|---|
| 宿主 | 支持 Agent Skills 的 AI 工具（DSH 已验证） |
| prompt 模式 | 不需要浏览器或执行环境 |
| build 模式 | 宿主能改文件即可；有浏览器/截图更好，没有就交未验证稿并说明 |
| Python（可选） | 3.9+；仅 prompt 模式里的本地校验/偏好脚本需要 |
| 目标 | 当前覆盖单文件 Three.js 3D HTML |

## 两种模式怎么选

| | prompt 模式（默认） | build 模式 |
|---|---|---|
| 什么时候用 | 只要提示词 / 想拿去别处生成 | 要成品 / 直接做 / 结构要稳 |
| 做什么 | 按扩写规则想全，输出 prompt（+ 需要的清单） | 先想清主体，直接构建、补场景；只守底线，不套固定验收表 |
| 产出 | prompt | 单文件 HTML 成品 + 最终截图 |
| 成本 | 低，不执行 | 轻量执行；有浏览器时拍默认图，不强制多轮 |

用户说“给我 prompt / 扩写 / 只要提示词”走 prompt 模式；说“做成品 / 直接做 / 要能打开 / 结构要稳”走 build 模式。没有明确要成品时默认 prompt，不中途弹窗问。

## 30 秒上手

```bash
git clone <本仓地址> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/wish-build ~/.dsh/skills/wish-build
```

只要提示词：

> 做一个旋转滑梯主题的儿童水上乐园 3D HTML 场景，明快卡通色彩，给我 prompt。

要成品：

> 做一个旋转滑梯主题的儿童水上乐园 3D HTML 场景，明快卡通色彩，直接做成成品，结构要稳。

## 接口

| 入口 | 说明 |
|---|---|
| `SKILL.md` | 唯一入口：模式开关 + prompt 阶段 + build 流程 |
| `references/expand/SKILL.md` | 完整的原 wish-expand 扩写规则，随包携带 |
| `references/expand/references/` | 扩写模板、细节复盘、互动与偏好规则 |
| `references/selfcheck.md` | 可选的结构断言/场景标注参考；默认 build 不读 |
| `references/expand/scripts/validate_output.py` | prompt 模式输出结构校验（可选） |
| `references/expand/scripts/prefs.py` | 提示词模式的本地偏好查看/更新 |

## 配置

| 变量 | 默认 | 说明 |
|---|---|---|
| `WISH_EXPAND_PREFS` | `~/.wish-expand/preferences.jsonl` | prompt 模式的本地偏好文件 |

偏好只存在本机，不上传、不建服务。build 模式不依赖该偏好文件。

## 目录

```
README.md / README.en.md      说明（中/英）
AGENT.md                      给 AI agent 的复刻与维护步骤
wish-build/SKILL.md           唯一入口：模式开关 + prompt 阶段 + build 流程
wish-build/references/expand/ 原 wish-expand 规则、模板、脚本与测试
wish-build/references/selfcheck.md  build 自检参考
wish-build/tests/             结构测试
```

## 边界

- 当前只做单文件 Three.js 3D HTML；用户指定技术/格式/已有入口时按用户。
- prompt 模式只产 prompt，不执行目标工具；build 模式不建准项目、不走正式 runner 流程。
- 旧的 wish-expand 独立 skill 已并入本 skill，不再单独维护；不要再让两个 skill 互相配合。
- 旧的 wish-build 四道门/独立判门版与 runner 重叠，已退役。
- build 模式没有浏览器/截图能力时不能冒充自检通过，只能交未验证稿并说明。
- 默认 build 不做固定结构断言；用户明确要求结构检查时再用 `references/selfcheck.md`；“好不好看”最后仍需人判断。
- 测试覆盖结构和硬规则，不代表语义效果评测。

---

作者：MarkMa84（中国） · https://github.com/MarkMa84

许可：Apache-2.0（见 [LICENSE](LICENSE)）
