# AntFlow 公开候选人工语义复核

## 1. 结论

- 原始候选文件：27 个
- 逐文件人工复核：27/27 已完成
- 修正后内容与安全复核：27/27 通过
- 新增复核文档：4 个
- 最终候选文件数：31 个
- 人工复核时门禁：`BLOCKED_BY_LICENSE`；本次明确授权后：`READY_TO_PUBLISH`

27 个原始文件在修正后均可保留在公开候选中；项目级发布仍被许可证选择阻断。该阻断不是秘密、源码范围或测试证据问题，而是用户尚未授权为自编 QA 资产选择具体开源许可证。

## 2. 复核方法

逐文件检查了文本内容、文件名、报告结构、环境配置、测试逻辑、统计口径、流程码、Skills 名单、派生报告来源和完整性清单。HTML 报告额外解析了内嵌环境与五个用例结果；JUnit 按 XML 结构解析；JSON 按字段和哈希复核；代码和脚本检查了秘密依赖、写数据库风险和报告输出范围。

本次人工复核实际使用：`qa-lts-router`、`qa-lts-security-testing`、`qa-lts-release-readiness`、`qa-quality-gate`。候选中记录的 10 个 Skills 属于此前剩余失败收口任务，已与正式安装清单核对，不与本次四个复核 Skill 混算。

## 3. 发现与修正

| 编号 | 发现 | 原影响 | 修正 | 结果 |
|---|---|---|---|---|
| `CLAIM-01` | README 未明确写出个人开源测试实践、`BUG-001` 尚未修复及“不代表系统无缺陷” | 可能造成公开声明不完整 | 补齐三项声明，并继续保留 `PARTIAL / PASS_WITH_WARNINGS` | 已修正 |
| `PATH-01` | HTML 环境区仍有本机 `JAVA_HOME` 绝对路径 | 不符合公开候选不保留本机绝对路径的要求 | 替换为 `[REDACTED_JAVA_HOME]`，更新派生哈希和来源记录 | 已修正 |
| `LICENSE-01` | 自编 QA 资产尚未选择开源许可证 | 不能准确完成“开源发布” | 明确第三方范围并建议 MIT；未擅自添加 `LICENSE` | 待用户授权，阻断发布 |

同步修正或更新的原始候选文件：

- `README.md`
- `LICENSE-NOTICE.md`
- `docs/evidence-index.md`
- `docs/release/release-gate.md`
- `docs/release/secret-scan.md`
- `reports/round-2/execution-summary.md`
- `reports/round-2/pytest-report.html`
- `reports/round-2/report-provenance.json`
- `integrity-manifest.tsv`

## 4. 十五项人工门禁

| 复核项 | 结果 | 证据/说明 |
|---|---|---|
| 真实账号、密码、Token、Cookie | 通过 | 只保留环境变量名；无非空秘密值 |
| 真实数据库地址、用户名或密码 | 通过 | JDBC 仅为 `127.0.0.1` 模板，用户名和密码为空 |
| 个人用户名和本机绝对路径 | 通过 | 用户名为 0；HTML 的 `JAVA_HOME` 已脱敏 |
| 内部请求 ID、追踪 ID | 通过 | JUnit/HTML 使用 `[REDACTED_REQUEST_ID]`；测试代码只断言字段存在 |
| 截图、Office、历史备份 | 通过 | 候选中不存在这些文件类型或备份命名 |
| 未经授权的完整产品源码 | 通过 | 无 `source/`，Java 文件仅为自编只读数据库探针 |
| README 关键声明 | 通过 | 已明确个人开源测试实践候选、PARTIAL、PASS_WITH_WARNINGS、BUG-001 未修复及结论边界 |
| 测试统计 | 通过 | HTML、JUnit、日志和 Markdown 均为 5 项、4 通过、1 失败、0 错误/跳过 |
| Skills 数量和名称 | 通过 | 10 个名称与审计记录一致，正式 `SKILL.md` 均存在 |
| HTML/JUnit/JSON/Markdown 一致 | 通过 | 统计、失败用例、五码、状态和派生哈希相互一致 |
| 运行命令不依赖仓库内真实秘密 | 通过 | 运行时从环境变量注入；仓库只提供空值模板 |
| JDBC 回环模板 | 通过 | 仅 `127.0.0.1:3306/antflow` |
| 环境变量仅保留名称 | 通过 | DB 用户、密码、源码和日志路径未填值 |
| 文件名适合公开 | 通过 | 无用户名、日期备份、临时或含秘密含义的文件名 |
| License/第三方范围 | 部分通过 | 范围已清楚；自编 QA 资产许可证仍需用户选择 |

## 5. 未执行动作

- 未修改 AntFlow 产品源码；
- 未连接或写入数据库；
- 未删除或覆盖原始证据；
- 未初始化 Git；
- 未执行 commit、push、创建仓库或 GitHub 发布；
- 未把 `BUG-001` 写成已修复；
- 未把 `PARTIAL` 改为 `PASS`。

## 6. 最小下一步

用户明确选择自编 QA 资产许可证。若授权使用 MIT，可在下一独立发布任务中添加标准 `LICENSE`，重新运行秘密扫描与清单校验，然后再由用户单独授权 GitHub 创建和推送。


## 7. 正式发布授权补充（2026-07-14）

用户已明确授权：自编 QA 资产使用 MIT License；保留脱敏自包含 pytest-html 报告并扩充 MPL-2.0 第三方声明；创建公开仓库、首个提交和普通 SSH 推送。因此人工复核阶段的唯一许可证阻断已经解除。正式发布副本新增 `LICENSE`、`THIRD_PARTY_NOTICES.md` 和 `reports/round-2/README.md`，并在发布前重新执行秘密、路径、来源范围和完整性扫描。

该授权不改变产品结论：项目仍为 `PARTIAL / PASS_WITH_WARNINGS`，5 项测试中 4 项通过、1 项失败，`BUG-001` 尚未修复。