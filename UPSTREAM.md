# Upstream

## 2026-12-06 · 个人账号的技能资源读取

补丁 `0042-account-skill-resource-reads.patch` 接在 0041 后。普通账号会话按本轮原生技能快照、PluginStore 当前安装版本及系统技能目录生成具体技能包的只读授权。账号 Runtime 的用户技能按原生发现根核验，兼容安装按 Host 登记的具体目录核验，安装回执和停用标记保持私有。工作区、网络和审批沿用账号的命名权限配置。下一轮和恢复会话时重新计算。回退使用前一份内容寻址的 Runtime 与配套来源锁。

## 2026-12-04 · 个人账号与原生 Full 审批顺序

补丁 `0041-native-full-tool-approval.patch` 将已确认的个人账号 Full 选择传入 Codex 原生 MCP 审批判断。所有已准入工具共用本轮授权，先处理 Full，再处理逐工具询问与记忆。服务内的空确认表单沿用原生判断，有字段的表单和外部身份验证保留原协议。市场调用仍须独立的单笔派发回执。账号文件隔离使用原有资源配置。

## 2026-12-04 · 个人账号的 MCP 工具审批

补丁 `0040-account-mcp-tool-approval.patch` 在工具调用时读取本轮的账号完全访问配置。它处理已登记的市场调用和 Host 管理的本机工具，保留原生逐工具审批配置、权限钩子和市场单笔回执。账号私有目录仍由原文件策略保护。构建入口为 `scripts/build-native-skill-marketplace.sh`。

## 2026-11-25 · Responses 历史输入

日常候选在 0038 之后重放 `0039-empty-assistant-replay.patch`。所有使用共用 Responses 请求构造器的模型均在发送前整理助手文本，原始历史可继续用于恢复与审计。沿用固定上游和 `scripts/build-native-skill-marketplace.sh` 的内容寻址构建流程。

2026-11-24 · FEAT-175 · `0038-minimax-search-source-titles.patch` requests per-call URLs on the managed MiniMax-M3 Responses path. The stream matches answer titles against the exact URLs of each search in that response. Public message completion or turn completion carries bounded display metadata. Native history applies the same updates to the original search IDs. Build through `scripts/build-native-skill-marketplace.sh`.

2026-11-24 · FEAT-175 · `0037-idle-review-publication.patch` follows the hosted-search overlay on the fixed upstream. An idle evidence review may return a private, schema-constrained delivery decision or invoke an existing native tool. Native publication checks complete commentary against the updates already sent for this user input. Original provider items remain available to the model and the rollout. Build with `scripts/build-native-skill-marketplace.sh`. Roll back with the previous matching Runtime and consumer pins.

2026-11-24 · FEAT-175 · `0036-hosted-search-followup.patch` follows the scoped Fetch and answer-context overlays on `rust-v0.144.6`. In opted-in Kimi ordinary chat, a completed hosted search moves the next sampling request into evidence review. A native function can name a missing fact and a targeted query to make the existing hosted capability available for one more sampling request. The canonical build is `scripts/build-native-skill-marketplace.sh`. The previous artifact and its matching consumer pins support rollback after normal shutdown.

2026-11-23 adds `0033-native-mcp-call-receipt.patch` to the local market adapter.
The ordinary native MCP tool-call policy evaluates the original annotations,
tool configuration, hooks, session choices and reviewer. A private per-call owner
receipt binds its outcome to the registered tool and arguments at dispatch.
The candidate is built by `scripts/build-native-skill-marketplace.sh`.


2026-11-22 FEAT-157 appends `0032-native-market-approval.patch` after the
0031 market turn admission overlay on `rust-v0.144.6`. The canonical
`scripts/build-native-skill-marketplace.sh` build produces 276 stable
app-server schemas. The approval adapter uses the existing MCP elicitation
wire, Guardian and native tool approval configuration. The scoped owner
callback requires Market Broker Control 0.10.0 and a paired Host and Desktop.

2026-11-13 FEAT-174 appends the authorized 0025 native local Skill marketplace
policy/state/refresh overlay after 0024. The fixed upstream and canonical source
remain unchanged. Local-only source admission and explicit refresh reuse native
PluginStore, configuration, Skill loading and refresh machinery. See
`docs/native-skill-marketplace.md`; canonical build:
`scripts/build-native-skill-marketplace.sh`. Local candidate only; no release.

2026-11-09 FEAT-171 appends the authorized 0024 cooperative-only execution
cleanup overlay after 0023. Canonical upstream remains unchanged; retained
artifacts are not overwritten. See `docs/document-runtime.md` and the canonical
`scripts/build-document-runtime.sh` entry. This is a local candidate, not a release.

2026-11-05 native-public-messages r2 appends 0017 after the retained 0016 candidate.
It validates the existing one-declaration-per-Item contract after a real provider
returned a scripted opening/final transcript inside one Item. Reuse the native
tagged-line parser for bounded streaming cleanup; keep raw Items, quoted/code
examples and native phase authority. Multiple unquoted declarations cannot drive
normal continuation. Canonical entry: `scripts/build-native-public-messages-r2.sh`.
See `docs/native-public-messages-r2.md`; no new wire shape, loop or permissions.

2026-11-05 native-public-messages candidate appends the Owner-approved 0016
after 0015. A model-authored, bounded first-line declaration can supply public
message phase and same-turn continuation to the existing native loop. Raw
Provider Items and native phase/end_turn facts are retained; no Host loop,
permissions change, external hook activation or data migration is introduced.
See `docs/native-public-messages.md`; canonical entry is
`scripts/build-native-public-messages.sh`, with a separate retained artifact.

2026-11-04 public-progress-completion candidate appends only the Owner-approved
`0015-public-progress-completion.patch` after 0014. It extends the existing bounded
completion classifier for unphased writing preambles; native message/response/turn
and `end_turn=false` continuation remain unchanged. The separate canonical build
is `scripts/build-public-progress-completion.sh`; see `docs/public-progress-completion.md`.

2026-11-01 execution guard candidate retains the fixed upstream and complete r5
patch chain, then appends `0012-web-retrieval-execution-guard.patch`. It reuses the
tool dispatcher and per-turn ExtensionData for pre-execution checks. The canonical
build is `scripts/build-web-retrieval-guard.sh`; original r5 artifacts are retained.
See `docs/web-retrieval-execution-guard.md` for scope and validation limits.

FEAT-164 r2 (2026-10-25) keeps the fixed upstream and original candidate patches intact. Its separate canonical build appends `chat-models/0008-feat-164-kimi-responses-include.patch` after 0007 to align K3.1 Pro's request include values with the official Responses enum. This is a semantic provider adaptation, not an app-server schema change. See `docs/kimi-k31-pro-candidate.md`; real G2V remains unqualified pending actual evidence.

## 固定版本

| 字段 | 值 |
|---|---|
| upstream remote | `https://github.com/openai/codex.git` |
| fork remote | `https://github.com/36Dge/yijie-codex.git` |
| pinned tag | `rust-v0.144.6` |
| pinned commit | `5d1fbf26c43abc65a203928b2e31561cb039e06d` |
| Runtime version | `0.144.6` |
| Rust toolchain | `1.95.0` |
| primary release target | `aarch64-apple-darwin` |
| synchronized at | `2026-07-21` |

机器可读值位于 `.yijie/upstream.env`。tag 必须解析到上表完整 commit，否则同步失败。

## 源码策略

- 将固定 commit 的 `codex-rs/` 子树物化到本仓库 `codex-rs/`；
- 同时保留上游根目录 `LICENSE` 和 `NOTICE`；
- 不导入 Codex 的 IDE extension、cloud 或其它非 Runtime 源码；
- 同步时通过临时目录生成候选源码，内容一致时保持幂等，内容不一致且目标存在本地改动时拒绝覆盖；
- `scripts/verify-upstream-source.sh` 使用上游 Git object 对 `codex-rs/`、`LICENSE` 和 `NOTICE` 做字节级比较，忽略本地 `target/` 构建缓存。

## Patch 顺序

固定上游源码物化保持零漂移。构建时按文件名字典序向临时工作区应用：

1. `0001-feat-126-filter-persistent-diagnostics.patch`：阻止路径承载的 HTTP、stream、shell、feedback、rollout、core util 和根级 app-server 配置诊断进入本地 SQLite；保留经审查的 state 与 app-server 子 target 日志。该 patch 不改变 app-server schema 或 transport。
2. `0002-feat-136-unified-exec-pre-emitter-command-lifecycle.patch`：基于同一上游 `rust-v0.144.6` / `5d1fbf26c43abc65a203928b2e31561cb039e06d`，并以此前易界 Runtime commit `0ce5902ed400866be0196886bb78f693a004d68d` 为 candidate 起点，修复 unified exec 在 early sandbox-denial 检测后、既有 emitter 创建前直接返回，导致 Command lifecycle 从 Runtime→Host→Desktop 链路消失的问题。它只在最终 `SandboxDenied` 返回分支，以相同 call/process identity 依次发布 canonical `item/started`（`inProgress`）和 `item/completed`（`failed`，保留 nonzero exit code、duration 与聚合输出），随后返回原错误；不删除检测、不改变 ToolOrchestrator retry/approval、sandbox 或权限语义，也不制造 Tool producer。
3. `0003-feat-137-stable-sandbox-provenance.patch`：为 stable `item/commandExecution/requestApproval` 增加必填 `sandboxPermissions`。字段只允许 Runtime 已有枚举 `use_default`、`require_escalated`、`with_additional_permissions`，并从 shell/unified-exec tool request 经 `ExecApprovalRequestEvent` 原样传递到 app-server stable wire；不改变执行权限、审批决策或 public v6 API。
4. `0004-feat-137-deterministic-approval-producer.patch`：默认关闭；仅当 Host 在 exact Owner-run D4 进程显式设置 `YIJIE_FEAT137_DETERMINISTIC_APPROVAL_PRODUCER=1` 时，每个新 user turn 首步只向 Provider 暴露一个 zero-argument、strict、closed `exec_command`，强制 `tool_choice=required` 且禁止 parallel。gate-on 的 raw Added/argument delta 在 client `items_added`、`LastResponse`、rollout trace、session telemetry/history/hooks/OTEL/dispatch 前抑制；首个 exact plain/nonempty-call-id Done 原子接纳并替换为唯一固定的 `use_default` 只读仓库检查，handler 再验证相同 call-id 与 one-shot lifecycle。无 admitted Done 的 Provider terminal、hidden/namespaced/empty-id/duplicate/后续 tool call 或未完成 handler 均 stable fail；fatal 直接丢弃未 poll tool future。首 call 后同一 TurnContext 即使收到 steer 仍保持 no-tools/auto。gate-on 在 hook/plugin 与 MCP extension contributor 之前返回空 surface，managed profile 必须显式关闭 hooks/plugins/apps/tool search，configured/runtime/effective MCP server 与 connector 均为零。shell snapshot capture 禁用；direct、exec-server、override 与 no-snapshot non-login wrapper 精确移除 reviewed private credential/gate/startup-file names。不提升权限、不修改审批/执行决定，也不改变 public v6 或 stable app-server schema。

`0002` 的 `contract-impact = semantic`：可观察的失败生命周期被补齐，但 stable wire 类型和字段 shape 不变。隔离 release build、Schema 生成和逐文件比较已确认仍为 267 个 stable JSON 文件且无 tracked diff。

`0004` 的 `contract-impact = semantic`：stable wire shape 不变，但显式 D4 gate 开启时的 Provider 工具可见性、turn-scoped admission/lifecycle、hook/plugin/MCP surface、wire logging 与 child-process environment 发生受限变化；gate 关闭时 tools、`tool_choice=auto`、parallel、Provider item/arguments、MCP composition、hook/plugin discovery 和环境 map/policy 均保持原结构/字节值。

patch 的相对路径和 SHA-256 进入 Runtime manifest。管理脚本只接受上述 `0001` → `0002` → `0003` → `0004` 精确名称与顺序，拒绝缺失、重命名、额外或乱序 patch。`make apply-patches` 必须从上述固定 commit 独立重放成功，且不得修改 canonical `codex-rs/` 物化目录。

`0002` 的回滚必须恢复此前受支持的 Runtime commit `0ce5902ed400866be0196886bb78f693a004d68d` 及其匹配的 Contracts provenance；若从 candidate 删除 patch，也必须在同一治理变更中同步 allowlist、manifest 和文档，不能临时跳过。下一次上游升级只有在新上游已经原生保证 early sandbox-denial 对同一 Command 恰好发布一次 canonical started/failed terminal、focused core/protocol 与下游 reconciliation 回归通过、Schema 和权限语义完成复核后，才可删除 `0002` 并重新 pin Runtime/Contracts。

## Release lock 正规化

此 release tag 的 `workspace.package.version` 是 `0.144.6`，但上游 `Cargo.lock` 中 132 个本地 workspace package 仍记录为 `0.0.0`。直接执行 `cargo build --locked` 会失败。

构建脚本不会修改上游 lockfile，而是在临时、从固定 commit 重新物化的构建工作树中执行目标平台解析。`verify-release-lock-drift.py` 要求解析结果与上游 lock 的唯一差异是本地 workspace package 的 `0.0.0 -> 0.144.6`；其它任何依赖或 checksum 漂移都会使构建失败。两个 lock 的 SHA-256 会进入构建报告和 Runtime manifest。

## 兼容性结论

既有单 patch Baseline 0 在 `2026-07-21` 对 macOS Apple Silicon 完成：

- 固定源码零漂移和单 patch 重放：通过；
- `codex-cli 0.144.6` release 构建：通过；
- stable app-server JSON Schema 生成：267 个文件；
- Schema 独立重生成一致性：通过；
- 无凭据 JSONL-over-stdio `initialize` / `initialized` 握手：通过；
- manifest、binary SHA-256、Schema tree SHA-256 和 lock 正规化记录：已生成。

未包含真实模型 turn、MCP 工具调用、审批链、Agent Host 事件映射、Desktop sidecar 签名或 cloud runner 验证。

FEAT-136 双 patch candidate 当前已通过：

- focused `codex-core` early sandbox-denial lifecycle 回归；
- 4 个 safe fake exec-server 场景，包括最终 direct denial、legacy exit metadata 和 replay gap；
- focused `codex-app-server-protocol` canonical v2 Command mapping 回归；
- `cargo fmt --all -- --check` 以及 `codex-core` / `codex-app-server-protocol` scoped `clippy --no-deps -D warnings`；
- `scripts/test-fork-management.sh`，包括严格双 patch allowlist、独立重放和 wrapper 单元/安全门禁；
- Rust `1.95.0` macOS Apple Silicon release build、267-file Schema 生成与逐文件零差异比较；
- normal-EOF app-server stdio `initialize` / `initialized`、双补丁 artifact manifest 与 Runtime→Contracts 双向兼容检查。

尚未完成 Contracts 新 immutable candidate、Host/Desktop 精确 repin 及 Runtime→Host→Desktop conformance。旧 Contracts commit `3c3000a6fbe2f08ab2131a463a1691e867d661b1` 仍记录此前 Runtime provenance；必须由新的 Contracts candidate 精确 repin 新 Runtime immutable commit 和已确认 Schema digest。Tool D4 保持 `BLOCKED/NOT RUN`。
# FEAT-155 input-only candidate supplement

## 2026-11-03 execution-progress local candidate

Owner authorized implementation after the native-reuse audit. The upstream pin and canonical subtree remain unchanged. New `chat-models/0014-execution-progress.patch` observes accepted native plan updates and routes repeated unchanged plans through the existing bounded answer finalizer. Native `rollout_budget`, context compaction, token reminders and explicit Goal budgets are reused rather than reimplemented. The canonical build writes only the new `execution-progress-v1` artifact and retains earlier binaries. See [reuse matrix and lifecycle boundaries](docs/execution-progress.md); activation requires verified schema and exact consumer provenance.

2026-09-19: the upstream pin and canonical `codex-rs/` subtree remain unchanged. The separately built input-only candidate applies the two active patches followed by `.yijie/patches/input-only/0003-input-only-execution.patch`. Its schema and binary live in dedicated candidate directories and must be projected through Contracts before Host activation. See [native restriction](docs/input-only-execution.md). Existing historical baseline statements below retain their original meaning.

## FEAT-156 Kimi compatibility candidate (2026-10-02)

Owner explicitly authorized restoring upstream `tool_choice="auto"` after the input-only patch, while retaining its empty advertised/executable tools, input-only admission, non-text output rejection, sandbox, permissions and extension restrictions. `.yijie/patches/chat-models/0004-feat-156-upstream-tool-choice.patch` changes only the Responses request value in `core/src/client.rs`. Upstream tag/commit, transport and toolchain are unchanged. Ordinary nonempty-tool requests already use auto.

`make chat-models-build` replays the active 0001/0002/input-only 0003/new 0004 in a temporary source workspace. It reuses the existing `codex-rs/target` cache (approximately 24 GiB); it does not copy or create another target cache. Candidate binary, manifest, resolved lock and 269 regenerated schemas are stored separately under `.yijie/build/chat-models/aarch64-apple-darwin/`. Existing fixed input-only and FEAT-136 artifacts are retained. The command refuses to overwrite an existing new candidate.

The new schema tree must equal the input-only authority byte for byte. Contracts imports a separate `runtime-chat-models` artifact projection; existing input-only source locks remain intact. Host accepts only exact artifact pins and continues checking each draft's live native policy. Rollback selects the preserved fixed artifact and disables new Kimi draft writes, retaining historical readers. No automatic fallback or provider proxy parameter rewrite is introduced.

The parameter change is semantic; the complete FEAT-156 candidate retains its conservative breaking classification because exact artifact pins change. This local working-tree candidate is not a release or immutable Git promotion. Actual build, schema and paid verification results are recorded in the FEAT-156 package.


## FEAT-156 流式参数候选（2026-10-02）

Owner已明确批准最小流式兼容补丁 `chat-models/0005-feat-156-terminal-tool-arguments.patch`（semantic）。固定上游与0001/0002/input-only0003/已批准0004保持。仅在中间function_call完成Item参数为空时暂存后续事件，等完整response.completed后校验Item索引、ID、callID、函数名、namespace、有效JSON对象及参数增量一致，再按原顺序进入工具处理。非空参数继续流式处理；未获完整一致终态时安全错误，不执行空/猜测参数。缓冲有界，不新增权限或工具，input-only原拒绝路径保持。

新候选由 `make chat-model-stream-build` 生成到 `.yijie/build/chat-models-stream-args/aarch64-apple-darwin/`，复用原 `codex-rs/target`。原input-only和chat-models产物不覆盖；原始codex-rs子树不修改。`make chat-model-stream-test`检验重放/逆向、schema和正常EOF握手。实际构建/资格结果及精确hash以FEAT-156 evidence为准，不能把本说明当已通过或已发布。
# 2026-10-23 原生搜索来源候选

固定上游不变。新增可重放 `0006-native-web-search-sources.patch`，复用现有构建入口的
`--web-search-sources` 选项与独立产物目录；旧产物保留。详情见
[原生搜索来源候选](docs/native-web-search-sources.md)。未发布，真实资格以本轮证据为准。

## FEAT-164 isolated Kimi K3.1 Pro candidate (2026-10-24)

Owner confirmed the FEAT-164 implementation plan. Preserve the upstream version and patches 0001–0006, then apply `chat-models/0007-feat-164-kimi-k31-pro.patch` only in the new canonical temporary build. It refuses retired K3 Responses requests and enables real search-source inclusion for K3.1 Pro; historical text, permission and app-server schema semantics remain unchanged. `bash scripts/build-kimi-k31-pro.sh` produces the independent `kimi-k31-pro-r1` artifact and validates ordinary request construction, schema equality and normal EOF. Existing Runtime artifacts and current Host/Desktop pins are not replaced. Actual qualification is recorded in the FEAT-164 implementation evidence, not inferred from this entry. See [candidate details](docs/kimi-k31-pro-candidate.md).

## FEAT-164 r3 native failure terminal candidate (2026-10-25)

Owner explicitly authorized the minimal core/patch repair and Contract First consumer projection. Independent `0009-feat-164-native-failure-terminals.patch` follows the retained r2 eight-patch chain. It preserves an errored native agent through TurnComplete, resets on TurnStarted, retains cancellation behavior, and ignores errors that do not affect the turn. Rollout persists only turn-affecting ErrorEvent facts with a fixed generic message and existing typed error code; original error prose is never copied to durable history. Both ordinary and metrics-enabled persistence paths use the same sanitizer. Existing history readers already recognize this unchanged event shape. No old rollout is rewritten.

Increment contract-impact=semantic pending directional conformance; complete FEAT-164 remains breaking. No app-server field/type change, authentication, approval, sandbox, provider retry or database migration. Canonical upstream stays byte-identical; only disposable build trees receive the patch. `make kimi-k31-pro-r3-check` runs safe focused tests and scoped clippy; `make kimi-k31-pro-r3-build` writes a new non-overwritable `.yijie/build/kimi-k31-pro-r3/` artifact, verifies canonical schema against retained r2, and performs normal-EOF handshake. The retained r2/legacy binaries and generators are unchanged. Qualification results and immutable downstream pins must be completed before use; this is not a release or full FEAT-164 acceptance.

### r4 review correction

Review of r3 found that turn-level post-filter byte totals still reused the raw error length while batch totals counted the sanitized ErrorEvent. Preserve the r3 source/0009 and artifact, and add the minimal `0010-feat-164-sanitized-persistence-metrics.patch`: keep pre-filter lengths, carry persisted lengths separately, and use them for turn post-filter totals. This does not add a new public event, telemetry field or permission. An ordinary failure-fact regression compares actual serialized persisted bytes with both batch and turn totals. Independent r4 canonical build/check/manifest use the exact ten-patch chain and a new non-overwritable output directory. r3 is not promoted or consumed downstream.

## FEAT-164 r5 normal state shutdown candidate (2026-10-26)

Owner approved the minimal six-existing-file shutdown repair after report41 necessity review. Independent 0011 follows r4, retains the pinned upstream and all previous artifacts, and provides owned stdio RPC/thread/listener/log drain then the existing four-pool close. No manual checkpoint, WAL deletion, schema, model, permission or core execution change. See [scope, source validation and rollback](docs/feat164-graceful-state-close.md). Build/schema/consumer qualification remains separately required; not activation or release.


## 2026-11-01 普通回答完成检查候选

用户授权修复只有过程说明就结束的问题。新增可重放 `chat-models/0013-answer-completion.patch`，接在完整网页检索约束链之后；上游 codex-rs 子树保持原样。Host 指令显式启用的普通轮次在原 turn loop 内最多补答两次，补答不允许新工具操作，仍缺结果则走既有失败终态。结构化输出和其他消费者默认不启用，无新增权限或协议形状。构建复用既有源码/缓存，产物为 `.yijie/build/answer-completion-v1/aarch64-apple-darwin`，旧 Runtime 不覆盖。验证与兼容范围见 `docs/answer-completion.md`。

## 2026-11-05 原生公开消息 r3 声明拼写修复

Owner 批准的限定适配候选继续复用相同上游和执行机制。真实 MiniMax 用启用标记的
连字符命名声明 commentary，r2 仅识别点号命名，导致第二条消息 unknown 并提前结束；
已在原 r2 二进制上用普通回环复现。0018 只扩展既有声明解析为两种明确的 v1 拼写，
不做模糊阶段猜测，流式与完成态共用来源，跨拼写的多声明仍不触发续行。原始记录、
权限、模型设置和两个补答上限不改。详见 `docs/native-public-messages-r3.md`。

canonical r3 继续复用 `.local/web-retrieval-guard/workspace` 和 `codex-rs/target`，
不另建大型 target；r1/r2 制品保留。构建和消费者同源验证需完成后才能正常接入，
不得把单个真实 Kimi 三阶段样本或离线通过记为两家生成覆盖率达标。

FEAT-168 adds an independently opt-in local Host image candidate on the native-public-messages-r3 patch chain. The upstream commit remains fixed. Build with `bash scripts/build-host-images.sh`; candidate provenance and scopes are recorded in `docs/host-images.md`.

## FEAT-169 问答与上下文工具候选（2026-11-08）

固定上游不变。在原四组 0020/0021 后增加独立 0022；不直接修改 codex-rs/。
`build-interaction-tools.sh` 构建独立来源目录并生成 canonical app-server/config schema。
策略与安全边界见 [两组工具适配](docs/user-input-context-tools.md)。它不是上游升级或发布。


## FEAT-170 原生 tool_search（2026-11-08）

0023 在0022之后新增受管Kimi function传输与既有CodeMode调用适配，检索/缓存/目录/执行仍复用原生。补齐线程搜索字段、完整定义历史和外部上下文保护；默认native路径及固定上游不变。独立候选fac52ad79cc7e0a379fc597a7ecfcee573205d38a60c9d0ed3a2e96871ab0f45，stable schema树不变；见[实现与验证边界](docs/tool-search.md)。未提交/发布，不覆盖原制品。

### FEAT-167 普通会话公开消息

chat-models/0028-public-message-publication.patch 叠加在 0027 之后。它修改配对 Runtime 的公开投影和 app-server 可选元数据，保留上游响应及模型上下文。新客户端协商 publication 2。Contracts 固定内容寻址产物和 canonical app-server schema 树。重建使用 scripts/build-native-skill-marketplace.sh。

## 2026-11-21 同线程模型切换

本地候选在 0028 之后重放 `0029-resume-after-terminal-error.patch`。上游版本与 app-server wire 保持原有定义。此项 `contract-impact = semantic`，修复 `thread/resume` 在已解除订阅的失败终态上应用配置的行为。Host 继续核对同一线程、模型、供应商及推理档位的原生回执。回退可重新选用上一个内容寻址的本地候选及其配对来源记录。

The local chat-model candidate adds 0030 for negotiated transient public-text
previews. It reuses the existing streamed declaration and assistant text parsers
for ordinary MiniMax-M3 and Kimi turns. Formal publication and saved history
remain controlled by 0028. Rebuild through scripts/build-native-skill-marketplace.sh.
