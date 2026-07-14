# 证据索引

| 证据 | 位置 | 性质 | 说明 |
|---|---|---|---|
| 根因分析 | `docs/remaining-failure/root-cause-analysis.md` | 脱敏派生文档 | 汇总 API、数据库、源码、页面和版本证据 |
| 缺陷决定 | `docs/remaining-failure/defect-decision.md` | 脱敏派生文档 | 核验七项缺陷门槛并沿用 BUG-001 |
| 第二轮 JUnit | `reports/round-2/junit.xml` | 已脱敏的真实执行报告 | 5 项、4 通过、1 失败；主机名和请求标识已替换 |
| 第二轮 HTML | `reports/round-2/pytest-report.html` | 已脱敏的真实执行报告 | 自包含报告；个人路径和请求标识已替换 |
| 执行摘要 | `reports/round-2/execution-summary.md` | 脱敏派生文档 | 解释运行环境、结果和未重跑原因 |
| 日志片段 | `reports/round-2/sanitized-log-excerpt.txt` | 脱敏派生片段 | 只保留测试状态和失败断言，不复制原始控制台日志 |
| 只读 SQL | `sql/readonly_workflow_consistency.sql` | 可复现模板 | 只含 SELECT，不含连接秘密和写语句 |
| Skill 使用 | `docs/skills/skill-usage-public.md` | 审计记录 | 10 个已实际读取和使用的 Skill |
| 秘密扫描 | `docs/release/secret-scan.md` | 发布安全证据 | 记录命中、判定、处理和复扫结果 |
| 发布门禁 | `docs/release/release-gate.md` | 门禁结论 | `READY_TO_PUBLISH` |
| 人工语义复核 | `docs/release/manual-review.md` | 人工审计 | 记录 27 个原始候选文件的逐文件结果和修正项 |
| 公开文件清单 | `docs/release/public-file-manifest.md` | 发布清单 | 记录原始 27 项和新增复核文档 |
| 声明一致性 | `docs/release/claims-consistency.md` | 交叉核验 | 对齐 README、HTML、JUnit、JSON、日志和 Skills 声明 |
| GitHub 发布记录 | `docs/release/github-publish-plan.md` | 授权与核验计划 | 记录正式发布范围和远端复核项 |
| MIT License | `LICENSE` | 自编 QA 资产许可证 | 不覆盖产品源码或第三方生成内容 |
| 第三方声明 | `THIRD_PARTY_NOTICES.md` | pytest-html / MPL-2.0 | 说明脱敏自包含 HTML 的第三方范围 |
| HTML 报告说明 | `reports/round-2/README.md` | 离线查看与结果边界 | 保留 PARTIAL、4 通过、1 失败和 BUG-001 |

原始 API/DB 快照、控制台日志、历史日志、产品源码和真实配置保留在本地证据域，没有复制到公开候选。
