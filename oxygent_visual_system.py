#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基于 OxyGent 可视化界面的微信公众号标题优化系统
参照官方文档实现完整的可视化调试功能
"""

import asyncio
import json
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from oxygent import Agent, MAS, Message, Role, OxySpace

@dataclass
class TitleOptimizationRequest:
    """标题优化请求"""
    original_title: str
    content_summary: str = ""
    target_audience: str = "广泛用户群体"
    content_type: str = "通用内容"
    optimization_goals: List[str] = None
    user_id: str = "user"

    def __post_init__(self):
        if self.optimization_goals is None:
            self.optimization_goals = ["提升点击率", "增强传播性", "优化用户体验"]

class WeChatTitleOptimizationMAS:
    """微信公众号标题优化多智能体系统"""
    
    def __init__(self, oxy_space: Optional[OxySpace] = None):
        """初始化MAS系统"""
        self.oxy_space = oxy_space or OxySpace()
        self.mas = MAS(oxy_space=self.oxy_space)
        self.agents = {}
        self._setup_agents()
    
    def _setup_agents(self):
        """设置所有智能体"""
        
        # 1. 用户心理分析专家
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

请以JSON格式输出分析结果：
{
    "expert_name": "用户心理分析专家",
    "analysis_score": 8.5,
    "key_insights": ["洞察1", "洞察2"],
    "optimized_titles": ["优化标题1", "优化标题2", "优化标题3"],
    "reasoning": "详细分析理由",
    "psychological_triggers": ["触发点1", "触发点2"]
}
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

请以JSON格式输出分析结果：
{
    "expert_name": "数据分析专家",
    "analysis_score": 8.0,
    "predicted_ctr": 0.12,
    "keyword_analysis": {"热门词汇": ["词1", "词2"], "搜索热度": 85},
    "optimized_titles": ["数据优化标题1", "数据优化标题2", "数据优化标题3"],
    "reasoning": "基于数据分析的详细理由",
    "metrics": {"长度": 15, "数字使用": true, "SEO分数": 78}
}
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

请以JSON格式输出分析结果：
{
    "expert_name": "内容营销专家",
    "analysis_score": 8.3,
    "target_match": 0.85,
    "value_proposition": "核心价值主张分析",
    "optimized_titles": ["营销优化标题1", "营销优化标题2", "营销优化标题3"],
    "reasoning": "营销策略分析理由",
    "conversion_potential": 0.78
}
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

请以JSON格式输出分析结果：
{
    "expert_name": "语言文字专家",
    "analysis_score": 8.7,
    "language_quality": {"简洁性": 0.9, "准确性": 0.85, "感染力": 0.8},
    "rhetoric_techniques": ["使用的修辞技巧"],
    "optimized_titles": ["语言优化标题1", "语言优化标题2", "语言优化标题3"],
    "reasoning": "语言文字分析理由",
    "readability_score": 0.88
}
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

请以JSON格式输出分析结果：
{
    "expert_name": "社交媒体专家",
    "analysis_score": 8.1,
    "viral_potential": 0.75,
    "share_motivation": ["分享动机1", "分享动机2"],
    "optimized_titles": ["社交优化标题1", "社交优化标题2", "社交优化标题3"],
    "reasoning": "社交传播分析理由",
    "platform_suitability": {"微信": 0.9, "微博": 0.7, "知乎": 0.8}
}
"""
            )
        )
        
        # 6. 综合协调专家
        coordinator = Agent(
            name="coordinator",
            role=Role(
                name="综合协调专家",
                description="协调各专家意见并提供最终优化方案的专家",
                instructions="""
你是标题优化系统的综合协调专家，负责整合所有专家的分析结果，提供最终的优化方案。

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

请以JSON格式输出最终结果：
{
    "expert_name": "综合协调专家",
    "final_score": 9.2,
    "expert_consensus": {"一致意见": ["意见1", "意见2"], "分歧点": ["分歧1"]},
    "final_recommendations": [
        {
            "title": "最终推荐标题1",
            "score": 9.5,
            "reasoning": "选择理由",
            "optimization_aspects": ["优化方面1", "优化方面2"]
        }
    ],
    "optimization_strategy": "综合优化策略说明",
    "implementation_suggestions": ["实施建议1", "实施建议2"]
}
"""
            )
        )
        
        # 注册所有智能体
        self.agents = {
            "psychology_expert": psychology_expert,
            "data_expert": data_expert,
            "marketing_expert": marketing_expert,
            "language_expert": language_expert,
            "social_expert": social_expert,
            "coordinator": coordinator
        }
        
        # 添加到MAS
        for agent in self.agents.values():
            self.mas.add_agent(agent)
    
    async def process_title_optimization(self, request: TitleOptimizationRequest) -> Dict[str, Any]:
        """处理标题优化请求"""
        
        # 构建分析任务
        task_prompt = f"""
请分析以下微信公众号标题优化任务：

原标题：{request.original_title}
内容摘要：{request.content_summary}
目标受众：{request.target_audience}
内容类型：{request.content_type}
优化目标：{', '.join(request.optimization_goals)}

请从你的专业角度进行深入分析，并提供优化建议。
"""
        
        # 发送消息给所有专家（除了协调者）
        expert_results = {}
        expert_agents = [name for name in self.agents.keys() if name != "coordinator"]
        
        for expert_name in expert_agents:
            agent = self.agents[expert_name]
            try:
                response = await agent.process(Message(
                    content=task_prompt,
                    sender=request.user_id
                ))
                expert_results[expert_name] = response.content
            except Exception as e:
                expert_results[expert_name] = f"分析失败: {str(e)}"
        
        # 协调者综合分析
        coordination_prompt = f"""
基于以下专家分析结果，请提供最终的标题优化方案：

原始任务：
- 原标题：{request.original_title}
- 内容摘要：{request.content_summary}
- 目标受众：{request.target_audience}
- 优化目标：{', '.join(request.optimization_goals)}

专家分析结果：
{json.dumps(expert_results, ensure_ascii=False, indent=2)}

请进行综合分析并提供最终方案。
"""
        
        try:
            coordinator_response = await self.agents["coordinator"].process(Message(
                content=coordination_prompt,
                sender=request.user_id
            ))
            final_analysis = coordinator_response.content
        except Exception as e:
            final_analysis = f"综合分析失败: {str(e)}"
        
        return {
            "request": request,
            "expert_analyses": expert_results,
            "final_analysis": final_analysis,
            "timestamp": asyncio.get_event_loop().time()
        }

class WeChatTitleOptimizationService:
    """微信公众号标题优化服务"""
    
    def __init__(self):
        self.oxy_space = OxySpace()
        self.optimization_mas = WeChatTitleOptimizationMAS(self.oxy_space)
    
    async def start_visual_service(self, port: int = 8080, first_query: str = None):
        """启动可视化服务"""
        
        if first_query is None:
            first_query = "请帮我优化这个微信公众号标题：如何提高工作效率"
        
        print("🚀 启动微信公众号标题优化可视化系统...")
        print("=" * 60)
        
        async with self.optimization_mas.mas as mas:
            # 启动Web服务
            await mas.start_web_service(
                first_query=first_query,
                port=port
            )
    
    async def optimize_title_with_chat(self, query: str) -> str:
        """通过聊天方式优化标题"""
        
        # 解析查询中的标题
        if "优化" in query and ("标题" in query or "题目" in query):
            # 提取标题
            import re
            title_match = re.search(r'[：:][""]?([^"""]+)[""]?', query)
            if title_match:
                title = title_match.group(1).strip()
            else:
                # 简单提取最后一个冒号后的内容
                parts = query.split("：")
                if len(parts) > 1:
                    title = parts[-1].strip()
                else:
                    parts = query.split(":")
                    title = parts[-1].strip() if len(parts) > 1 else "如何提高工作效率"
            
            # 创建优化请求
            request = TitleOptimizationRequest(
                original_title=title,
                content_summary="用户通过聊天方式提交的标题优化请求",
                target_audience="广泛用户群体",
                content_type="通用内容"
            )
            
            # 处理优化
            result = await self.optimization_mas.process_title_optimization(request)
            
            # 格式化返回结果
            response = f"""
📝 原标题：{title}

🤖 专家分析完成！以下是各专家的分析结果：

"""
            
            for expert_name, analysis in result["expert_analyses"].items():
                expert_display_name = {
                    "psychology_expert": "👥 用户心理专家",
                    "data_expert": "📊 数据分析专家", 
                    "marketing_expert": "📈 内容营销专家",
                    "language_expert": "✍️ 语言文字专家",
                    "social_expert": "🌐 社交媒体专家"
                }.get(expert_name, expert_name)
                
                response += f"{expert_display_name}：\n{analysis[:200]}...\n\n"
            
            response += f"🎯 综合分析结果：\n{result['final_analysis'][:300]}..."
            
            return response
        
        else:
            return "请提供需要优化的标题，格式如：请帮我优化这个标题：如何提高工作效率"

# 便捷启动函数
async def start_wechat_title_optimization_service(
    port: int = 8080,
    first_query: str = None
):
    """启动微信公众号标题优化可视化服务"""
    
    service = WeChatTitleOptimizationService()
    await service.start_visual_service(port=port, first_query=first_query)

# 主函数
async def main():
    """主函数 - 启动可视化服务"""
    
    print("🎯 微信公众号标题优化专家系统")
    print("基于 OxyGent 可视化界面")
    print("=" * 50)
    
    # 默认查询
    default_query = """
请帮我优化这个微信公众号标题：如何提高工作效率

内容摘要：本文介绍了10个提高工作效率的实用方法，包括时间管理、工具使用、习惯养成等方面的建议。

目标受众：职场人士
"""
    
    try:
        await start_wechat_title_optimization_service(
            port=8080,
            first_query=default_query.strip()
        )
    except KeyboardInterrupt:
        print("\n👋 服务已停止")
    except Exception as e:
        print(f"❌ 服务启动失败: {e}")
        print("💡 请检查端口是否被占用或依赖是否正确安装")

if __name__ == "__main__":
    asyncio.run(main())