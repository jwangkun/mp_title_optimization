#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OxyGent 标题优化系统启动脚本
"""

import asyncio
import sys
import os
from pathlib import Path

def check_dependencies():
    """检查依赖包"""
    required_packages = [
        'oxygent',
        'jieba',
        'dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ 缺少以下依赖包:")
        for package in missing_packages:
            print(f"   • {package}")
        print("\n💡 请运行以下命令安装依赖:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def check_oxygent_import():
    """检查 OxyGent 导入"""
    try:
        from oxygent import Agent, MAS, Message, Role
        print("✅ OxyGent 框架导入成功")
        return True
    except ImportError as e:
        print(f"❌ OxyGent 框架导入失败: {e}")
        print("💡 请确保正确安装了 OxyGent 包")
        return False

def display_startup_info():
    """显示启动信息"""
    print("🚀 微信公众号标题优化专家系统")
    print("基于 OxyGent 框架开发")
    print("=" * 50)
    print("📋 可用模式:")
    print("   1. visual   - 可视化界面 (推荐)")
    print("   2. demo     - 交互式演示")
    print("   3. test     - 系统测试")
    print("   4. simple   - 简化演示")
    print("=" * 50)

async def run_visual():
    """运行可视化界面"""
    try:
        from oxygent_visual_system import main as visual_main
        await visual_main()
    except ImportError as e:
        print(f"❌ 无法导入可视化模块: {e}")
        print("💡 可能是 OxyGent 依赖问题，尝试使用简化版本")
        return False
    except Exception as e:
        print(f"❌ 可视化界面启动失败: {e}")
        return False
    return True

async def run_demo():
    """运行演示模式"""
    try:
        from oxygent_demo import main as demo_main
        await demo_main()
    except ImportError:
        print("❌ 无法导入演示模块")
        return False
    except Exception as e:
        print(f"❌ 演示运行失败: {e}")
        return False
    return True

async def run_test():
    """运行测试模式"""
    try:
        from test_oxygent_system import main as test_main
        return await test_main() == 0
    except ImportError:
        print("❌ 无法导入测试模块")
        return False
    except Exception as e:
        print(f"❌ 测试运行失败: {e}")
        return False

def run_simple():
    """运行简化演示"""
    try:
        import subprocess
        result = subprocess.run([sys.executable, "simple_demo.py"], 
                              capture_output=False, text=True)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ 简化演示运行失败: {e}")
        return False

async def main():
    """主函数"""
    display_startup_info()
    
    # 检查依赖
    if not check_dependencies():
        return 1
    
    # 检查 OxyGent 导入
    if not check_oxygent_import():
        print("\n🔄 尝试使用简化版本...")
        mode = "simple"
    else:
        # 获取运行模式
        if len(sys.argv) > 1:
            mode = sys.argv[1].lower()
        else:
            mode = input("\n请选择运行模式 (visual/demo/test/simple): ").strip().lower()
            if not mode:
                mode = "visual"  # 默认使用可视化模式
    
    print(f"\n🎯 启动模式: {mode}")
    print("-" * 30)
    
    success = False
    
    try:
        if mode == "visual":
            success = await run_visual()
        elif mode == "demo":
            success = await run_demo()
        elif mode == "test":
            success = await run_test()
        elif mode == "simple":
            success = run_simple()
        else:
            print(f"❌ 未知模式: {mode}")
            print("💡 可用模式: visual, demo, test, simple")
            return 1
        
        if success:
            print("\n✅ 程序执行完成")
            return 0
        else:
            print("\n❌ 程序执行失败")
            return 1
            
    except KeyboardInterrupt:
        print("\n👋 程序被用户中断")
        return 0
    except Exception as e:
        print(f"\n💥 发生未预期错误: {e}")
        return 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)