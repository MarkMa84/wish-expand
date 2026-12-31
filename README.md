# wish-expand · 许愿扩写

**Wish Expand** · 给刚上手 AI 的人用的 prompt 扩写工具

## 是什么

wish-expand 是一个装在支持 Agent Skills 的 AI 工具里的 prompt 扩写工具。用户只说一句模糊愿望，它会把愿望扩写成一份可直接粘贴给 AI 使用的 prompt；只产出 prompt，不替用户执行目标工具。

## 能帮到谁

- **刚上手 AI 的人**：不知道该给 AI 什么格式、什么条件，先用它把愿望说清楚。
- **画图 / 写码 / 测模型的人**：同一套结构覆盖三类工具，输出直接可用。
- **想复用自己习惯的人**：互动中留下的稳定偏好，下次自动带出。

## 解决什么问题

AI 对多数人还是新事物：AI 能接受什么输入、在什么条件下更容易出好结果，大家并不了解。模糊的愿望直接交给 AI，结果往往泛泛，学习和试错成本都高。

wish-expand 在保留用户原话的前提下，参照公开的通用做法，把模糊愿望做有边界扩写，转译成 AI 更容易理解和执行的 prompt，让新手更快拿到相对满意的结果。

## 安装

把 `wish-expand/` 放到你的 Agent Skills 目录。以 DSH 为例：

```bash
mkdir -p ~/.dsh/skills
ln -s /path/to/wish-expand ~/.dsh/skills/wish-expand
```

其他支持 Agent Skills 的工具，保持 `SKILL.md` 与 `references/`、`scripts/` 同级。核心逻辑只用 Python 标准库，Python 3.9+。

## 使用

- 直接说一个愿望，例如「帮我画一张雨夜便利店，微缩模型质感」。
- 默认自动扩写，零提问；想校准方向时说「开第二层」或「交互式智能扩写」。
- 说「切回自动扩写」可回到默认模式；说「看看我的偏好」查看已存偏好。

## License

Apache-2.0。第三方依赖与素材由使用者保留其许可证与署名。
