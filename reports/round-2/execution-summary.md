# 第二轮执行摘要

## 结果

| 项目 | 值 |
|---|---|
| 执行时间 | 2026-07-14 12:47:07–12:47:08（UTC+08:00） |
| Python | 3.12.10 |
| pytest | 8.0.0 |
| 用例数 | 5 |
| 通过 | 4 |
| 失败 | 1 |
| 错误/跳过 | 0 / 0 |
| 状态 | `PARTIAL / PASS_WITH_WARNINGS` |

失败用例：

```text
tests.api.test_readonly_flow_consistency::test_api_codes_are_backed_by_effective_database_configs
```

失败原因：API 暴露的五个 DIY 流程码，在 `t_bpmn_conf` 中没有有效且未删除的对应配置。

## 报告来源与脱敏

- `junit.xml` 与 `pytest-report.html` 是第二轮真实执行报告的派生副本；
- 只替换个人用户名、主机名、本机绝对路径、`JAVA_HOME` 和请求追踪标识；
- 测试数量、通过/失败状态、用例名、失败断言和耗时未被修改；
- 原件与派生件 SHA-256 记录在 `report-provenance.json`。

## 本阶段未重跑

完成剩余失败收口时，AntFlow 后端按安全停机要求保持停止。阶段 A 依赖已有第二轮执行证据和新增只读数据库规范化探针，不为生成公开候选而重启产品、再次写入环境或制造新结果。
