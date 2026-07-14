# AntFlow OA 审批流系统测试实践｜API、数据库一致性与缺陷定位

这是一个面向软件测试求职展示的个人开源测试实践，从本地 AntFlow 测试实践中单独整理并完成脱敏。它只包含测试代码、只读 SQL、审计文档和脱敏报告，不包含 AntFlow 产品源码、数据库导出、真实配置或凭据。仓库根 MIT License 仅适用于自编 QA 资产；第三方生成报告范围另见 `THIRD_PARTY_NOTICES.md`。

## 当前结论

- 项目状态：`PARTIAL / PASS_WITH_WARNINGS`
- 第二轮真实执行：5 项测试中 4 项通过、1 项失败
- 唯一失败：`GET /bpmnBusiness/getDIYFormCodeList` 返回 5 个 DIY 流程码，但数据库没有对应的有效、未删除 `t_bpmn_conf` 配置
- 根因分类：`PRODUCT_DEFECT_CONFIRMED`
- 缺陷机制：`STALE_UI_OR_API_MAPPING`
- 缺陷状态：`BUG-001` 尚未修复
- 结论边界：当前结果不代表系统无缺陷，也不代表全部测试通过
- 发布门禁：`READY_TO_PUBLISH`；这只表示公开资产通过发布准备度检查，不表示产品测试全绿

5 个流程码为：

```text
LEAVE_WMA
BXSP_WMA
PURCHASE_WMA
DSFZH_WMA
UCARREFUEl_WMA
```

## 缺陷机制链

1. API 从已注册的 `FormOperationAdaptor` 注解枚举 DIY 表单；
2. 有效工作流配置只用于补充信息，没有过滤掉未配置表单；
3. 返回 DTO 没有 `available`、`configured`、`disabled` 或 `effective` 字段；
4. 工作台把返回项标为“可用流程(DIY)”并全部渲染为可点击卡片；
5. 启动页继续使用同一 `formCode` 提交；
6. 提交切面要求数据库存在匹配的流程配置，否则拒绝发起。
## 测试范围

- DIY 流程码 API 合同检查
- API 流程码与有效数据库配置的一致性检查
- 核心工作流表结构与人员配置图只读检查
- 历史 Activiti BPMN XMLException 与基线源码的证据关联
- 剩余失败的来源、版本、种子数据和页面行为分析

## 技术栈

- Python 3.12
- pytest 8
- requests
- pytest-html / JUnit XML
- Java 17 + MySQL Connector/J
- PowerShell
- MySQL 只读事务

## 安全设计

- 数据库连接设置为只读，事务最后执行回滚
- 不调用写入型业务接口
- 不创建流程配置，不降低断言
- 凭据只从环境变量读取，不写入代码或报告
- 运行时报告目录默认被 `.gitignore` 排除，发布前仍需复扫

## 环境准备

1. 复制 `.env.example` 中的变量名到本机安全的环境配置方式，秘密值不要写入仓库。
2. `ANTFLOW_SOURCE_ROOT` 指向本机外部的 AntFlow 基线源码；本候选不含产品源码。
3. `ANTFLOW_HISTORICAL_LOG` 指向本机历史日志；原始日志不应提交。
4. 准备 Java 17 和 MySQL Connector/J。
5. 安装 Python 依赖：

```powershell
python -m pip install -r requirements.txt
```

## 执行

先在当前 PowerShell 会话注入环境变量，再运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_readonly_audit_tests.ps1
```

也可以直接运行：

```powershell
python -m pytest tests -v --html=reports/current/pytest-report.html --self-contained-html --junitxml=reports/current/junit.xml
```

在产品修复前，一致性测试预期保持红色；这不是脚本故障，也不能通过补数据库数据或放宽断言来伪造全绿。

## 证据入口

- [根因分析](docs/remaining-failure/root-cause-analysis.md)
- [缺陷决定](docs/remaining-failure/defect-decision.md)
- [Skill 使用记录](docs/skills/skill-usage-public.md)
- [第二轮执行摘要](reports/round-2/execution-summary.md)
- [证据索引](docs/evidence-index.md)
- [秘密扫描](docs/release/secret-scan.md)
- [发布门禁](docs/release/release-gate.md)
- [人工语义复核](docs/release/manual-review.md)
- [公开文件清单](docs/release/public-file-manifest.md)
- [声明一致性](docs/release/claims-consistency.md)
- [GitHub 发布记录与核验计划](docs/release/github-publish-plan.md)
- [MIT License](LICENSE)
- [第三方声明](THIRD_PARTY_NOTICES.md)
- [HTML 报告说明](reports/round-2/README.md)

## 限制

- 本候选没有重新启动本地 AntFlow；随附报告来自 2026-07-14 已真实执行的第二轮结果，并经过脱敏。
- 原产品源码、原始数据库配置、原始控制台日志和历史日志均未复制。
- 在缺陷修复并重新执行回归前，不应把项目描述为“全部通过”。
- `BUG-001` 仍处于未修复状态；本项目不能被用来声称 AntFlow 系统无缺陷。
