#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基于 OxyGent 的多智能体标题优化系统
按照官方文档实现的多智能体协作演示
"""

import os
import asyncio
from typing import Dict, Any, List

# 尝试导入 OxyGent 相关模块
try:
    from oxygent import MAS, Config, oxy, preset_tools
    OXYGENT_AVAILABLE = True
except ImportError:
    OXYGENT_AVAILABLE = False
    print("⚠️  OxyGent 未安装，请运行: pip install oxygent")

# 导入现有的配置和工具
from config import MODEL_PROVIDERS, DEFAULT_PROVIDER
from title_analyzer import TitleAnalyzer

class OxyGentTitleOptimizer:
    """基于 OxyGent 的标题优化器"""
    
    def __init__(self):
        self.analyzer = TitleAnalyzer()
        self.setup_config()
    
    def setup_config(self):
        """设置 OxyGent 配置"""
        if not OXYGENT_AVAILABLE:
            return
        
        # 设置默认 LLM 模型
        Config.set_agent_llm_model("default_llm")
    
    def create_oxy_space(self) -> List[Any]:
        """创建 OxyGent 智能体空间"""
        if not OXYGENT_AVAILABLE:
            return []
        
        # 获取环境变量配置
        api_key = os.getenv("DEFAULT_LLM_API_KEY", "your_api_key")
        base_url = os.getenv("DEFAULT_LLM_BASE_URL", "https://api-inference.modelscope.cn/v1")
        model_name = os.getenv("DEFAULT_LLM_MODEL_NAME", "ZhipuAI/GLM-4.5")
        
        oxy_space = [
            # LLM 配置
            oxy.HttpLLM(
                name="default_llm",
                api_key=api_key,
                base_url=base_url,
                model_name=model_name,
            ),
            
            # 时间工具和智能体
            preset_tools.time_tools,
            oxy.ReActAgent(
                name="time_agent",
                desc="A tool that can query the time and handle time-related tasks",
                tools=["time_tools"],
            ),
            
            # 文件操作工具和智能体
            preset_tools.file_tools,
            oxy.ReActAgent(
                name="file_agent",
                desc="A tool that can operate the file system, read and write files",
                tools=["file_tools"],
            ),
            
            # 数学计算工具和智能体
            preset_tools.math_tools,
            oxy.ReActAgent(
                name="math_agent",
                desc="A tool that can perform mathematical calculations and analysis",
                tools=["math_tools"],
            ),
            
            # 标题分析智能体（专门用于标题优化）
            oxy.ReActAgent(
                name="title_analysis_agent",
                desc="专门负责分析标题的各项指标，包括长度、关键词、吸引力等",
                tools=["math_tools"],  # 用于计算评分
            ),
            
            # 内容营销智能体
            oxy.ReActAgent(
                name="marketing_agent", 
                desc="从营销角度分析标题，关注目标受众、价值主张和转化效果",
                tools=["file_tools"],  # 用于保存分析结果
            ),
            
            # 用户心理智能体
            oxy.ReActAgent(
                name="psychology_agent",
                desc="分析标题的心理触发点，关注用户情感和行为驱动",
                tools=["math_tools"],
            ),
            
            # 语言优化智能体
            oxy.ReActAgent(
                name="language_agent",
                desc="优化标题的语言表达，关注简洁性、准确性和表达力",
                tools=["file_tools"],
            ),
            
            # 主控智能体
            oxy.ReActAgent(
                is_master=True,
                name="master_agent",
                desc="协调各个专业智能体，综合分析结果，生成最终的标题优化建议",
                sub_agents=[
                    "time_agent", 
                    "file_agent", 
                    "math_agent",
                    "title_analysis_agent",
                    "marketing_agent", 
                    "psychology_agent",
                    "language_agent"
                ],
            ),
        ]
        
        return oxy_space
    
    async def optimize_title_with_agents(self, title: str, content_summary: str = "") -> Dict[str, Any]:
        """使用多智能体系统优化标题"""
        if not OXYGENT_AVAILABLE:
            print("❌ OxyGent 不可用，请安装后重试")
            return {"error": "OxyGent not available"}
        
        oxy_space = self.create_oxy_space()
        
        # 构建查询提示
        query = f"""
        请帮我优化这个微信公众号标题："{title}"
        
        内容摘要：{content_summary if content_summary else "无"}
        
        请按以下步骤进行：
        1. 使用 title_analysis_agent 分析标题的基本指标（长度、关键词密度、可读性等）
        2. 使用 marketing_agent 从营销角度评估标题的商业价值和目标受众匹配度
        3. 使用 psychology_agent 分析标题的心理触发点和情感吸引力
        4. 使用 language_agent 评估语言表达的优化空间
        5. 综合所有分析结果，生成5个优化后的标题建议
        6. 使用 file_agent 将分析结果保存到 title_optimization_result.txt 文件中
        7. 使用 time_agent 记录分析完成的时间
        
        请确保每个智能体都参与分析，并提供具体的改进建议。
        """
        
        try:
            async with MAS(oxy_space=oxy_space) as mas:
                # 启动多智能体系统并处理查询
                result = await mas.process_query(query)
                return {
                    "success": True,
                    "original_title": title,
                    "content_summary": content_summary,
                    "agent_result": result,
                    "timestamp": "由 time_agent 提供"
                }
        except Exception as e:
            print(f"❌ 多智能体处理失败: {e}")
            return {
                "success": False,
                "error": str(e),
                "original_title": title
            }

async def demo_basic_agents():
    """基础多智能体演示（按照官方文档）"""
    if not OXYGENT_AVAILABLE:
        print("❌ OxyGent 不可用，请先安装: pip install oxygent")
        return
    
    print("🚀 OxyGent 多智能体系统演示")
    print("基于官方文档的基础实现")
    print("=" * 50)
    
    # 设置配置
    Config.set_agent_llm_model("default_llm")
    
    # 创建智能体空间（按照官方文档）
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
        async with MAS(oxy_space=oxy_space) as mas:
            # 按照官方文档的示例查询
            query = "What time is it now? Please save it into time.txt."
            print(f"📝 执行查询: {query}")
            print("⏳ 智能体正在协作处理...")
            
            # 启动 Web 服务（如果需要）
            # await mas.start_web_service(first_query=query)
            
            # 或者直接处理查询
            result = await mas.process_query(query)
            print("✅ 处理完成!")
            print(f"📋 结果: {result}")
            
    except Exception as e:
        print(f"❌ 演示失败: {e}")
        print("💡 请检查:")
        print("1. OxyGent 是否正确安装")
        print("2. 环境变量是否正确配置")
        print("3. LLM API 是否可用")

async def demo_title_optimization():
    """标题优化多智能体演示"""
    if not OXYGENT_AVAILABLE:
        print("❌ OxyGent 不可用，使用简化版本")
        # 回退到简化版本
        from demo import SimpleTitleOptimizer
        optimizer = SimpleTitleOptimizer()
        result = optimizer.optimize_title("如何提高工作效率", "介绍提高工作效率的方法")
        return
    
    print("🤖 OxyGent 标题优化多智能体系统")
    print("专业智能体协作优化微信公众号标题")
    print("=" * 50)
    
    optimizer = OxyGentTitleOptimizer()
    
    # 测试用例
    test_cases = [
        {
            "title": "如何提高工作效率",
            "summary": "介绍10个提高工作效率的实用方法，包括时间管理、工具使用等"
        },
        {
            "title": "Python编程入门",
            "summary": "面向初学者的Python编程教程，从基础语法到实际项目"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📝 测试案例 {i}: {test_case['title']}")
        print(f"📄 内容摘要: {test_case['summary']}")
        print("-" * 40)
        
        try:
            result = await optimizer.optimize_title_with_agents(
                test_case["title"], 
                test_case["summary"]
            )
            
            if result.get("success"):
                print("✅ 多智能体分析完成!")
                print(f"🎯 原标题: {result['original_title']}")
                print(f"📊 分析结果已保存到文件")
                print(f"⏰ 处理时间: {result['timestamp']}")
            else:
                print(f"❌ 分析失败: {result.get('error', '未知错误')}")
                
        except Exception as e:
            print(f"❌ 处理异常: {e}")
        
        if i < len(test_cases):
            print("\n" + "="*50)
            input("按回车键继续下一个测试案例...")

async def interactive_oxygent_mode():
    """OxyGent 交互式模式"""
    if not OXYGENT_AVAILABLE:
        print("❌ OxyGent 不可用，请安装后重试")
        return
    
    print("🎯 OxyGent 交互式标题优化")
    print("输入 'quit' 退出程序")
    print("-" * 30)
    
    optimizer = OxyGentTitleOptimizer()
    
    while True:
        title = input("\n请输入要优化的标题: ").strip()
        
        if title.lower() == 'quit':
            print("👋 再见！")
            break
        
        if not title:
            print("⚠️  请输入有效的标题")
            continue
        
        summary = input("请输入内容摘要 (可选): ").strip()
        
        print(f"\n🔍 正在启动多智能体分析: {title}")
        print("⏳ 请稍候，智能体团队正在协作...")
        print("-" * 40)
        
        try:
            result = await optimizer.optimize_title_with_agents(title, summary)
            
            if result.get("success"):
                print("✨ 多智能体分析完成！")
                print("📁 详细结果已保存到 title_optimization_result.txt")
                
                # 询问是否查看文件内容
                show_file = input("是否查看分析结果文件? (y/n): ").strip().lower()
                if show_file == 'y':
                    try:
                        with open("title_optimization_result.txt", "r", encoding="utf-8") as f:
                            content = f.read()
                            print("\n📋 分析结果:")
                            print("-" * 30)
                            print(content)
                    except FileNotFoundError:
                        print("⚠️  结果文件未找到")
            else:
                print(f"❌ 分析失败: {result.get('error', '未知错误')}")
        
        except Exception as e:
            print(f"❌ 处理异常: {e}")

def setup_environment():
    """设置环境变量"""
    print("🔧 环境配置检查")
    print("=" * 30)
    
    # 检查必要的环境变量
    required_vars = [
        "DEFAULT_LLM_API_KEY",
        "DEFAULT_LLM_BASE_URL", 
        "DEFAULT_LLM_MODEL_NAME"
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print("⚠️  缺少以下环境变量:")
        for var in missing_vars:
            print(f"   - {var}")
        
        print("\n💡 请在 .env 文件中配置这些变量，或者设置环境变量")
        print("参考 .env.example 文件")
        
        # 提供默认配置
        print("\n🔧 使用默认配置:")
        os.environ["DEFAULT_LLM_API_KEY"] = os.getenv("DEFAULT_LLM_API_KEY", "your_api_key")
        os.environ["DEFAULT_LLM_BASE_URL"] = os.getenv("DEFAULT_LLM_BASE_URL", "https://api-inference.modelscope.cn/v1")
        os.environ["DEFAULT_LLM_MODEL_NAME"] = os.getenv("DEFAULT_LLM_MODEL_NAME", "ZhipuAI/GLM-4.5")
        
        for var in required_vars:
            print(f"   {var} = {os.getenv(var)}")
    else:
        print("✅ 环境变量配置完整")
        for var in required_vars:
            print(f"   {var} = {os.getenv(var)}")

def show_oxygent_menu():
    """显示 OxyGent 菜单"""
    print("\n🤖 OxyGent 多智能体标题优化系统")
    print("=" * 45)
    print("1. 基础多智能体演示 (官方示例)")
    print("2. 标题优化多智能体演示")
    print("3. 交互式多智能体模式")
    print("4. 环境配置检查")
    print("5. 启动 Web 服务模式")
    
    if not OXYGENT_AVAILABLE:
        print("\n⚠️  OxyGent 未安装，部分功能不可用")
        print("安装命令: pip install oxygent")
    
    print("0. 返回主菜单")
    print("=" * 45)

async def start_web_service():
    """启动 Web 服务模式"""
    if not OXYGENT_AVAILABLE:
        print("❌ OxyGent 不可用，请安装后重试")
        return
    
    print("🌐 启动 OxyGent Web 服务")
    print("=" * 30)
    
    Config.set_agent_llm_model("default_llm")
    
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
        print("📝 首次查询: 获取当前时间并保存到文件")
        
        async with MAS(oxy_space=oxy_space) as mas:
            await mas.start_web_service(
                first_query="What time is it now? Please save it into time.txt and tell me about OxyGent capabilities."
            )
    except Exception as e:
        print(f"❌ Web 服务启动失败: {e}")

async def oxygent_menu():
    """OxyGent 菜单循环"""
    setup_environment()
    
    while True:
        show_oxygent_menu()
        
        try:
            choice = input("\n请选择功能 (0-5): ").strip()
            
            if choice == "0":
                break
            elif choice == "1":
                await demo_basic_agents()
            elif choice == "2":
                await demo_title_optimization()
            elif choice == "3":
                await interactive_oxygent_mode()
            elif choice == "4":
                setup_environment()
            elif choice == "5":
                await start_web_service()
            else:
                print("⚠️  无效选择，请重新输入")
                
        except KeyboardInterrupt:
            print("\n👋 程序已退出")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")

async def main():
    """主函数"""
    print("🚀 微信公众号标题优化系统")
    print("集成 OxyGent 多智能体框架")
    print("=" * 40)
    
    if len(os.sys.argv) > 1:
        mode = os.sys.argv[1].lower()
        if mode == "basic":
            await demo_basic_agents()
        elif mode == "title":
            await demo_title_optimization()
        elif mode == "interactive":
            await interactive_oxygent_mode()
        elif mode == "web":
            await start_web_service()
        elif mode == "setup":
            setup_environment()
        else:
            print(f"❌ 未知模式: {mode}")
            print("可用模式: basic, title, interactive, web, setup")
    else:
        await oxygent_menu()

if __name__ == "__main__":
    asyncio.run(main())