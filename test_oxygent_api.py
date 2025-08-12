#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试 OxyGent API 的实际方法
"""

import asyncio
import os
from oxygent import MAS, Config, oxy, preset_tools

async def test_oxygent_api():
    """测试 OxyGent 的实际 API"""
    print("🔍 测试 OxyGent API...")
    
    # 设置配置
    Config.set_agent_llm_model("default_llm")
    
    # 创建智能体空间
    oxy_space = [
        oxy.HttpLLM(
            name="default_llm",
            api_key="test_key",
            base_url="https://api.example.com",
            model_name="test_model",
        ),
        preset_tools.time_tools,
        oxy.ReActAgent(
            name="time_agent",
            desc="A tool that can query the time",
            tools=["time_tools"],
        ),
        oxy.ReActAgent(
            is_master=True,
            name="master_agent",
            sub_agents=["time_agent"],
        ),
    ]
    
    try:
        async with MAS(oxy_space=oxy_space) as mas:
            print("✅ MAS 对象创建成功")
            
            # 检查可用的方法
            methods = [method for method in dir(mas) if not method.startswith('_')]
            print(f"📋 可用方法: {methods}")
            
            # 尝试不同的方法
            for method_name in ['query', 'process_query', 'run_query', 'ask', 'chat']:
                if hasattr(mas, method_name):
                    print(f"✅ 找到方法: {method_name}")
                    method = getattr(mas, method_name)
                    print(f"   方法类型: {type(method)}")
                    
                    # 尝试调用（使用简单查询避免实际 API 调用）
                    try:
                        if asyncio.iscoroutinefunction(method):
                            print(f"   {method_name} 是异步方法")
                        else:
                            print(f"   {method_name} 是同步方法")
                    except Exception as e:
                        print(f"   方法检查失败: {e}")
                else:
                    print(f"❌ 未找到方法: {method_name}")
            
            return True
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

if __name__ == "__main__":
    asyncio.run(test_oxygent_api())