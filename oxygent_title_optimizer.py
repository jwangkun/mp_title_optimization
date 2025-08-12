#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基于 OxyGent 框架的微信公众号标题优化系统
参照官方示例开发
"""

import asyncio
import json
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from oxygent import Agent, MAS, Message, Role

@dataclass
class TitleOptimizationTask:
    """标题优化任务"""
    original_title: str
    content_summary: str = ""
    target_audience: str = "广泛用户群体"
    content_type: str = "通用内容"
    optimization_goals: List[str] = None

    def __post_init__(self):
        if self.optimization_goals is None:
            self.optimization_goals = ["提升点击率", "增强传播性", "优化用户体验"]

@dataclass
class ExpertAnalysis:
    """专家分析结果"""
    expert_name: str
    analysis: str
    optimized_titles: List[str]
    score: float
    reasoning: str
    key_insights: List[str]

class WeChatTitleExpertSystem:
    """微信公众号标题专家系统"""
    
    def __init__(self):
        self.mas = MAS()
        self.experts = self._create_expert_agents()
        self.coordinator = self._create_coordinator_agent()
        
        # 注册所有智能体到MAS
        for expert in self.experts:
            self.mas.add_agent(expert)
        self.mas.add_agent(self.coordinator)
    
    def _create_expert_agents(self) -> List[Agent]:
        """创建8个专家智能体"""
        experts = []
        
        # 1. 用户心理专家
        psychology_expert = Agent(
            name="psychology_expert",
            role=Role(
                name="用户心理分析专家",
                description="专门分析用户心理需求和情感触发点的专家",
                instructions="""
你是一位资深的用户心理分析专家，专注于微信公众号标题的心理学优化。

核心职责：
1. 分析标题的心理吸引力机制
2. 识别情感触发词汇和心理暗示
3. 评估不同用户群体的心理反应
4. 基于心理学原理提供优化建议

分析维度：
- 好奇心驱动：使用疑问句、悬念设置
- 恐惧与焦虑：适度的紧迫感和风险提示
- 成就感与认同：成功暗示和身份认同
- 社交需求：分享动机和群体归属感

输出要求：
- 提供3-5个心理学优化的标题版本
- 详细说明每个标题的心理机制
- 给出1-10分的心理吸引力评分
- 提供具体的心理学依据和改进建议
"""
            )
        )
        
        # 2. 数据分析专家
        data_expert = Agent(
            name="data_expert",
            role=Role(
                name="数据分析专家",
                description="基于数据和算法分析标题效果的专家",
                instructions="""
你是一位数据驱动的内容分析专家，专注于微信公众号标题的数据表现优化。

核心职责：
1. 分析标题的数据表现潜力
2. 识别热门关键词和搜索趋势
3. 预测点击率和传播效果
4. 提供基于数据洞察的优化建议

分析维度：
- 关键词热度：搜索量、竞争度、相关性
- 长度优化：最佳字符数、阅读体验
- 结构分析：标点符号、数字使用
- SEO友好性：搜索引擎优化要素

输出要求：
- 提供3-5个数据优化的标题版本
- 给出具体的数据预测（CTR、分享率等）
- 提供1-10分的数据表现评分
- 说明优化的数据依据和预期效果
"""
            )
        )
        
        # 3. 内容营销专家
        marketing_expert = Agent(
            name="marketing_expert",
            role=Role(
                name="内容营销专家",
                description="从营销角度优化标题商业价值的专家",
                instructions="""
你是一位经验丰富的内容营销专家，专注于微信公众号标题的营销价值最大化。

核心职责：
1. 评估标题的营销价值和转化潜力
2. 分析目标受众匹配度
3. 优化价值主张表达
4. 提供营销导向的标题策略

分析维度：
- 目标受众：用户画像、需求匹配
- 价值主张：核心利益、独特卖点
- 转化路径：从标题到行动的引导
- 品牌一致性：品牌调性、信息传达

输出要求：
- 提供3-5个营销优化的标题版本
- 分析每个标题的营销逻辑
- 给出1-10分的营销价值评分
- 提供具体的营销策略建议
"""
            )
        )
        
        # 4. 语言文字专家
        language_expert = Agent(
            name="language_expert",
            role=Role(
                name="语言文字专家",
                description="优化标题语言表达和文字技巧的专家",
                instructions="""
你是一位专业的语言文字专家，专注于微信公众号标题的语言艺术优化。

核心职责：
1. 优化标题的语言表达和可读性
2. 提升文字的感染力和美感
3. 确保语法正确和表达清晰
4. 运用修辞技巧增强吸引力

分析维度：
- 语言简洁性：冗余词汇、表达效率
- 表达准确性：语义清晰、避免歧义
- 修辞技巧：比喻、对比、排比等
- 节奏韵律：语言节奏、音韵美感

输出要求：
- 提供3-5个语言优化的标题版本
- 详细说明使用的语言技巧
- 给出1-10分的语言表达评分
- 提供具体的文字改进建议
"""
            )
        )
        
        # 5. 社交媒体专家
        social_expert = Agent(
            name="social_expert",
            role=Role(
                name="社交媒体专家",
                description="优化标题在社交平台传播效果的专家",
                instructions="""
你是一位社交媒体传播专家，专注于微信公众号标题的社交传播优化。

核心职责：
1. 分析标题的社交传播潜力
2. 优化标题的分享友好性
3. 评估病毒式传播可能性
4. 提供社交媒体优化策略

分析维度：
- 分享动机：用户为什么要分享
- 话题性：讨论价值、争议度控制
- 平台适配：不同社交平台特点
- 传播机制：转发、评论、点赞驱动

输出要求：
- 提供3-5个社交优化的标题版本
- 分析每个标题的传播机制
- 给出1-10分的传播潜力评分
- 提供具体的社交媒体策略
"""
            )
        )
        
        # 6. 行业趋势专家
        trend_expert = Agent(
            name="trend_expert",
            role=Role(
                name="行业趋势专家",
                description="结合行业趋势和热点优化标题的专家",
                instructions="""
你是一位行业趋势分析专家，专注于微信公众号标题的趋势结合优化。

核心职责：
1. 识别当前行业热点和趋势
2. 将趋势元素融入标题优化
3. 预测标题的时效性和持续性
4. 提供趋势导向的优化建议

分析维度：
- 热点话题：当前热门事件、话题
- 趋势词汇：流行语、新概念
- 时效性：内容的时间敏感度
- 前瞻性：未来发展趋势预测

输出要求：
- 提供3-5个趋势结合的标题版本
- 说明使用的趋势元素和理由
- 给出1-10分的趋势匹配评分
- 提供趋势跟踪和更新建议
"""
            )
        )
        
        # 7. 用户体验专家
        ux_expert = Agent(
            name="ux_expert",
            role=Role(
                name="用户体验专家",
                description="从用户体验角度优化标题的专家",
                instructions="""
你是一位用户体验设计专家，专注于微信公众号标题的用户体验优化。

核心职责：
1. 分析标题的用户体验友好性
2. 优化标题的可理解性和易读性
3. 确保标题与内容的匹配度
4. 提供用户体验导向的优化建议

分析维度：
- 认知负荷：理解难度、信息密度
- 期望管理：标题与内容的一致性
- 信息层次：重要信息的突出
- 用户旅程：从标题到内容的体验

输出要求：
- 提供3-5个用户体验优化的标题版本
- 分析每个标题的体验优势
- 给出1-10分的用户体验评分
- 提供具体的体验改进建议
"""
            )
        )
        
        # 8. 创意策略专家
        creative_expert = Agent(
            name="creative_expert",
            role=Role(
                name="创意策略专家",
                description="提供创新性和差异化标题策略的专家",
                instructions="""
你是一位创意策略专家，专注于微信公众号标题的创新表达和差异化定位。

核心职责：
1. 提供创新性的标题创意
2. 打造差异化的表达方式
3. 突破常规思维模式
4. 平衡创意与实用性

分析维度：
- 创意独特性：与众不同的表达
- 记忆点打造：令人印象深刻的元素
- 差异化定位：竞争优势体现
- 创新表达：新颖的修辞手法

输出要求：
- 提供3-5个创意优化的标题版本
- 说明每个创意的独特之处
- 给出1-10分的创意价值评分
- 提供创意实现的具体建议
"""
            )
        )
        
        experts = [
            psychology_expert, data_expert, marketing_expert, language_expert,
            social_expert, trend_expert, ux_expert, creative_expert
        ]
        
        return experts
    
    def _create_coordinator_agent(self) -> Agent:
        """创建协调者智能体"""
        coordinator = Agent(
            name="coordinator",
            role=Role(
                name="标题优化协调专家",
                description="协调各专家意见并提供最终优化方案的专家",
                instructions="""
你是标题优化系统的协调专家，负责整合所有专家的分析结果，提供最终的优化方案。

核心职责：
1. 收集和分析所有专家的意见
2. 识别专家意见的共同点和分歧
3. 权衡不同角度的建议
4. 提供综合性的最终优化方案

工作流程：
1. 接收所有专家的分析结果
2. 对比分析各专家的建议
3. 识别最有价值的优化方向
4. 综合生成最终推荐标题
5. 提供详细的优化策略说明

输出要求：
- 提供5个最终推荐的优化标题
- 为每个标题提供综合评分（1-10分）
- 详细说明选择理由和优化逻辑
- 提供实施建议和注意事项
- 总结关键优化策略和最佳实践
"""
            )
        )
        return coordinator
    
    async def optimize_title(self, task: TitleOptimizationTask) -> Dict[str, Any]:
        """执行标题优化任务"""
        
        print(f"🚀 开始优化标题：{task.original_title}")
        print("=" * 60)
        
        # 构建专家分析任务
        expert_task_prompt = f"""
请分析以下微信公众号标题优化任务：

原标题：{task.original_title}
内容摘要：{task.content_summary}
目标受众：{task.target_audience}
内容类型：{task.content_type}
优化目标：{', '.join(task.optimization_goals)}

请从你的专业角度进行深入分析，并提供优化建议。

分析要求：
1. 详细分析当前标题的优缺点
2. 提供3-5个优化后的标题选项
3. 为每个优化标题提供详细论证
4. 给出专业评分（1-10分）并说明理由
5. 提供具体的优化策略和实施建议

请确保你的建议符合微信公众号特点和目标用户群体需求。
"""
        
        # 收集专家分析
        expert_analyses = []
        
        for expert in self.experts:
            print(f"🔍 {expert.role.name} 分析中...")
            
            try:
                # 发送分析任务给专家
                response = await expert.process(Message(
                    content=expert_task_prompt,
                    sender="system"
                ))
                
                expert_analyses.append({
                    "expert_name": expert.role.name,
                    "agent_name": expert.name,
                    "analysis": response.content,
                    "timestamp": response.timestamp
                })
                
                print(f"✅ {expert.role.name} 分析完成")
                
            except Exception as e:
                print(f"❌ {expert.role.name} 分析失败: {e}")
                expert_analyses.append({
                    "expert_name": expert.role.name,
                    "agent_name": expert.name,
                    "analysis": f"分析失败: {str(e)}",
                    "timestamp": None
                })
        
        # 协调者综合分析
        print("🎯 协调专家进行综合分析...")
        
        coordination_prompt = f"""
基于以下专家分析结果，请提供最终的标题优化方案：

原始任务：
- 原标题：{task.original_title}
- 内容摘要：{task.content_summary}
- 目标受众：{task.target_audience}
- 优化目标：{', '.join(task.optimization_goals)}

专家分析结果：
{json.dumps(expert_analyses, ensure_ascii=False, indent=2)}

请进行综合分析并提供最终方案。
"""
        
        try:
            coordination_response = await self.coordinator.process(Message(
                content=coordination_prompt,
                sender="system"
            ))
            
            final_analysis = coordination_response.content
            print("✅ 综合分析完成")
            
        except Exception as e:
            print(f"❌ 综合分析失败: {e}")
            final_analysis = f"综合分析失败: {str(e)}"
        
        # 提取最终推荐
        final_recommendations = self._extract_recommendations(final_analysis)
        
        # 生成优化报告
        optimization_report = {
            "task": task,
            "expert_analyses": expert_analyses,
            "coordination_analysis": final_analysis,
            "final_recommendations": final_recommendations,
            "optimization_summary": self._generate_summary(
                task, expert_analyses, final_recommendations
            ),
            "timestamp": asyncio.get_event_loop().time()
        }
        
        return optimization_report
    
    def _extract_recommendations(self, analysis_content: str) -> List[Dict[str, Any]]:
        """从分析内容中提取推荐标题"""
        # 简化的提取逻辑，实际应用中可以使用更复杂的NLP方法
        recommendations = []
        
        lines = analysis_content.split('\n')
        current_title = ""
        current_score = 0.0
        current_reason = ""
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 尝试提取标题和评分
            if any(keyword in line for keyword in ['推荐', '标题', '优化', '建议']):
                if '：' in line or ':' in line:
                    parts = line.split('：') if '：' in line else line.split(':')
                    if len(parts) > 1:
                        potential_title = parts[1].strip()
                        if 5 < len(potential_title) < 50:
                            recommendations.append({
                                "title": potential_title,
                                "score": 8.5,  # 默认评分
                                "reasoning": "基于专家综合分析的推荐",
                                "optimization_aspects": ["综合优化"]
                            })
        
        # 如果没有提取到推荐，返回默认推荐
        if not recommendations:
            recommendations = [
                {
                    "title": "请查看详细分析获取推荐标题",
                    "score": 7.5,
                    "reasoning": "自动提取失败，请查看完整分析内容",
                    "optimization_aspects": ["需要人工提取"]
                }
            ]
        
        return recommendations[:5]  # 最多返回5个推荐
    
    def _generate_summary(
        self, 
        task: TitleOptimizationTask,
        expert_analyses: List[Dict],
        recommendations: List[Dict]
    ) -> Dict[str, Any]:
        """生成优化总结"""
        
        successful_analyses = [
            a for a in expert_analyses 
            if "分析失败" not in a["analysis"]
        ]
        
        return {
            "original_title": task.original_title,
            "optimization_goals": task.optimization_goals,
            "experts_consulted": len(expert_analyses),
            "successful_analyses": len(successful_analyses),
            "recommendations_count": len(recommendations),
            "top_recommendation": recommendations[0] if recommendations else None,
            "expert_consensus": self._analyze_expert_consensus(successful_analyses),
            "optimization_confidence": len(successful_analyses) / len(expert_analyses) if expert_analyses else 0
        }
    
    def _analyze_expert_consensus(self, analyses: List[Dict]) -> Dict[str, Any]:
        """分析专家共识"""
        # 简化的共识分析
        return {
            "high_agreement_areas": ["用户体验优化", "语言表达改进"],
            "divergent_opinions": ["创意程度", "营销强度"],
            "unanimous_suggestions": ["增加数字元素", "优化标题长度"]
        }

# 便捷函数
async def optimize_wechat_title(
    title: str,
    content_summary: str = "",
    target_audience: str = "广泛用户群体",
    content_type: str = "通用内容",
    optimization_goals: List[str] = None
) -> Dict[str, Any]:
    """便捷的标题优化函数"""
    
    if optimization_goals is None:
        optimization_goals = ["提升点击率", "增强传播性", "优化用户体验"]
    
    task = TitleOptimizationTask(
        original_title=title,
        content_summary=content_summary,
        target_audience=target_audience,
        content_type=content_type,
        optimization_goals=optimization_goals
    )
    
    system = WeChatTitleExpertSystem()
    return await system.optimize_title(task)

# 示例使用
async def main():
    """主函数示例"""
    
    print("🚀 微信公众号标题优化专家系统")
    print("基于 OxyGent 框架的多智能体协作系统")
    print("=" * 60)
    
    # 示例任务
    test_cases = [
        {
            "title": "如何提高工作效率",
            "summary": "本文介绍了10个提高工作效率的实用方法，包括时间管理、工具使用、习惯养成等方面的建议。",
            "audience": "职场人士",
            "type": "教程指南",
            "goals": ["提升点击率", "增强实用性", "优化用户体验"]
        },
        {
            "title": "Python编程入门",
            "summary": "面向初学者的Python编程教程，从基础语法到实际项目开发。",
            "audience": "编程初学者",
            "type": "技术教程",
            "goals": ["提升点击率", "降低学习门槛", "增强传播性"]
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n📝 测试案例 {i}:")
        
        result = await optimize_wechat_title(
            title=case["title"],
            content_summary=case["summary"],
            target_audience=case["audience"],
            content_type=case["type"],
            optimization_goals=case["goals"]
        )
        
        # 显示结果
        summary = result["optimization_summary"]
        print(f"\n📊 优化结果:")
        print(f"   原标题: {summary['original_title']}")
        print(f"   咨询专家: {summary['experts_consulted']} 位")
        print(f"   成功分析: {summary['successful_analyses']} 位")
        print(f"   推荐数量: {summary['recommendations_count']} 个")
        print(f"   优化信心: {summary['optimization_confidence']:.1%}")
        
        if summary['top_recommendation']:
            top = summary['top_recommendation']
            print(f"\n🏆 最佳推荐: {top['title']}")
            print(f"   评分: {top['score']}/10")
            print(f"   理由: {top['reasoning']}")
        
        print(f"\n🎯 所有推荐:")
        for j, rec in enumerate(result['final_recommendations'], 1):
            print(f"   {j}. {rec['title']} (评分: {rec['score']}/10)")
        
        if i < len(test_cases):
            print("\n" + "="*60)
            input("按回车键继续下一个测试案例...")

if __name__ == "__main__":
    asyncio.run(main())