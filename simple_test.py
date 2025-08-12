#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单测试脚本 - 验证基本功能
"""

import sys
import os
from pathlib import Path

def test_basic_imports():
    """测试基本模块导入"""
    print("🧪 测试基本模块导入...")
    
    try:
        import config
        print("✅ config 模块导入成功")
    except ImportError as e:
        print(f"❌ config 模块导入失败: {e}")
        return False
    
    try:
        import title_analyzer
        print("✅ title_analyzer 模块导入成功")
    except ImportError as e:
        print(f"❌ title_analyzer 模块导入失败: {e}")
        return False
    
    return True

def test_oxygent_availability():
    """测试 OxyGent 可用性"""
    print("\n🤖 测试 OxyGent 可用性...")
    
    try:
        from oxygent import MAS, Config, oxy, preset_tools
        print("✅ OxyGent 框架可用")
        return True
    except ImportError as e:
        print(f"⚠️  OxyGent 框架不可用: {e}")
        print("   这是正常的，如果你还没有安装 OxyGent")
        return False
    except AttributeError as e:
        if "np.float_" in str(e):
            print("⚠️  OxyGent 存在 NumPy 版本兼容性问题")
            print("   建议降级 NumPy: pip install 'numpy<2.0'")
            print("   或等待 OxyGent 更新以支持 NumPy 2.0")
        else:
            print(f"⚠️  OxyGent 导入错误: {e}")
        return False
    except Exception as e:
        print(f"⚠️  OxyGent 测试失败: {e}")
        return False

def test_file_existence():
    """测试关键文件是否存在"""
    print("\n📁 测试关键文件...")
    
    key_files = [
        "config.py",
        "title_analyzer.py", 
        "oxygent_agent_demo.py",
        "quick_start.py",
        "setup_oxygent.py",
        "requirements.txt",
        ".env.example"
    ]
    
    all_exist = True
    for file_path in key_files:
        if Path(file_path).exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} 不存在")
            all_exist = False
    
    return all_exist

def test_basic_functionality():
    """测试基本功能"""
    print("\n⚙️  测试基本功能...")
    
    try:
        from title_analyzer import TitleAnalyzer
        analyzer = TitleAnalyzer()
        
        # 测试基本分析功能
        result = analyzer.comprehensive_analysis("测试标题")
        
        if result and isinstance(result, dict):
            print("✅ 标题分析功能正常")
            return True
        else:
            print("❌ 标题分析功能异常")
            return False
    except Exception as e:
        print(f"❌ 基本功能测试失败: {e}")
        return False

def show_next_steps():
    """显示后续步骤"""
    print("\n🎯 后续步骤:")
    print("=" * 40)
    print("1. 如果要使用 OxyGent 多智能体功能:")
    print("   python setup_oxygent.py")
    print()
    print("2. 运行传统模式演示:")
    print("   python demo.py simple")
    print()
    print("3. 运行 OxyGent 快速开始:")
    print("   python quick_start.py")
    print()
    print("4. 查看详细文档:")
    print("   cat OXYGENT_INTEGRATION.md")

def main():
    """主函数"""
    print("🚀 简单集成测试")
    print("验证基本功能和文件完整性")
    print("=" * 40)
    
    tests = [
        ("基本模块导入", test_basic_imports),
        ("OxyGent 可用性", test_oxygent_availability), 
        ("关键文件存在", test_file_existence),
        ("基本功能", test_basic_functionality)
    ]
    
    results = {}
    for test_name, test_func in tests:
        print(f"\n🔍 执行测试: {test_name}")
        results[test_name] = test_func()
    
    # 显示总结
    print("\n" + "="*40)
    print("📊 测试总结")
    print("="*40)
    
    passed = sum(1 for result in results.values() if result)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
    
    print(f"\n总体结果: {passed}/{total} 测试通过")
    
    if passed >= 3:  # 至少3个测试通过
        print("🎉 基本功能正常！")
        show_next_steps()
    else:
        print("❌ 存在问题，请检查安装")
        print("💡 建议重新安装依赖: pip install -r requirements.txt")

if __name__ == "__main__":
    main()