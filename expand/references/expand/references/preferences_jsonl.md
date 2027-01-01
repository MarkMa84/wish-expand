# 偏好记忆：本地单文件 JSONL

## 路径与文件

- 固定：`~/.wish-expand/preferences.jsonl`（Windows：`%USERPROFILE%\.wish-expand\preferences.jsonl`）。
- 单用户单文件，不按项目/会话拆分，不建数据库/索引/服务；卸载重装不丢。
- 目录 `~/.wish-expand/` 首次写入创建，权限 0700；UTF-8 无 BOM、LF，每行一个独立 JSON 对象。
- 测试用隔离文件：`WISH_EXPAND_PREFS=/tmp/xxx.jsonl` 或 `--path`。

## 行格式

状态行（`type="state"`，全文件 1 条，置首）：

```json
{"type":"state","schema":1,"mode":"auto","layer1_count":0,"hint_shown":false,"interactive_rounds":0,"extract_count":0,"candidates":[],"updated_at":"2026-12-30T14:30:00+08:00"}
```

- `mode`、`interactive_rounds`、`extract_count`、`layer1_count`、`hint_shown` 为旧流程兼容/保留字段；**现在是两个阶段（先出首版→邀请反馈→用户回应后校准），不靠这些字段切阶段，也不再用满 5 次/吐槽提示开关**。
- `candidates`：未升级候选（最多 5 条、30 天过期），元素 `{category,rule,scope,count,evidence,last_seen_at}`；是「偏好种子 + 模型缺陷透镜」，只作参考，不参与阶段一硬套用。

偏好行（`type="pref"`，每条稳定偏好 1 行）：

```json
{"type":"pref","id":"p_ab12cd34","category":"style","rule":"3D HTML 默认用写实材质","scope":"3d_html","source":"explicit_remember","evidence":"用户说以后 3D HTML 都用写实材质","created_at":"2026-12-30T14:20:00+08:00","updated_at":"2026-12-30T14:20:00+08:00"}
```

- `id`：`p_`+8 位十六进制；手改缺 id 时加载器按 `category|scope|rule` 哈希补生。
- `category`：`style`|`detail_level`|`language`|`structure`|`constraint`|`other`。
- `rule`：可复用规则短句 ≤120 字；不写具体愿望主体/一次性细节。
- `scope`：`3d_html`|`all`（兼容旧值 `image`/`code`/`model_test`）。
- `source`：`explicit_remember` > `repeated_correction` > `manual`。
- `evidence`：可解释依据 ≤120 字；不抄愿望细节、不存聊天全文。

## 容量与清理

- 偏好 ≤ 50 条；文件 ≤ 16384 字节；候选 ≤5 条/30 天；rule/evidence ≤120 字。
- **去重合并**：同 `category+scope` 且规范化 rule 相同 → 留 1 条，合并时间/evidence，source 取强。
- **冲突更新**：同 `category+scope` 下新规则推翻旧规则 → `replace-pref` 替换；可叠加的不同维度保留两条。单次愿望临时冲突不算长期纠正。
- **淘汰**：超限时按 `updated_at` 最旧优先逐条淘汰；刚记住的优先保留；状态行不丢。

## 提取规则

**反馈候选（两个阶段都执行）**：

- 用户带回来的缺陷、吐槽或修正，不管是一次性模型缺陷还是稳定习惯，先记候选；不要求用户说「记住」。
- 用 `correct --category C --scope S --rule R --evidence E`：`rule` 写成可复用的缺陷模式/约束（≤120 字），`evidence` 写用户原话或现象（≤120 字），不抄愿望主体/聊天全文。一次反馈记 1–3 条。
- 候选只是候选：单次不升 pref，不参与阶段一硬套用；候选同时作为模型缺陷的参考视角（下次出首版时读一眼，避免重复同类错误）。
- 同一 `category+scope+规范化 rule` 在两个不同任务累计 ≥2 次才由 `correct` 自动升级为 `repeated_correction`；用户明确说「记住」时走 `add-pref`。

升级路径（满足其一才写 pref 行）：

1. 用户明确说「记住这个 / 以后都这样 / 以后默认…」且内容可复用 → `add-pref --source explicit_remember`；**任何阶段都执行**。如果只是本次一次性愿望细节 → 不写。
2. 反复纠正成同一偏好：同一 `category+scope+规范化rule` 在**两个不同任务**中累计 ≥2 次 → `correct` 自动升级为 `repeated_correction` 并移除候选；同一任务连续纠正只记候选，不升级长期偏好。

**不记**：一次性愿望内容、一次性情绪/偶发要求、拿不准的内容。注意：用户反馈本身要进候选（见上），但不要把具体愿望主体/一次性场景写进 `rule` 或长期 pref。

**推翻/遗忘**：用户明确否定旧偏好 → `replace-pref`；说「忘掉这个偏好/不要记这个」→ `forget --id`。

**可解释**：每条偏好带 category/rule/scope/source/evidence/时间；套用输出 `applied_preferences`；更新能说清来自哪次表达或纠正。

## 阶段二当场整理

- 只在阶段二**用户确认后当场整理**最近反馈，最多写 3 条；不累计跨会话轮次窗口。
- 先聚类：稳定个人偏好 / 一次性任务约束 / 通用工程规则；只有第一类考虑写入。
- 先泛化再写入；单次只进候选；用户明确说记住或跨两个不同任务重复才升级为 pref。
- 不改原话优先：偏好只是默认值；当前原话仍高于偏好。

## 命令速查（scripts/prefs.py）

| 场景 | 命令 |
|---|---|
| 读偏好 | `load` |
| 阶段一成功交付（兼容计数） | `success`（旧计数，skill 不再据此弹开关提示） |
| 旧吐槽触发（兼容） | `hint --trigger complaint`（skill 不再使用） |
| 写偏好 | `add-pref --category C --scope 3d_html --rule R --source S --evidence E` |
| 冲突替换 | `replace-pref … --replace-id <旧id>` 或 `--same-scope` |
| 反馈进候选/反复纠正 | `correct --category C --scope 3d_html --rule R --evidence E` |
| 忘掉 | `forget --id <id>` |
| 查看 | `view`（人话列出，空则说明暂无） |
| 清空 | `clear-prefs`（删 pref+candidates，保留 layer1_count/hint_shown） |

用户手删整个文件 = 全部重置；也可按行格式手改/手删单条。

## 容错与降级

- 缺文件/空文件 → 空状态（无偏好），不报错；首次写入才创建。
- 坏行 → 跳过继续用其余有效行；下次写入规范化丢弃坏行。
- BOM/CRLF → 可读；写回一律 UTF-8 无 BOM＋LF。
- 状态行缺失/缺字段 → 安全默认值；多状态行取最后一条有效；旧 `mode` 非法→auto；计数非法→0；hint_shown 非法→false。
- 偏好行：最低可用 = 非空 rule（≤120 截断）＋合法 scope；缺 rule/scope 非法 → 跳过；缺 category→other；缺 source→manual；缺 id→哈希补生；重复 id→最后一条有效行生效；未知字段忽略。
- 读写失败 → 不崩溃、一条简短提示，本轮按无状态继续；写用同目录临时文件+原子替换。
