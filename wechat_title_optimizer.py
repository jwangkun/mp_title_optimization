#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号标题优化 Agent 系统
基于 OxyGent 框架开发的多专家协作系统
"""

import asyncio
import json
from typing import List, Dict, Any
from dataclasses import dataclass
# 尝试导入 OxyGent，如果失败则使用模拟类
try:
    from oxygent import MAS, Config, oxy, preset_tools
    OXYGENT_AVAILABLE = True
except ImportError:
    OXYGENT_AVAILABLE = False
    # 创建模拟类以保持兼容性
    class Agent:
        def __init__(self, name, role, instructions):
            self.name = name
            self.role = role
            self.instructions = instructions
        
        async def process(self, message):
            class MockResponse:
                def __init__(self, content):
                    self.content = content
            return MockResponse(f"模拟响应来自 {self.name}")
    
    class MultiAgentSystem:
        def __init__(self, agents):
            self.agents = agents
    
    class Message:
        def __init__(self, content):
            self.content = content
from openai_client import llm_client
from config import DEFAULT_PROVIDER

@dataclass
class TitleAnalysis:
    """标题分析结果"""
    original_title: str
    optimized_title: str
    reasoning: str
    score: float
    expert_type: str

class WeChatTitleOptimizer:
    """微信公众号标题优化系统"""
    
    def __init__(self):
        self.experts = self._create_experts()
        self.system = MultiAgentSystem(agents=self.experts)
    
    def _create_experts(self) -> List[Agent]:
        """创建8个专家Agent"""
        experts = []
        
        # 1. 用户心理专家
        psychology_expert = Agent(
            name="用户心理专家",
            role="分析用户心理需求和情感触发点",
            instructions="""
            你是一位资深的用户心理分析专家。你的任务是：
            1. 分析标题的心理吸引力
            2. 识别情感触发词汇
            3. 评估标题对不同用户群体的心理影响
            4. 提供基于心理学原理的优化建议
            
            重点关注：
            - 好奇心驱动
            - 恐惧与焦虑
            - 成就感与认同感
            - 社交需求
            """
        )
        
        # 2. 数据分析专家
        data_expert = Agent(
            name="数据分析专家", 
            role="基于数据和趋势分析标题效果",
            instructions="""
            你是一位数据驱动的内容分析专家。你的任务是：
            1. 分析标题的数据表现潜力
            2. 识别热门关键词和趋势
            3. 评估标题的搜索友好性
            4. 提供基于数据洞察的优化建议
            
            重点关注：
            - 关键词热度
            - 搜索趋势
            - 点击率预测
            - 传播潜力
            """
        )
        
        # 3. 内容营销专家
        marketing_expert = Agent(
            name="内容营销专家",
            role="从营销角度优化标题的商业价值",
            instructions="""
            你是一位经验丰富的内容营销专家。你的任务是：
            1. 评估标题的营销价值
            2. 分析目标受众匹配度
            3. 优化标题的转化潜力
            4. 提供营销导向的标题建议
            
            重点关注：
            - 目标受众定位
            - 价值主张表达
            - 行动召唤
            - 品牌一致性
            """
        )
        
        # 4. 语言文字专家
        language_expert = Agent(
            name="语言文字专家",
            role="优化标题的语言表达和文字技巧",
            instructions="""
            你是一位专业的语言文字专家。你的任务是：
            1. 优化标题的语言表达
            2. 提升文字的感染力和可读性
            3. 确保语法正确和表达清晰
            4. 运用修辞技巧增强吸引力
            
            重点关注：
            - 语言简洁性
            - 表达准确性
            - 修辞技巧运用
            - 节奏感和韵律
            """
        )
        
        # 5. 社交媒体专家
        social_expert = Agent(
            name="社交媒体专家",
            role="优化标题在社交平台的传播效果",
            instructions="""
            你是一位社交媒体传播专家。你的任务是：
            1. 分析标题的社交传播潜力
            2. 优化标题的分享友好性
            3. 评估病毒式传播可能性
            4. 提供社交媒体优化建议
            
            重点关注：
            - 分享动机
            - 话题性
            - 争议度控制
            - 平台适配性
            """
        )
        
        # 6. 行业趋势专家
        trend_expert = Agent(
            name="行业趋势专家",
            role="结合行业趋势和热点优化标题",
            instructions="""
            你是一位行业趋势分析专家。你的任务是：
            1. 识别当前行业热点和趋势
            2. 将趋势元素融入标题优化
            3. 预测标题的时效性和持续性
            4. 提供趋势导向的优化建议
            
            重点关注：
            - 热点话题结合
            - 趋势词汇运用
            - 时效性把握
            - 前瞻性思考
            """
        )
        
        # 7. 用户体验专家
        ux_expert = Agent(
            name="用户体验专家",
            role="从用户体验角度优化标题",
            instructions="""
            你是一位用户体验设计专家。你的任务是：
            1. 分析标题的用户体验友好性
            2. 优化标题的可理解性和易读性
            3. 确保标题与内容的匹配度
            4. 提供用户体验导向的优化建议
            
            重点关注：
            - 认知负荷
            - 期望管理
            - 信息层次
            - 用户旅程
            """
        )
        
        # 8. 创意策略专家
        creative_expert = Agent(
            name="创意策略专家",
            role="提供创新性和差异化的标题策略",
            instructions="""
            你是一位创意策略专家。你的任务是：
            1. 提供创新性的标题创意
            2. 打造差异化的表达方式
            3. 突破常规思维模式
            4. 平衡创意与实用性
            
            重点关注：
            - 创意独特性
            - 记忆点打造
            - 差异化定位
            - 创新表达方式
            """
        )
        
        experts = [
            psychology_expert, data_expert, marketing_expert, language_expert,
            social_expert, trend_expert, ux_expert, creative_expert
        ]
        
        return experts
    
    async def optimize_title(self, original_title: str, content_summary: str = "") -> Dict[str, Any]:
        """优化标题的主要方法"""
        
        # 构建分析提示
        analysis_prompt = f"""
        请分析以下微信公众号文章标题：
        
        原标题：{original_title}
        内容摘要：{content_summary}
        
        请从你的专业角度进行深入分析，并提供优化建议。
        
        分析要求：
        1. 详细说明当前标题的优缺点
        2. 提供3-5个优化后的标题选项
        3. 为每个优化标题提供详细的论证
        4. 给出1-10分的评分和理由
        5. 说明你的优化策略和思路
        
        请确保你的建议符合微信公众号的特点和广泛用户群体的需求。
        """
        
        # 收集所有专家的分析结果
        expert_analyses = []
        
        for expert in self.experts:
            try:
                response = await expert.process(Message(content=analysis_prompt))
                expert_analyses.append({
                    "expert": expert.name,
                    "analysis": response.content,
                    "role": expert.role
                })
            except Exception as e:
                print(f"专家 {expert.name} 分析失败: {e}")
        
        # 综合分析结果
        synthesis_result = await self._synthesize_analyses(original_title, expert_analyses)
        
        return {
            "original_title": original_title,
            "expert_analyses": expert_analyses,
            "synthesis": synthesis_result,
            "final_recommendations": synthesis_result.get("recommendations", [])
        }
    
    async def _synthesize_analyses(self, original_title: str, analyses: List[Dict]) -> Dict[str, Any]:
        """综合所有专家的分析结果"""
        
        # 创建综合分析专家
        synthesizer = Agent(
            name="综合分析专家",
            role="综合所有专家意见，提供最终优化方案",
            instructions="""
            你是一位综合分析专家，需要整合所有专家的意见，提供最终的标题优化方案。
            
            任务：
            1. 综合分析所有专家的意见和建议
            2. 识别共同点和分歧点
            3. 权衡不同角度的建议
            4. 提供3-5个最终的优化标题
            5. 为每个推荐标题提供综合评分和理由
            
            输出格式：
            - 专家意见总结
            - 关键洞察提取
            - 最终推荐标题（按优先级排序）
            - 每个标题的综合评分和选择理由
            """
        )
        
        synthesis_prompt = f"""
        原标题：{original_title}
        
        以下是8位专家的分析结果：
        
        {json.dumps(analyses, ensure_ascii=False, indent=2)}
        
        请综合所有专家的意见，提供最终的优化方案。
        """
        
        try:
            response = await synthesizer.process(Message(content=synthesis_prompt))
            return {
                "synthesis_analysis": response.content,
                "recommendations": self._extract_recommendations(response.content)
            }
        except Exception as e:
            return {
                "synthesis_analysis": f"综合分析失败: {e}",
                "recommendations": []
            }
    
    def _extract_recommendations(self, synthesis_content: str) -> List[Dict[str, Any]]:
        """从综合分析中提取推荐标题"""
        # 这里可以添加更复杂的解析逻辑
        # 暂时返回基本结构
        return [
            {
                "title": "待解析的优化标题",
                "score": 0.0,
                "reasoning": "待解析的推理过程"
            }
        ]

# 使用示例
async def main():
    """主函数示例"""
    optimizer = WeChatTitleOptimizer()
    
    # 示例标题优化
    test_title = "如何提高工作效率"
    content_summary = "本文介绍了10个提高工作效率的实用方法，包括时间管理、工具使用、习惯养成等方面的建议。"
    
    print("🚀 开始分析标题...")
    result = await optimizer.optimize_title(test_title, content_summary)
    
    print(f"\n📝 原标题：{result['original_title']}")
    print("\n👥 专家分析结果：")
    
    for analysis in result['expert_analyses']:
        print(f"\n🔍 {analysis['expert']} ({analysis['role']}):")
        print(f"   {analysis['analysis'][:200]}...")
    
    print(f"\n🎯 综合分析：")
    print(result['synthesis']['synthesis_analysis'])

if __name__ == "__main__":
    asyncio.run(main())