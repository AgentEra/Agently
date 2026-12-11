# Agently 4.1.4.12 发布说明

Agently 4.1.4.12 优化 YAML 响应解析和证据校验，并修复重复使用 MCP 工具 Schema
时类型信息丢失的问题。现有 API、默认输出格式和配套协议保持兼容。本版继续支持
Python 3.10；Agently 4.2 仍在开发，将要求 Python 3.11 或更新版本。

```bash
python -m pip install --upgrade "agently==4.1.4.12"
```

| 范围 | 核心变化 | 推荐用法 | 兼容性与限制 | 验证依据 |
|---|---|---|---|---|
| YAML 输出 | 使用可选的安全 LibYAML 解析器，减少边界扫描的重复工作。 | 继续使用 `.output(schema, format="yaml_literal")`，无需新增配置。 | 未安装 LibYAML 时继续使用 Python 解析；错误诊断和安全构造规则得到保留。 | 解析兼容测试覆盖值、别名、无效输入、边界和回退。 |
| 证据校验 | 在单次校验内复用已标准化的定位信息。 | 现有 TaskBoard 证据校验自动受益。 | 缓存不跨调用保留；后续 ledger 变更仍会生效，身份、歧义与支持范围规则不变。 | 证据合同测试和缓存生命周期回归。 |
| MCP Schema | 提取类型和描述前先复制字段元数据。 | 沿用现有 MCP 注册 API。 | 重复转换及共享输入/输出 Schema 保留声明类型，调用方的原 Schema 保持完整。 | 四项 Schema 回归和真实本地 MCP 协议测试。 |
| Agently 4.2 | 前向同步仍适用的解析和 Schema 改动。 | 需要 Python 3.10 时继续使用 4.1 系列。 | 延期范围：旧 EvidenceLedger 优化不适用于 4.2 重写后的长任务实现；本次不发布 4.2。 | 单独验证 4.2 受影响范围。 |

性能收益取决于文档大小、复合引用数量，以及是否安装 LibYAML。这些改动减少的是
本地解析和校验开销，不代表模型响应或完整任务也按相同比例提速。

YAML 请求的可运行示例见
[`03-output-06_yaml.py`](../../../examples/step_by_step/03-output-06_yaml.py)。
无需模型的 MCP 协议示例见
[`2_5_mcp_protocol_compat.py`](../../../examples/action_runtime/2_5_mcp_protocol_compat.py)。

感谢 Dex Hünter（@dexhunter）贡献 [YAML 优化](https://github.com/AgentEra/Agently/pull/377)
和[证据校验优化](https://github.com/AgentEra/Agently/pull/378)，感谢 @austinchennn
贡献 [Schema 保留修复](https://github.com/AgentEra/Agently/pull/380)。
