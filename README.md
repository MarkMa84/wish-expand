# wish-expand · 许愿扩写

**Wish Expand** · 把一句模糊愿望，扩成一份可直接粘贴使用的高质量 prompt。

wish-expand 是给刚上手 AI 的人用的 prompt 扩写工具。

对多数用户来说，AI 仍是新事物：AI 接受什么样的输入、在什么条件下更容易产出好结果，大家并不清楚。模糊的愿望直接丢给 AI，结果往往泛泛，学习和试错成本都高。

wish-expand 在保留用户原话的前提下，参照公开的通用做法，把模糊愿望做**有边界扩写**，扩写成一份给 AI、更容易理解和执行的 prompt，让新手更快拿到相对满意的结果。

## 核心做法

- **有边界扩写**：不替用户改目标、不凭空加需求；只补让 AI 能理解、能执行的必要信息。
- **对标通用做法**：把公开的通用经验，转译成当前可用的 prompt。
- **模型自适应**：自动判断本地或云端模型并调整写法，不让用户先学模型差异。
- **两级使用**：傻瓜模式零提问、直接扩写；高阶互动模式可校准方向、补充盲区。
- **越用越懂用户**：互动中沉淀的偏好，在切回傻瓜模式后继续复用；输出的不只是通用 prompt，还包括按用户习惯定制的 prompt。
- **只产 prompt**：不替用户执行目标工具，也不替用户拍板。

## 一个 skill，自动选档

只保留一个 `wish-expand/` skill。运行时先看当前模型/环境，**不问用户**：

- 小参数、本地推理、上下文/输出受限 → 自动走**本地/小模型档**：长板优先，只打 1–2 个关键点，短句、硬主次，默认不启用克制/性冷淡/高级感。
- 远程大模型、上下文/工具能力强 → 自动走**云端/大模型档**：先宏观架构（R40），基础主次成立后按水桶补全关键细节，但不平均用力、不丢聚焦。
- 信息不足 → 默认走本地安全档（先保可用）；后续有明确云端证据再升档。用户口头说本地/云端只作辅助，不算必答问题。

## 仓库地址

- Gitee：https://gitee.com/markma84/wish-expand
- GitHub：https://github.com/MarkMa84/wish-expand

以后两边同时推送，内容保持一致。

## 适合谁

- **不会写 prompt 的人**：一句「雨夜便利店 3D 小场景」也能扩成可执行 prompt。
- **画图 / 写码 / 测模型用户**：同一套结构覆盖三类工具，输出可直接粘贴。
- **想复用自己习惯的人**：第二层互动中可把稳定偏好记入本地 JSONL，下次自动带出。

## 安装

把 skill 目录链接到你的 Agent Skills 目录（以 DSH 为例）：

```bash
git clone https://gitee.com/markma84/wish-expand.git
cd wish-expand
mkdir -p ~/.dsh/skills
ln -s "$PWD/wish-expand" ~/.dsh/skills/wish-expand
```

其他支持 Agent Skills 的工具：把 `wish-expand/` 放到其 skills 目录，保持 `SKILL.md` 与 `references/`、`scripts/` 同级。核心逻辑纯 Python 标准库，Python 3.9+。

## 使用

- 直接说一个愿望，例如「帮我画一张雨夜便利店，微缩模型质感」，由 agent 读取 skill 后扩写。
- 第一层自动扩写，零提问；想校准方向时说「开第二层」或「交互式智能扩写」。
- 说「切回自动扩写 / 切回第一层 / 关掉互动」可回到第一层。
- 说「看看我的偏好 / 我的偏好」查看已存偏好；说「清空我的偏好」清空。

偏好只存在本机单文件：`~/.wish-expand/preferences.jsonl`，不上传、不建服务。

## 目录

```
wish-expand/
├── SKILL.md                     # 规则、流程、固定话术（含 R24 自动选档）
├── references/                  # 三类模板、偏好 JSONL、模型档位、查均值、第二层协议
├── scripts/                     # validate_output.py / prefs.py / search_means.py
├── schema/                      # 输出与偏好行结构校验
└── tests/test_hard_checks.py    # 硬规则/结构测试
```

## 校验

```bash
python3 wish-expand/tests/test_hard_checks.py
python3 wish-expand/scripts/validate_output.py --selftest
```

测试覆盖规则结构、schema、原话保真、补项溯源、硬边界和偏好 JSONL；**不代表语义效果评测**。同一批愿望开/关 skill 或本地/云端对比，仍需另行做效果评测。

## License

Apache-2.0。第三方依赖与素材（如使用 Three.js 的产物）由使用者自行保留其许可证与署名。
