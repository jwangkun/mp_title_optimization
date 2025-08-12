#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工作版本的 OxyGent 演示
基于实际 API 的正确实现
"""

import asyncio
import os
from oxygent import MAS, Config, oxy, preset_tools

async def demo_web_service():
    """演示 Web 服务模式"""
    print("🌐 启动 OxyGent Web 服务演示")
    print("这将启动一个 Web 界面，你可以在浏览器中与智能体交互")
    print("=" * 60)
    
    # 设置配置
    Config.set_agent_llm_model("default_llm")
    
    # 创建智能体空间
    oxy_space = [
        oxy.HttpLLM(
            name="default_llm",
            api_key=os.getenv("DEFAULT_LLM_API_KEY", "your_api_key"),
            base_url=os.getenv("DEFAULT_LLM_BASE_URL", "https://api-inference.modelscope.cn/v1"),
            model_name=os.getenv("DEFAULT_LLM_MODEL_NAME", "ZhipuAI/GLM-4.5"),
        ),
        preset_tools.time_tools,
        oxy.ReActAgent(
            name="time_agent",
            desc="A tool that can query the time",
            tools=["time_tools"],
        ),
        preset_tools.file_tools,
        oxy.ReActAgent(
            name="file_agent",
            desc="A tool that can operate the file system",
            tools=["file_tools"],
        ),
        preset_tools.math_tools,
        oxy.ReActAgent(
            name="math_agent",
            desc="A tool that can perform mathematical calculations.",
            tools=["math_tools"],
        ),
        oxy.ReActAgent(
            is_master=True,
            name="master_agent",
            sub_agents=["time_agent", "file_agent", "math_agent"],
        ),
    ]
    
    try:
        print("🚀 正在启动 Web 服务...")
        print("📝 首次查询: What time is it now? Please save it into time.txt.")
        print("🌐 Web 界面将在浏览器中打开...")
        print("💡 按 Ctrl+C 停止服务")
        
        async with MAS(oxy_space=oxy_space) as mas:
            # 使用正确的 API 方法
            await mas.start_web_service(
                first_query="What time is it now? Please save it into time.txt."
            )
            
    except KeyboardInterrupt:
        print("\n👋 Web 服务已停止")
    except Exception as e:
        print(f"❌ Web 服务启动失败: {e}")

async def demo_cli_mode():
    """演示 CLI 模式"""
    print("💻 启动 OxyGent CLI 演示")
    print("这将启动一个命令行界面，你可以直接与智能体对话")
    print("=" * 60)
    
    # 设置配置
    Config.set_agent_llm_model("default_llm")
    
    # 创建智能体空间
    oxy_space = [
        oxy.HttpLLM(
            name="default_llm",
            api_key=os.getenv("DEFAULT_LLM_API_KEY", "your_api_key"),
            base_url=os.getenv("DEFAULT_LLM_BASE_URL", "https://api-inference.modelscope.cn/v1"),
            model_name=os.getenv("DEFAULT_LLM_MODEL_NAME", "ZhipuAI/GLM-4.5"),
        ),
        preset_tools.time_tools,
        oxy.ReActAgent(
            name="time_agent",
            desc="A tool that can query the time",
            tools=["time_tools"],
        ),
        preset_tools.file_tools,
        oxy.ReActAgent(
            name="file_agent",
            desc="A tool that can operate the file system",
            tools=["file_tools"],
        ),
        preset_tools.math_tools,
        oxy.ReActAgent(
            name="math_agent",
            desc="A tool that can perform mathematical calculations.",
            tools=["math_tools"],
        ),
        oxy.ReActAgent(
            is_master=True,
            name="master_agent",
            sub_agents=["time_agent", "file_agent", "math_agent"],
        ),
    ]
    
    try:
        print("🚀 正在启动 CLI 模式...")
        print("💡 输入你的问题，智能体团队将协作回答")
        print("💡 输入 'quit' 或按 Ctrl+C 退出")
        
        async with MAS(oxy_space=oxy_space) as mas:
            # 使用正确的 API 方法
            await mas.start_cli_mode()
            
    except KeyboardInterrupt:
        print("\n👋 CLI 模式已退出")
    except Exception as e:
        print(f"❌ CLI 模式启动失败: {e}")

async def demo_title_optimization():
    """演示标题优化专用智能体"""
    print("📝 启动标题优化专用智能体演示")
    print("=" * 50)
    
    # 设置配置
    Config.set_agent_llm_model("default_llm")
    
    # 创建专门用于标题优化的智能体空间
    oxy_space = [
        oxy.HttpLLM(
            name="default_llm",
            api_key=os.getenv("DEFAULT_LLM_API_KEY", "your_api_key"),
            base_url=os.getenv("DEFAULT_LLM_BASE_URL", "https://api-inference.modelscope.cn/v1"),
            model_name=os.getenv("DEFAULT_LLM_MODEL_NAME", "ZhipuAI/GLM-4.5"),
        ),
        
        # 文件工具 - 用于保存分析结果
        preset_tools.file_tools,
        oxy.ReActAgent(
            name="file_agent",
            desc="专门负责保存和管理标题优化结果的智能体",
            tools=["file_tools"],
        ),
        
        # 数学工具 - 用于评分计算
        preset_tools.math_tools,
        oxy.ReActAgent(
            name="scoring_agent",
            desc="专门负责标题评分和数据分析的智能体",
            tools=["math_tools"],
        ),
        
        # 时间工具 - 用于记录分析时间
        preset_tools.time_tools,
        oxy.ReActAgent(
            name="time_agent",
            desc="负责记录分析时间和时效性评估的智能体",
            tools=["time_tools"],
        ),
        
        # 标题分析专家
        oxy.ReActAgent(
            name="title_expert",
            desc="""你是一位专业的微信公众号标题优化专家。你的任务是：
            1. 分析标题的吸引力、准确性、传播性
            2. 识别标题的优缺点
            3. 提供具体的优化建议
            4. 生成3-5个优化后的标题选项
            5. 为每个标题提供评分和理由
            
            重点关注：
            - 用户心理触发点
            - 关键词优化
            - 长度控制（8-30字符）
            - 情感共鸣
            - 传播潜力""",
            tools=[],
        ),
        
        # 主控智能体
        oxy.ReActAgent(
            is_master=True,
            name="master_agent",
            desc="协调各个专业智能体，综合分析结果，生成最终的标题优化方案",
            sub_agents=["title_expert", "scoring_agent", "file_agent", "time_agent"],
        ),
    ]
    
    try:
        print("🚀 正在启动标题优化智能体团队...")
        print("📝 示例查询已准备好")
        print("🌐 将启动 Web 界面进行标题优化...")
        
        # 准备标题优化的初始查询
        initial_query = """
        请帮我优化这个微信公众号标题："如何提高工作效率"
        
        内容摘要：本文介绍了10个提高工作效率的实用方法，包括时间管理、工具使用、习惯养成等方面的建议。
        
        请按以下步骤进行：
        1. 使用 title_expert 分析当前标题的优缺点
        2. 使用 scoring_agent 对标题进行评分
        3. 生成5个优化后的标题建议
        4. 使用 file_agent 将分析结果保存到 title_optimization_result.txt
        5. 使用 time_agent 记录分析完成时间
        
        请确保每个智能体都参与分析过程。
        """
        
        async with MAS(oxy_space=oxy_space) as mas:
            await mas.start_web_service(first_query=initial_query)
            
    except KeyboardInterrupt:
        print("\n👋 标题优化服务已停止")
    except Exception as e:
        print(f"❌ 标题优化服务启动失败: {e}")

def show_menu():
    """显示菜单"""
    print("\n🤖 OxyGent 多智能体演示菜单")
    print("=" * 40)
    print("1. Web 服务模式 (推荐)")
    print("2. CLI 命令行模式")
    print("3. 标题优化专用模式")
    print("4. 查看环境配置")
    print("0. 退出")
    print("=" * 40)

def check_environment():
    """检查环境配置"""
    print("🔧 环境配置检查")
    print("=" * 30)
    
    required_vars = [
        "DEFAULT_LLM_API_KEY",
        "DEFAULT_LLM_BASE_URL",
        "DEFAULT_LLM_MODEL_NAME"
    ]
    
    for var in required_vars:
        value = os.getenv(var, "未设置")
        if value == "未设置" or value == "your_api_key":
            print(f"⚠️  {var}: {value}")
        else:
            print(f"✅ {var}: {value}")
    
    print("\n💡 如果配置不正确，请编辑 .env 文件")

async def main():
    """主函数"""
    print("🚀 OxyGent 多智能体系统演示")
    print("基于实际 API 的正确实现")
    print("=" * 50)
    
    while True:
        show_menu()
        
        try:
            choice = input("\n请选择功能 (0-4): ").strip()
            
            if choice == "0":
                print("👋 再见！")
                break
            elif choice == "1":
                await demo_web_service()
            elif choice == "2":
                await demo_cli_mode()
            elif choice == "3":
                await demo_title_optimization()
            elif choice == "4":
                check_environment()
            else:
                print("⚠️  无效选择，请重新输入")
                
        except KeyboardInterrupt:
            print("\n👋 程序已退出")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    # 检查命令行参数
    import sys
    
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        if mode == "web":
            asyncio.run(demo_web_service())
        elif mode == "cli":
            asyncio.run(demo_cli_mode())
        elif mode == "title":
            asyncio.run(demo_title_optimization())
        elif mode == "check":
            check_environment()
        else:
            print(f"❌ 未知模式: {mode}")
            print("可用模式: web, cli, title, check")
    else:
        asyncio.run(main())