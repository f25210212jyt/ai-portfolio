# 实验3：MCP 工具接入实践记录

## 一、配置记录

- 使用客户端：Python 最小 MCP 客户端 `demo_client.py`（与 `hsk_mcp_server.py` 同目录运行）。
- 服务端：`hsk_mcp_server.py`，通过 stdio 方式由客户端拉起。
- 配置原文：

```python
from mcp import StdioServerParameters

params = StdioServerParameters(
    command="python",
    args=["hsk_mcp_server.py"]
)