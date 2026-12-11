# SageOS 统一 to-ticket

本文件是唯一执行票据。共30张EVO-T票，不再并行执行旧EXT/BE/FE/UI票。每张票有独立owner、依赖、交付与验收。目标产品是Sanbao，当前仓库只管理设计和任务，不包含产品实现。

所有产品功能票状态为未开始。文档统一、校验通过、发布本仓库不改变功能票状态。优先级不能解除硬依赖；可用fixture设计UI，但后端未接线时真实功能保持blocked。

## 1. 依赖总表

| 票号 | 任务 | 优先级 | 硬依赖 | 覆盖需求 |
| --- | --- | --- | --- | --- |
| EVO-T01 | 正式对象、协议与唯一DTO合同 | P0 | 无 | EVO-R001、EVO-R002、EVO-R003、EVO-R005、EVO-R007、EVO-R011、EVO-R027、EVO-R028 |
| EVO-T02 | 扩展包贡献、来源与影响 | P0 | EVO-T01 | EVO-R002、EVO-R004、EVO-R009、EVO-R026 |
| EVO-T03 | 连接身份、凭据、探测与六事实 | P0 | EVO-T01 | EVO-R005、EVO-R006、EVO-R007、EVO-R024 |
| EVO-T04 | 技能Provider、双入口与加载 | P0 | EVO-T01、EVO-T02、EVO-T03、EVO-T05 | EVO-R010、EVO-R013 |
| EVO-T05 | 知识归属、绑定与资料范围 | P0 | EVO-T01、EVO-T03 | EVO-R003、EVO-R014、EVO-R015、EVO-R016、EVO-R017 |
| EVO-T06 | 可信组装、范围协议与步骤绑定 | P0 | EVO-T01、EVO-T03、EVO-T04、EVO-T05 | EVO-R011、EVO-R012、EVO-R013、EVO-R016、EVO-R017、EVO-R018 |
| EVO-T07 | 共享查询、引用及所有召回入口 | P0 | EVO-T03、EVO-T05、EVO-T06 | EVO-R015、EVO-R020、EVO-R024 |
| EVO-T08 | 原生最终guard、撤权和受控派发 | P0 | EVO-T06、EVO-T07 | EVO-R019、EVO-R020、EVO-R022 |
| EVO-T09 | PTC、子代理和旁路准入 | P0 | EVO-T08 | EVO-R021、EVO-R029 |
| EVO-T10 | 操作幂等、恢复、生命周期与行动 | P0 | EVO-T03、EVO-T06、EVO-T08 | EVO-R008、EVO-R022、EVO-R023、EVO-R024、EVO-R074、EVO-R095 |
| EVO-T11 | 旧数据、目录和深链迁移 | P0 | EVO-T02、EVO-T03、EVO-T04、EVO-T05、EVO-T06、EVO-T10 | EVO-R025、EVO-R026、EVO-R027、EVO-R028 |
| EVO-T12 | 结构输出、领域事件与结果投影 | P0 | EVO-T01 | EVO-R067、EVO-R068、EVO-R069、EVO-R070、EVO-R071、EVO-R072、EVO-R073、EVO-R074、EVO-R075、EVO-R082、EVO-R092、EVO-R095 |
| EVO-T13 | 多素材审核、发现和复核领域 | P0 | EVO-T01、EVO-T07、EVO-T12 | EVO-R075、EVO-R076、EVO-R077、EVO-R078、EVO-R079、EVO-R082、EVO-R083 |
| EVO-T14 | 精确改写、冲突和版本保存 | P0 | EVO-T10、EVO-T12、EVO-T13 | EVO-R079、EVO-R080、EVO-R081、EVO-R082 |
| EVO-T15 | 经营数据、计算和假设合同 | P1 | EVO-T03、EVO-T07、EVO-T12 | EVO-R084、EVO-R085、EVO-R086、EVO-R087、EVO-R088、EVO-R094 |
| EVO-T16 | 市场资料、机会和证据合同 | P1 | EVO-T07、EVO-T12 | EVO-R089、EVO-R090、EVO-R091、EVO-R092、EVO-R093、EVO-R094 |
| EVO-T17 | 导航与2.7设计契约迁移 | P0 | 无 | EVO-R031、EVO-R032、EVO-R033、EVO-R034、EVO-R035、EVO-R036、EVO-R064 |
| EVO-T18 | 客户端解析、版本和兼容状态 | P0 | EVO-T01、EVO-T12 | EVO-R046、EVO-R051、EVO-R056、EVO-R059、EVO-R061、EVO-R063、EVO-R066、EVO-R073 |
| EVO-T19 | 扩展三分类、包详情与A19迁移 | P0 | EVO-T02、EVO-T11、EVO-T17、EVO-T18 | EVO-R037、EVO-R038、EVO-R039、EVO-R040、EVO-R041、EVO-R042、EVO-R052 |
| EVO-T20 | 连接列表、详情与分步反馈 | P0 | EVO-T03、EVO-T05、EVO-T08、EVO-T18、EVO-T19 | EVO-R043、EVO-R044、EVO-R045、EVO-R046、EVO-R047、EVO-R048 |
| EVO-T21 | 技能、Composer和队列 | P0 | EVO-T04、EVO-T06、EVO-T18、EVO-T19 | EVO-R049、EVO-R050、EVO-R051、EVO-R052 |
| EVO-T22 | 专家统一目录和真实组装 | P1 | EVO-T06、EVO-T11、EVO-T17、EVO-T18 | EVO-R013、EVO-R053、EVO-R054 |
| EVO-T23 | 知识归属、预览与工具目录 | P0 | EVO-T02、EVO-T05、EVO-T07、EVO-T08、EVO-T18 | EVO-R055、EVO-R056、EVO-R057、EVO-R058 |
| EVO-T24 | Chat输出、轨迹与流式衔接 | P0 | EVO-T09、EVO-T10、EVO-T12、EVO-T18 | EVO-R067、EVO-R068、EVO-R069、EVO-R070、EVO-R071、EVO-R072、EVO-R073、EVO-R074、EVO-R075、EVO-R095 |
| EVO-T25 | 审核卡、对照与复核UI | P0 | EVO-T14、EVO-T24 | EVO-R075、EVO-R076、EVO-R077、EVO-R078、EVO-R079、EVO-R080、EVO-R081、EVO-R082、EVO-R083 |
| EVO-T26 | 独立站诊断卡与实验建议 | P1 | EVO-T15、EVO-T24 | EVO-R084、EVO-R085、EVO-R086、EVO-R087、EVO-R088、EVO-R094 |
| EVO-T27 | 市场机会、证据与来源卡 | P1 | EVO-T16、EVO-T24 | EVO-R089、EVO-R090、EVO-R091、EVO-R092、EVO-R093、EVO-R094 |
| EVO-T28 | 真实动作、通知和用户状态整合 | P0 | EVO-T10、EVO-T19、EVO-T20、EVO-T21、EVO-T23、EVO-T24 | EVO-R059、EVO-R061、EVO-R062、EVO-R063、EVO-R095 |
| EVO-T29 | 后端故障注入与服务准入 | P0 | EVO-T09、EVO-T11、EVO-T14、EVO-T15、EVO-T16 | EVO-R001、EVO-R029、EVO-R030、EVO-R096 |
| EVO-T30 | 主题、桌面、安装包与总交付 | P0 | EVO-T17、EVO-T19、EVO-T20、EVO-T21、EVO-T22、EVO-T23、EVO-T25、EVO-T26、EVO-T27、EVO-T28、EVO-T29 | EVO-R030、EVO-R060、EVO-R064、EVO-R065、EVO-R066、EVO-R096 |

## 2. 首个交付单元与共享写面

先完成EVO-T01，再用EVO-T03/05/06/07/08打通一个本地假知识服务的真实登记、受理、步骤、允许与拒绝路径。EVO-T17的纯导航文档与代码可独立开始，但不得让尚未接线的工作流显示已运行。

共享contracts、Main wiring、client、page、文案、session-card-registry只由一名整合owner管理。各票可提出字段需求，只有EVO-T01 owner定义正式字段、版本和缺失语义。任何迁移票不能写第二份DTO。

### EVO-T01 正式对象、协议与唯一DTO合同

位置：Sanbao的appservice/contracts、ports、Main read model及客户端解析。定义扩展包/适配器/连接实例/技能/库/工具、有效上下文、业务输出、事件信封和动作引用。定义安装、配置、运行、授权、能力、任务采用六事实及unknown/unsupported。

交付：正式字段字典、版本握手、兼容reader、状态矩阵。验收：缺状态不补成功，Renderer/模型不能提供最终身份或秘密；schema变更有升级及回退边界。回退保留旧reader，不在新reader验证前改writer。

### EVO-T02 扩展包贡献、来源与影响

位置：Main/extensions/plugin-install、extensions、profile/plugin-generation-inputs和generation-remint。记录真实贡献和反向依赖；系统内置/市场包/包提供本地工具/外部工具分开。保留Generation事务。

验收：系统包拒卸载；贡献未知不写0；安装失败不报已保存；新包待重启与旧运行共存；停用不假撤权；卸载不删账号、凭据或用户库。验证安装允许路径和故障回滚。

### EVO-T03 连接身份、凭据、探测与六事实

位置：mcp、mcp-oauth、mcp-metadata-store、已有安全凭据和IM通道owner。前台聚合连接器，后端分定义/账号实例。目标变化新ID，改名普通修订保留ID。凭据独立修订，不覆盖旧运行引用。

验收：同名账号不串；身份不可核验为unknown；probe保留截断；auth成功不等可执行；API/IM未支持明确标未支持。分步骤失败保留前序。真实秘密不出Main安全服务。

### EVO-T04 技能Provider、双入口与加载

位置：skill-install、bundle-scan、Main skill roster、commerce-session-bridge和Sage自有Host Provider适配。使用pin候选/工厂/control/rank规则，用户和模型入口共定义，来源固定、正文去重与压缩后重载。解析技能对知识库、连接和工具的稳定依赖，不按相似名字替换；缺失、未映射或授权未知不得标就绪。

验收：显式加载在模型处理前；旧方括号手势不假兼容；保存未加载仍待加载；同名选源/工具不混用；缺必需知识库或连接时具体阻塞；全局登记不等本次可执行；组织不可覆盖不只靠rank；Provider失败按批准策略回退，权限/范围失败不回退。目录成本实际测量。

### EVO-T05 知识归属、绑定与资料范围

位置：knowledge-store、expert-kb-bindings、session-kb-context及真实适配。沉淀归属独立于scope，保留多对多绑定；SourceRange结构、配置/授权/映射/范围修订与动态容器分记。

验收：旧库未知归属仍可读；解绑不删库；一个外部库一连接，多个库同连接允许；无法细限可登记但严格查询阻塞；范围外读取前拒绝。静态推荐只读，本机覆写幂等。

### EVO-T06 可信组装、范围协议与步骤绑定

位置：Main/session上下文、appservice受控动作、Host bridge及自有插件，不在desktop/session-assembly写授权。Main登记→版本化Host准入→原prompt→真实step绑定，受理和持久化事实分开。用专家职责/默认库/声明能力、工作流输入/步骤/结果/验收和开放任务现场计划构造运行请求，区分流程定义与运行实例。手动、定时、文件变化、Webhook触发须绑定实际执行身份、已验证输入和去重来源。

验收：工作流定义与实例有不同稳定身份；停用自动化不删除流程；触发输入/来源标签不能提升权限；专家和流程的知识库/连接/工具依赖使用稳定引用，缺失或未映射不就绪，同名工具不替换；开放任务不超声明范围。多steer/queue任务关联明确，无新输入续步有效；新turn不继承旧范围；冲突不取并集/最后值；编辑队列同步边界；伪造requestId无权；恢复核对现有sessionPersistence而非新受理账本。原普通消息兼容，严格能力不支持明确拒绝。

### EVO-T07 共享查询、引用及所有召回入口

位置：Sage知识search/read适配、local/global recall、Repo Wiki/批量查询及真实连接。search有界游标绑定，read opaque ref绑定；自动注入也用allowedBases，个人记忆独立。

验收：A库游标/ref不能读B；0命中不报失败；partial保留缺口；实际limit/页数/字节/截断可追溯；模型不能指定账号/URL/secret或override。search成功后撤权read拒绝。管理预览不借任务/管理员范围。

### EVO-T08 原生最终guard、撤权和受控派发

位置：Host/index、自有guard、mcp-tool-approval、受控内部派发。同步guard读取可信策略，在审批后仍拒绝；外部读取前重核范围与撤权，不按前缀/readonly标签授权。

验收：允许例确实调用tool body，拒绝例body未调用；raw MCP直调拒绝；模型“内部调用”/parent token伪造无效；不裸execute绕过管线。pre-step不假定更新本步全部schema。

### EVO-T09 PTC、子代理和旁路准入

位置：自有Host PTC/child绑定与sandbox策略，pin只读。验证真实内层prepare/dispatch、child首次输入前绑定，外部/恢复缺身份明确拒绝受限访问。

验收：native/PTC/child各有允许与拒绝；缺绑定不扩域；终端/任意插件直连网络单列限制，未覆盖不报全部隔离。保存模式矩阵，拒绝模式不计为可用。

### EVO-T10 操作幂等、恢复、生命周期与行动

位置：Main操作和安全服务、appservice动作、Host审批，不在前端签许可。副作用前operationId/baseId预分配，唯一writer读判写；六态操作，范围/目标/修订重核。

验收：同ID异内容冲突；读失败不重建库；metadata失败不报全部未写；连接成功库失败保留连接；unknown按原operationId核对，不再次新提交；断网不假后台停止，取消请求不假完成；五动作语义独立；关面板不取消；移除登记不删远端/共享凭据。动作真正绑定目标与参数，审批不是执行完成。

### EVO-T11 旧数据、目录和深链迁移

位置：extensions、专家目录store、knowledge bindings、readers和路由。迁移plugins/agents显示口径不全局改键，A19内容迁专家，旧ID/深链/团队/绑定不丢。消费EVO-T01合同不再定义DTO。

验收：重复迁移不复制；名称/metadata/共享凭据冲突待确认；旧schema不判空；writer切换前reader和备份验证；回退不宽查询、不删除原数据。市场与管理共安装状态。

### EVO-T12 结构输出、领域事件与结果投影

位置：Main/session-channel-fold、tool-results、Main状态DTO、session transport、assembly和card-registry的共享合同。补全table/key-values/image/file及业务事实，不对任意JSON猜业务含义。领域事件完整条目、对象修订、cursor和唯一事实提交。

验收：结构字段端到端保留；未知fallback可理解且安全；read≠success；批准≠执行；同事件不重复计数，同修订异内容拒；saved事件只代表核对成功，unknown用operation；大载荷引用分页。不得靠宽松校验补假字段通过。

### EVO-T13 多素材审核、发现和复核领域

位置：review-store与可信审核服务、artifact版本/说明材料、appservice。建立包/素材/报告/发现、检查覆盖、判断/依据、跨素材和原问题复核关系。

验收：待审素材/证明材料/背景角色分开，稳定materialId和内容摘要对应实际版本；增删替换生成新包，旧报告不重写。读取/OCR不等全图已审；risk和partial可共存；问题/位置计数不同；同名新版本不继承；单问题多处不因改一处关闭；复用核对全部依赖；空findings不关问题；人工纠正记录依据，不授发布权。

### EVO-T14 精确改写、冲突和版本保存

位置：review rewrite、artifact版本及操作服务。采纳记录独立于生成/保存，确定位置+原文+基准版本+建议修订，合并同修改但保留问题关联。

验收：重复quote不改首处；冲突和语义不一致阻止该素材自动保存；无原文只建议清单；并发新编辑不覆盖；unknown按原操作核对；撤销生成新版本不删历史/后续编辑；图片未有编辑能力只提供指引。

### EVO-T15 经营数据、计算和假设合同

位置：commerce诊断服务与实际连接适配，不全局替代参数估算计算器。定义范围/快照、基础度量、可信计算、估算/模型假设、缺值/0和口径。

验收：同币种不强制FX；不同比较期/时区/分母/退款口径不可算则解释；基期0不无限增长；比率不平均；营收/ROAS/ROI/净利分开，广告重复归因不求和；没有数据只页面观察。模型不造数，合法计算允许绘图且可追输入。

### EVO-T16 市场资料、机会和证据合同

位置：受控检索/读取、source内容快照与市场诊断。资料/观察/机会/支持和反例分开，日期、样本单位与独立性明确。

验收：搜索链接不算已读；成功0命中不报失败；无资料可给明确探索假设但不造实证规模；3文章不等3用户；冲突与证据充分度不互斥；不以N<10或多来源自动high confidence；quote高亮须核实，未定位可显示来源限制。

### EVO-T17 导航与2.7设计契约迁移

位置：desktop-sidebar-shell、sidebar-nav-groups、Page、route/命令、DESIGN、figma-final-surface-contract和拓扑测试。工作流置顶、资源四项、工作区/账号保持，无未读红点。

验收：A01系列/98c及实际页面正确，workflows定义不等运行实例；浅深窄栏一致；256/52栏、400抽屉、44账号目标保持；只改已授权导航/对象文案，Token不变。全量设计画板需真实清单，不假100屏已完成。

### EVO-T18 客户端解析、版本和兼容状态

位置：client/contracts/parser/session状态、现有通用StatePanel。消费唯一DTO，明确未知、未支持、partial、失败、过期和完整/分页快照。

验收：缺auth/currentRevision/load不补真；业务六事实各自可核对；未知预览不等0或失败；旧事件不覆盖新对象；fixture不能开真实动作。秘密不传Renderer。

### EVO-T19 扩展三分类、包详情与A19迁移

位置：extensions-market/unified-market、plugin-market、installed-plugins、extension-items、page。市场/扩展包/连接器/技能四入口，市场三对象，专家迁资源。

验收：旧实体和深链保留；系统不可卸载；贡献/影响未知不写0；包提供工具不标系统内置；停用待重启不假撤权；业务边界12px单行，关键失败不是faint。没有第二市场/安装状态源。

### EVO-T20 连接列表、详情与分步反馈

位置：extension-items/mcp-form-v2/mcp-actions、实际API/IM适配。用途筛选和MCP/API/Webhook独立，卡片一主徽标，详情多事实和多库。

验收：未核账号不加已验证；授权成功但未运行仍不可执行；旧/新配置并列未知不假旧token有效；失败保留连接/草稿；测试截断可见；登记库为显式选项；核对/重试/取消真接线；禁用说明键盘可读。

### EVO-T21 技能、Composer和队列

位置：preset-skills、skill detail、composer、Main input-selections与queue bridge。用途/来源、依赖、加载事实分开，发送前明确选库意图及范围；已发任务不随草稿变。

验收：选中不loaded；加载失败不换源；queue编辑/转steer不扩域；IME不误发；重复点击不重复提交；显式不选库不恢复默认；技能关联无正文不冒调用。

### EVO-T22 专家统一目录和真实组装

位置：expert directory/profile/teams/knowledge panel、composer expert picker。53位内置目录与自建团队归一，职责/默认库/声明能力分开。

验收：A19旧专家仍可找；推荐与用户绑定来源可读；解绑不删库/账号或授权；多个库按项保存；专家依赖来源明确，缺失/未映射不就绪，同名Tool不替换；明确选择不静默补默认；目录数量不等生产授权。权限/禁用/操作恢复的统一行为由EVO-T28消费后端事实实现，EVO-T22不新建状态系统。

### EVO-T23 知识归属、预览与工具目录

位置：knowledge pages、sourceRange editor、independent preview、settings工具目录。岗位/组织/业务沉淀不改scope；资源树只真实发现，externalId须校验。

验收：五类预览布局区分partial、denied、failed、unknown，未发起/查询中不归0；预览不能借当前任务/管理员范围；库删除登记不删远端；工具来源精确、注册不等本次可执行，无账号工具不虚造连接。

### EVO-T24 Chat输出、轨迹与流式衔接

位置：session-stream-buffer/main-column/assembly/card-registry/process/Markdown。正文业务优先，结构完整再发布，真实轨迹包括PTC和child，未知可读fallback。

验收：局部结果不整包完成；流结束不保存/审核完成；推理不充进度；复用key不重复；用户选择/展开/编辑保留；迟到旧结果归历史；断网不假停止；格式错不误执行失败；raw细节脱敏且受控。

### EVO-T25 审核卡、对照与复核UI

位置：review-reports-section、summary card、artifact preview及操作。risk/coverage、采纳/草稿/保存/复核独立，版本和原问题关联。

验收：包/素材版本和角色明确，不能按同名文件或同消息上传继承旧报告；多素材缺口直接可见；改一处不全关闭；冲突不应用全部；草稿ready不已保存；新版本待复核；无原文不完整改写；导出保留限制；不存在通过并发布。虚构样例逐阶段核对。

### EVO-T26 独立站诊断卡与实验建议

位置：新增或复用commerce卡、表格、来源详情和产物。范围、口径、有效数据、可追计算、估算与假设分段，不推倒现有样式。

验收：缺费不0ROI；平台归因不真实总营收；日转化率不平均；零分母/不可比显示理由；图表缺点不补0；页面观察不确认因果；创建实验与实际执行不同。

### EVO-T27 市场机会、证据与来源卡

位置：机会/观察列表、引用与快照preview、支持/反对证据和table。同卡分段即可，不造未经校准分数。

验收：样本单位/去重/独立性可见；空命中不失败；无依据探索标注；无效引用不高亮但不空白丢结果；反例保留；没有数字不能画市场趋势；数据图表与可核对来源一致。

### EVO-T28 真实动作、通知和用户状态整合

位置：action groups/dock、shared notice、controller。动作只可信后端生成，绑定参数/目标/修订/权限，依据真实policy审批；不不可见地给Agent泛指令让它自行改目标。

验收：模型Markdown不能执行；合法普通链接仍可按安全规则查看；未授权不泄漏敏感目标；真实授权范围/期限/撤销结果可读，允许一次不扩库，没有默认全库/关闭范围/共享token选项；安装失败不成功toast；read/allowed-once非执行完成；关面板不取消，重复点击不重建，unknown保留草稿只核对；当前/新配置及用户选择稳定，禁用原因可键盘读，无轮询/动画假进度。

### EVO-T29 后端故障注入与服务准入

范围：全部后端票的允许与拒绝、持久化重启、真实controller、范围/引用、PTC/child、操作unknown、业务域输出。沿用Sanbao现有门禁，不降低阈值或加豁免。

验收：原14/8/10研究不计生产通过；对每新安全测试有可达允许负控；真实服务缺账户标未测，不借他人凭据；schema/route/ADR登记一致；仅local不称生产准入。前端独立验收不被后端代替。

### EVO-T30 主题、桌面、安装包与总交付

范围：导航、扩展、知识、专家、chat和三业务卡；浅深、五主题、1024/800真实覆盖、256/52/400/44和2.7工艺。单测、Stitch、桌面、安装包和外部服务逐层报告。

验收：所有EVO-R有对应证据，旧深链/IME/focus/disabled/长名称/失败/unknown可操作。实际画板清单代替100屏口头声明。未实施功能不标完成，条件未满足票保持blocked。发布Sanbao产品另授权，不由本仓库commit自动许可。

## 3. 回退与关闭规则

每张票关闭记录包含活动仓commit、修改文件、需求、命令、允许/拒绝实际输出、未测项和数据回退。范围/授权失败不回默认库，数据迁移失败不判空，操作未知不再副作用。

代码回退与数据降级不同。保留已提交结果、历史版本和唯一writer，旧reader无法读新schema时阻止未经验证降级。只有功能层真实验收才能改变票状态。
