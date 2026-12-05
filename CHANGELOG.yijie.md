# Yijie Changelog

## 2026-12-06 · 已启用技能的随包文件

个人账号聊天可以按需打开已启用技能的主说明、规则、脚本和模板。授权范围是当前账号下的具体技能安装目录，程序继续使用原生文件系统沙箱。

## 2026-11-25 · 助手空文本重放

Runtime 在构造 Responses 请求时省略只有空白文本的助手消息，并移除混合助手消息中的零长度文本块。工具调用、工具结果与原始会话历史按原有格式保留。

## 2026-11-24 · MiniMax 网页搜索来源

MiniMax-M3 托管搜索完成时提供逐次网址。Runtime 在同一响应内比对回答引用，为原搜索项补充可唯一匹配的标题，实时通知和历史重放共用来源归属。

## 2026-11-24 · 杭州天气进度播报

Kimi 在空状态查询后的证据判断步骤可以直接选择交付，或调用现有工具补齐缺项。相同进度再次返回时，Runtime 保存供应商原文，在产生公开进度事件前识别复述。新增细节和明确的最终回答继续通过原有发布流程。

## 2026-11-24

Kimi 普通聊天收到托管搜索结果后，下一步依据已有材料作答。确有缺项时可以读已知来源，或给出待查事实和查询词，再使用一次原有的托管搜索。每条新的用户输入重新评估需求。重复进度和空目标查询沿用原生有界收尾。

## 2026-11-23

市场工具与普通 MCP 调用共用原生审批决策。受管网关在发送前核对同一请求的凭据引用、轮次、参数和一次性回执。


2026-11-13 FEAT-174 appends the authorized 0025 native local Skill marketplace
policy/state/refresh overlay after 0024. The fixed upstream and canonical source
remain unchanged. Local-only source admission and explicit refresh reuse native
PluginStore, configuration, Skill loading and refresh machinery. See
`docs/native-skill-marketplace.md`; canonical build:
`scripts/build-native-skill-marketplace.sh`. Local candidate only; no release.

## Unreleased

- FEAT-157 connects registered market calls to native MCP approval, Guardian,
  and confirmed full access. Session grants use the existing approval store
  across same-thread reconfiguration. Durable tool grants use native
  configuration, including cold reload and revocation. Each call still
  requires an acknowledgement from its owner before execution.

- Ordinary MiniMax and Kimi turns may negotiate live declared public-text previews
  with the paired desktop. Preview deltas have stable item identity and UTF-8 byte
  offsets. The final public phase, history and turn completion continue through
  the existing publication rules.

- FEAT-171: add the optional native `cooperative_only` process lifecycle policy
  and a separate content-addressed build. Retain live command ownership and
  output through normal stop; no force-kill fallback in this profile. Reuse
  native execution/approval/view_image. See `docs/document-runtime.md`.
  Reaudit: keep draining output after direct-child exit without signalling its
  retired process-group identity; three normal lifecycle tests cover this path.

- Accept both exact v1 public-message namespace spellings through 0018. The
  observed hyphen spelling now supplies the explicit model-declared phase,
  while unknown stages/versions remain unknown. Streaming, completed messages
  and mixed-declaration validation share the same constants; raw provider data,
  native phase/end_turn priority and existing bounded completion remain intact.
  Reuse the current build workspace and target cache. See
  `docs/native-public-messages-r3.md` for the reproduced failure and scope.

- Validate public-message declarations through the 0017 r2 overlay: one actual
  Item remains one public Item; additional unquoted control lines are removed
  from its public stream, ambiguous declared phase becomes unknown at completion,
  and it cannot request normal continuation. Raw provider data and quoted/code
  examples remain intact. Reuse the existing tagged-line parser and native
  snapshot replacement. See `docs/native-public-messages-r2.md`.

- Add the Owner-approved 0016 native public-message candidate. Project an
  explicit model-authored declaration through native Item/delta events while
  retaining original Provider messages in model history. Reuse the same turn
  loop, budget, cancellation and finalizer; very simple tasks may answer directly.
  Also close the observed unphased "我按…来写" completion fallback gap. No native
  phase/end_turn is fabricated in raw records. Qualification remains separate
  from implementation; see `docs/native-public-messages.md`.

- Extend the existing bounded answer finalizer for observed unphased writing
  preambles through the Owner-approved 0015 overlay. Preserve normal native
  continuation, tool/permission boundaries, two-recovery limit and history.
  Build a separate canonical candidate without replacing retained artifacts;
  see `docs/public-progress-completion.md` for scope and qualification.

- Add the Owner-authorized execution-progress candidate: accepted unchanged native plans enter the existing bounded answer finalizer. Reuse native rollout accounting, token/context reminders and explicit Goal budgets. No Host accounting engine or second execution loop; fixed upstream and previous Runtime artifacts remain intact. See `docs/execution-progress.md` for scope and pending qualification.

- Add the user-requested execution guard candidate: refuse local webpage fetching
  after retrieval and unchanged failed operations before tool execution, return
  Chinese reasons through existing warning/tool-result channels, retain local
  development operations and allow retries after relevant input changes. No new
  public RPC/schema or enabled external hooks; see `docs/web-retrieval-execution-guard.md`.

- FEAT-164 r2 adds a separate replayable 0008 patch to omit the OpenAI encrypted-content include only for Kimi K3.1 Pro, matching the official Responses include enum while preserving max reasoning, search sources, other models and response replay. The r1 artifacts remain intact; downstream repins and real qualification are required. See `docs/kimi-k31-pro-candidate.md`.

- Harden the Owner-authorized FEAT-137 `0004-feat-137-deterministic-approval-producer.patch` after live RCA. Under the exact D4 gate, raw tool Added/argument delta/Done payloads are suppressed or fixed before client `items_added`, `LastResponse`, rollout trace, session telemetry/history/hooks/OTEL/dispatch; a Provider terminal without the exact admitted call and a turn without the completed handler lifecycle fail with stable errors. Duplicate/hidden/invalid calls drop queued, unpolled tool work before approval/execute, and admitted state keeps same-turn steer/follow-up tools closed. Hook/plugin startup and ambient configured/plugin/extension/Apps MCP contributions are disabled before contributors run, producing zero configured/runtime/effective MCP servers and connectors. Shell snapshot capture is disabled and the no-snapshot non-login wrapper plus direct/exec-server policies remove only reviewed private credential/gate/startup-file names. Gate-off behavior, permissions, approval decisions, public v6, and stable app-server wire shape remain unchanged (`contract-impact = semantic`).
- Add the Owner-authorized FEAT-137 `0003-feat-137-stable-sandbox-provenance.patch`: stable `item/commandExecution/requestApproval` now requires `sandboxPermissions` (`use_default`, `require_escalated`, or `with_additional_permissions`) carried unchanged from the originating tool request through the core approval event to app-server. Execution authority, approval decisions, and the public v6 API remain unchanged.
- Require the exact ordered `0001` → `0002` → `0003` → `0004` overlay. The versioned Contracts v6 compatibility projection remains authoritative for stable provenance; `0004` adds no wire shape.
- Add the Owner-authorized FEAT-136 candidate patch `0002-feat-136-unified-exec-pre-emitter-command-lifecycle.patch` after FEAT-126 `0001`. It emits one canonical Command `item/started` followed by one failed `item/completed` when final early sandbox denial previously returned before emitter creation, while preserving the original error, nonzero exit details, retry/approval decisions, sandbox, and permissions.
- Classify the FEAT-136 Runtime change as `semantic`: isolated macOS Apple Silicon release build and schema regeneration confirm the stable app-server Schema remains 267 files with no tracked diff. Focused core, four safe fake exec-server scenarios, focused app-server-protocol, fmt, scoped clippy, fork-management, normal-EOF stdio smoke, and Runtime→Contracts checks pass; downstream Host/Desktop conformance is not yet claimed.
- Require the exact ordered `0001` → `0002` overlay in patch replay and Runtime manifests, and make the credential-free app-server smoke harness close by stdin EOF without terminate/kill fallback.
- Keep Contracts `3c3000a6fbe2f08ab2131a463a1691e867d661b1` as historical provenance only until a new immutable candidate repins the repaired Runtime and confirmed Schema digest. Tool D4 remains blocked and was not run.
- Add a replayable FEAT-126 Runtime patch that excludes path-bearing HTTP, stream, shell, rollout, core utility, and feedback diagnostic targets from persistent SQLite logs while retaining reviewed state and app-server sub-target logs.
- Bind the reviewed patch path and SHA-256 into the Runtime artifact manifest and apply it only inside disposable build workspaces.
- Add a bidirectional `yijie-contracts` compatibility gate that pins the Runtime source, stable Schema tree, and exact Agent Host method/notification projection while remaining optional for standalone checkouts.
- Ignore local `.DS_Store` metadata consistently in upstream sync and zero-patch source verification while retaining all substantive source-drift checks.
- Establish Runtime Baseline 0 on upstream `rust-v0.144.6` commit `5d1fbf26c43abc65a203928b2e31561cb039e06d`.
- Materialize the exact upstream `codex-rs/` subtree with Apache-2.0 license and notice files.
- Keep canonical `codex-rs/` byte-for-byte equal to upstream and verify any Yijie overlay independently.
- Add reproducible release build orchestration for macOS Apple Silicon and host-target CI.
- Audit the upstream release lock normalization without modifying the pinned source lockfile.
- Generate and canonicalize 267 stable app-server JSON Schema files.
- Add credential-free JSONL-over-stdio app-server handshake compatibility testing.
- Generate artifact manifests with source, binary, Schema, and build-lock SHA-256 records.
## FEAT-155 input-only candidate (2026-09-19)

Add an opt-in native text-input restriction with no executable tools, no task filesystem/network permissions, no inherited instructions/skills/hooks/MCP/plugin contributors, and a stable read-only policy query. Default ordinary behavior and the immutable upstream source remain unchanged. Build from the active two-patch baseline into a separate reproducible candidate; the retired FEAT-137 patch set is excluded. Qualification and downstream activation require actual native evidence and source-first Contracts projection. See [design and validation boundaries](docs/input-only-execution.md).

## FEAT-156 Kimi compatibility candidate (2026-10-02)

Owner explicitly authorized restoring upstream `tool_choice="auto"` after the input-only patch, while retaining its empty advertised/executable tools, input-only admission, non-text output rejection, sandbox, permissions and extension restrictions. `.yijie/patches/chat-models/0004-feat-156-upstream-tool-choice.patch` changes only the Responses request value in `core/src/client.rs`. Upstream tag/commit, transport and toolchain are unchanged. Ordinary nonempty-tool requests already use auto.

`make chat-models-build` replays the active 0001/0002/input-only 0003/new 0004 in a temporary source workspace. It reuses the existing `codex-rs/target` cache (approximately 24 GiB); it does not copy or create another target cache. Candidate binary, manifest, resolved lock and 269 regenerated schemas are stored separately under `.yijie/build/chat-models/aarch64-apple-darwin/`. Existing fixed input-only and FEAT-136 artifacts are retained. The command refuses to overwrite an existing new candidate.

The new schema tree must equal the input-only authority byte for byte. Contracts imports a separate `runtime-chat-models` artifact projection; existing input-only source locks remain intact. Host accepts only exact artifact pins and continues checking each draft's live native policy. Rollback selects the preserved fixed artifact and disables new Kimi draft writes, retaining historical readers. No automatic fallback or provider proxy parameter rewrite is introduced.

The parameter change is semantic; the complete FEAT-156 candidate retains its conservative breaking classification because exact artifact pins change. This local working-tree candidate is not a release or immutable Git promotion. Actual build, schema and paid verification results are recorded in the FEAT-156 package.


## FEAT-156 terminal tool arguments（2026-10-02）

Owner已明确批准最小流式兼容补丁 `chat-models/0005-feat-156-terminal-tool-arguments.patch`（semantic）。固定上游与0001/0002/input-only0003/已批准0004保持。仅在中间function_call完成Item参数为空时暂存后续事件，等完整response.completed后校验Item索引、ID、callID、函数名、namespace、有效JSON对象及参数增量一致，再按原顺序进入工具处理。非空参数继续流式处理；未获完整一致终态时安全错误，不执行空/猜测参数。缓冲有界，不新增权限或工具，input-only原拒绝路径保持。

新候选由 `make chat-model-stream-build` 生成到 `.yijie/build/chat-models-stream-args/aarch64-apple-darwin/`，复用原 `codex-rs/target`。原input-only和chat-models产物不覆盖；原始codex-rs子树不修改。`make chat-model-stream-test`检验重放/逆向、schema和正常EOF握手。实际构建/资格结果及精确hash以FEAT-156 evidence为准，不能把本说明当已通过或已发布。
# 2026-10-23 本地搜索来源候选

- 在现有 Responses/WebSearchAction 链路请求并保留真实搜索来源；不生成答案引用或进度。
- 独立补丁和构建产物，保留固定上游、权限策略与旧产物。详见 `docs/native-web-search-sources.md`。

## FEAT-164 isolated Kimi K3.1 Pro candidate (2026-10-24)

Owner confirmed the FEAT-164 implementation plan. Preserve the upstream version and patches 0001–0006, then apply `chat-models/0007-feat-164-kimi-k31-pro.patch` only in the new canonical temporary build. It refuses retired K3 Responses requests and enables real search-source inclusion for K3.1 Pro; historical text, permission and app-server schema semantics remain unchanged. `bash scripts/build-kimi-k31-pro.sh` produces the independent `kimi-k31-pro-r1` artifact and validates ordinary request construction, schema equality and normal EOF. Existing Runtime artifacts and current Host/Desktop pins are not replaced. Actual qualification is recorded in the FEAT-164 implementation evidence, not inferred from this entry. See [candidate details](docs/kimi-k31-pro-candidate.md).

## FEAT-164 r3 native failure terminal candidate (2026-10-25)

Owner explicitly authorized the minimal core/patch repair and Contract First consumer projection. Independent `0009-feat-164-native-failure-terminals.patch` follows the retained r2 eight-patch chain. It preserves an errored native agent through TurnComplete, resets on TurnStarted, retains cancellation behavior, and ignores errors that do not affect the turn. Rollout persists only turn-affecting ErrorEvent facts with a fixed generic message and existing typed error code; original error prose is never copied to durable history. Both ordinary and metrics-enabled persistence paths use the same sanitizer. Existing history readers already recognize this unchanged event shape. No old rollout is rewritten.

Increment contract-impact=semantic pending directional conformance; complete FEAT-164 remains breaking. No app-server field/type change, authentication, approval, sandbox, provider retry or database migration. Canonical upstream stays byte-identical; only disposable build trees receive the patch. `make kimi-k31-pro-r3-check` runs safe focused tests and scoped clippy; `make kimi-k31-pro-r3-build` writes a new non-overwritable `.yijie/build/kimi-k31-pro-r3/` artifact, verifies canonical schema against retained r2, and performs normal-EOF handshake. The retained r2/legacy binaries and generators are unchanged. Qualification results and immutable downstream pins must be completed before use; this is not a release or full FEAT-164 acceptance.

### r4 review correction

Review of r3 found that turn-level post-filter byte totals still reused the raw error length while batch totals counted the sanitized ErrorEvent. Preserve the r3 source/0009 and artifact, and add the minimal `0010-feat-164-sanitized-persistence-metrics.patch`: keep pre-filter lengths, carry persisted lengths separately, and use them for turn post-filter totals. This does not add a new public event, telemetry field or permission. An ordinary failure-fact regression compares actual serialized persisted bytes with both batch and turn totals. Independent r4 canonical build/check/manifest use the exact ten-patch chain and a new non-overwritable output directory. r3 is not promoted or consumed downstream.

Compatibility refinement: the overall increment is **breaking** under the conservative governance rule. Existing r2 history parsers can interpret the unchanged ErrorEvent shape, but that does not qualify the old writer: its persistence policy drops these failure facts when it passes them through a write/filter path. No older Runtime is permitted to write r4 history as a rollback. The supported fallback is the matching r4 Host/Desktop with Kimi execution paused and history retained. New-reader/old-history and the current exact producer/consumer pair require conformance; no mixed old-writer/new-history support is claimed, no old user history is rewritten, and no old Runtime is launched on a new data store.

## FEAT-164 r5 normal state shutdown candidate (2026-10-26)

Owner approved the minimal six-existing-file shutdown repair after report41 necessity review. Independent 0011 follows r4, retains the pinned upstream and all previous artifacts, and provides owned stdio RPC/thread/listener/log drain then the existing four-pool close. No manual checkpoint, WAL deletion, schema, model, permission or core execution change. See [scope, source validation and rollback](docs/feat164-graceful-state-close.md). Build/schema/consumer qualification remains separately required; not activation or release.


## 2026-11-01 普通回答完成检查候选

用户授权修复只有过程说明就结束的问题。新增可重放 `chat-models/0013-answer-completion.patch`，接在完整网页检索约束链之后；上游 codex-rs 子树保持原样。Host 指令显式启用的普通轮次在原 turn loop 内最多补答两次，补答不允许新工具操作，仍缺结果则走既有失败终态。结构化输出和其他消费者默认不启用，无新增权限或协议形状。构建复用既有源码/缓存，产物为 `.yijie/build/answer-completion-v1/aarch64-apple-darwin`，旧 Runtime 不覆盖。验证与兼容范围见 `docs/answer-completion.md`。

## FEAT-168 local image candidate

The native image executor can request one Host-managed generation on the existing app-server transport. See [Host image qualification](docs/host-images.md).

## 2026-11-08：原生问答与上下文工具本地候选

0022 补齐已有问答协议的自由输入与敏感标记，诊断预览不带答案，非根代理不声明问答工具。
复用原等待/响应/取消，不新增执行引擎。新增可选 reset_on_compact（默认 true）保留原默认；
易界 profile=false 保持普通摘要，显式 new_context 仍使用原生 fresh-window。
清理取消/新任务入口的待切换标记，防止跨轮遗留。见对应文档及元仓 FEAT-169 阶段记录。


## FEAT-170 原生 tool_search（2026-11-08）

0023 在0022之后新增受管Kimi function传输与既有CodeMode调用适配，检索/缓存/目录/执行仍复用原生。补齐线程搜索字段、完整定义历史和外部上下文保护；默认native路径及固定上游不变。独立候选fac52ad79cc7e0a379fc597a7ecfcee573205d38a60c9d0ed3a2e96871ab0f45，stable schema树不变；见[实现与验证边界](docs/tool-search.md)。未提交/发布，不覆盖原制品。

## 2026-11-20 普通会话的公开消息阶段

FEAT-167 新增可重放补丁 0028。配对的 Host 为 MiniMax-M3 和 Kimi K3.1 Pro 普通／专家根会话启用公开消息发布。原生阶段、完整条目的有效声明、同一采样步骤的后续工具调用，以及整轮最终采用的条目 ID 构成判定依据。待判定正文保存在发布缓冲区，真实工具、采样和中断仍走原执行路径。首次公开的消息带阶段、原生 ID、顺序和来源；冷读重用该身份。中断、失败和被替代的待定文字使用有界的 unpublishedText 条目。canonical 构建入口为 scripts/build-native-skill-marketplace.sh。

## 2026-11-21 失败轮次后切换模型

补丁 0029 修正已结束但状态为 `systemError` 的线程重新加载配置时返回旧模型的问题。无订阅者、无运行中的轮次、待审批、待输入和后台终端时，复用已有的正常关闭及同线程恢复逻辑。已保存的失败轮次保留。
