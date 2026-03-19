"""测试MCP工具导入"""

import os
os.environ["OPENAI_API_KEY"] = "sk-test-key"

from mcp_tools import get_all_tools

tools = get_all_tools()
print(f"✅ 成功导入 {len(tools)} 个MCP工具")
for tool in tools:
    print(f"   - {tool.__name__}")
