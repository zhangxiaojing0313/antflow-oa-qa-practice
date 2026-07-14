# 五个 DIY 流程码根因分析

## 固定证据

第二轮只读回归在 2026-07-14 12:47:08（UTC+08:00）完成。API 证据为：

| 项目 | 值 |
|---|---|
| 方法 | `GET` |
| 路径 | `/bpmnBusiness/getDIYFormCodeList` |
| HTTP | `200` |
| 业务码 | `200` |
| `success` | `true` |
| 返回项字段 | `key`、`type`、`value` |
| 流程码 | `LEAVE_WMA`、`BXSP_WMA`、`PURCHASE_WMA`、`DSFZH_WMA`、`UCARREFUEl_WMA` |

数据库探针使用只读连接、只读事务和回滚。查询结果表明：

- `t_bpmn_conf` 中没有上述五个 `form_code` 的有效、未删除配置；
- 大小写、前后空格、连字符/下划线和字符串规范化后仍无匹配；
- 23 个候选字符串编码字段中也没有规范化匹配；
- `t_bpmn_conf` 没有可解释差异的版本或工作区字段；
- 当前配置均为 `LEAVEAPPR`，不能解释这五个 DIY 码。

`UCARREFUEl_WMA` 中倒数第二段使用小写字母 `l`。即使规范化为 `UCARREFUEL_WMA`，数据库仍无匹配，因此它不是本次不一致的根因。

## 产品行为链

只读源码审计确认：

1. API 从已注册的 `FormOperationAdaptor` 注解枚举 DIY 表单；
2. 有效工作流配置只用于补充信息，没有过滤掉未配置表单；
3. 返回 DTO 没有 `available`、`configured`、`disabled` 或 `effective` 字段；
4. 工作台把返回项标为“可用流程(DIY)”并全部渲染为可点击卡片；
5. 启动页继续使用同一 `formCode` 提交；
6. 提交切面要求数据库存在匹配的流程配置，否则拒绝发起。

五个适配器都包含真实业务提交/更新逻辑，不能仅凭“测试服务”命名把它们认定为无交互占位。

## 数据来源与版本排除

- 初始化 SQL、migration 和 seed/demo 数据中没有这五个流程码；
- Java 17 基线、历史备份和两个 ZIP 中的关键 API/Service/DTO/提交校验链一致；
- 两个前端版本的实现细节存在差异，但都不能解决“未配置项仍作为可用流程暴露”的矛盾；
- 因此不能把问题归因于单一 Java 版本、ZIP 来源或当前部署错配；
- 历史 Activiti BPMN XMLException 属于 `LEAVEAPPR` 低代码流程的另一问题，不用于证明本次五码不一致。

## 分类

- 主要分类：`PRODUCT_DEFECT_CONFIRMED`
- 具体机制：`STALE_UI_OR_API_MAPPING`
- 置信度：高

“缺少种子数据”是可观察事实，但不是充分根因。即使部署有意不预置这些配置，API/UI 仍不应把未配置流程标为可用且允许进入提交链。补种子数据只能绕过该映射缺陷，不能替代产品修复。

## 当前状态

保持 `PARTIAL / PASS_WITH_WARNINGS`。在产品修复并重新执行红色回归前，不将项目标记为全绿。

