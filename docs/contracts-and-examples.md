# 合同字典、卡片状态与虚构样例

本文件解释统一spec中对象和事件。字段是目标产品合同，不是已实现API；正式类型由EVO-T01确认。不得把样例复制成真实账号或审核成功声明。

## 1. 共用对象和字段

| 对象 | 最小字段 | 谁提供事实 | 缺失语义 |
| --- | --- | --- | --- |
| 扩展包 | stableId、origin、contributions、install/config/run facts、impact | 安装账本、真实运行观察和贡献目录 | unknown不填0，不自动可卸载 |
| 连接定义与账号实例 | definitionId、connectionId、methods、category、target、config/auth/run revisions、credentialRef | Main与既有安全服务 | auth/run未核验不标可执行 |
| 技能 | name、body/source revision、invocation flags、dependencies、discovery/load/adoption | Provider、正文与任务加载记录 | 只声明无正文不标loaded |
| 知识库 | baseId、kind、scope/workspaceRefs、depositionOwnership、connectionId、SourceRange/revision | 知识唯一writer和真实范围验证 | 归属未知不推权限 |
| 有效任务边界 | task/run/epoch、claimed requests、allowedBases、scope revisions、policy refs | Main可信登记与Host实际步骤 | 无绑定不拿旧上下文默认 |
| 行动提案 | actionId、target、parameterRevision、expectedVersion、scope、availability/reason | 可信动作服务 | 缺权限不执行，不能前端加URL |
| 操作 | operationId、intentDigest、expectedRevision、state、resultRefs | 实际操作与核对服务 | unknown先核，不重复副作用 |

六事实固定为安装、配置、运行、授权、能力、当前任务采用，各自有来源和修订。不同对象展示适用子集。权限是实时判定，不代替安装成为第六事实。

### SourceRange

- connection指当前连接获准且可访问的资料范围。
- resources为非空去重的document/container externalId集合。
- 动态container成员关系由服务核验，集合不是快照。
- 范围修订、资料版本和查询时间独立，无法细限不客户端全查后过滤。

### 查询结果

完整、部分、拒绝、不可用、未知分别记录。完整可以0命中。search只接baseId/query/limit/受控游标；read接受绑定任务、库、连接、资料和范围的opaque ref。普通网页链接不是可信资料ref。

## 2. 审核最小对象

| 对象 | 最少记录 |
| --- | --- |
| 送审包版本 | packageId/revision、parent、materialId/revision、role、contentRef/digest、context、requestedChecks |
| 报告 | reportId/revision、runId、packageRevision、purpose、execution、check records、findingRefs、reassessments |
| 发现 | findingId/revision、reportRef、occurrences、statement/severity、judgment source、evidence/suggestions revisions |
| 用户决定 | decisionId、finding/suggestion revisions、selectedOccurrences、decision、actor receipt |
| 草稿 | draftId/revision、rewriteRun、base versions、decisionRefs、contentRefs、edits/results/conflicts、generationState |
| 保存结果 | operationId、draftRevision、expectedBases、state、actual material/package revision refs、reason |

复核是新报告，不新增一套永久“问题已解决”对象。每次原问题评估限定版本、范围和依据。人工纠正不是用户dismissed自动解决，保留角色、理由和适用版本。

## 3. 事件信封与更新

共同字段为schemaVersion、eventId、runId、packageRevisionId、entityId/revision、cursor、occurredAt、causationRef、payload或受控引用。模型delta不是业务事件。

| 事件 | 真实含义 | 更新卡片 |
| --- | --- | --- |
| review.started | 审核已受理并建立版本/范围 | 固定报告概览 |
| review.check.updated | 完整某项检查记录已提交 | 素材行和覆盖 |
| review.finding.updated | 完整发现修订已提交 | 同finding明细 |
| review.settled | 本次审核结束，可能partial/失败 | 报告范围与发现摘要 |
| review.decision.recorded | 用户决定有回执 | 决定栏，不改保存 |
| rewrite.started | 草稿生成开始 | 生成状态 |
| rewrite.draft.ready | 完整草稿和实际修改结果已校验 | 草稿/冲突，不改保存 |
| content.revision.saved | 实际新版本保存已核对成功 | 成果引用/待复核 |
| operation.updated | 失败/未知/取消请求/恢复等操作事实 | 反馈和核对入口 |

相同事件去重，旧修订不覆盖新修订；同修订异内容冲突。数据快照和分页不混，缺页不等删条目。事件通知失败可从唯一事实家恢复，不另建相互竞争账本。snapshot/cursor缺口保留待核对，不发重复任务。

## 4. 前端卡片状态矩阵

| 条件 | 显示 | 禁止 |
| --- | --- | --- |
| file saved，load不存在 | 已保存，待加载核对 | 即时生效 |
| package installed，run旧，pending新 | 当前配置/已安装待重启 | 已启动新包 |
| auth valid，run unknown | 授权已核对，运行未知 | 自动有写权 |
| userDecision accepted，draft未生成 | 已采用，待生成 | 已修改 |
| draft complete，edits conflict | 草稿有冲突，待选择 | 应用全部成功 |
| operation saved，有actualRevision | 新版本已保存，待复核 | 已审核通过 |
| check valid，原问题无再发现 | 本次相关检查未再发现 | 永久已解决、可发布 |
| coverage partial，findings空 | 已检查范围未发现＋缺口 | 全部通过 |
| revision保存响应丢失 | 结果待核对，原操作核对 | 重建保存操作 |
| presentation未知，tool结果实际存在 | 不能完整显示格式，保留安全详情 | 工具没执行或空白 |
| stream ended，report未settled | 内容收到，审核仍待确认 | 业务完成 |
| explicit-none，合法无知识计算 | 不检索库，计算可执行 | 全部工具被禁用 |

上述条件需真实服务字段，不由按钮点击、本地计时或HTTP200推导。

## 5. 完整虚构审核样例

### 输入和初审

送审包package-r1含待审文案text-r1“本产品适合所有年龄。”、待审主图image-r1中文字“成人使用”、证明材料spec-r1“使用对象为成年人”。同包关系和检查范围已明确。

report-1中，文案与材料检查、主图文字、图文一致性完成，图片视觉检查失败。形成F1“适用人群声明超出本次材料支持”，F2“图文人群不一致”。判断来源和实际摘录分别保留，不据此自动判违法。

初审卡显示两项问题、部分检查完成、视觉缺口。F1关联文案位置，F2关联文案和图片。不能写全面合规或可发布。

### 采用、生成和保存

用户采用S1/S2 revision-1，都绑定text-r1同一句。相同替换可合并一次改写，但保留F1/F2两项关联。决定记录不显示文件已改。

draft-1将该句改成“本产品适合成人。”，原图未变；生成完整、修改已写草稿、无冲突、尚未保存。没有图片编辑能力，不能声称图片已修改。

save-1核对基础仍text-r1后产生text-r2和package-r2。只实际保存核对成功才发布content.revision.saved。卡片显示新版本保存，待复核。旧report-1仍属于package-r1。

### 新版本复核

report-2重新检查文案和图文关系。主图文字只有全部依赖仍有效才复用report-1，注明来源。视觉仍未取得结果。F1/F2在相关有效检查中未再发现，整包覆盖仍partial。

最终显示原两项本次相关检查未再发现，图片视觉缺口仍在，不授发布资格。无新增finding不自动整包通过。

### 失败分支

基础已变text-r3时save-1返回冲突，保留草稿不覆盖。定位多处不能改首处；重叠不同替换需要选择。保存响应丢失按save-1核对实际版本，不再创造save-2。说明书更新重新检查相关依据。用户暂不采用不关闭风险，素材移出仅标移出范围。

## 6. 经营与市场样例

虚构经营数据本周sessions=1000、validOrders=20，只有当周期、对象、单位和计数口径一致才服务计算2%转化；上周1000/25可算下降0.5个百分点。若上周定义不同则不可比，不能硬算下降。

广告费用missing不等0，不算利润/ROI。实际0订单且数据完整可显示0，流量分母0不显示0转化率。参数估算计算器的汇率/平台费默认值必须标假设。趋势图不补缺点，不把多个平台重复归因收入求和当总营收。

虚构市场调研读取3篇文章，其中2篇转载同一来源。显示3文档、2来源、独立性待核，不等3用户。成功0命中显示未找到本次资料，可给无外部依据探索假设，不说获取失败或编市场规模。支持/反对证据并列，只有实际quote位置核验才高亮。

## 7. 实施映射

当前字段quote/suggestion/status、rewrittenText、McpServerView.saved/mounted、toolResults.read、streamPhase都不能直接替代新版本/授权/复核事实。保留兼容reader，增加明确字段和完整链路，不在Renderer补出第二DTO。

主要改动位置在Sanbao Main/session fold及tool-results、appservice合同、session assembly/card registry/process、review-store/review-reports、commerce诊断与知识search/read。这些是目标，不表示本仓库实现了它们。
