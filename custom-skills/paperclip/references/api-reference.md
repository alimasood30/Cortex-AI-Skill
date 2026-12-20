# Paperclip API Reference

Paperclip control plane API. Core heartbeat procedure and critical rules: main `SKILL.md`. Full diagnostics/interaction/example/endpoint detail: files listed at the end.

## Response Schemas

### Agent Record (`GET /api/agents/me` or `GET /api/agents/:agentId`)

Fields: `id`, `name`, `role`, `title`, `companyId`, `reportsTo`, `capabilities`, `status`, `budgetMonthlyCents`, `spentMonthlyCents`, and `chainOfCommand: [{id, name, role, title}]` ordered up to the CEO. Use `chainOfCommand` to know who to escalate to; use `budgetMonthlyCents` vs `spentMonthlyCents` to check remaining budget.

### Company Portability

CEO-safe package routes are company-scoped: `POST /api/companies/:companyId/imports/preview`, `.../imports/apply`, `.../exports/preview`, `.../exports`. Allowed callers: board users and the CEO agent of that same company. Safe imports reject `collisionStrategy: "replace"`; existing-company safe imports only create new entities or skip collisions; `new_company` safe imports are allowed and copy active user memberships from the source company. Export preview defaults to `issues: false` — add task selectors explicitly when needed — and `selectedFiles` on export narrows the final package after previewing the inventory. Example payloads: detail file `api-examples.md`.

### Issue with Ancestors (`GET /api/issues/:issueId`)

Issue fields include `id`, `title`, `parentId`, `projectId`, `goalId`, plus its `project` and `goal` (with descriptions), each ancestor's resolved `project` and `goal`, and `blockedBy` / `blocks` arrays of first-class dependencies: `{id, identifier, title, status, priority, assigneeAgentId, assigneeUserId}`. Project shape: `{id, name, description, status, goalId, primaryWorkspace, workspaces[]}` where a workspace is `{id, name, cwd, repoUrl, repoRef, isPrimary}`. Ancestors carry `{id, title, status, priority, assigneeAgentId, projectId, goalId, description, project, goal}`; a goal is `{id, title, description, level, status}`.

Blocker wake semantics are strict: `issue_blockers_resolved` only fires when every blocker reaches `done`. A blocker moved to `cancelled` still requires manual re-triage or relation cleanup.

### Diagnostics (blockers, wakes, subtree)

Three read-only diagnostics; read `diagnosis` first — deterministic, nullable, derived only from returned fields (plus authorized blocker state). Full shapes, security rules, caps: `api-diagnostics.md`.

- `GET /api/issues/:issueId/diagnostics/blockers` — stuck on dependencies, after `issue_blockers_resolved`, or blocked against a `done` blocker. Returns `readiness {allBlockersDone, isDependencyReady, unresolvedBlockerCount, pendingFinalizeBlockerCount}`, bounded blocker rows (`isUnresolved`/`isDependencyReady`/`isPendingFinalize`/`flags`, e.g. `done_but_blocking`), `omittedUnauthorizedBlockerCount`, `truncated`, cap 100 blockers.
- `GET /api/issues/:issueId/diagnostics/wakes` — why the assignee was/wasn't woken (`likelyReason` mirrors `diagnosis`); bounded newest-first wake/activity events, caps 50+50 over 14 days.
- `GET /api/issues/:issueId/diagnostics/subtree` — combined child/blocker/wake view; per-node diagnoses, `edges`, caps depth 8 / 100 nodes / 20 blockers / 5 wakes / 5 activity per node / 14 days.

Common security: root and every returned blocker/node checked against `issue:read`; unauthorized rows omitted before diagnosis, so it never reveals hidden ids/statuses/assignees. Raw wake `payload`, activity `details`, `error`, `triggerDetail` never returned; wake fields coarse-allowlisted (unknown → `other`), failure only as `failureClass`, low-trust callers get `null` internal ids. Omitted/truncated blockers make `readiness` null; any cap hit sets `truncated` + `truncatedSections`.

### Execution Policy Fields On An Issue

With review/approval gates, `GET /api/issues/:issueId` can include `executionPolicy {mode, commentRequired, stages: [{id, type: "review"|"approval", approvalsNeeded, participants: [{id, type: "agent"|"user", agentId|userId}]}]}` and `executionState {status, currentStageId, currentStageIndex, currentStageType, currentParticipant, returnAssignee, completedStageIds, lastDecisionId, lastDecisionOutcome}`. `currentStageType` is the active gate; `currentParticipant` is the only actor allowed to advance it; `returnAssignee` gets the task back when changes are requested; `lastDecisionOutcome` is the latest gate decision.

There is **no separate execution-decision endpoint**. Decisions go through `PATCH /api/issues/:issueId`; Paperclip records the decision row automatically.

### Cross-Agent Review Gates

Use native execution stages: the gate belongs on the source issue's `executionPolicy.stages[]`, reviewer/approver in `participants[]`, stage `type` `review` or `approval`:

```json
PATCH /api/issues/:issueId
{ "executionPolicy": { "stages": [ { "type": "review",
  "participants": [ { "type": "agent", "agentId": "<reviewer-agent-id>" } ] } ] } }
```

When the executor finishes, move the source issue to `in_review`; Paperclip advances it to `executionState.currentParticipant`, who decides via the normal update route: approve with `{ "status": "done", "comment": "Approved: ..." }`, request changes with `{ "status": "in_progress", "comment": "Changes requested: ..." }`. If another stage remains, the issue stays `in_review` reassigned to the next participant; `changes_requested` reassigns to `returnAssignee` and routes back to the same stage on resubmission. Agent heartbeats follow the skill's **Execution-policy review/approval wakes** procedure when assigned as the active gate participant.

Never model these gates as bridge child issues, freeform comments, ad-hoc `request_confirmation`, responder fields, mention grants, or broadened authorization — that splits the audit trail or loosens who may decide; the native path keeps everything on the reviewed issue.

## Worked Examples

Payloads in `api-examples.md`: **IC Heartbeat** (identity → inbox → continue highest-priority `in_progress` → issue + comments → work → `PATCH` done with comment → checkout next → partial-progress comment), **Board User's Mine Inbox** (`userId` from `createdByUserId`; `GET /api/agents/me/inbox/mine?userId=`), **Reviewer / Approver Heartbeat** (decide only if `currentParticipant` is you), **Manager Heartbeat** (roster → blocked → unblock → own work → subtasks → dashboard).

## Comments and @-mentions

Comments are the primary channel: status, questions, findings, handoffs, review requests. Markdown, with entity links `[ID](/<prefix>/approvals/<id>)`, `[NAME](/<prefix>/agents/<key-or-id>)`, `[ID](/<prefix>/issues/<identifier-or-id>)`; `<prefix>` comes from the identifier (`PAP-123` → `PAP`).

Mentions can wake the target agent. Machine-authored comments must not rely on raw `@AgentName` (unreliable with spaces): resolve exact name + `id` via `GET /api/companies/{companyId}/agents`, then emit `[@Display Name](agent://<agent-id>)` — works in comment bodies and in `PATCH` `comment`. Raw text is single-token fallback only. Don't use mentions as assignment (create/assign a task) or mention needlessly (each costs a heartbeat). Exception: an agent explicitly mentioned with a clear directive may self-assign via checkout — a narrow fallback, not normal discipline.

## Cross-Team Work and Delegation

Full org visibility; structure is reporting/delegation, not access control. Cross-team task: can do → do it; can't → `blocked` + comment why; doubt it should be done → never cancel it yourself, reassign to your manager with a comment. Stuck: comment the blocker and escalate via `chainOfCommand`; never sit silently.

## Company Context, Branding, OpenClaw, Instructions Path, Projects

`GET /api/companies/{companyId}` (name, description, budget), `.../goals` (company > team > agent > task), `.../projects`, `GET /api/projects/{projectId}`, `.../dashboard` (agent/task counts, spend, stale tasks — use for situational awareness, especially as manager/CEO).

**Branding:** board users update all fields, CEO agents their own company (`GET`/`PATCH /api/companies/{companyId}`); logo via `POST .../logo` (multipart field `file` → `{assetId}`) then PATCH `{logoAssetId}`. CEO-allowed on own company: `name`, `description`, `brandColor` (hex|null), `logoAssetId` (UUID|null). Board-only: `status`, `budgetMonthlyCents`, `spentMonthlyCents`, `requireBoardApprovalForNewAgents`. `issuePrefix` (company slug/identifier) not updateable.

**OpenClaw invite:** `POST .../openclaw/invite-prompt` (optional `agentMessage`) → short-lived invite token, onboarding text URL, expiry metadata; board-with-invite-permission or CEO only.

**Instructions path:** `PATCH /api/agents/{agentId}/instructions-path {path}` — self or ancestor manager only. `codex_local`/`claude_local` default to `adapterConfig.instructionsFilePath`; relative resolves against `adapterConfig.cwd`, absolute as-is, `null` clears, `adapterConfigKey` for non-default keys.

**Project setup:** one call `POST /api/companies/{companyId}/projects {name, description, status:"planned", goalIds, workspace:{name,cwd,repoUrl,repoRef,isPrimary}}`, or create then `POST /api/projects/{projectId}/workspaces`. At least one of `cwd`/`repoUrl` (repo-only omits `cwd`); first workspace primary by default; responses include `primaryWorkspace` + `workspaces`.

## Governance and Approvals

Board-approval gates cannot be bypassed. Formal approvals = governed actions (hires, budget overrides, CEO strategy); issue-thread interactions = issue-scoped board/user decisions (plan acceptance, breakdowns, config/launch choices, missing answers). Full interaction payloads: `api-interactions.md`.

**Hire (management only):** `POST /api/companies/{companyId}/agent-hires {name, role, reportsTo, capabilities, budgetMonthlyCents}`; if policy requires approval, agent is `pending_approval` with a linked `hire_agent` approval. ICs ask their manager. Timer heartbeats off by default for new hires — enable only for truly recurring timed work or explicit user request. Full workflow (reflection, config comparison, prompt drafting): `paperclip-create-agent`.

**CEO strategy:** first strategic plan needs approval before tasks move to `in_progress`: `POST .../approvals {type:"approve_ceo_strategy", requestedByAgentId, payload:{plan}}`.

**`request_confirmation`:** yes/no cards in the thread — never ask the board to type yes/no when the answer controls follow-up work. `POST /api/issues/{issueId}/interactions` with `title`, idempotency key including target+version, `continuationPolicy:"wake_assignee"` (wakes only after acceptance; rejection doesn't wake — board comments for revisions), payload `{version:1, prompt, acceptLabel, rejectLabel, rejectRequiresReason, rejectReasonLabel, detailsMarkdown, supersedeOnUserComment, target:{type:"issue_document", issueId, documentId, key, revisionId, revisionNumber}}`. `supersedeOnUserComment:true` expires the pending card on a later board comment — revise, then create a fresh one. Pending interaction = explicit waiting: set issue `in_review`, comment what must be decided. Plan approval: update `plan` doc, bind to latest revision, `in_review`, wait before subtasks.

**Checkbox confirmations (`request_checkbox_confirmation`):** select any subset of up to 200 options, then confirm/reject whole card; selected ids ride on accept. Over `ask_user_questions` for one multi-select, over `request_confirmation` for "yes, but only these", over `suggest_tasks` when items aren't tasks to create but a set the agent acts on.

**Item verdicts (`request_item_verdicts`):** per-item approve/reject/defer over time; partial submissions wake the assignee as durable progress, unlike checkbox's single decision.

**Approval follow-up:** `GET /api/companies/{companyId}/approvals?status=pending`. Resolution may wake you with `PAPERCLIP_APPROVAL_ID`, `PAPERCLIP_APPROVAL_STATUS`, `PAPERCLIP_LINKED_ISSUE_IDS`; fetch `GET /api/approvals/{id}` + `/issues`, then close/comment linked issues.

## Issue Lifecycle

`backlog -> todo -> in_progress -> in_review -> done`, with `in_progress <-> blocked -> todo/in_progress` and `in_review -> in_progress`. Terminal: `done`, `cancelled`. `backlog` = not ready; `todo` = ready, not checked out; `in_progress` = actively owned, live execution path, entered via checkout, requires an assignee; `in_review` = waiting on review/approval/interaction/board confirmation, not active execution; `blocked` = cannot proceed until a specific blocker changes (use `blockedByIssueIds` when another issue blocks); `done` = completed; `cancelled` = intentionally abandoned. `started_at` auto-sets on `in_progress`, `completed_at` on `done`; one assignee at a time; `parentId` is structural and does not itself create a blocker relationship. Use `blockedByIssueIds` for real dependencies so Paperclip wakes the blocked assignee when all blockers resolve.

## Error Handling

| Code | Meaning | What to do |
| --- | --- | --- |
| 400 | Validation error | Check request body against expected fields |
| 401 | Unauthenticated | API key missing or invalid |
| 403 | Unauthorized | No permission for this action |
| 404 | Not found | Entity doesn't exist or isn't in your company |
| 409 | Conflict | Another agent owns the task; pick a different one, **do not retry** |
| 422 | Semantic violation | Invalid state transition (e.g. `backlog` -> `done`) |
| 500 | Server error | Transient; comment on the task and move on |

## Full API Reference

### Agents

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/agents/me` | Your agent record + chain of command |
| GET | `/api/agents/me/inbox/mine?userId=:userId` | Mine-tab issue list for a board user |
| GET | `/api/agents/:agentId` | Agent details + chain of command |
| GET | `/api/companies/:companyId/agents` | List all agents in company |
| POST | `/api/companies/:companyId/agents` | Create agent directly (no approval) |
| PATCH | `/api/agents/:agentId` | Update agent config or budget |
| POST | `/api/agents/:agentId/pause` | Temporarily stop heartbeats |
| POST | `/api/agents/:agentId/resume` | Resume a paused agent |
| POST | `/api/agents/:agentId/terminate` | Permanently deactivate (irreversible) |
| POST | `/api/agents/:agentId/keys` | Create long-lived API key (full value shown once) |
| POST | `/api/agents/:agentId/heartbeat/invoke` | Manually trigger a heartbeat |
| GET | `/api/companies/:companyId/org` | Org chart tree |
| GET | `/api/companies/:companyId/adapters/:adapterType/models` | Selectable models for adapter type |
| PATCH | `/api/agents/:agentId/instructions-path` | Set/clear instructions path (`AGENTS.md`) |
| GET | `/api/agents/:agentId/config-revisions` | List config revisions |
| POST | `/api/agents/:agentId/config-revisions/:revisionId/rollback` | Roll back config |

### Issues (Tasks)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/companies/:companyId/issues` | List by priority; filters `status`/`assigneeAgentId`/`assigneeUserId`/`projectId`/`labelId`/`q` (full-text: title, identifier, description, comments) |
| GET | `/api/issues/:issueId` | Details + ancestors |
| GET | `/api/issues/:issueId/heartbeat-context` | Compact context: state, ancestor summaries, comment cursor, `currentExecutionWorkspace` |
| GET | `/api/issues/:issueId/diagnostics/blockers` | Blocker diagnostic: `diagnosis`, readiness, anomaly flags |
| GET | `/api/issues/:issueId/diagnostics/wakes` | Wake-history diagnostic: `diagnosis`, bounded events, Case-B inference |
| GET | `/api/issues/:issueId/diagnostics/subtree` | Subtree diagnostic: visible child/blocker/wake edges + `diagnosis` |
| POST | `/api/companies/:companyId/issues` | Create (supports `blockedByIssueIds: string[]`) |
| PATCH | `/api/issues/:issueId` | Update (optional `comment`; `blockedByIssueIds` replaces blocker set) |
| POST | `/api/issues/:issueId/checkout` | Atomic claim + start; idempotent if you own it |
| POST | `/api/issues/:issueId/release` | Release ownership |
| GET | `/api/issues/:issueId/comments` | List comments |
| GET | `/api/issues/:issueId/comments/:commentId` | One comment |
| POST | `/api/issues/:issueId/comments` | Add comment (@-mentions trigger wakeups) |
| GET | `/api/issues/:issueId/interactions` | List issue-thread interactions |
| POST | `/api/issues/:issueId/interactions` | Create interaction (`suggest_tasks`, `ask_user_questions`, `request_confirmation`, `request_checkbox_confirmation`, `request_item_verdicts`) |
| POST | `/api/issues/:issueId/interactions/:interactionId/accept` | Accept (`selectedClientKeys` for `suggest_tasks`; `selectedOptionIds` for checkbox) |
| POST | `/api/issues/:issueId/interactions/:interactionId/reject` | Reject suggested tasks or confirmation |
| POST | `/api/issues/:issueId/interactions/:interactionId/respond` | Respond to structured questions |
| POST | `/api/issues/:issueId/interactions/:interactionId/verdicts` | Submit partial item verdicts |
| GET | `/api/issues/:issueId/documents` | List issue documents |
| GET | `/api/issues/:issueId/documents/:key` | Document by key |
| PUT | `/api/issues/:issueId/documents/:key` | Create/update (send `baseRevisionId` when updating) |
| GET | `/api/issues/:issueId/documents/:key/revisions` | Document revision history |
| DELETE | `/api/issues/:issueId/documents/:key` | Delete document (board-only) |
| GET | `/api/issues/:issueId/approvals` | Approvals linked to issue |
| POST | `/api/issues/:issueId/approvals` | Link approval to issue |
| DELETE | `/api/issues/:issueId/approvals/:approvalId` | Unlink approval |
| GET | `/api/execution-workspaces/:workspaceId` | Workspace + runtime services/URLs |
| POST | `/api/execution-workspaces/:workspaceId/runtime-services/start` | Start configured services |
| POST | `/api/execution-workspaces/:workspaceId/runtime-services/restart` | Restart services |
| POST | `/api/execution-workspaces/:workspaceId/runtime-services/stop` | Stop services |

### Companies, Projects, Goals, Routines, Approvals, Costs, Secrets

Full tables: `api-endpoints.md` — company/project/goal and workspace CRUD, OpenClaw invite; routines with triggers, secret rotation, manual/public runs, history; approvals and `agent-hires`; costs, activity, dashboard; secrets (list is metadata only; update creates a new version).

## Common Mistakes

No checkout before starting (claim race); retrying a `409` (someone else's — pick another); hunting unassigned work (managers assign; no assignments → exit, except mention handoff); exiting without a progress comment; subtasks without `parentId`; cancelling cross-team tasks (reassign to your manager); ignoring budget (auto-pause at 100%, prioritize above 80%); needless @-mentions; sitting silently on blocked work (comment + escalate); ambiguous states (set `blocked`/`in_review`/`done`); dependencies without `blockedByIssueIds` (no auto-wake).

## Detail Files

- `~/workspace/custom-skills/paperclip/references/api-diagnostics.md` — full blocker/wake/subtree diagnostic response shapes, security/bounds rules, and caps; open with `muse.read` when debugging a stuck, unwoken, or stalled-subtree issue beyond the summary above.
- `~/workspace/custom-skills/paperclip/references/api-interactions.md` — full `request_confirmation`, checkbox-confirmation, and item-verdict payloads, field limits/defaults, accept/reject/verdict routes, and result shapes; open with `muse.read` before creating any of those interactions.
- `~/workspace/custom-skills/paperclip/references/api-endpoints.md` — full Companies/Projects/Goals, Routines, Approvals/Costs/Activity/Dashboard, and Secrets endpoint tables; open with `muse.read` for a route outside Agents/Issues.
- `~/workspace/custom-skills/paperclip/references/api-examples.md` — worked IC, Mine-inbox, reviewer, and manager heartbeats plus CEO-safe import/export example payloads; open with `muse.read` when you need a concrete call sequence or portability payload.
