# 在线购物系统 · 小组 Wiki

代码仓库：[online-shopping-mvp](https://github.com/LittleChenLiya/online-shopping-mvp)（公开）。本 Home 地址固定，后续评审继续使用。

## 基本情况

- 项目组号：第十二组
- 组长：王暾（wangtun773）；仓库由谢相逸创建并持有（LittleChenLiya）。
- 当前成员：王暾、余昕越、黄扬轩、曾大君、谢相逸、庄云月（Ricee1129）。
- 项目范围：在线购物系统基线需求。
- 已完成评审：第 1 次，日期 2026-10-08。
- 当前阶段：第 2 次迭代，课程评审日期 2026-10-22。
- 技术调整：第 1 阶段 Python 后端作为历史版本保留；后续正式后端统一迁移为 Java，建议 Java 17 + Spring Boot + Maven。HTML/CSS/JavaScript 前端继续通过 REST API 与 Java 后端交互。Java 迁移尚未完成。
- 第 1 阶段提交了 01-05 五个模块；当前六人职责也包含 06 系统测试，详见新版协作指南。

## 当前分工（第 2 阶段，按前后端接口）

| 成员 | 方向 | 负责范围 | 接口/成果边界 |
|---|---|---|---|
| 谢相逸 | 前端 | 页面与交互维护 | #shop/#buy/#products/#trades/#account 页面，通过 API 访问后端 |
| 余昕越 | Java 后端 | 商品公开浏览、购买意向 | GET /api/product、POST /api/intents |
| 王暾 | Java 后端 | 商品发布与列表/历史 | GET/POST /api/products；协调接口冻结、PR 审查 |
| 黄扬轩 | Java 后端 | 交易查询、冻结与状态处理 | GET /api/trades、POST /api/trade；核定 action 和状态规则 |
| 曾大君 | Java 后端与集成 | 账号认证、会话、应用入口、Maven 构建和模块集成 | /api/account、/api/login、/api/logout、/api/password；集成测试与构建说明 |
| 庄云月 | 跨前后端接口验收 | 06 系统测试、接口验收、回归执行与证据记录 | test_acceptance.py、run_tests.py；Java 迁移后按同一验收场景验证 API |

谢相逸负责前端，余昕越、王暾、黄扬轩、曾大君负责 Java 后端各接口模块；庄云月负责跨前后端系统测试。模块负责人维护对应 Java 测试；实际完成情况以 PR、代码和运行证据为准。

## 已上传成果

- [前端界面成果与关键函数说明](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%88%90%E6%9E%9C%E7%89%A9-%E5%89%8D%E7%AB%AF%E7%95%8C%E9%9D%A2)
- [前端接口与集成约定](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E5%89%8D%E7%AB%AF%E6%8E%A5%E5%8F%A3%E4%B8%8E%E9%9B%86%E6%88%90%E7%BA%A6%E5%AE%9A)
- [协作与提交指南](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E5%8D%8F%E4%BD%9C%E4%B8%8E%E6%8F%90%E4%BA%A4%E6%8C%87%E5%8D%97)
- [Java 后端迁移与接口契约](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/Java-%E5%90%8E%E7%AB%AF%E8%BF%81%E7%A7%BB%E4%B8%8E%E6%8E%A5%E5%8F%A3%E5%A5%91%E7%BA%A6)
- Python 代码作为第 1 阶段历史版本保留；Java 通过构建和接口验收后再标为当前后端主线。

## 正式评审报告（最新放最下面）

- [第1次阶段性评审报告](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E7%AC%AC1%E6%AC%A1%E9%98%B6%E6%AE%B5%E6%80%A7%E8%AF%84%E5%AE%A1%E6%8A%A5%E5%91%8A)
- [第2次阶段性评审报告](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E7%AC%AC2%E6%AC%A1%E9%98%B6%E6%AE%B5%E6%80%A7%E8%AF%84%E5%AE%A1%E6%8A%A5%E5%91%8A)

## 本阶段优先事项

1. 冻结 REST API 路径、字段、错误响应和登录 Cookie 约定。
2. 建立可运行、可由 Maven 构建的 Java 后端。
3. 按原业务行为迁移 Python 后端模块并补充 Java 接口测试。
4. 由庄云月按第 1 阶段六人版验收场景执行跨接口回归；前端与 Java 服务联调买家浏览/意向、卖家登录/发布/交易处理主流程。
5. 补齐构建、部署、测试和真实运行演示证据；完成前不宣称 Java 版本已验收。

## 第一次汇报配套材料

- [需求规格说明书](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E9%9C%80%E6%B1%82%E8%A7%84%E6%A0%BC%E8%AF%B4%E6%98%8E%E4%B9%A6)
- [总体迭代计划](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%80%BB%E4%BD%93%E8%BF%AD%E4%BB%A3%E8%AE%A1%E5%88%92)
- [构建部署与接入说明](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%9E%84%E5%BB%BA%E9%83%A8%E7%BD%B2%E4%B8%8E%E6%8E%A5%E5%85%A5%E8%AF%B4%E6%98%8E)
- [测试用例与运行说明](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%B5%8B%E8%AF%95%E7%94%A8%E4%BE%8B%E4%B8%8E%E8%BF%90%E8%A1%8C%E8%AF%B4%E6%98%8E)
- [第一次汇报交接清单](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E7%AC%AC%E4%B8%80%E6%AC%A1%E6%B1%87%E6%8A%A5%E4%BA%A4%E6%8E%A5%E6%B8%85%E5%8D%95)
- [成果物-第一次汇报材料](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%88%90%E6%9E%9C%E7%89%A9-%E7%AC%AC%E4%B8%80%E6%AC%A1%E6%B1%87%E6%8A%A5%E6%9D%90%E6%96%99)

## 成员成果入口

- [商品浏览与购买意向](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%88%90%E6%9E%9C%E7%89%A9-%E5%95%86%E5%93%81%E6%B5%8F%E8%A7%88%E4%B8%8E%E8%B4%AD%E4%B9%B0%E6%84%8F%E5%90%91)
- [商品发布与历史](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%88%90%E6%9E%9C%E7%89%A9-%E5%95%86%E5%93%81%E5%8F%91%E5%B8%83%E4%B8%8E%E5%8E%86%E5%8F%B2)
- [交易与冻结管理](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%88%90%E6%9E%9C%E7%89%A9-%E4%BA%A4%E6%98%93%E4%B8%8E%E5%86%BB%E7%BB%93%E7%AE%A1%E7%90%86)
- [卖家账号与系统集成](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E6%88%90%E6%9E%9C%E7%89%A9-%E5%8D%96%E5%AE%B6%E8%B4%A6%E5%8F%B7%E4%B8%8E%E7%B3%BB%E7%BB%9F%E9%9B%86%E6%88%90)
- [系统测试与跨接口验收](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/第2次阶段性评审报告)
- [仓库上传快照](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/%E4%BB%93%E5%BA%93%E4%B8%8A%E4%BC%A0%E5%BF%AB%E7%85%A7)

公开源码和 Wiki 无需登录浏览；未向课程 Wiki 或钉钉群代发内容。