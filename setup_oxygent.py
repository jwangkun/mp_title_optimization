#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OxyGent 环境设置脚本
按照官方文档设置 OxyGent 多智能体环境
"""

import os
import sys
import subprocess
import asyncio
from pathlib import Path

def check_python_version():
    """检查 Python 版本"""
    version = sys.version_info
    print(f"🐍 当前 Python 版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print("⚠️  建议使用 Python 3.10+ 版本")
        print("💡 可以使用 conda 创建新环境:")
        print("   conda create -n oxy_env python==3.10")
        print("   conda activate oxy_env")
        return False
    else:
        print("✅ Python 版本符合要求")
        return True

def install_oxygent():
    """安装 OxyGent"""
    print("\n📦 安装 OxyGent...")
    
    try:
        # 检查是否已安装
        import oxygent
        print("✅ OxyGent 已安装")
        print(f"📍 版本: {getattr(oxygent, '__version__', '未知')}")
        return True
    except ImportError:
        print("📥 正在安装 OxyGent...")
        
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "oxygent"])
            print("✅ OxyGent 安装成功")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ OxyGent 安装失败: {e}")
            print("💡 请手动安装: pip install oxygent")
            return False

def install_dependencies():
    """安装其他依赖"""
    print("\n📦 安装项目依赖...")
    
    if Path("requirements.txt").exists():
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ 依赖安装成功")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 依赖安装失败: {e}")
            return False
    else:
        print("⚠️  requirements.txt 文件不存在")
        return False

def setup_env_file():
    """设置环境变量文件"""
    print("\n🔧 设置环境变量...")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("✅ .env 文件已存在")
        return True
    
    if env_example.exists():
        print("📋 从 .env.example 创建 .env 文件")
        try:
            with open(env_example, 'r', encoding='utf-8') as f:
                content = f.read()
            
            with open(env_file, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print("✅ .env 文件创建成功")
            print("⚠️  请编辑 .env 文件，填入正确的 API 密钥")
            return True
        except Exception as e:
            print(f"❌ 创建 .env 文件失败: {e}")
            return False
    else:
        print("❌ .env.example 文件不存在")
        return False

def test_oxygent_import():
    """测试 OxyGent 导入"""
    print("\n🧪 测试 OxyGent 导入...")
    
    try:
        from oxygent import MAS, Config, oxy, preset_tools
        print("✅ OxyGent 核心模块导入成功")
        
        # 测试基本配置
        Config.set_agent_llm_model("test_model")
        print("✅ 配置设置成功")
        
        return True
    except ImportError as e:
        print(f"❌ OxyGent 导入失败: {e}")
        print("💡 请检查安装是否成功")
        return False
    except Exception as e:
        print(f"❌ OxyGent 测试失败: {e}")
        return False

async def test_basic_agent():
    """测试基础智能体"""
    print("\n🤖 测试基础智能体...")
    
    try:
        from oxygent import MAS, Config, oxy, preset_tools
        
        # 设置测试配置
        Config.set_agent_llm_model("default_llm")
        
        # 创建简单的智能体空间
        oxy_space = [
            oxy.HttpLLM(
                name="default_llm",
                api_key="test_key",  # 测试用的假密钥
                base_url="https://api.example.com",
                model_name="test_model",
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
                sub_agents=["math_agent"],
            ),
        ]
        
        print("✅ 智能体空间创建成功")
        print("⚠️  实际运行需要有效的 API 密钥")
        return True
        
    except Exception as e:
        print(f"❌ 智能体测试失败: {e}")
        return False

def show_next_steps():
    """显示后续步骤"""
    print("\n🎯 后续步骤:")
    print("=" * 40)
    print("1. 编辑 .env 文件，填入正确的 API 配置:")
    print("   - DEFAULT_LLM_API_KEY=你的API密钥")
    print("   - DEFAULT_LLM_BASE_URL=API基础URL")
    print("   - DEFAULT_LLM_MODEL_NAME=模型名称")
    print()
    print("2. 运行演示程序:")
    print("   python oxygent_agent_demo.py")
    print()
    print("3. 或者运行特定模式:")
    print("   python oxygent_agent_demo.py basic      # 基础演示")
    print("   python oxygent_agent_demo.py title      # 标题优化")
    print("   python oxygent_agent_demo.py interactive # 交互模式")
    print("   python oxygent_agent_demo.py web        # Web服务")
    print()
    print("4. 查看原有功能:")
    print("   python demo.py                          # 原有演示")

async def main():
    """主函数"""
    print("🚀 OxyGent 多智能体环境设置")
    print("按照官方文档配置开发环境")
    print("=" * 50)
    
    success_count = 0
    total_steps = 6
    
    # 1. 检查 Python 版本
    if check_python_version():
        success_count += 1
    
    # 2. 安装 OxyGent
    if install_oxygent():
        success_count += 1
    
    # 3. 安装依赖
    if install_dependencies():
        success_count += 1
    
    # 4. 设置环境文件
    if setup_env_file():
        success_count += 1
    
    # 5. 测试导入
    if test_oxygent_import():
        success_count += 1
    
    # 6. 测试智能体
    if await test_basic_agent():
        success_count += 1
    
    # 总结
    print(f"\n📊 设置完成: {success_count}/{total_steps} 步骤成功")
    
    if success_count == total_steps:
        print("🎉 环境设置完全成功！")
        show_next_steps()
    elif success_count >= 4:
        print("⚠️  环境基本设置成功，但有部分问题")
        show_next_steps()
    else:
        print("❌ 环境设置失败，请检查错误信息")
        print("💡 建议:")
        print("1. 检查网络连接")
        print("2. 确认 Python 环境正确")
        print("3. 手动安装依赖: pip install oxygent")

if __name__ == "__main__":
    asyncio.run(main())