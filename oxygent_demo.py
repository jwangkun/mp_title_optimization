#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OxyGent 标题优化系统演示
基于官方示例的完整实现
"""

import asyncio
import json
from typing import Dict, Any, List
from oxygent_title_optimizer import optimize_wechat_title, TitleOptimizationTask
from oxygent_config import get_audience_config, get_content_type_config, validate_title

class TitleOptimizationDemo:
    """标题优化演示类"""
    
    def __init__(self):
        self.demo_cases = self._prepare_demo_cases()
    
    def _prepare_demo_cases(self) -> List[Dict[str, Any]]:
        """准备演示案例"""
        return [
            {
                "name": "职场效率提升",
                "title": "如何提高工作效率",
                "summary": "本文介绍了10个提高工作效率的实用方法，包括时间管理、工具使用、习惯养成等方面的建议。适合所有希望提升工作表现的职场人士。",
                "audience": "职场人士",
                "type": "教程指南",
                "goals": ["提升点击率", "增强实用性", "优化用户体验"]
            },
            {
                "name": "编程技术学习",
                "title": "Python编程入门教程",
                "summary": "面向零基础初学者的Python编程教程，从基础语法到实际项目开发，包含大量实例和练习，帮助快速掌握Python编程技能。",
                "audience": "技术人员",
                "type": "教程指南",
                "goals": ["提升点击率", "降低学习门槛", "增强传播性"]
            },
            {
                "name": "投资理财指导",
                "title": "投资理财的基本知识",
                "summary": "为普通人介绍投资理财的基础概念、风险控制和实用技巧，帮助建立正确的理财观念，实现财富稳健增长。",
                "audience": "广泛用户群体",
                "type": "经验分享",
                "goals": ["提升点击率", "建立信任", "增强实用性"]
            },
            {
                "name": "健康生活方式",
                "title": "健康饮食习惯养成",
                "summary": "分享科学的饮食原则和健康习惯养成方法，包括营养搭配、饮食时间、食材选择等实用建议。",
                "audience": "广泛用户群体",
                "type": "生活方式",
                "goals": ["提升点击率", "增强共鸣", "促进分享"]
            },
            {
                "name": "行业趋势分析",
                "title": "人工智能发展趋势",
                "summary": "深度分析人工智能行业的最新发展趋势、技术突破和未来机遇，为从业者和投资者提供专业洞察。",
                "audience": "技术人员",
                "type": "行业分析",
                "goals": ["提升专业性", "增强前瞻性", "建立权威"]
            }
        ]
    
    def display_welcome(self):
        """显示欢迎信息"""
        print("🚀 微信公众号标题优化专家系统")
        print("基于 OxyGent 框架的多智能体协作平台")
        print("=" * 60)
        print("✨ 功能特色:")
        print("   • 8位专业领域专家协作分析")
        print("   • 基于心理学、数据科学、营销学等多维度优化")
        print("   • 智能化标题生成和评分系统")
        print("   • 支持多种内容类型和目标受众")
        print("=" * 60)
    
    def display_menu(self):
        """显示菜单"""
        print("\n📋 选择演示模式:")
        print("1. 🎯 预设案例演示")
        print("2. ✏️  自定义标题优化")
        print("3. 🔍 标题验证工具")
        print("4. 📊 配置信息查看")
        print("0. 👋 退出程序")
        print("-" * 40)
    
    async def run_preset_demo(self):
        """运行预设案例演示"""
        print("\n🎯 预设案例演示")
        print("=" * 50)
        
        for i, case in enumerate(self.demo_cases, 1):
            print(f"\n📝 案例 {i}: {case['name']}")
            print(f"   原标题: {case['title']}")
            print(f"   目标受众: {case['audience']}")
            print(f"   内容类型: {case['type']}")
            print(f"   优化目标: {', '.join(case['goals'])}")
            
            # 显示受众和内容类型配置
            audience_config = get_audience_config(case['audience'])
            content_config = get_content_type_config(case['type'])
            
            print(f"\n🎯 受众特征:")
            print(f"   关键词: {', '.join(audience_config['keywords'][:3])}")
            print(f"   痛点: {', '.join(audience_config['pain_points'][:2])}")
            print(f"   偏好语调: {audience_config['preferred_tone']}")
            
            print(f"\n📄 内容特征:")
            print(f"   推荐模式: {', '.join(content_config['title_patterns'][:2])}")
            print(f"   优化重点: {', '.join(content_config['optimization_focus'])}")
            
            # 标题验证
            validation = validate_title(case['title'])
            print(f"\n✅ 标题验证:")
            print(f"   长度: {validation['length']} 字符")
            print(f"   合规性: {'通过' if validation['is_valid'] else '需要改进'}")
            if validation['issues']:
                for issue in validation['issues']:
                    print(f"   ⚠️  {issue}")
            
            # 询问是否执行优化
            choice = input(f"\n是否执行 AI 优化分析？(y/n): ").strip().lower()
            if choice == 'y':
                await self._execute_optimization(case)
            
            if i < len(self.demo_cases):
                input("\n按回车键继续下一个案例...")
    
    async def run_custom_demo(self):
        """运行自定义标题优化"""
        print("\n✏️  自定义标题优化")
        print("=" * 50)
        
        # 收集用户输入
        title = input("请输入要优化的标题: ").strip()
        if not title:
            print("❌ 标题不能为空")
            return
        
        summary = input("请输入内容摘要 (可选): ").strip()
        
        print("\n🎯 选择目标受众:")
        audiences = ["职场人士", "学生群体", "创业者", "家长", "技术人员", "广泛用户群体"]
        for i, audience in enumerate(audiences, 1):
            print(f"   {i}. {audience}")
        
        try:
            audience_choice = int(input("请选择 (1-6): ")) - 1
            audience = audiences[audience_choice]
        except (ValueError, IndexError):
            audience = "广泛用户群体"
            print(f"使用默认受众: {audience}")
        
        print("\n📄 选择内容类型:")
        content_types = ["教程指南", "新闻资讯", "观点评论", "经验分享", "产品介绍", "行业分析", "生活方式"]
        for i, content_type in enumerate(content_types, 1):
            print(f"   {i}. {content_type}")
        
        try:
            type_choice = int(input("请选择 (1-7): ")) - 1
            content_type = content_types[type_choice]
        except (ValueError, IndexError):
            content_type = "教程指南"
            print(f"使用默认类型: {content_type}")
        
        # 构建优化任务
        case = {
            "name": "自定义优化",
            "title": title,
            "summary": summary,
            "audience": audience,
            "type": content_type,
            "goals": ["提升点击率", "增强传播性", "优化用户体验"]
        }
        
        print(f"\n📋 优化任务确认:")
        print(f"   标题: {case['title']}")
        print(f"   受众: {case['audience']}")
        print(f"   类型: {case['type']}")
        
        confirm = input("\n确认执行优化？(y/n): ").strip().lower()
        if confirm == 'y':
            await self._execute_optimization(case)
    
    async def _execute_optimization(self, case: Dict[str, Any]):
        """执行优化任务"""
        print(f"\n🚀 开始执行 AI 优化分析...")
        print("⏳ 请稍候，8位专家正在协作分析...")
        
        try:
            result = await optimize_wechat_title(
                title=case["title"],
                content_summary=case["summary"],
                target_audience=case["audience"],
                content_type=case["type"],
                optimization_goals=case["goals"]
            )
            
            # 显示优化结果
            self._display_optimization_result(result)
            
        except Exception as e:
            print(f"❌ 优化过程中发生错误: {e}")
            print("💡 建议检查网络连接和系统配置")
    
    def _display_optimization_result(self, result: Dict[str, Any]):
        """显示优化结果"""
        summary = result["optimization_summary"]
        
        print(f"\n📊 优化分析完成!")
        print("=" * 50)
        print(f"🤖 系统状态:")
        print(f"   咨询专家: {summary['experts_consulted']} 位")
        print(f"   成功分析: {summary['successful_analyses']} 位")
        print(f"   推荐数量: {summary['recommendations_count']} 个")
        print(f"   优化信心: {summary['optimization_confidence']:.1%}")
        
        # 显示专家共识
        if 'expert_consensus' in summary:
            consensus = summary['expert_consensus']
            print(f"\n🤝 专家共识:")
            print(f"   高度一致: {', '.join(consensus['high_agreement_areas'])}")
            print(f"   分歧领域: {', '.join(consensus['divergent_opinions'])}")
            print(f"   一致建议: {', '.join(consensus['unanimous_suggestions'])}")
        
        # 显示最佳推荐
        if summary['top_recommendation']:
            top = summary['top_recommendation']
            print(f"\n🏆 最佳推荐:")
            print(f"   标题: {top['title']}")
            print(f"   评分: {top['score']}/10")
            print(f"   理由: {top['reasoning']}")
            if 'optimization_aspects' in top:
                print(f"   优化方面: {', '.join(top['optimization_aspects'])}")
        
        # 显示所有推荐
        print(f"\n🎯 所有推荐标题:")
        for i, rec in enumerate(result['final_recommendations'], 1):
            print(f"   {i}. {rec['title']}")
            print(f"      评分: {rec['score']}/10")
            print(f"      理由: {rec['reasoning']}")
            print()
        
        # 显示专家分析摘要
        print(f"👥 专家分析摘要:")
        for analysis in result['expert_analyses'][:3]:  # 显示前3个专家
            if "分析失败" not in analysis['analysis']:
                print(f"   • {analysis['expert_name']}: 分析完成")
            else:
                print(f"   • {analysis['expert_name']}: 分析失败")
        
        if len(result['expert_analyses']) > 3:
            print(f"   ... 以及其他 {len(result['expert_analyses']) - 3} 位专家")
    
    def run_validation_tool(self):
        """运行标题验证工具"""
        print("\n🔍 标题验证工具")
        print("=" * 50)
        
        while True:
            title = input("\n请输入要验证的标题 (输入 'q' 退出): ").strip()
            if title.lower() == 'q':
                break
            
            if not title:
                print("❌ 请输入有效的标题")
                continue
            
            validation = validate_title(title)
            
            print(f"\n📋 验证结果:")
            print(f"   标题: {title}")
            print(f"   长度: {validation['length']} 字符")
            print(f"   状态: {'✅ 通过' if validation['is_valid'] else '❌ 需要改进'}")
            print(f"   合规分数: {validation['compliance_score']:.2f}")
            
            if validation['issues']:
                print(f"   问题:")
                for issue in validation['issues']:
                    print(f"      ⚠️  {issue}")
            else:
                print(f"   ✅ 标题符合所有规范要求")
    
    def display_config_info(self):
        """显示配置信息"""
        print("\n📊 系统配置信息")
        print("=" * 50)
        
        from oxygent_config import get_config
        config = get_config()
        
        print(f"🎯 目标受众配置 ({len(config['target_audiences'])} 种):")
        for audience in config['target_audiences'].keys():
            print(f"   • {audience}")
        
        print(f"\n📄 内容类型配置 ({len(config['content_types'])} 种):")
        for content_type in config['content_types'].keys():
            print(f"   • {content_type}")
        
        print(f"\n👥 专家权重配置:")
        for expert, weight in config['expert_weights'].items():
            expert_name = expert.replace('_expert', '').replace('_', ' ').title()
            print(f"   • {expert_name}: {weight:.2f}")
        
        print(f"\n📏 标题规则:")
        rules = config['optimization_rules']
        print(f"   • 长度范围: {rules['length']['min_chars']}-{rules['length']['max_chars']} 字符")
        print(f"   • 最佳长度: {rules['length']['optimal_range'][0]}-{rules['length']['optimal_range'][1]} 字符")
        print(f"   • 禁用词汇: {len(rules['forbidden_words'])} 个")
        print(f"   • 推荐模式: {len(rules['recommended_patterns'])} 种")
    
    async def run(self):
        """运行演示程序"""
        self.display_welcome()
        
        while True:
            self.display_menu()
            
            try:
                choice = input("请选择功能 (0-4): ").strip()
                
                if choice == "0":
                    print("\n👋 感谢使用微信公众号标题优化专家系统！")
                    break
                elif choice == "1":
                    await self.run_preset_demo()
                elif choice == "2":
                    await self.run_custom_demo()
                elif choice == "3":
                    self.run_validation_tool()
                elif choice == "4":
                    self.display_config_info()
                else:
                    print("❌ 无效选择，请重新输入")
                    
            except KeyboardInterrupt:
                print("\n\n👋 程序被用户中断，再见！")
                break
            except Exception as e:
                print(f"❌ 发生错误: {e}")
                print("💡 请重试或联系技术支持")

async def main():
    """主函数"""
    demo = TitleOptimizationDemo()
    await demo.run()

if __name__ == "__main__":
    asyncio.run(main())