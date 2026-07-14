# 公开文件人工复核清单

## 清单说明

- 原始自动审计候选：27 个文件，已逐文件人工复核。
- 人工复核任务新增：4 个发布复核文档；正式发布新增 3 个授权文件。
- 正式发布副本：34 个文件。
- `integrity-manifest.tsv` 保存其余 33 个文件的大小和 SHA-256；它不记录自身哈希，避免自引用循环。

| # | 文件 | 类型/用途 | 人工结果 | 发布建议 |
|---:|---|---|---|---|
| 1 | `.env.example` | 空值环境模板 | 通过 | 保留 |
| 2 | `.gitignore` | 排除秘密、缓存与运行产物 | 通过 | 保留 |
| 3 | `README.md` | 公开项目说明 | 修正后通过 | 保留 |
| 4 | `LICENSE-NOTICE.md` | 产品与第三方范围说明 | 授权后通过 | 保留 |
| 5 | `pytest.ini` | pytest 标记与路径 | 通过 | 保留 |
| 6 | `requirements.txt` | Python 依赖范围 | 通过 | 保留 |
| 7 | `integrity-manifest.tsv` | 大小与 SHA-256 清单 | 更新后通过 | 保留 |
| 8 | `docs/evidence-index.md` | 证据导航 | 更新后通过 | 保留 |
| 9 | `docs/release/release-gate.md` | 最终发布门禁 | 更新后通过 | 保留 |
| 10 | `docs/release/secret-scan.md` | 自动与人工脱敏记录 | 更新后通过 | 保留 |
| 11 | `docs/remaining-failure/defect-decision.md` | BUG-001 决定 | 通过 | 保留 |
| 12 | `docs/remaining-failure/root-cause-analysis.md` | 根因证据链 | 通过 | 保留 |
| 13 | `docs/skills/skill-usage-public.md` | 10 个 Skills 审计 | 通过 | 保留 |
| 14 | `reports/round-2/execution-summary.md` | 第二轮结果摘要 | 更新后通过 | 保留 |
| 15 | `reports/round-2/junit.xml` | 真实执行 JUnit 派生副本 | 通过 | 保留 |
| 16 | `reports/round-2/pytest-report.html` | 真实执行 HTML 派生副本 | 脱敏后通过 | 条件保留；同时保留第三方许可说明 |
| 17 | `reports/round-2/report-provenance.json` | 原件/派生件哈希 | 更新后通过 | 保留 |
| 18 | `reports/round-2/sanitized-log-excerpt.txt` | 最小失败日志 | 通过 | 保留 |
| 19 | `scripts/run_readonly_audit_tests.ps1` | 可复现只读运行入口 | 通过 | 保留 |
| 20 | `sql/readonly_workflow_consistency.sql` | 只读一致性查询 | 通过 | 保留 |
| 21 | `tests/__init__.py` | Python 包标记 | 通过 | 保留 |
| 22 | `tests/config.py` | 环境变量与五码 | 通过 | 保留 |
| 23 | `tests/conftest.py` | API/DB/日志证据夹具 | 通过 | 保留 |
| 24 | `tests/api/test_readonly_flow_consistency.py` | API 与 DB 一致性断言 | 通过 | 保留 |
| 25 | `tests/db/AntflowReadOnlyDbProbe.java` | 只读 JDBC 探针 | 通过 | 保留；不是产品源码 |
| 26 | `tests/db/test_database_snapshot.py` | 数据库结构与图校验 | 通过 | 保留 |
| 27 | `tests/logs/test_historical_exception_evidence.py` | 历史异常证据关联 | 通过 | 保留 |
| 28 | `docs/release/manual-review.md` | 本次人工审计 | 自检通过 | 保留 |
| 29 | `docs/release/public-file-manifest.md` | 本清单 | 自检通过 | 保留 |
| 30 | `docs/release/claims-consistency.md` | 声明交叉核验 | 自检通过 | 保留 |
| 31 | `docs/release/github-publish-plan.md` | 授权发布与远端核验计划 | 自检通过 | 保留 |
| 32 | `LICENSE` | 自编 QA 资产 MIT License | 授权后通过 | 保留 |
| 33 | `THIRD_PARTY_NOTICES.md` | pytest-html / MPL-2.0 范围声明 | 授权后通过 | 保留 |
| 34 | `reports/round-2/README.md` | HTML 离线查看与结果边界 | 自检通过 | 保留 |

## 明确排除

候选外继续排除：AntFlow 产品源码、真实 application 配置、真实 `.env`、数据库导出、原始日志、原始截图、Office 文件、历史备份、ZIP、`node_modules`、`target`、IDE 配置和 Git 历史。

本次已按用户授权保留 `reports/round-2/pytest-report.html`，并同时保留 JUnit、执行摘要、脱敏日志、来源哈希、根 `THIRD_PARTY_NOTICES.md` 和报告目录说明。
