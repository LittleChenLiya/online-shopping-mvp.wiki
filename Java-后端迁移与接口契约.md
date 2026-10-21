# Java 后端迁移与前后端接口契约

## 技术边界

第 1 阶段 Python 后端是已评审历史版本。后续后端主线迁移到 Java；建议 Java 17、Spring Boot、Maven。现有 HTML/CSS/JavaScript 前端继续保留，通过 REST API 调用 Java 服务。Java 迁移完成前，保留已评审 Python 快照，不把迁移计划写成完成状态。

建议工程目录为 backend-java/，按 account、product、intent、trade 分包。Controller 处理 HTTP，Service 处理业务规则，DTO 定义请求和响应，持久化层沿用已确认的数据模型。数据库与依赖由小组统一确认。

## 六人分工

| 成员 | 方向 | 工作范围 |
|---|---|---|
| 谢相逸 | 前端 | 维护 #shop/#buy/#products/#trades/#account 页面和交互；按接口契约发起请求 |
| 余昕越 | Java 后端 | 商品公开查询、购买意向：GET /api/product、POST /api/intents |
| 王暾 | Java 后端与接口协调 | 商品发布与管理列表：GET/POST /api/products；协调接口冻结与 PR 审查 |
| 黄扬轩 | Java 后端 | 交易、意向与商品状态：GET /api/trades、POST /api/trade；对照现有代码确认 action 和状态转换 |
| 曾大君 | Java 后端与集成 | 账号与会话接口、Spring Boot 入口、Maven 构建、模块集成 |
| 庄云月（Ricee1129） | 系统测试与跨层验收 | 维护 06_系统测试、test_acceptance.py、run_tests.py；把验收场景对齐 Java API，补充接口/浏览器流程回归证据并报告缺陷 |

所有成员按前后端接口协作：后端负责人实现并测试接口，谢相逸按契约接入页面，庄云月负责跨层验收和回归记录。庄云月已有的 Python 测试脚本可作为第一阶段验收用例来源；Java 阶段需据此补齐适配新服务的测试，不能仅保留无法运行的旧测试。实际贡献以仓库 PR 和可运行成果为准。

## 通用约定

- 请求和响应使用 JSON；错误响应使用 { "error": "原因" } 并返回合适错误码。
- POST 使用 Content-Type: application/json。登录用 HttpOnly Cookie；前端同源请求携带 Cookie。
- 金额以整数分传输和保存；输入价格按元字符串校验后转换。
- 编号为正整数。公开接口不返回买家姓名或联系方式。
- 未登录访问卖家管理接口返回 401；输入不合法返回 400；资源不存在返回 404；业务状态冲突返回 409。
- 购买意向仅记录线下联系意愿，不代表在线付款或交付。

## API 清单

| 方法与路径 | 登录 | 请求字段 | 响应要点 |
|---|---|---|---|
| GET /api/product | 否 | 无 | product：商品对象或 null；公开在售/冻结商品 |
| POST /api/intents | 否 | product_id、buyer_name、contact、note | id、message |
| GET /api/account | 否 | 无 | logged_in、username |
| POST /api/login | 否 | username、password | message；设置 HttpOnly Cookie |
| POST /api/logout | 否 | 空对象 | message；清除会话 Cookie |
| POST /api/password | 是 | old_password、new_password | message；改密后清旧会话 |
| GET /api/products | 是 | 无 | products 数组 |
| POST /api/products | 是 | name、description、price、image | id、message |
| GET /api/trades | 是 | 无 | product、intents、events |
| POST /api/trade | 是 | product_id、action；冻结操作另需 intent_id | message |

action 的合法值、商品状态转换和异常边界由黄扬轩对照现有代码/需求列出，经前后端确认后冻结。本页不预设未核实的交易动作名称。

## 迁移和验收

1. 保留第一阶段 Python 实现快照，整理业务行为、字段校验、状态转换和现有测试。
2. 前后端共同确认 API 字段、错误码、Cookie、交易 action，并维护接口说明。
3. 建立 Maven 工程并统一错误处理；按模块迁移 Java 业务代码，分别提交 PR。
4. 每个 PR 附模块测试结果；以原行为为基准核对，不能只改文件扩展名。
5. 联调买家查询/提交意向、卖家登录/发布商品、查看意向、冻结/恢复/成交流程。
6. 通过 mvn clean test package，补齐部署说明和真实运行证据后，才将 Java 标为当前验收版本。

### 完成检查表

- [ ] 后端功能由 Java 提供，不依赖 Python 启动。
- [ ] Maven 可在干净环境构建，JDK/Maven 版本和步骤已说明。
- [ ] API 参数校验、错误码、响应字段和会话行为符合契约。
- [ ] 自动测试覆盖正常流程、输入错误、未登录、资源不存在和非法状态转换。
- [ ] 浏览器端主流程联调通过并有真实运行证据。
- [ ] README、Wiki、成员成果链接与实际代码及 PR 一致。

参考：[课程系统验收标准](https://github.com/sebestp/coursewise/wiki/系统验收标准) · [现有前端接口约定](https://github.com/LittleChenLiya/online-shopping-mvp/wiki/前端接口与集成约定)。