# 实施与验收

## 开始前

这是文档任务仓库，不在这里安装Sanbao产品依赖或运行Electron。产品实施会话先读取当前Sanbao HEAD、AGENTS、DESIGN、contracts、数据writer和门禁。参考SHA只用于历史定位，不代替最新状态。

先读根目录方案、spec、ticket，再读合同字典、来源映射和本文件。旧稿不是并行规范。EVO-T01管理正式合同，其他票只消费/提出需求。共享client/page/copy/registry由一个整合owner管理。

## 第一交付单元

先正式协议与reader兼容，再连接/SourceRange/可信组装/sharedSearch/guard。用真实控制器和假服务贯穿意图登记、实际受理、step边界、合法调用、范围拒绝和恢复。拒绝模式不等可用模式。

导航EVO-T17可以并行做纯结构迁移，产品功能不存在不能假active。前端fixture只允许设计，不解除后端依赖。真实账户不足标未测，不借别的用户凭据。

## 文档检查

```sh
python3 -I scripts/validate.py
python3 -I scripts/test_validate.py
```

修改规范/票据后运行`--refresh`生成追踪，必须再运行校验和负控。校验只证明文档一致性、源ID映射、依赖、链接和公开内容规则，不证明功能正确。

## 产品验收样本

| 编号 | 场景 | 预期与负例 | 相关票 |
| --- | --- | --- | --- |
| AC01 | 所有侧栏/窄窗/主题 | 工作流置顶，无红点；资源四项；旧入口去向正确 | EVO-T17、EVO-T30 |
| AC02 | 系统包/市场包 | 系统不卸载；失败不成功；待重启不已加载；贡献未知不0 | EVO-T02、EVO-T19 |
| AC03 | 两同名账号/身份变化 | ID稳定且不串；目标变化新连接；未知身份不继承权限 | EVO-T03、EVO-T20 |
| AC04 | 授权/运行/登记分步 | auth成功不等write；登记失败保留连接；unknown原操作核对 | EVO-T03、EVO-T10 |
| AC05 | Skill写入/目录/正文 | 保存不即时生效；四invocation组合、来源冲突、去重与重载 | EVO-T04、EVO-T21 |
| AC06 | 角色绑定/归属标签 | 多角色多库；解绑不删；组织归属不授权；旧库可读 | EVO-T05、EVO-T22、EVO-T23 |
| AC07 | 显式选A/defaultB/explicit-none | A不扩B；空库不检索；合法无知识计算允许 | EVO-T06、EVO-T08 |
| AC08 | 多queue/steer/续步/恢复 | 不取并集/最后值；任务epoch正确；无绑定受限拒绝 | EVO-T06 |
| AC09 | 共享query/ref/游标 | 跨库/任务篡改拒绝；0hits完整不是失败；撤权后read拒绝 | EVO-T07、EVO-T08 |
| AC10 | raw MCP/PTC/child/终端 | raw拒绝，内部派发合法；各模式正负证据；旁路未覆盖标未支持 | EVO-T08、EVO-T09 |
| AC11 | operation读失败/重复/并发 | 不新建第二库；同ID异内容冲突；唯一writer；unknown不重放 | EVO-T10 |
| AC12 | old schema/agents/A19 | 旧数据不空；深链/团队迁移；reader前writer不切；不force数据降级 | EVO-T11 |
| AC13 | table/key-values/image/raw/unknown | 完整结构到卡；未知可读；秘密/大数据不fallback外泄 | EVO-T12、EVO-T24 |
| AC14 | stream/settling/旧修订/重复 | 流结束非完成；stable key不重复；用户选择/编辑保留 | EVO-T12、EVO-T18、EVO-T24 |
| AC15 | 审批read/轨迹/PTC | 批准不是执行；read非success；真实轨迹覆盖与限制 | EVO-T24、EVO-T28 |
| AC16 | 多素材/跨素材/partial | 风险和缺口同显；无findings不全通过；多位置计数 | EVO-T13、EVO-T25 |
| AC17 | 重复quote/冲突/新编辑 | 不改首处；冲突不全保存；基础变更拒绝，不覆盖手动编辑 | EVO-T14、EVO-T25 |
| AC18 | 保存unknown/撤销/复核 | 原operation核对；新版本待复核；恢复版本不删历史；局部复用有依据 | EVO-T14、EVO-T25 |
| AC19 | 缺费/0/基期0/周期不齐 | 缺不0；不可比给原因；比率不平均；ROAS/ROI不混 | EVO-T15、EVO-T26 |
| AC20 | 页面观察/估算/归因 | 估算明确默认输入；页面不证转化；多平台归因不求和 | EVO-T15、EVO-T26 |
| AC21 | 3文档/转载/0检索/冲突 | 样本单位/独立性明确；0结果非失败；探索无依据不实证 | EVO-T16、EVO-T27 |
| AC22 | citation/提取/趋势 | 无效不假高亮；可信计算可图；无时序不造趋势；反例保留 | EVO-T16、EVO-T27 |
| AC23 | Markdown伪按钮/action篡改 | 不执行业务链接；后端重核目标/修订；合法浏览链接仍受规则 | EVO-T10、EVO-T28 |
| AC24 | 2.7/禁用/focus/IME/长名 | 256/52/400/44与实际基准；五主题真实截图；失败可读不只hover | EVO-T30 |

这些都是待实施的产品测试。当前仓库测试不得把它们打印成生产PASS。测试必须验证真实允许/拒绝行为，不能只fixture Props或事件名字。

## 实施者命令

以下是参考Sanbao现有scripts，实施前核对活动仓，不在本仓库运行：

```sh
pnpm --dir apps/sage-shell typecheck
pnpm --dir apps/sage-shell test
node --test scripts/gates/figma-surface-alignment.test.mjs
pnpm gate
```

之后按当前规定执行full/strict、Electron和安装包检查。不能降低阈值/添加豁免为过门禁。图稿、单测、真实Host、桌面、外部服务与安装包独立记录。

## 关闭记录

每票记录产品commit、文件、规范ID、命令、关键输出、允许/负控、未测、回退。文档校验和本仓库Git推送只改变文档交付，不关闭产品票。

敏感出站、发布资格、部署、真实数据删除和未知副作用恢复都使用相应权限；文档不是额外授权。无法验证schema降级或外部模式时明确blocked，保留原数据与历史。
