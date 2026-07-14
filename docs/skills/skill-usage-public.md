# QA Skills 使用记录（公开版）

本次共确认并实际读取 10 个正式安装的 Skill。公开候选仅保留相对安装位置，避免暴露个人用户目录。

| Skill | 正式安装位置 | 本次输入 | 本次输出/用途 | 用于最终判断 |
|---|---|---|---|---|
| `qa-lts-router` | `[USER_HOME]/.agents/skills/qa-lts-router/SKILL.md` | 两阶段门禁、只读限制 | 路由到上下文、证据、需求、数据、缺陷、安全和门禁能力 | 是 |
| `qa-lts-project-context` | `[USER_HOME]/.agents/skills/qa-lts-project-context/SKILL.md` | 已解析基线、测试资产、环境状态 | 固定基线、端口、证据来源和禁止操作 | 是 |
| `qa-lts-requirements-analysis` | `[USER_HOME]/.agents/skills/qa-lts-requirements-analysis/SKILL.md` | “可用流程”语义与接口字段 | 把可展示、可配置、可发起拆成可验证条件 | 是 |
| `qa-lts-test-data-management` | `[USER_HOME]/.agents/skills/qa-lts-test-data-management/SKILL.md` | 缺少五码配置、禁止写库 | 区分缺 seed 与产品映射缺陷，不制造数据 | 是 |
| `qa-lts-evidence-collector` | `[USER_HOME]/.agents/skills/qa-lts-evidence-collector/SKILL.md` | JSON、JUnit、API、DB、源码和 ZIP | 建立哈希、证据地图和可追溯结论 | 是 |
| `qa-lts-log-triage` | `[USER_HOME]/.agents/skills/qa-lts-log-triage/SKILL.md` | 第二轮日志、历史 XMLException | 将当前一致性失败与另一历史异常分离 | 是 |
| `qa-lts-bug-reproduction` | `[USER_HOME]/.agents/skills/qa-lts-bug-reproduction/SKILL.md` | 唯一红色回归和历史手工记录 | 核验稳定复现和 BUG-001 条件 | 是 |
| `qa-lts-security-testing` | `[USER_HOME]/.agents/skills/qa-lts-security-testing/SKILL.md` | 候选文件与敏感模式 | 执行秘密、个人路径、私钥和配置范围扫描 | 是 |
| `qa-lts-release-readiness` | `[USER_HOME]/.agents/skills/qa-lts-release-readiness/SKILL.md` | PARTIAL 状态、证据和回滚边界 | 给出 `READY_FOR_REVIEW`，不宣称可直接发布 | 是 |
| `qa-quality-gate` | `[USER_HOME]/.agents/skills/qa-quality-gate/SKILL.md` | 公开候选结构、报告与复现说明 | 核验真实性、作品集价值和敏感信息边界 | 是 |

没有为了增加数量调用不适用的 Skill，也没有声称未读取的 Skill 已被使用。

