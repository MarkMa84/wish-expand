# 偏好记忆：本地单文件 JSONL 全规则（R6）

## 路径与文件

- 固定：`~/.wish-expand/preferences.jsonl`（当前 OS 用户 home；Windows `%USERPROFILE%\.wish-expand\preferences.jsonl`）。
- 单用户单文件：不按项目/会话/工具类型拆分；不建数据库/索引/缓存文件；不放 skill 本体或项目成果目录；卸载重装不丢。
- 目录 `~/.wish-expand/` 首次写入时创建，权限 0700。
- 编码：UTF-8 无 BOM、LF；每行一个独立 JSON 对象（单行、不 pretty-print）；文件末尾保留换行。
- 测试用隔离文件：`WISH_EXPAND_PREFS=/tmp/xxx.jsonl` 或 `--path`，避免污染真实用户状态。

## 行格式（两种行，靠 type 区分，逐行 json.loads 即可解析）

**状态行**（`type="state"`，全文件 1 条，置首）：

```json
{"type":"state","schema":1,"mode":"auto","layer1_count":0,"hint_shown":false,"candidates":[],"updated_at":"2026-12-30T14:30:00+08:00"}
```

- `schema`：固定 1。`mode`：`auto`（默认）| `interactive`；新会话第一次使用强制回 `auto`。
- `layer1_count`：第一层成功交付累计（跨会话；第二层不算；满 5 触发告知）。
- `hint_shown`：开关提示是否已展示（每用户仅一次）。
- `candidates`：未升级候选（最多 5 条、30 天过期），元素 `{category,rule,scope,count,last_seen_at}`；不参与第一层套用。

**偏好行**（`type="pref"`，每条稳定偏好 1 行）：

```json
{"type":"pref","id":"p_ab12cd34","category":"style","rule":"画图默认用写实风格","scope":"image","source":"explicit_remember","evidence":"用户说以后画图都用写实风","created_at":"2026-12-30T14:20:00+08:00","updated_at":"2026-12-30T14:20:00+08:00"}
```

- `id`：`p_`+8 位十六进制；手改缺 id 时加载器按 `category|scope|rule` 哈希补生。
- `category`：`style`|`detail_level`|`language`|`structure`|`constraint`|`other`（未知归 other）。
- `rule`：可复用规则短句 ≤120 字；**禁止写具体愿望主体/一次性细节**。
- `scope`：`image`|`code`|`model_test`|`all`。
- `source`：`explicit_remember` > `repeated_correction` > `manual`（合并时取强）。
- `evidence`：可解释依据 ≤120 字；不抄愿望细节、不存聊天全文。

## 容量与清理（硬上限，脚本常量，无用户配置项）

- 偏好 ≤ **50** 条（MAX_PREFS）；文件 ≤ **16384 字节**（MAX_FILE_BYTES）；候选 ≤5 条/30 天；rule/evidence ≤120 字。
- **去重合并**：同 `category+scope` 且规范化 rule 相同（去空白、英文不区分大小写）→ 只留 1 条，合并时间/evidence，source 取强。
- **冲突更新**：同 `category+scope` 下新规则推翻旧规则（"英文"→"以后都中文"）→ `replace-pref` 替换旧条目，不并存；可叠加的不同维度（"写实"+"胶片感"）保留两条。单次愿望里的临时冲突不算长期纠正。
- **淘汰**：仍超限时按 `updated_at` 最旧优先（并列按 id 字典序）逐条淘汰；刚记住的优先保留；极端情况先清候选、截短 evidence；状态行不丢；不发通知不报错。

## 提取规则（只学第二层；第一层只读不写偏好条目）

升级路径（满足其一才写 pref 行）：

1. 用户明确说「记住这个 / 以后都这样 / 以后默认…」且内容可复用 → `add-pref --source explicit_remember`。用户说"记住"但内容是一次性愿望细节（"记住这次加海鸥"）→ 不写。
2. 反复纠正成同一偏好：同一 `category+scope+规范化rule` 跨轮次（可跨会话）累计 ≥2 次 → `correct` 自动升级 `repeated_correction` 并移除候选；第 1 次只进候选 count=1。

**不记**：一次性愿望内容（"鹈鹕骑自行车""这次加海鸥""这次要 6 根手指"）；一次性情绪/偶发要求；拿不准的（宁缺勿滥，候选也不建）。

**推翻/遗忘**：用户明确否定旧偏好 → `replace-pref`；说「忘掉这个偏好/不要记这个」→ `forget --id`。

**可解释**：每条偏好带 category/rule/scope/source/evidence/时间；套用输出 `applied_preferences`（id/rule）；更新能说清来自哪次表达或纠正。

## 第二层偏好整理窗（5–10 轮，固定规则）

- **只在第二层互动模式累计**：每完成一轮互动调 `prefs.py interactive-round`；满 5 轮进入整理窗，最晚第 10 轮必须整理一次；整理完调 `extract-done` 清零窗口。3–5 轮太密，容易把一次性修复误记成偏好。
- **整理输入**：最近 5–10 轮用户反馈/纠正/称赞，不扫全聊天；先聚类，再分类：
  1. **稳定个人偏好**（跨任务可复用：风格、详细程度、语言、结构、硬约束等）→ 候选或偏好行。
  2. **任务/项目约束**（只是一次场景的细节修复、验收要求）→ 不留个人偏好，留在本次交付或对应规则。
  3. **通用工程规则**（物理、亮度、招牌品牌、背景位置等）→ 归母本 skill 规则，不进个人偏好。
- **先泛化再写入**：把具体抱怨写成可迁移原则（例：「招牌要统一品牌系统、不要彩色拼盘」而不是「便利店招牌用深青+奶油」）；单次观察只进候选，用户明确说「记住/以后都这样」或跨轮累计 ≥2 次才升级为 pref；拿不准不写。
- **整理输出**：最多 3 条候选/偏好；去重、冲突按原有规则处理；evidence 写清来自哪一轮/哪句概括，不抄聊天全文。整理结束向用户报一句「本轮整理了 X 条偏好/候选」，不把整理过程刷屏。
- **不改原话优先**：偏好只是默认值；用户当前原话仍高于偏好，单次冲突不删偏好。

## 命令速查（scripts/prefs.py）

| 场景 | 命令 |
|---|---|
| 新会话开始 | `session-start`（强制 mode=auto） |
| 读状态+偏好 | `load` |
| 切层 | `set-mode --mode interactive/auto` |
| 第一层成功交付 | `success`（计数+1；hint_needed=true 时按固定话术提示一次） |
| 第二层完成一轮互动 | `interactive-round`（累计轮次；返回 extract_due / extract_urgent） |
| 完成偏好整理 | `extract-done`（清窗口计数；记录 extract_count / last_extract_at） |
| 吐槽/主动开层触发 | `hint --trigger complaint/interactive` |
| 写偏好 | `add-pref --category C --scope S --rule R --source S --evidence E` |
| 冲突替换 | `replace-pref … --replace-id <旧id>` 或 `--same-scope` |
| 反复纠正 | `correct --category C --scope S --rule R` |
| 忘掉 | `forget --id <id>` |
| 查看（触发词「看看我的偏好/我的偏好」） | `view`（人话列出，不写文件；空则说明暂无） |
| 清空（触发词「清空我的偏好/忘掉我的偏好」） | `clear-prefs`（删 pref+candidates，保留 layer1_count/hint_shown；之后第一层纯均值） |

用户手删整个文件 = 全部状态重置；也可按行格式手改/手删单条，加载器容错。

## 容错与降级（6.5）

- 缺文件/空文件 → 空状态（auto/0/false/无偏好），不报错；首次写入才创建。
- 坏行（非法 JSON/非对象/未知 type/>4KB）→ 跳过继续用其余有效行；下次写入规范化丢弃坏行。
- BOM/CRLF → 可读；写回一律 UTF-8 无 BOM＋LF。
- 状态行缺失/缺字段 → 安全默认值下次写入补建；多状态行取最后一条有效；mode 非法→auto；计数非法→0；hint_shown 非法→false；候选坏元素丢弃。
- 偏好行：最低可用 = 非空 rule（≤120 截断）＋合法 scope；缺 rule/scope 非法 → 跳过；缺 category→other；缺 source→manual；缺 id→哈希补生；缺时间→文件 mtime 或当前时间；重复 id→最后一条有效行生效；未知字段忽略。
- 手改超 50 条/>16KB → 读入尽量保留，写回按淘汰规则达标；全坏 → 空偏好+安全默认，第一层仍可用。
- 读写失败（权限/磁盘）→ 不崩溃，一条简短提示，本轮按无状态继续；写用同目录临时文件+原子替换（失败降级直接写）；单行损坏不影响其他偏好。
