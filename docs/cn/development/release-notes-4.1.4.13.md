# Agently 4.1.4.13

Agently 4.1.4.13 修复了流式处理覆盖正确解析结果的问题。4.1.4.12 中，合法的
YAML 列表可能在 AgentExecution 消费内部结构化流后变成空字符串：完整解析
本来正确，后到的字段边界标记却覆盖了缓存。本次在共同的 ResponseParser
中修复该问题，覆盖 YAML、hybrid 和 XML 字段格式。

```bash
python -m pip install --upgrade "agently==4.1.4.13"
```

```python
result = agent.input("汇总提供的库存信息").output(
    {"summary": str, "items": [{"name": str, "units": int}]},
    format="yaml_literal",
).get_result()
data = result.get_data()  # 经过执行流桥接，items 仍保持列表类型
```

| 范围 | 修复后的行为 | 兼容边界 |
|---|---|---|
| 数据缓存与输出模型 | 消费流后仍以完整解析结果为准。 | 公开 API 与默认格式不变。 |
| 类型正确的完成事件 | YAML、hybrid、XML 字段完成值来自最终解析，标注 `completion_source="final_reconciliation"`；早期原始边界仍属临时文本。 | 复用现有事件字段，无配套协议变更。 |
| 空值与失败结果 | 显式空列表、false、0 保持原值；空边界标记不能把解析失败变成成功。 | 保留原有校验、重试和 JSON 回退。 |
| JSON 续传 | 保留既有边界观察与修复补全的区别。 | 续传策略不变。 |

验证：新增 50 项协议回归；本机完整测试 4319 通过、5 跳过，源码类型检查和
Ruff 通过。真实 DeepSeek 验证中，AgentExecution 与直接 ModelRequest 均完整
保留库存列表，各一次 HTTP 请求、无重试。将同一真实响应分别离线交给旧实现
和修订实现，也复现了原值丢失并验证修复。

可运行示例 `examples/step_by_step/03-output-06_yaml.py` 默认使用 AgentExecution，
加 `--request` 可切换直接 ModelRequest。仍支持 Python 3.10。适用改动已同步到
正在开发的 4.2 工作区；本次不发布 4.2，也不承诺所有模型的内容质量。
