# 电商核心链路接口自动化测试框架 (E-commerce API Automation)

##  项目简介
本项目是一个基于 `Python + Pytest + Requests` 搭建的**全栈接口自动化测试框架**。为了脱离对外部不稳定公网接口（如 httpbin）的依赖，本项目使用 `Flask + SQLite` **独立开发了真实的业务 Mock 后端**，实现了包含 Token 鉴权、真实数据库落库、以及并发防超卖的完整电商核心业务闭环测试。

##  技术栈
*   **自动化测试**: Python, Pytest, Requests
*   **后端 Mock 服务**: Flask, SQLite3
*   **测试工具**: Allure (测试报告), YAML (数据驱动), Logging (日志)
*   **CI/CD**: Git, GitHub Actions (实现代码 Push 自动回归测试)

##  框架架构
*   `api/`: 接口层，使用面向对象思想封装请求，统一管理环境域名与 Token Header。
*   `common/`: 工具层，封装了通用日志模块 (`logger`) 和数据库通用操作类 (`db_util`)。
*   `data/`: 数据层，存放 YAML 格式的测试用例数据，实现数据与代码解耦。
*   `mock_server/`: 真实的后端服务，包含登录鉴权、商品查询、下单库存扣减等真实逻辑。
*   `testcases/`: 测试用例层，包含数据驱动测试与真实的业务场景测试。

##  设计取舍与核心亮点 (这也是我最大的收获)
*   **全链路闭环验证**：不再仅仅是校验 HTTP 200，测试用例会在调用下单接口后，直接通过 `db_util` 执行 SQL 语句查询数据库，校验库存是否真实扣减，实现真正的数据一致性校验。
*   **并发防超卖校验**：自行设计防超卖边界测试场景。通过 SQL 强行将库存置为 1，连续两次调用下单接口，结合后端的乐观锁（`stock > 0`）判断，精准断言第二次请求被拦截（返回业务 `code: 400`）。
*   **全局鉴权注入**：利用 Pytest 的 `conftest.py` 结合 `@pytest.fixture(scope="session")`，实现全局仅登录一次，并将 Token 自动注入到所有需要鉴权的测试用例中。
*   **防御性编程与死锁防范**：在数据库操作类中全面使用 `try...finally` 确保连接被安全关闭；在提取 JSON 数据时使用 `.get()` 链式调用，防止 `KeyError` 导致框架中断。
*   **CI/CD落地**：配置 GitHub Actions 流水线，云端会自动安装 Flask 依赖、后台启动 Mock 服务，并执行全量 Pytest 测试。

##  待优化方向
*   引入 `requests.Session()` 保持长连接，进一步提升执行效率。
*   增加网络抖动时的失败重试机制（Retry）。
*   增加多端（Web/App）兼容性自动化覆盖。