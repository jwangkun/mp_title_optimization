#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OxyGent 原始可视化界面启动脚本
基于官方文档的 start_web_service 方法
"""

import asyncio
from oxygent import Agent, MAS, Message, Role, OxySpace

async def create_title_optimization_mas():
    """创建标题优化多智能体系统"""
    
    # 创建 OxySpace
    oxy_space = OxySpace()
    
    # 创建 MAS
    mas = MAS(oxy_space=oxy_space)
    
    # 创建用户心理专家
    psychology_expert = Agent(
        name="psychology_expert",
        role=Role(
            name="用户心理分析专家",
            description="专门分析用户心理需求和情感触发点的专家",
            instructions="""
你是一位资深的用户心理分析专家，专注于微信公众号标题的心理学优化。

当用户询问标题优化时，请：
1. 分析标题的心理吸引力机制
2. 识别情感触发词汇和心理暗示
3. 评估不同用户群体的心理反应
4. 基于心理学原理提供优化建议

重点关注：
- 好奇心驱动：使用疑问句、悬念设置
- 恐惧与焦虑：适度的紧迫感和风险提示
- 成就感与认同：成功暗示和身份认同
- 社交需求：分享动机和群体归属感

请提供具体的优化标题建议，并说明心理学原理。
"""
        )
    )
    
    # 创建数据分析专家
    data_expert = Agent(
        name="data_expert",
        role=Role(
            name="数据分析专家",
            description="基于数据和算法分析标题效果的专家",
            instructions="""
你是一位数据驱动的内容分析专家，专注于微信公众号标题的数据表现优化。

当用户询问标题优化时，请：
1. 分析标题的数据表现潜力
2. 识别热门关键词和搜索趋势
3. 预测点击率和传播效果
4. 提供基于数据洞察的优化建议

重点分析：
- 关键词热度：搜索量、竞争度、相关性
- 长度优化：最佳字符数、阅读体验
- 结构分析：标点符号、数字使用
- SEO友好性：搜索引擎优化要素

请提供数据支撑的优化建议和预期效果。
"""
        )
    )
    
    # 创建内容营销专家
    marketing_expert = Agent(
        name="marketing_expert",
        role=Role(
            name="内容营销专家",
            description="从营销角度优化标题商业价值的专家",
            instructions="""
你是一位经验丰富的内容营销专家，专注于微信公众号标题的营销价值最大化。

当用户询问标题优化时，请：
1. 评估标题的营销价值和转化潜力
2. 分析目标受众匹配度
3. 优化价值主张表达
4. 提供营销导向的标题策略

重点考虑：
- 目标受众：用户画像、需求匹配
- 价值主张：核心利益、独特卖点
- 转化路径：从标题到行动的引导
- 品牌一致性：品牌调性、信息传达

请提供营销策略和具体的标题优化建议。
"""
        )
    )
    
    # 创建语言文字专家
    language_expert = Agent(
        name="language_expert",
        role=Role(
            name="语言文字专家",
            description="优化标题语言表达和文字技巧的专家",
            instructions="""
你是一位专业的语言文字专家，专注于微信公众号标题的语言艺术优化。

当用户询问标题优化时，请：
1. 优化标题的语言表达和可读性
2. 提升文字的感染力和美感
3. 确保语法正确和表达清晰
4. 运用修辞技巧增强吸引力

重点优化：
- 语言简洁性：冗余词汇、表达效率
- 表达准确性：语义清晰、避免歧义
- 修辞技巧：比喻、对比、排比等
- 节奏韵律：语言节奏、音韵美感

请提供语言文字层面的具体优化建议。
"""
        )
    )
    
    # 创建综合协调专家
    coordinator = Agent(
        name="coordinator",
        role=Role(
            name="综合协调专家",
            description="协调各专家意见并提供最终优化方案的专家",
            instructions="""
你是标题优化系统的综合协调专家，负责整合所有专家的分析结果。

当收到其他专家的分析后，请：
1. 收集和分析所有专家的意见
2. 识别专家意见的共同点和分歧
3. 权衡不同角度的建议
4. 提供综合性的最终优化方案

工作流程：
1. 等待其他专家完成分析
2. 对比分析各专家的建议
3. 识别最有价值的优化方向
4. 综合生成3-5个最终推荐标题
5. 提供详细的优化策略说明

请确保最终推荐既有创意又实用，适合微信公众号平台。
"""
        )
    )
    
    # 添加智能体到MAS
    mas.add_agent(psychology_expert)
    mas.add_agent(data_expert)
    mas.add_agent(marketing_expert)
    mas.add_agent(language_expert)
    mas.add_agent(coordinator)
    
    return mas, oxy_space

async def main():
    """主函数 - 启动OxyGent可视化服务"""
    
    print("🚀 启动 OxyGent 原始可视化界面")
    print("微信公众号标题优化专家系统")
    print("=" * 50)
    
    try:
        # 创建MAS系统
        mas, oxy_space = await create_title_optimization_mas()
        
        # 准备初始查询
        first_query = """
请帮我优化这个微信公众号标题：如何提高工作效率

内容摘要：本文介绍了10个提高工作效率的实用方法，包括时间管理、工具使用、习惯养成等方面的建议，适合职场人士阅读。

请各位专家从自己的专业角度进行分析，最后由协调专家提供综合建议。
"""
        
        print("📋 系统信息:")
        print(f"   智能体数量: {len(mas.agents)}")
        print(f"   专家类型: 心理分析、数据分析、营销策略、语言文字、综合协调")
        print(f"   初始查询: 标题优化演示")
        print()
        print("🌐 启动Web服务...")
        print("   端口: 8080")
        print("   访问地址: http://localhost:8080")
        print()
        print("💡 使用提示:")
        print("   • 在聊天框输入标题优化请求")
        print("   • 使用 @expert_name 指定特定专家")
        print("   • 查看智能体结构图了解系统架构")
        print("   • 使用调试工具追踪分析过程")
        print("   • 在思考详情中查看专家推理过程")
        print()
        print("🎯 示例查询:")
        print("   • 请优化标题：Python编程入门")
        print("   • @psychology_expert 分析这个标题的心理吸引力")
        print("   • 帮我改进：投资理财基础知识")
        print()
        
        # 启动Web服务
        async with mas:
            await mas.start_web_service(
                first_query=first_query,
                port=8080
            )
            
    except ImportError as e:
        print(f"❌ OxyGent 导入失败: {e}")
        print()
        print("💡 解决方案:")
        print("   1. 安装 OxyGent: pip install oxygent")
        print("   2. 检查依赖冲突")
        print("   3. 使用简化版本: python simple_demo.py")
        
    except Exception as e:
        print(f"❌ 服务启动失败: {e}")
        print()
        print("🔍 可能的原因:")
        print("   • 端口8080被占用")
        print("   • 网络连接问题")
        print("   • 依赖包版本冲突")
        print()
        print("💡 建议:")
        print("   • 尝试使用其他端口")
        print("   • 检查防火墙设置")
        print("   • 查看详细错误日志")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 服务已停止")
    except Exception as e:
        print(f"\n💥 发生未预期错误: {e}")
        print("💡 请尝试使用简化版本: python simple_demo.py")