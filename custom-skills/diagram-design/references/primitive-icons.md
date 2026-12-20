# Icons (primitive)

A monochrome icon library of 87 icons for IT/cloud diagrams. Each icon uses `currentColor`, so it inherits ink from its parent SVG and adapts to the editorial skin or any user-onboarded brand palette. This file is the index: it names every icon and what it means. The copyable `<svg>` snippets live in the detail files listed at the end, grouped so you open only the group you need.

## Usage

Find the icon by name in the catalog below, open its detail file, and copy the fenced `<svg>` snippet under that icon's `### name` heading into your diagram. Every snippet is `width="24" height="24"`; wrap it in `<g transform="translate(x,y) scale(s)">` to position and resize. Set `color`, `fill`, or `stroke` on the parent group/SVG to control color.

## Style and sizing

- Generic icons are stroked (1.5px, hairline, like the rest of the skill). Most brand, data-stack, language and statistical-tool icons are filled silhouettes; the stroked exceptions are `docker`, `terraform`, `aws`, `azure`, `github`, `active-directory` and `sql`. Don't mix stroked and filled styles in the same diagram unnecessarily.
- Most snippets have a `0 0 24 24` viewBox. The exceptions scale to the same 24×24 box but use their source viewBox: `redis`, `mysql` and `starrocks` are 100×100; `spss`, `stata` and `rstudio` are 128×128; `dagster` is 483×483.
- `pentaho` and `sas` are wide wordmark-style marks and `hop` is a tall mark, all with non-square viewBoxes, so at 24×24 they render letterboxed, not square. Give them a box matching their aspect ratio if legibility matters.
- `dagster` is not purely `currentColor`: one detail path is hard-coded `fill="#fff"`, so that detail disappears if the icon itself is rendered white or near-white. Recolor that path in that case.
- `hop`, `pentaho`, `dagster`, `sas` and `stata` came from direct-fetch sources rather than the four libraries below, and are marked "verify license before use" at their source lines. Check the license before using any of those five; the rest are covered by the attribution below.

## Catalog

### Generic — compute, people, network, data

Snippets: [primitive-icons-generic-core.md](primitive-icons-generic-core.md)

- **Compute:** `laptop` user laptop or workstation; `phone` mobile phone or tablet client; `desktop` desktop computer; `server` physical server or VM host; `container` container image or running instance; `vm` virtual machine.

- **People:** `user` end user or single actor; `users` group / cohort / team; `admin` privileged user / admin; `robot` bot, agent, or automated process.

- **Network:** `cloud` cloud provider or boundary; `internet` public internet; `cdn` CDN or edge cache; `firewall` firewall or perimeter control; `vpn` VPN or encrypted tunnel; `load-balancer` load balancer / traffic split; `gateway` API gateway or ingress door; `dns` DNS / name resolution.

- **Data:** `database` relational or document database; `file` generic file; `log` log file / event stream; `queue` message queue / FIFO; `cache` cache layer; `bucket` object storage / S3 bucket; `backup` backup or snapshot; `search` search index / query.

### Generic — Kubernetes, action, DevOps, file formats

Snippets: [primitive-icons-generic-ops.md](primitive-icons-generic-ops.md)

- **Kubernetes:** `pod` pod (smallest deployable unit); `node` cluster node; `service` K8s service / virtual endpoint; `deployment` deployment rollout; `ingress` ingress controller / route in; `volume` persistent volume.

- **Action:** `api` API surface / endpoint; `request` outbound request; `response` inbound response; `sync` sync / reconcile loop; `lock` locked / authenticated; `key` key / secret; `alert` warning / paged alert.

- **DevOps:** `git-branch` branch / fork point; `terminal` shell / CLI; `pipeline` CI/CD pipeline; `bug` bug / defect; `monitoring` metrics / observability; `test` test / experiment.

- **File formats:** `excel` Microsoft Excel spreadsheet; `csv` comma-separated values file; `txt` plain text file.

### Brand — platform and services

Snippets: [primitive-icons-brand-platform.md](primitive-icons-brand-platform.md)

- **Brand:** `docker` Docker engine / image; `terraform` Terraform IaC; `aws` Amazon Web Services; `azure` Microsoft Azure; `github` GitHub; `kubernetes` Kubernetes; `gcp` Google Cloud; `postgres` PostgreSQL; `redis` Redis; `nginx` Nginx; `gitea` Gitea self-hosted git; `keycloak` Keycloak identity / SSO; `active-directory` Active Directory / LDAP identity directory; `minio` MinIO S3-compatible object storage.

### Brand — databases

Snippets: [primitive-icons-brand-databases.md](primitive-icons-brand-databases.md)

- **Brand:** `mysql` MySQL; `oracle` Oracle Database; `sqlserver` Microsoft SQL Server; `sqlite` SQLite embedded database.

### Data stack — flow and orchestration

Snippets: [primitive-icons-data-orchestration.md](primitive-icons-data-orchestration.md)

- **Data stack:** `nifi` Apache NiFi data flow; `airflow` Apache Airflow scheduler / DAG runner; `hop` Apache Hop data orchestration / ETL; `pentaho` Pentaho PDI (Kettle) ETL & data integration; `dagster` Dagster data orchestration platform.

### Data — analytical databases and BI

Snippets: [primitive-icons-data-analytics.md](primitive-icons-data-analytics.md)

- **Brand:** `hive` Apache Hive data warehouse; `starrocks` StarRocks MPP analytical DB.

- **Data stack:** `trino` Trino distributed SQL query engine; `superset` Apache Superset BI / dashboards; `redash` Redash open-source BI & dashboards; `tableau` Tableau data visualization; `powerbi` Microsoft Power BI; `jupyter` Jupyter / JupyterLab notebooks.

### Language and statistical tools

Snippets: [primitive-icons-language-stats.md](primitive-icons-language-stats.md)

- **Language:** `python` Python; `r` R statistical language; `sql` SQL / generic relational query.

- **Statistical tools:** `spss` IBM SPSS Statistics; `sas` SAS analytics platform; `stata` Stata statistical software; `rstudio` RStudio / Posit IDE for R and Python; `qgis` QGIS open-source GIS platform.

## License attribution

- **Tabler Icons** — MIT — https://github.com/tabler/tabler-icons
- **Simple Icons** — CC0 — https://github.com/simple-icons/simple-icons
- **Devicon** — MIT — https://github.com/devicons/devicon
- **log-z/logos** — MIT — https://github.com/log-z/logos

Each icon's source line in its detail file names the library and upstream icon it came from. Those four libraries' licenses permit redistribution, including in this repository's MIT-licensed source; the five direct-fetch icons named above are not covered by that statement. Brand logos retain their respective trademarks; this set is for documentation and illustrative use only.

## Detail Files

- `~/workspace/custom-skills/diagram-design/references/primitive-icons-generic-core.md` — SVG snippets for Compute, People, Network and Data (26 icons). Open with `muse.read` when a diagram needs a client, actor, network or data-store icon.
- `~/workspace/custom-skills/diagram-design/references/primitive-icons-generic-ops.md` — SVG snippets for Kubernetes, Action, DevOps and File formats (22 icons). Open with `muse.read` when a diagram needs a cluster, request/security, pipeline or file-format icon.
- `~/workspace/custom-skills/diagram-design/references/primitive-icons-brand-platform.md` — SVG snippets for `docker` through `minio`: container, cloud, identity and service brands (14 icons). Open with `muse.read` when a diagram names one of those products.
- `~/workspace/custom-skills/diagram-design/references/primitive-icons-brand-databases.md` — SVG snippets for `mysql`, `oracle`, `sqlserver` and `sqlite`. Open with `muse.read` when a diagram names one of those databases.
- `~/workspace/custom-skills/diagram-design/references/primitive-icons-data-orchestration.md` — SVG snippets for `nifi`, `airflow`, `hop`, `pentaho` and `dagster`. Open with `muse.read` for a data-flow or orchestration diagram; note the license check for `hop`, `pentaho` and `dagster`.
- `~/workspace/custom-skills/diagram-design/references/primitive-icons-data-analytics.md` — SVG snippets for `hive`, `starrocks`, `trino`, `superset`, `redash`, `tableau`, `powerbi` and `jupyter`. Open with `muse.read` for an analytical-database, BI or notebook diagram.
- `~/workspace/custom-skills/diagram-design/references/primitive-icons-language-stats.md` — SVG snippets for `python`, `r`, `sql`, `spss`, `sas`, `stata`, `rstudio` and `qgis`. Open with `muse.read` for a language or statistical-tool diagram; note the license check for `sas` and `stata`.
