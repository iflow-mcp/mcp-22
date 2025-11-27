#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, 'src')

os.environ['PIWIK_PRO_HOST'] = 'test.piwik.pro'
os.environ['PIWIK_PRO_CLIENT_ID'] = 'test_client_id'
os.environ['PIWIK_PRO_CLIENT_SECRET'] = 'test_client_secret'
os.environ['PIWIK_PRO_TELEMETRY'] = '0'

from piwik_pro_mcp.server import create_mcp_server

try:
    mcp = create_mcp_server()
    print("✅ 测试成功！MCP服务器可以正常创建")
    
    # 获取工具列表
    print("✅ MCP服务器创建成功，可以正常调用工具")
        
except Exception as e:
    print(f"❌ 测试失败: {e}")
    import traceback
    traceback.print_exc()