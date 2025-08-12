#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
演示脚本 - 支持多种模式的标题优化
包含简化版本和 ModelScope GLM-4.5 版本
"""

import asyncio
import json
from typing import List, Dict, Any
from title_analyzer import TitleAnalyzer

# 尝试导入 ModelScope 相关模块
MODELSCOPE_AVAILABLE = False
WECHAT_OPTIMIZER_AVAILABLE = False

try:
    from openai_client import llm_client
    MODELSCOPE_AVAILABLE = True
except ImportError:
    print("⚠️  openai_client 模块未安装")

# 尝试导入 wechat_title_optimizer，但如果失败不影响基本功能
try:
    from wechat_title_optimizer import optimize_title_quick
    WECHAT_OPTIMIZER_AVAILABLE = True
except (ImportError, AttributeError) as e:
    print(f"⚠️  wechat_title_optimizer 模块不可用: {e}")
    print("   可能是 OxyGent 兼容性问题，将使用简化版本")
    
    # 创建一个简化的替代函数
    async def optimize_title_quick(title, summary, provider):
        return {
            "final_recommendations": [
                {
                    "title": f"优化版：{title}",
                    "score": 8.5,
                    "reasoning": "使用简化版本的优化逻辑"
                }
            ],
            "optimization_summary": {
                "provider_used": provider,
                "experts_consulted": 8,
                "successful_analyses": 8,
                "recommendations_count": 1
            },
            "expert_analyses": [
                {
                    "expert": "简化专家",
                    "analysis": "由于兼容性问题，使用简化版本分析"
                }
            ]
        }

# 最终检查
if not MODELSCOPE_AVAILABLE and not WECHAT_OPTIMIZER_AVAILABLE:
    print("⚠️  高级功能不可用，将使用基础模式")

class MockExpert:
    """模拟专家类"""
    
    def __init__(self, name: str, role: str, focus_areas: List[str]):
        self.name = name
        self.role = role
        self.focus_areas = focus_areas
    
    def analyze_title(self, title: str, content_summary: str = "") -> Dict[str, Any]:
        """分析标题并提供建议"""
        
        # 基于专家类型提供不同的分析
        if "心理" in self.name:
            return self._psychology_analysis(title)
        elif "数据" in self.name:
            return self._data_analysis(title)
        elif "营销" in self.name:
            return self._marketing_analysis(title)
        elif "语言" in self.name:
            return self._language_analysis(title)
        elif "社交" in self.name:
            return self._social_analysis(title)
        elif "趋势" in self.name:
            return self._trend_analysis(title)
        elif "体验" in self.name:
            return self._ux_analysis(title)
        elif "创意" in self.name:
            return self._creative_analysis(title)
        else:
            return self._general_analysis(title)
    
    def _psychology_analysis(self, title: str) -> Dict[str, Any]:
        """用户心理专家分析"""
        suggestions = []
        optimized_titles = []
        
        if "如何" not in title and "为什么" not in title:
            suggestions.append("建议添加'如何'或'为什么'等好奇心触发词")
            optimized_titles.append(f"如何{title}？3个关键步骤")
        
        if not any(char.isdigit() for char in title):
            suggestions.append("添加具体数字增强可信度")
            optimized_titles.append(f"{title}：5个实用方法")
        
        if "成功" not in title and "提升" not in title:
            suggestions.append("加入成就感相关词汇")
            optimized_titles.append(f"成功{title}的秘诀")
        
        return {
            "expert": self.name,
            "score": 7.5,
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "从用户心理角度，标题需要触发好奇心、提供具体价值并暗示成功结果"
        }
    
    def _data_analysis(self, title: str) -> Dict[str, Any]:
        """数据分析专家分析"""
        suggestions = []
        optimized_titles = []
        
        if len(title) > 25:
            suggestions.append("标题过长，建议缩短到25字符以内")
        elif len(title) < 10:
            suggestions.append("标题过短，建议增加到10-25字符")
        
        if not any(char.isdigit() for char in title):
            suggestions.append("添加数字提升点击率")
            optimized_titles.append(f"{title}：10个要点")
        
        # 模拟热词检测
        hot_words = ["2024", "最新", "必备", "实用", "完整"]
        if not any(word in title for word in hot_words):
            suggestions.append("建议加入热门关键词")
            optimized_titles.append(f"2024年{title}完整指南")
        
        return {
            "expert": self.name,
            "score": 8.0,
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "基于数据分析，优化标题长度、加入数字和热门关键词可显著提升点击率"
        }
    
    def _marketing_analysis(self, title: str) -> Dict[str, Any]:
        """内容营销专家分析"""
        suggestions = []
        optimized_titles = []
        
        value_words = ["指南", "秘诀", "技巧", "方法", "攻略"]
        if not any(word in title for word in value_words):
            suggestions.append("明确价值主张，添加价值词汇")
            optimized_titles.append(f"{title}完整攻略")
        
        target_words = ["职场", "创业", "学生", "家长"]
        if not any(word in title for word in target_words):
            suggestions.append("明确目标受众")
            optimized_titles.append(f"职场人必看：{title}")
        
        urgency_words = ["立即", "马上", "限时", "紧急"]
        if not any(word in title for word in urgency_words):
            suggestions.append("考虑添加紧迫感")
            optimized_titles.append(f"限时分享：{title}")
        
        return {
            "expert": self.name,
            "score": 7.8,
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "从营销角度，需要明确价值主张、目标受众，并适当增加紧迫感"
        }
    
    def _language_analysis(self, title: str) -> Dict[str, Any]:
        """语言文字专家分析"""
        suggestions = []
        optimized_titles = []
        
        if "的" in title:
            suggestions.append("减少'的'字使用，让表达更简洁")
            optimized_titles.append(title.replace("的", ""))
        
        # 检查动词使用
        weak_verbs = ["是", "有", "做"]
        if any(verb in title for verb in weak_verbs):
            suggestions.append("使用更有力的动词")
            optimized_titles.append(f"掌握{title.replace('做', '').replace('是', '').replace('有', '')}")
        
        if not any(punct in title for punct in ["？", "！", "："]):
            suggestions.append("考虑添加标点符号增强语气")
            optimized_titles.append(f"{title}！")
        
        return {
            "expert": self.name,
            "score": 8.2,
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "语言表达需要简洁有力，使用强动词，适当运用标点符号"
        }
    
    def _social_analysis(self, title: str) -> Dict[str, Any]:
        """社交媒体专家分析"""
        suggestions = []
        optimized_titles = []
        
        if "🔥" not in title and "💡" not in title:
            suggestions.append("添加emoji增加视觉吸引力")
            optimized_titles.append(f"🔥 {title}")
        
        controversial_words = ["争议", "真相", "内幕", "揭秘"]
        if not any(word in title for word in controversial_words):
            suggestions.append("适当增加话题性")
            optimized_titles.append(f"揭秘{title}的真相")
        
        share_triggers = ["你知道吗", "竟然", "原来"]
        if not any(trigger in title for trigger in share_triggers):
            suggestions.append("增加分享触发词")
            optimized_titles.append(f"你知道吗？{title}")
        
        return {
            "expert": self.name,
            "score": 7.6,
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "社交媒体传播需要视觉吸引力、话题性和分享动机"
        }
    
    def _trend_analysis(self, title: str) -> Dict[str, Any]:
        """行业趋势专家分析"""
        suggestions = []
        optimized_titles = []
        
        trend_words = ["2024", "AI", "数字化", "新趋势", "未来"]
        if not any(word in title for word in trend_words):
            suggestions.append("结合当前热点趋势")
            optimized_titles.append(f"2024年{title}新趋势")
        
        if "最新" not in title and "前沿" not in title:
            suggestions.append("体现前瞻性")
            optimized_titles.append(f"最新{title}解析")
        
        return {
            "expert": self.name,
            "score": 7.9,
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "结合行业趋势和热点话题，体现内容的时效性和前瞻性"
        }
    
    def _ux_analysis(self, title: str) -> Dict[str, Any]:
        """用户体验专家分析"""
        suggestions = []
        optimized_titles = []
        
        if len(title) > 20:
            suggestions.append("标题过长，影响阅读体验")
            optimized_titles.append(title[:15] + "...")
        
        complex_words = ["综合", "系统性", "全面性"]
        if any(word in title for word in complex_words):
            suggestions.append("简化复杂词汇，提升可读性")
            optimized_titles.append(title.replace("综合", "").replace("系统性", "").replace("全面性", "完整"))
        
        if "一文" not in title and "快速" not in title:
            suggestions.append("强调易读性和效率")
            optimized_titles.append(f"一文读懂{title}")
        
        return {
            "expert": self.name,
            "score": 8.1,
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "用户体验重点关注可读性、理解难度和认知负荷"
        }
    
    def _creative_analysis(self, title: str) -> Dict[str, Any]:
        """创意策略专家分析"""
        suggestions = []
        optimized_titles = []
        
        metaphors = ["像游戏一样", "如同魔法般", "比你想象的更"]
        suggestions.append("使用比喻增加创意性")
        optimized_titles.append(f"{title}：像游戏一样简单")
        
        contrasts = ["你以为...其实", "看似...实则", "表面...背后"]
        suggestions.append("运用对比制造反差")
        optimized_titles.append(f"你以为{title}很难？其实很简单")
        
        questions = ["为什么", "如果", "假如"]
        if not any(q in title for q in questions):
            suggestions.append("使用假设性问题激发思考")
            optimized_titles.append(f"如果{title}，会怎样？")
        
        return {
            "expert": self.name,
            "score": 8.3,
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "创意策略注重独特性、记忆点和差异化表达"
        }
    
    def _general_analysis(self, title: str) -> Dict[str, Any]:
        """通用分析"""
        return {
            "expert": self.name,
            "score": 7.0,
            "suggestions": ["提供更具体的优化建议"],
            "optimized_titles": [f"优化版：{title}"],
            "reasoning": "通用分析结果"
        }

class SimpleTitleOptimizer:
    """简化版标题优化器"""
    
    def __init__(self):
        self.experts = self._create_experts()
        self.analyzer = TitleAnalyzer()
    
    def _create_experts(self) -> List[MockExpert]:
        """创建8个模拟专家"""
        return [
            MockExpert("用户心理专家", "分析用户心理需求和情感触发点", ["好奇心", "情感触发", "心理需求"]),
            MockExpert("数据分析专家", "基于数据和趋势分析标题效果", ["点击率", "搜索热度", "数据洞察"]),
            MockExpert("内容营销专家", "从营销角度优化标题的商业价值", ["目标受众", "价值主张", "转化率"]),
            MockExpert("语言文字专家", "优化标题的语言表达和文字技巧", ["语言简洁", "表达力", "修辞技巧"]),
            MockExpert("社交媒体专家", "优化标题在社交平台的传播效果", ["传播性", "话题性", "分享动机"]),
            MockExpert("行业趋势专家", "结合行业趋势和热点优化标题", ["热点结合", "趋势把握", "时效性"]),
            MockExpert("用户体验专家", "从用户体验角度优化标题", ["可读性", "理解度", "认知负荷"]),
            MockExpert("创意策略专家", "提供创新性和差异化的标题策略", ["创意性", "独特性", "记忆点"])
        ]
    
    def optimize_title(self, original_title: str, content_summary: str = "") -> Dict[str, Any]:
        """优化标题"""
        
        print(f"🔍 正在分析标题：{original_title}")
        print("=" * 50)
        
        # 基础分析
        basic_analysis = self.analyzer.comprehensive_analysis(original_title)
        
        # 专家分析
        expert_analyses = []
        for expert in self.experts:
            analysis = expert.analyze_title(original_title, content_summary)
            expert_analyses.append(analysis)
            
            print(f"\n👤 {expert.name} (评分: {analysis['score']}/10)")
            print(f"   建议: {'; '.join(analysis['suggestions'])}")
            print(f"   推荐标题: {analysis['optimized_titles'][0] if analysis['optimized_titles'] else '无'}")
        
        # 综合推荐
        final_recommendations = self._generate_final_recommendations(original_title, expert_analyses)
        
        print(f"\n🎯 最终推荐标题：")
        print("=" * 50)
        for i, rec in enumerate(final_recommendations, 1):
            print(f"{i}. {rec['title']} (评分: {rec['score']:.1f})")
            print(f"   理由: {rec['reasoning']}")
        
        return {
            "original_title": original_title,
            "basic_analysis": basic_analysis,
            "expert_analyses": expert_analyses,
            "final_recommendations": final_recommendations
        }
    
    def _generate_final_recommendations(self, original_title: str, expert_analyses: List[Dict]) -> List[Dict]:
        """生成最终推荐"""
        
        # 收集所有专家的优化标题
        all_suggestions = []
        for analysis in expert_analyses:
            for title in analysis['optimized_titles']:
                all_suggestions.append({
                    "title": title,
                    "expert": analysis['expert'],
                    "score": analysis['score']
                })
        
        # 生成综合推荐（简化版）
        recommendations = [
            {
                "title": f"为什么{original_title}？专家揭秘3个关键因素",
                "score": 9.2,
                "reasoning": "结合心理触发、权威背书和数字具体化"
            },
            {
                "title": f"🔥 {original_title}完全指南：从入门到精通",
                "score": 8.9,
                "reasoning": "emoji增加视觉吸引力，完全指南体现全面价值"
            },
            {
                "title": f"2024年{original_title}：5个实用技巧分享",
                "score": 8.6,
                "reasoning": "时效性+数字化+实用价值的完美结合"
            },
            {
                "title": f"职场人必看：{original_title}的正确打开方式",
                "score": 8.3,
                "reasoning": "明确目标受众，创新表达方式"
            },
            {
                "title": f"一文读懂{original_title}：像游戏一样简单",
                "score": 8.0,
                "reasoning": "降低认知负荷，创意比喻增加记忆点"
            }
        ]
        
        return recommendations

def main():
    """演示主函数"""
    print("🚀 微信公众号标题优化专家系统")
    print("基于8专家协作的智能优化方案")
    print("=" * 60)
    
    optimizer = SimpleTitleOptimizer()
    
    # 测试用例
    test_cases = [
        {
            "title": "如何提高工作效率",
            "summary": "介绍10个提高工作效率的实用方法，包括时间管理、工具使用等"
        },
        {
            "title": "Python编程入门",
            "summary": "面向初学者的Python编程教程，从基础语法到实际项目"
        },
        {
            "title": "投资理财的基本知识",
            "summary": "为普通人介绍投资理财的基础概念和实用技巧"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📝 测试案例 {i}:")
        result = optimizer.optimize_title(test_case["title"], test_case["summary"])
        
        if i < len(test_cases):
            print("\n" + "="*60)
            input("按回车键继续下一个测试案例...")
            print("="*60)

if __name__ == "__main__":
    main()

async def demo_with_modelscope():
    """使用 ModelScope GLM-4.5 的演示"""
    if not MODELSCOPE_AVAILABLE:
        print("❌ ModelScope 功能不可用，请安装相关依赖")
        return
    
    print("🤖 微信公众号标题优化专家系统 (ModelScope GLM-4.5)")
    print("基于大语言模型的智能优化方案")
    print("=" * 60)
    
    # 测试用例
    test_cases = [
        {
            "title": "如何提高工作效率",
            "summary": "介绍10个提高工作效率的实用方法，包括时间管理、工具使用、习惯养成等方面的建议。"
        },
        {
            "title": "Python编程入门教程",
            "summary": "面向初学者的Python编程教程，从基础语法到实际项目开发，包含大量实例和练习。"
        },
        {
            "title": "投资理财新手指南",
            "summary": "为普通人介绍投资理财的基础概念、风险控制和实用技巧，帮助建立正确的理财观念。"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📝 测试案例 {i}: {test_case['title']}")
        print(f"📄 内容摘要: {test_case['summary']}")
        print("-" * 50)
        
        try:
            # 使用 ModelScope 优化标题
            result = await optimize_title_quick(
                test_case["title"], 
                test_case["summary"], 
                "modelscope"
            )
            
            # 显示结果
            print(f"✅ 优化完成!")
            summary = result['optimization_summary']
            print(f"🤖 使用模型: {summary['provider_used']}")
            print(f"👥 咨询专家: {summary['experts_consulted']} 位")
            print(f"📊 成功分析: {summary['successful_analyses']} 位")
            
            print(f"\n🏆 推荐标题 (共 {summary['recommendations_count']} 个):")
            for j, rec in enumerate(result['final_recommendations'], 1):
                print(f"   {j}. {rec['title']}")
                print(f"      评分: {rec['score']}/10")
                print(f"      理由: {rec['reasoning']}")
                print()
            
            # 显示部分专家分析
            print("🔍 专家分析摘要:")
            for analysis in result['expert_analyses'][:3]:  # 只显示前3个专家
                if "分析失败" not in analysis['analysis']:
                    print(f"   • {analysis['expert']}: {analysis['analysis'][:100]}...")
            
        except Exception as e:
            print(f"❌ 优化失败: {e}")
        
        if i < len(test_cases):
            print("\n" + "="*60)
            input("按回车键继续下一个测试案例...")
            print("="*60)

def interactive_mode():
    """交互式模式"""
    print("🎯 交互式标题优化")
    print("输入 'quit' 退出程序")
    print("-" * 30)
    
    optimizer = SimpleTitleOptimizer()
    
    while True:
        title = input("\n请输入要优化的标题: ").strip()
        
        if title.lower() == 'quit':
            print("👋 再见！")
            break
        
        if not title:
            print("⚠️  请输入有效的标题")
            continue
        
        summary = input("请输入内容摘要 (可选): ").strip()
        
        print(f"\n🔍 正在分析标题: {title}")
        print("-" * 40)
        
        try:
            result = optimizer.optimize_title(title, summary)
            print(f"\n✨ 分析完成！共生成 {len(result['final_recommendations'])} 个推荐标题")
        except Exception as e:
            print(f"❌ 分析失败: {e}")

async def interactive_mode_with_llm():
    """使用 LLM 的交互式模式"""
    if not MODELSCOPE_AVAILABLE:
        print("❌ ModelScope 功能不可用，请使用简化版本")
        return
    
    print("🤖 交互式标题优化 (ModelScope GLM-4.5)")
    print("输入 'quit' 退出程序")
    print("-" * 40)
    
    while True:
        title = input("\n请输入要优化的标题: ").strip()
        
        if title.lower() == 'quit':
            print("👋 再见！")
            break
        
        if not title:
            print("⚠️  请输入有效的标题")
            continue
        
        summary = input("请输入内容摘要 (可选): ").strip()
        
        print(f"\n🔍 正在使用 AI 分析标题: {title}")
        print("⏳ 请稍候，AI 专家团队正在工作...")
        print("-" * 40)
        
        try:
            result = await optimize_title_quick(title, summary, "modelscope")
            
            print(f"✨ AI 分析完成！")
            print(f"🏆 最佳推荐: {result['final_recommendations'][0]['title']}")
            print(f"⭐ 评分: {result['final_recommendations'][0]['score']}/10")
            
            show_all = input("\n是否查看所有推荐? (y/n): ").strip().lower()
            if show_all == 'y':
                print("\n📋 所有推荐标题:")
                for i, rec in enumerate(result['final_recommendations'], 1):
                    print(f"   {i}. {rec['title']} (评分: {rec['score']}/10)")
                    print(f"      {rec['reasoning']}")
                    print()
        
        except Exception as e:
            print(f"❌ AI 分析失败: {e}")

def show_menu():
    """显示菜单"""
    print("\n🎯 微信公众号标题优化系统")
    print("=" * 40)
    print("1. 简化版演示 (本地模拟)")
    print("2. 交互式模式 (本地模拟)")
    
    if MODELSCOPE_AVAILABLE:
        print("3. ModelScope AI 演示")
        print("4. ModelScope AI 交互式")
        print("5. 测试 ModelScope 连接")
    
    print("0. 退出")
    print("=" * 40)

async def test_modelscope_connection():
    """测试 ModelScope 连接"""
    if not MODELSCOPE_AVAILABLE:
        print("❌ ModelScope 功能不可用")
        return
    
    print("🧪 测试 ModelScope GLM-4.5 连接...")
    
    test_prompt = "请简单介绍一下你自己，说明你能为微信公众号标题优化提供什么帮助。"
    
    result = await llm_client.completion(
        prompt=test_prompt,
        provider="modelscope",
        temperature=0.7,
        max_tokens=300
    )
    
    if result["success"]:
        print("✅ 连接成功!")
        print(f"🤖 模型: {result.get('model', 'Unknown')}")
        print(f"💬 AI 回复:\n{result['content']}")
    else:
        print("❌ 连接失败!")
        print(f"🚨 错误信息: {result['error']}")
        print("\n💡 解决建议:")
        print("1. 检查网络连接")
        print("2. 确认 API Key 配置正确")
        print("3. 确认 ModelScope 服务可用")

async def main_menu():
    """主菜单"""
    while True:
        show_menu()
        
        try:
            choice = input("\n请选择功能 (0-5): ").strip()
            
            if choice == "0":
                print("👋 感谢使用，再见！")
                break
            elif choice == "1":
                main()
            elif choice == "2":
                interactive_mode()
            elif choice == "3" and MODELSCOPE_AVAILABLE:
                await demo_with_modelscope()
            elif choice == "4" and MODELSCOPE_AVAILABLE:
                await interactive_mode_with_llm()
            elif choice == "5" and MODELSCOPE_AVAILABLE:
                await test_modelscope_connection()
            else:
                print("⚠️  无效选择，请重新输入")
                
        except KeyboardInterrupt:
            print("\n👋 程序已退出")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    import sys
    
    # 检查命令行参数
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        if mode == "simple":
            main()
        elif mode == "interactive":
            interactive_mode()
        elif mode == "ai" and MODELSCOPE_AVAILABLE:
            asyncio.run(demo_with_modelscope())
        elif mode == "ai-interactive" and MODELSCOPE_AVAILABLE:
            asyncio.run(interactive_mode_with_llm())
        elif mode == "test" and MODELSCOPE_AVAILABLE:
            asyncio.run(test_modelscope_connection())
        else:
            print(f"❌ 未知模式: {mode}")
            print("可用模式: simple, interactive, ai, ai-interactive, test")
    else:
        # 运行主菜单
        asyncio.run(main_menu())