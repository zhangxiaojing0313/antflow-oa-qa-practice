# GitHub 正式发布记录与核验计划

## 1. 授权状态

- 发布门禁：`READY_TO_PUBLISH`
- 用户已授权 MIT、公开仓库创建、首个提交和普通 SSH 推送。
- 仓库：`zhangxiaojing0313/antflow-oa-qa-practice`
- 默认分支：`main`
- 首个提交：`feat: publish audited AntFlow QA practice`

## 2. 公开信息

- README 标题：`AntFlow OA 审批流系统测试实践｜API、数据库一致性与缺陷定位`
- GitHub 描述：`个人软件测试实践：使用 pytest、API 合同测试、MySQL 只读校验和证据链定位 AntFlow DIY 流程一致性缺陷；当前 PARTIAL / PASS_WITH_WARNINGS，BUG-001 未修复。`
- Topics：`software-testing`、`qa`、`pytest`、`api-testing`、`database-testing`、`mysql`、`defect-analysis`、`ai-assisted-testing`

## 3. 发布范围

保留 README、空值环境模板、测试代码、只读 SQL、审计文档、JUnit、脱敏自包含 HTML、脱敏日志、来源记录、MIT License 和第三方声明。

明确排除 AntFlow 产品完整源码、真实配置和凭据、数据库导出、原始日志、截图、Office 文件、备份、ZIP、`node_modules`、`target`、IDE 配置、本机缓存和未经复扫的运行产物。

## 4. 远端核验

发布后核验仓库为 public、默认分支为 `main`、提交 SHA 与本地一致、关键文件可访问、README 仍显示 `PARTIAL / PASS_WITH_WARNINGS` 和 `BUG-001` 未修复、HTML 文件存在、描述与 Topics 完整。不得创建 tag、Release 或 GitHub Actions。
