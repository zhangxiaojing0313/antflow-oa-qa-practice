# 公开声明一致性核验

## 1. 结论

`PASS`

README、测试代码、HTML、JUnit、JSON 来源记录、日志片段和 Markdown 报告之间没有实质性冲突。所有公开声明继续保留 `PARTIAL / PASS_WITH_WARNINGS`，并明确 `BUG-001` 尚未修复。

## 2. 测试统计

| 来源 | 总数 | 通过 | 失败 | 错误 | 跳过 |
|---|---:|---:|---:|---:|---:|
| `README.md` | 5 | 4 | 1 | 未单列 | 未单列 |
| `reports/round-2/execution-summary.md` | 5 | 4 | 1 | 0 | 0 |
| `reports/round-2/junit.xml` | 5 | 4 | 1 | 0 | 0 |
| `reports/round-2/pytest-report.html` | 5 | 4 | 1 | 0 | 0 |
| `reports/round-2/sanitized-log-excerpt.txt` | 5 | 4 | 1 | 未单列 | 未单列 |

JUnit 的 `tests=5`、`failures=1`、`errors=0`、`skipped=0` 与 HTML 五个用例结果完全一致。唯一失败用例均为：

```text
tests.api.test_readonly_flow_consistency::test_api_codes_are_backed_by_effective_database_configs
```

## 3. 五个流程码

以下值在 README、配置、API 断言、只读 SQL、根因分析、JUnit、HTML 和脱敏日志中保持一致：

```text
LEAVE_WMA
BXSP_WMA
PURCHASE_WMA
DSFZH_WMA
UCARREFUEl_WMA
```

`UCARREFUEl_WMA` 的小写 `l` 按真实 API 值保留，没有擅自改写。

## 4. 状态与缺陷声明

| 声明 | 一致性结果 |
|---|---|
| `PARTIAL` | README、执行摘要、根因分析一致 |
| `PASS_WITH_WARNINGS` | README、执行摘要、根因分析一致 |
| `BUG-001` 尚未修复 | README、缺陷决定、发布门禁一致 |
| 产品缺陷确认 | README 与根因/缺陷文档一致 |
| 不代表系统无缺陷 | README 已明确 |
| 没有把失败改成通过 | JUnit/HTML/日志仍保留 1 个失败 |

## 5. Skills 声明

`docs/skills/skill-usage-public.md` 记录 10 个此前实际使用的 Skills。名称数量为 10，且本机正式安装目录中对应的 10 个 `SKILL.md` 均存在。该记录不把本次人工复核新增使用的四个 Skills 追加到此前任务统计，因此没有重复或混算。

## 6. 报告来源与脱敏

- `report-provenance.json` 保留原始 JUnit/HTML 哈希和当前派生副本哈希；
- JUnit 和 HTML 均保留真实测试状态、用例名、失败断言和耗时；
- 用户名、主机名、请求标识和本机 `JAVA_HOME` 已替换；
- HTML 的环境版本 `Python 3.12.10`、`pytest 8.0.0`、`pytest-html 4.1.1` 与执行摘要和依赖范围兼容；
- JSON 不包含额外测试统计，不与 Markdown 或 XML 冲突。

## 7. 运行与秘密依赖

运行命令依赖本机环境变量提供连接值，但仓库内只保留变量名和回环模板。运行时新生成的 `reports/current/` 已被 `.gitignore` 排除；若未来要公开新的运行结果，必须重新脱敏和复扫。

