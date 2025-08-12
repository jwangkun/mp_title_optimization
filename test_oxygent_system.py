#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OxyGent 标题优化系统测试脚本
"""

import asyncio
import json
from typing import Dict, Any
from oxygent_title_optimizer import (
    WeChatTitleExpertSystem, 
    TitleOptimizationTask,
    optimize_wechat_title
)
from oxygent_config import get_config, validate_title

async def test_basic_functionality():
    """测试基本功能"""
    print("🧪 测试 OxyGent 标题优化系统基本功能")
    print("=" * 50)
    
    # 创建测试任务
    task = TitleOptimizationTask(
        original_title="如何提高工作效率",
        content_summary="本文介绍了10个提高工作效率的实用方法，包括时间管理、工具使用、习惯养成等方面的建议。",
        target_audience="职场人士",
        content_type="教程指南",
        optimization_goals=["提升点击率", "增强实用性", "优化用户体验"]
    )
    
    print(f"📝 测试任务:")
    print(f"   原标题: {task.original_title}")
    print(f"   目标受众: {task.target_audience}")
    print(f"   内容类型: {task.content_type}")
    print(f"   优化目标: {', '.join(task.optimization_goals)}")
    
    try:
        # 创建专家系统
        system = WeChatTitleExpertSystem()
        print(f"\n✅ 专家系统创建成功")
        print(f"   专家数量: {len(system.experts)}")
        print(f"   协调者: {system.coordinator.role.name}")
        
        # 执行优化任务
        print(f"\n🚀 开始执行优化任务...")
        result = await system.optimize_title(task)
        
        # 显示结果
        print(f"\n📊 优化结果:")
        summary = result["optimization_summary"]
        print(f"   咨询专家: {summary['experts_consulted']} 位")
        print(f"   成功分析: {summary['successful_analyses']} 位")
        print(f"   推荐数量: {summary['recommendations_count']} 个")
        print(f"   优化信心: {summary['optimization_confidence']:.1%}")
        
        if summary['top_recommendation']:
            top = summary['top_recommendation']
            print(f"\n🏆 最佳推荐:")
            print(f"   标题: {top['title']}")
            print(f"   评分: {top['score']}/10")
            print(f"   理由: {top['reasoning']}")
        
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

async def test_convenience_function():
    """测试便捷函数"""
    print("\n🧪 测试便捷函数")
    print("=" * 50)
    
    try:
        result = await optimize_wechat_title(
            title="Python编程入门教程",
            content_summary="面向初学者的Python编程教程，从基础语法到实际项目开发。",
            target_audience="编程初学者",
            content_type="技术教程",
            optimization_goals=["提升点击率", "降低学习门槛"]
        )
        
        print("✅ 便捷函数测试成功")
        print(f"   原标题: {result['task'].original_title}")
        print(f"   推荐数量: {len(result['final_recommendations'])}")
        
        return True
        
    except Exception as e:
        print(f"❌ 便捷函数测试失败: {e}")
        return False

def test_configuration():
    """测试配置系统"""
    print("\n🧪 测试配置系统")
    print("=" * 50)
    
    try:
        # 获取配置
        config = get_config()
        print("✅ 配置加载成功")
        print(f"   专家权重配置: {len(config['expert_weights'])} 个专家")
        print(f"   目标受众配置: {len(config['target_audiences'])} 种受众")
        print(f"   内容类型配置: {len(config['content_types'])} 种类型")
        
        # 测试标题验证
        test_titles = [
            "如何提高工作效率",  # 正常标题
            "震惊！点击查看",    # 包含禁用词
            "短标题",            # 过短
            "这是一个非常非常非常长的标题，超过了建议的最大长度限制"  # 过长
        ]
        
        print(f"\n📋 标题验证测试:")
        for title in test_titles:
            validation = validate_title(title)
            status = "✅" if validation["is_valid"] else "❌"
            print(f"   {status} '{title}' - 长度: {validation['length']}")
            if validation["issues"]:
                for issue in validation["issues"]:
                    print(f"      ⚠️  {issue}")
        
        return True
        
    except Exception as e:
        print(f"❌ 配置测试失败: {e}")
        return False

async def test_multiple_scenarios():
    """测试多种场景"""
    print("\n🧪 测试多种场景")
    print("=" * 50)
    
    scenarios = [
        {
            "name": "职场效率类",
            "title": "时间管理的艺术",
            "audience": "职场人士",
            "type": "经验分享"
        },
        {
            "name": "技术教程类",
            "title": "机器学习基础",
            "audience": "技术人员",
            "type": "教程指南"
        },
        {
            "name": "生活方式类",
            "title": "健康饮食习惯",
            "audience": "广泛用户群体",
            "type": "生活方式"
        }
    ]
    
    success_count = 0
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n📝 场景 {i}: {scenario['name']}")
        
        try:
            result = await optimize_wechat_title(
                title=scenario["title"],
                target_audience=scenario["audience"],
                content_type=scenario["type"]
            )
            
            print(f"✅ 场景 {i} 测试成功")
            print(f"   推荐数量: {len(result['final_recommendations'])}")
            success_count += 1
            
        except Exception as e:
            print(f"❌ 场景 {i} 测试失败: {e}")
    
    print(f"\n📊 场景测试总结: {success_count}/{len(scenarios)} 成功")
    return success_count == len(scenarios)

def test_expert_system_structure():
    """测试专家系统结构"""
    print("\n🧪 测试专家系统结构")
    print("=" * 50)
    
    try:
        system = WeChatTitleExpertSystem()
        
        print("✅ 专家系统结构测试")
        print(f"   MAS 系统: {type(system.mas).__name__}")
        print(f"   专家数量: {len(system.experts)}")
        print(f"   协调者: {system.coordinator.name}")
        
        print(f"\n👥 专家列表:")
        for expert in system.experts:
            print(f"   • {expert.role.name} ({expert.name})")
        
        print(f"\n🎯 协调者信息:")
        print(f"   • {system.coordinator.role.name} ({system.coordinator.name})")
        
        return True
        
    except Exception as e:
        print(f"❌ 专家系统结构测试失败: {e}")
        return False

async def run_comprehensive_test():
    """运行综合测试"""
    print("🚀 OxyGent 标题优化系统综合测试")
    print("=" * 60)
    
    test_results = []
    
    # 测试配置系统
    print("1️⃣ 配置系统测试")
    config_result = test_configuration()
    test_results.append(("配置系统", config_result))
    
    # 测试专家系统结构
    print("\n2️⃣ 专家系统结构测试")
    structure_result = test_expert_system_structure()
    test_results.append(("专家系统结构", structure_result))
    
    # 测试基本功能
    print("\n3️⃣ 基本功能测试")
    basic_result = await test_basic_functionality()
    test_results.append(("基本功能", basic_result))
    
    # 测试便捷函数
    print("\n4️⃣ 便捷函数测试")
    convenience_result = await test_convenience_function()
    test_results.append(("便捷函数", convenience_result))
    
    # 测试多种场景
    print("\n5️⃣ 多场景测试")
    scenarios_result = await test_multiple_scenarios()
    test_results.append(("多场景", scenarios_result))
    
    # 测试总结
    print("\n" + "=" * 60)
    print("📊 测试总结")
    print("=" * 60)
    
    passed = 0
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 总体结果: {passed}/{total} 测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！系统运行正常")
    else:
        print("⚠️  部分测试失败，请检查系统配置")
    
    return passed == total

async def main():
    """主函数"""
    try:
        success = await run_comprehensive_test()
        return 0 if success else 1
    except KeyboardInterrupt:
        print("\n👋 测试被用户中断")
        return 1
    except Exception as e:
        print(f"\n💥 测试过程中发生未预期错误: {e}")
        return 1

if __name__ == "__main__":
    import sys
    exit_code = asyncio.run(main())
    sys.exit(exit_code)