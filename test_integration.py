#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
集成测试脚本
验证 OxyGent 多智能体系统和原有系统的兼容性
"""

import asyncio
import sys
import os
from pathlib import Path

def test_imports():
    """测试模块导入"""
    print("🧪 测试模块导入...")
    
    success_count = 0
    total_tests = 0
    
    # 测试原有模块
    modules_to_test = [
        ("config", "配置模块"),
        ("title_analyzer", "标题分析器"),
    ]
    
    for module_name, description in modules_to_test:
        total_tests += 1
        try:
            __import__(module_name)
            print(f"✅ {description} 导入成功")
            success_count += 1
        except ImportError as e:
            print(f"❌ {description} 导入失败: {e}")
    
    # 测试 OxyGent
    total_tests += 1
    try:
        from oxygent import MAS, Config, oxy, preset_tools
        print("✅ OxyGent 框架导入成功")
        success_count += 1
    except ImportError as e:
        print(f"⚠️  OxyGent 框架导入失败: {e}")
        print("   请运行: pip install oxygent")
    
    # 测试新增模块
    new_modules = [
        ("oxygent_agent_demo", "OxyGent 演示模块"),
        ("quick_start", "快速开始模块"),
        ("setup_oxygent", "环境设置模块"),
    ]
    
    for module_name, description in new_modules:
        total_tests += 1
        try:
            __import__(module_name)
            print(f"✅ {description} 导入成功")
            success_count += 1
        except ImportError as e:
            print(f"❌ {description} 导入失败: {e}")
    
    print(f"\n📊 导入测试结果: {success_count}/{total_tests} 成功")
    return success_count == total_tests

def test_file_structure():
    """测试文件结构"""
    print("\n📁 测试文件结构...")
    
    required_files = [
        # 原有文件
        "config.py",
        "demo.py", 
        "title_analyzer.py",
        "requirements.txt",
        ".env.example",
        "README.md",
        
        # 新增文件
        "oxygent_agent_demo.py",
        "quick_start.py",
        "setup_oxygent.py",
        "OXYGENT_INTEGRATION.md",
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
        else:
            print(f"✅ {file_path}")
    
    if missing_files:
        print(f"\n❌ 缺少文件:")
        for file_path in missing_files:
            print(f"   - {file_path}")
        return False
    else:
        print(f"\n✅ 所有必需文件都存在")
        return True

def test_environment():
    """测试环境配置"""
    print("\n🔧 测试环境配置...")
    
    # 检查 Python 版本
    version = sys.version_info
    print(f"🐍 Python 版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 版本过低，建议使用 3.8+")
        return False
    else:
        print("✅ Python 版本符合要求")
    
    # 检查环境变量
    env_vars = [
        "DEFAULT_LLM_API_KEY",
        "DEFAULT_LLM_BASE_URL",
        "DEFAULT_LLM_MODEL_NAME"
    ]
    
    missing_vars = []
    for var in env_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"⚠️  缺少环境变量: {', '.join(missing_vars)}")
        print("   请配置 .env 文件或设置环境变量")
        return False
    else:
        print("✅ 环境变量配置完整")
        return True

async def test_basic_functionality():
    """测试基础功能"""
    print("\n⚙️  测试基础功能...")
    
    try:
        # 测试原有功能
        from demo import SimpleTitleOptimizer
        optimizer = SimpleTitleOptimizer()
        
        print("🔍 测试传统模式标题优化...")
        result = optimizer.optimize_title("测试标题", "测试内容摘要")
        
        if result and 'final_recommendations' in result:
            print("✅ 传统模式功能正常")
            traditional_success = True
        else:
            print("❌ 传统模式功能异常")
            traditional_success = False
    except Exception as e:
        print(f"❌ 传统模式测试失败: {e}")
        traditional_success = False
    
    # 测试 OxyGent 功能
    oxygent_success = False
    try:
        from oxygent_agent_demo import OxyGentTitleOptimizer
        
        print("🤖 测试 OxyGent 多智能体模式...")
        optimizer = OxyGentTitleOptimizer()
        
        # 这里只测试初始化，不执行实际的 API 调用
        if optimizer:
            print("✅ OxyGent 模式初始化成功")
            oxygent_success = True
        else:
            print("❌ OxyGent 模式初始化失败")
    except Exception as e:
        print(f"⚠️  OxyGent 模式测试跳过: {e}")
        print("   这可能是因为 OxyGent 未安装或配置不完整")
    
    return traditional_success, oxygent_success

def test_compatibility():
    """测试兼容性"""
    print("\n🔄 测试向后兼容性...")
    
    try:
        # 测试原有接口是否仍然可用
        from config import MODEL_PROVIDERS, DEFAULT_PROVIDER
        from title_analyzer import TitleAnalyzer
        
        analyzer = TitleAnalyzer()
        result = analyzer.comprehensive_analysis("测试标题")
        
        if result:
            print("✅ 原有接口完全兼容")
            return True
        else:
            print("❌ 原有接口存在问题")
            return False
    except Exception as e:
        print(f"❌ 兼容性测试失败: {e}")
        return False

def show_test_summary(results):
    """显示测试总结"""
    print("\n" + "="*50)
    print("📊 集成测试总结")
    print("="*50)
    
    total_tests = len(results)
    passed_tests = sum(1 for result in results.values() if result)
    
    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
    
    print(f"\n总体结果: {passed_tests}/{total_tests} 测试通过")
    
    if passed_tests == total_tests:
        print("🎉 所有测试通过！系统集成成功！")
        print("\n🚀 你可以开始使用以下功能:")
        print("   • python demo.py                    # 传统模式")
        print("   • python quick_start.py             # OxyGent 快速开始")
        print("   • python oxygent_agent_demo.py      # 多智能体演示")
        print("   • python setup_oxygent.py           # 环境设置")
    elif passed_tests >= total_tests * 0.7:
        print("⚠️  大部分测试通过，系统基本可用")
        print("💡 建议解决失败的测试项以获得最佳体验")
    else:
        print("❌ 多项测试失败，请检查安装和配置")
        print("💡 建议:")
        print("   1. 重新运行 python setup_oxygent.py")
        print("   2. 检查依赖安装: pip install -r requirements.txt")
        print("   3. 配置环境变量: 编辑 .env 文件")

async def main():
    """主测试函数"""
    print("🧪 OxyGent 集成测试")
    print("验证多智能体系统和原有系统的兼容性")
    print("="*60)
    
    # 执行各项测试
    test_results = {}
    
    # 1. 模块导入测试
    test_results["模块导入"] = test_imports()
    
    # 2. 文件结构测试
    test_results["文件结构"] = test_file_structure()
    
    # 3. 环境配置测试
    test_results["环境配置"] = test_environment()
    
    # 4. 基础功能测试
    traditional_ok, oxygent_ok = await test_basic_functionality()
    test_results["传统模式功能"] = traditional_ok
    test_results["OxyGent 模式功能"] = oxygent_ok
    
    # 5. 兼容性测试
    test_results["向后兼容性"] = test_compatibility()
    
    # 显示测试总结
    show_test_summary(test_results)

if __name__ == "__main__":
    asyncio.run(main())