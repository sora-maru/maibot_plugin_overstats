# 本地验证记录

## 1.1.6 · 2026-12-21 · MaiBot 1.5.0

GitHub 官方 latest 正式版为 [v1.5.0](https://github.com/Mai-with-u/MaiBot/releases/tag/v1.5.0)，发布时间为北京时间 2026-12-20 19:41:15，对应源码提交 `63208b6c22e29d8a2918e9624ab1ee3222bbcee7`，要求 `maibot-plugin-sdk>=2.24.0`、`aiohttp>=3.14.3`；官方最新正式版 SDK 为 [v2.24.0](https://github.com/Mai-with-u/maibot-plugin-sdk/releases/tag/v2.24.0)（提交 `e16b9d80fc5a173a6c5a1d8f78ad6d60604da31f`）。

**结果：MaiBot 1.5.0 + SDK 2.24.0 与 MaiBot 1.4.10 + SDK 2.24.0 均 63 项通过，旧 SDK 2.16.0 回归 54 项通过 / 9 项 Host 检查跳过；Ruff（`E,F,W`，忽略 `E501`）、`py_compile` 与 `git diff --check` 全部通过。**

| 环境 | 验证内容 | 结果 |
| --- | --- | --- |
| Windows / Python 3.13.5 / SDK 2.24.0 / aiohttp 3.14.5 / Pydantic 2.14.4 | 完整插件回归及真实 MaiBot 1.5.0 清单校验、加载、配置启用判定、Hook 改写契约、注册、停止流程 | 63 项通过 |
| Windows / Python 3.13.5 / SDK 2.24.0 / aiohttp 3.14.5 / Pydantic 2.14.4 | 完整插件回归及真实 MaiBot 1.4.10 兼容回归 | 63 项通过 |
| Windows / Python 3.13.5 / SDK 2.16.0 / aiohttp 3.13.2 / Pydantic 2.12.4 | 旧 SDK 的配置、中文标签、原绑定数据、HTTP 与消息发送接口 | 54 项通过，9 项 Host 专用检查跳过 |

本次针对 MaiBot `v1.4.11` / `v1.5.0` 的核查与补充验证：

- 清单在 Host `1.3.16`、`1.4.7`、`1.4.10`、`1.5.0`、`1.5.1` 版本值下均零错误、零警告通过真实 `ManifestValidator` 校验；`aiohttp>=3.9,<4` 依赖约束与 Host `aiohttp>=3.14.3` 重叠且当前 `3.14.5` 无弃用警告。
- 核对 MaiBot 1.5.0 `capabilities/core.py` 与 `capabilities/registry.py`：`send.text` 与 `send.image` 参数及默认布尔返回值语义保持兼容（新增 `post_delivery_errors` 仅在 `return_details=True` 返回）。
- 验证 MaiBot 1.5.0 `plugin_enabled.is_plugin_config_enabled` 对本插件默认配置与禁用配置的解析、真实 `PluginLoader` / `PluginRunner._build_plugin_registration_payload` 注册载荷与 `ComponentRegistry.has_enabled_hook_handler` 缓存刷新。
- 保留全中文配置分区、字段名、描述及原有 TOML 键名、`config_version = "1.0.0"` 与 `local.overstats` 数据目录。
- **未在真实运行环境验证的路径**：尚未启动完整 MaiBot 1.5.0 进程、SnowLuma / QQ 适配器（`v1.3.3`）收发图片或连接实际部署的 Overstats 后端与真实 AI 分析服务，仍需部署后端到端验收。

## 1.1.5 · 2026-12-10 · MaiBot 1.4.10

GitHub 官方 latest 正式版为 [v1.4.10](https://github.com/Mai-with-u/MaiBot/releases/tag/v1.4.10)，发布时间为北京时间 2026-12-07 22:39:15，对应源码提交 `7be744c3a5fed7339e7db9933aca38a8262c4721`，要求 SDK >= 2.23.0；官方最新正式版 SDK 为 [v2.24.0](https://github.com/Mai-with-u/maibot-plugin-sdk/releases/tag/v2.24.0)，发布时间为北京时间 2026-12-09 11:01:30，对应源码提交 `e16b9d80fc5a173a6c5a1d8f78ad6d60604da31f`。

**结果：MaiBot 1.4.10 + SDK 2.24.0 与 MaiBot 1.4.7 + SDK 2.23.0 均 61 项通过，旧 SDK 2.16.0 回归 54 项通过 / 7 项 Host 检查跳过；Ruff（`E,F,W`，忽略 `E501`）、编译与 Git 空白检查通过。**

| 环境 | 验证内容 | 结果 |
| --- | --- | --- |
| Windows / Python 3.13.5 / SDK 2.24.0 / aiohttp 3.14.5 / Pydantic 2.14.4 | 完整插件回归及真实 MaiBot 1.4.10 加载、注册、Hook 改写契约、停止流程 | 61 项通过 |
| Windows / Python 3.13.5 / SDK 2.23.0 / aiohttp 3.14.5 / Pydantic 2.14.4 | 完整插件回归及真实 MaiBot 1.4.7 加载、注册、停止流程 | 61 项通过 |
| Windows / Python 3.13.5 / SDK 2.16.0 / aiohttp 3.13.2 / Pydantic 2.12.4 | 旧 SDK 的配置、原绑定数据、HTTP 与消息发送接口 | 54 项通过，7 项 Host 专用检查跳过 |

在 1.1.4 验证项基础上，本次针对 MaiBot 1.4.10 变更补充验证：

- 清单在 Host `1.3.16`、`1.4.7`、`1.4.10` 版本值下均零错误、零警告通过真实 `ManifestValidator` 校验。
- 真实 `ComponentRegistry.has_enabled_hook_handler("chat.receive.after_process")` 在注册、禁用插件与重新启用插件后的预排序缓存刷新行为正常。
- 对齐 MaiBot 1.4.10 的 `chat.receive.after_process` 无二进制序列化（`include_binary_data=False`）与 `HookDispatchResult.modified` 改写判定：普通消息不返回 `modified_kwargs`；命中艾特指令时改写正文、保留 `raw_message`，经官方 `get_command_text` 与 `ComponentRegistry.find_command_by_text` 正确路由至 `local.overstats`。
- 以上仍为本地兼容与模拟服务验证；真实 QQ 收发图片、实际部署的 Overstats 后端接口与真实 AI 分析需部署后验收。

## 1.1.4 · 2026-11-20 · MaiBot 1.4.7

GitHub 官方 latest 正式版为 [v1.4.7](https://github.com/Mai-with-u/MaiBot/releases/tag/v1.4.7)，发布时间为北京时间 2026-11-19 01:15:12。对应源码提交 `b7f36825463413c47e61d44fe8a93427f6fe5a6f`，要求 SDK >= 2.23.0。

**结果：新环境 59 项通过，旧 SDK 回归 54 项通过 / 5 项 Host 检查跳过；静态检查通过。**

| 环境 | 验证内容 | 结果 |
| --- | --- | --- |
| Windows / Python 3.13 / SDK 2.23.0 / aiohttp 3.14.5 / Pydantic 2.14.4 | 完整插件回归及真实 MaiBot 1.4.7 加载、注册、停止流程 | 59 项通过 |
| Windows / Python 3.13 / SDK 2.16.0 / aiohttp 3.13.2 / Pydantic 2.12.4 | 旧 SDK 的配置、原绑定数据、HTTP 与消息发送接口 | 54 项通过，5 项 Host 专用检查跳过 |

本次验证直接使用实际 SDK 和 MaiBot 1.4.7 的 `ManifestValidator`、`PluginLoader`、`PluginRunner._build_plugin_registration_payload`、`ComponentRegistry` 和 `PluginTaskRegistry`，包括：

- 清单在 Host 1.4.7 和 1.3.16 版本值下通过校验；实际读取本地依赖，没有使用强制兼容开关。
- 真实加载器执行插件入口和工厂，真实 Runner 构造注册载荷，Host 注册命令及有效的阻塞式 `chat.receive.after_process` Hook。
- 命令保留半角/全角斜杠和免斜杠写法，普通聊天不触发。
- 接收账号 ID 匹配、连续艾特、带空格的群名片、其他账号艾特保留、原始消息不变，以及“原显示文本 + 匹配组”命令上下文。
- 使用官方 `get_command_text` 和 `register_chat_hook_specs` 函数的原 AST 独立执行，不导入完整聊天业务；其他上述类为直接导入。
- 宿主在命令返回后继续追踪长任务，取消后正确释放轻重池、单人并发和 AI 执行状态。
- Basic 认证在新旧 aiohttp 下均覆盖图片、健康检查和同源图片下载，使用标准请求头后不再产生新版弃用警告。
- 重启后继续使用旧配置版本 `1.0.0` 和 `local.overstats` 数据目录，保留绑定、聊天设置和最近 AI 目标。

测试源码和命令见 [tests/README.md](tests/README.md)。没有改动官方 Host 源码，没有启动完整 MaiBot/QQ 适配器或访问用户部署的 Overstats，平台实际上传、模型分析与后台接口可用性仍需实际部署验证。QQ 官方适配器改变 ID 映射方式时，账号身份也可能改变，此次不猜测映射或自动迁移不同身份的数据。

## 历史版本验证

日期：2026-11-05。结论：**46 项本地测试通过，Ruff 静态检查通过**。这是源码兼容与模拟服务验证，不是线上部署验收。

## 参考源码

- AstrBot 插件：v2.10.0，提交 `e18c9dc831ca52a271f41f57047a86cbc46c3a5c`。
- MaiBot：`v1.3.16`，提交 `fe88ec6b6053e40eaf430cb5ba7ed7e805add2cb`。
- 插件 SDK：`v2.16.0`，提交前缀 `7cd4189`；直接导入该版本真实 SDK，未使用仿造的基类或装饰器。
- 本地测试环境：Windows、Python 3.13、aiohttp 3.13.2、Pydantic 2.12.4、pytest 8.4.2。

## 已验证

- 使用真实 SDK 构建插件配置、注册命令和 `chat.receive.after_process` 阻塞式 Hook 组件。
- 按 MaiBot 1.3.16 Runner 的 `spec_from_file_location(..., submodule_search_locations=...)` 方式加载入口，验证包内相对导入。
- 使用 MaiBot 1.3.16 原始 `PluginManifest` Pydantic 模型校验清单及 Host/SDK 兼容区间。验证时移除会启动主程序依赖的导入，保持校验模型和方法原样。
- 账号绑定持久化、解绑、平台身份隔离、全角井号转换、参数引号与错误参数处理。
- 玩家卡片、赛季总结、同玩查询双 ID/绑定补位、开放队列省榜、英雄百科自由文本、开庭序号和 AI 结果请求参数。
- 单局 1～20 的零基索引转换、全员/锐评开关、错误局数和历史赛季边界。
- 本地 aiohttp 后端的真实 HTTP 通讯、今日总结空数据时回退昨日总结。
- 单局 JSON 图片列表，包括 base64 和同来源相对 URL 下载；多图发送、按用户与聊天隔离的缓存补取。
- MaiBot 1.3.16 实际 `MessageDict` 字段结构、数字快捷查询保持上次对局查询目标、完整指令直接支持省略斜杠。Hook 改写文本后交给正常命令链，避免依赖该版本已停用的 `ON_MESSAGE` 分发。
- AI 默认关闭、普通用户权限、成功后的冷却、结果查询 `use_db=true`。
- 默认无自动重试、JSON 伪图片拒绝、图片 URL 跨来源拒绝、响应大小限制、原始 JPEG base64 `/9j/` 与 data URI 识别。
- 并发准入、卸载任务取消、后端配置切换关闭旧 HTTP 会话。
- 猜猜阶段提示和答案发送顺序，音频题型拒绝；测试中缩短了 15 秒等待。
- 维护命令权限、维护期间业务拦截、绑定可用、群允许列表和健康检查权限。

## 仍需你的部署环境验证

- MaiBot 1.3.16 完整进程的插件发现、能力授权和实际消息适配器上传。
- 你部署的 Overstats 的版本、接口完整度、战网账号可查询状态、真实战绩与图片渲染内容。
- 真实 AI 查询耗时、上游限流、QQ 图片大小/数量限制和长任务最终送达。
- 本地测试的消息发送端使用真实 SDK 能力代理与模拟 RPC；没有登录 QQ，也没有访问你的后端地址。

建议部署后依次测试 `/owhelp`、`/绑定 Player#12345`、`/今日总结`、`/大神对局`、`/单局详细 1`。需要开启 AI 时再配置 `ai.enabled`、访问权限及后端 AI 服务。

## 1.1.0 新增验证

- 真实 SDK 2.16.0 生成配置页面，逐个检查全部分组及字段具有中文名称，密码字段标记为 password。
- 带斜杠、全角斜杠和免斜杠命令匹配，日常聊天句子不匹配。
- 本地受 HTTP Basic Auth 保护的后端：战绩请求、健康检查及图片下载均携带正确认证；留空凭据时收到明确 401 提示。
- 每日首次提示、单局锐评次数耗尽后只出图、白名单豁免次数及维护限制。
- 专属节点优先级、是区吗生成与结果路由一致、普通和重指令池分别准入及取消回收。
- 新增设置不替换旧配置版本，保留 1.0.0 配置键及 local.overstats 数据身份。

用户已反馈 1.0.0 从 ZIP 安装并重启后可以加载；1.1.0 尚未在用户部署环境验证，网页表单登录不在 Basic Auth 测试范围内。

## 1.1.1 艾特修复验证

- 群名片、昵称、账号及缺少消息段但有宿主艾特标记的前缀，分别验证免斜杠、半角与全角斜杠绑定。
- 含空格群名片、普通聊天保留、参数内艾特保留、配置文字昵称、艾特数字快捷入口及命令上下文去前缀。
- 46 项本地测试通过；尚未在用户真实 QQ 适配器中验证此次修复。
## 1.2.0 升级说明

- 新增严格匹配保护、多节点诊断、WebUI 管理页、状态清理和多图合并转发。
- 验证结果：MaiBot 1.5.0 + SDK 2.24.0：68 passed；MaiBot 1.4.10 + SDK 2.24.0：68 passed；旧版 SDK 2.16.0：59 passed、9 skipped。
