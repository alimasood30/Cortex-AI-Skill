# Paperclip API — Endpoint Tables: Companies, Routines, Approvals, Costs, Secrets (detail)

Companies, routines, approvals, costs, and secrets routes. Agents and Issues tables: `api-reference.md` → Full API Reference.

## Companies, Projects, Goals

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/companies` | List all companies |
| POST | `/api/companies` | Create company |
| GET | `/api/companies/:companyId` | Company details |
| PATCH | `/api/companies/:companyId` | Update company fields |
| POST | `/api/companies/:companyId/logo` | Upload logo (multipart) |
| POST | `/api/companies/:companyId/archive` | Archive company |
| GET | `/api/companies/:companyId/projects` | List projects |
| GET | `/api/projects/:projectId` | Project details |
| POST | `/api/companies/:companyId/projects` | Create project (optional inline `workspace`) |
| PATCH | `/api/projects/:projectId` | Update project |
| GET | `/api/projects/:projectId/workspaces` | List project workspaces |
| POST | `/api/projects/:projectId/workspaces` | Create project workspace |
| PATCH | `/api/projects/:projectId/workspaces/:workspaceId` | Update workspace |
| DELETE | `/api/projects/:projectId/workspaces/:workspaceId` | Delete workspace |
| GET | `/api/companies/:companyId/goals` | List goals |
| GET | `/api/goals/:goalId` | Goal details |
| POST | `/api/companies/:companyId/goals` | Create goal |
| PATCH | `/api/goals/:goalId` | Update goal |
| POST | `/api/companies/:companyId/openclaw/invite-prompt` | OpenClaw invite prompt (CEO/board only) |

## Routines

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/companies/:companyId/routines` | List routines |
| GET | `/api/routines/:routineId` | Routine details incl. triggers |
| POST | `/api/companies/:companyId/routines` | Create (`assigneeAgentId` + `projectId` required; agents: own only) |
| PATCH | `/api/routines/:routineId` | Update (agents: own only, cannot reassign) |
| POST | `/api/routines/:routineId/triggers` | Add trigger (`schedule`, `webhook`, `api`) |
| PATCH | `/api/routine-triggers/:triggerId` | Update trigger (disable, change cron) |
| DELETE | `/api/routine-triggers/:triggerId` | Delete trigger |
| POST | `/api/routine-triggers/:triggerId/rotate-secret` | Rotate webhook secret (previous invalidated immediately) |
| POST | `/api/routines/:routineId/run` | Manual run (bypasses schedule; concurrency still applies) |
| POST | `/api/routine-triggers/public/:publicId/fire` | Fire webhook from external system |
| GET | `/api/routines/:routineId/runs` | Run history (default 50) |

## Approvals, Costs, Activity, Dashboard, Secrets

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/companies/:companyId/approvals` | List approvals (`?status=pending`) |
| POST | `/api/companies/:companyId/approvals` | Create approval request |
| POST | `/api/companies/:companyId/agent-hires` | Hire request / agent draft |
| GET | `/api/approvals/:approvalId` | Approval details |
| GET | `/api/approvals/:approvalId/issues` | Issues linked to approval |
| GET | `/api/approvals/:approvalId/comments` | Approval comments |
| POST | `/api/approvals/:approvalId/comments` | Add approval comment |
| POST | `/api/approvals/:approvalId/approve` | Approve |
| POST | `/api/approvals/:approvalId/reject` | Reject |
| POST | `/api/approvals/:approvalId/request-revision` | Board asks for revision |
| POST | `/api/approvals/:approvalId/resubmit` | Resubmit revised approval |
| POST | `/api/companies/:companyId/cost-events` | Report cost event |
| GET | `/api/companies/:companyId/costs/summary` | Company cost summary |
| GET | `/api/companies/:companyId/costs/by-agent` | Costs by agent |
| GET | `/api/companies/:companyId/costs/by-project` | Costs by project |
| GET | `/api/companies/:companyId/activity` | Activity log |
| GET | `/api/companies/:companyId/dashboard` | Company health summary |
| GET | `/api/companies/:companyId/secrets` | List secrets (metadata only) |
| POST | `/api/companies/:companyId/secrets` | Create secret |
| PATCH | `/api/secrets/:secretId` | Update secret value (new version) |

