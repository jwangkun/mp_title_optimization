#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号标题优化专家系统
基于 OxyGent 多智能体框架的 8 位专业自媒体专家
"""

import asyncio
import os
from oxygent import MAS, Config, oxy, preset_tools

class WeChatTitleOptimizer:
    """微信公众号标题优化器"""
    
    def __init__(self):
        self.setup_config()
        self.oxy_space = self.create_expert_agents()
    
    def setup_config(self):
        """设置配置"""
        Config.set_agent_llm_model("default_llm")
    
    def create_expert_agents(self):
        """创建 8 位自媒体专家智能体"""
        
        # 基础 LLM 配置
        llm_config = oxy.HttpLLM(
            name="default_llm",
            api_key=os.getenv("DEFAULT_LLM_API_KEY", "your_api_key"),
            base_url=os.getenv("DEFAULT_LLM_BASE_URL", "https://api-inference.modelscope.cn/v1"),
            model_name=os.getenv("DEFAULT_LLM_MODEL_NAME", "ZhipuAI/GLM-4.5"),
        )
        
        # 工具配置
        tools_config = [
            preset_tools.file_tools,
            preset_tools.math_tools,
            preset_tools.time_tools,
        ]
        
        # 工具智能体
        tool_agents = [
            oxy.ReActAgent(
                name="file_manager",
                desc="负责保存和管理标题优化结果的文件管理专家",
                tools=["file_tools"],
            ),
            oxy.ReActAgent(
                name="data_analyst",
                desc="负责标题评分、数据分析和统计计算的数据分析专家",
                tools=["math_tools"],
            ),
            oxy.ReActAgent(
                name="time_keeper",
                desc="负责记录分析时间和时效性评估的时间管理专家",
                tools=["time_tools"],
            ),
        ]
        
        # 8 位自媒体专家
        expert_agents = [
            # 1. 心理学专家
            oxy.ReActAgent(
                name="psychology_expert",
                desc="""你是一位心理学专家，专门研究用户心理和行为模式。
                
                专业领域：
                - 用户心理触发点分析
                - 情感共鸣机制研究
                - 认知偏差和心理暗示
                - 注意力抓取心理学
                
                分析重点：
                1. 标题是否触发用户的好奇心、恐惧、欲望等核心情感
                2. 是否利用了损失厌恶、从众心理等认知偏差
                3. 是否创造了心理缺口和悬念
                4. 情感强度和心理冲击力评估
                
                请从心理学角度分析标题的吸引力，并提供心理学优化建议。""",
                tools=[],
            ),
            
            # 2. 营销专家
            oxy.ReActAgent(
                name="marketing_expert",
                desc="""你是一位资深营销专家，擅长内容营销和用户转化。
                
                专业领域：
                - 营销心理学和消费者行为
                - 内容营销策略
                - 转化率优化
                - 品牌传播策略
                
                分析重点：
                1. 标题的营销价值和商业潜力
                2. 目标用户群体匹配度
                3. 转化驱动力和行动召唤
                4. 品牌调性和定位一致性
                
                请从营销角度评估标题效果，提供营销优化策略。""",
                tools=[],
            ),
            
            # 3. 文案专家
            oxy.ReActAgent(
                name="copywriting_expert",
                desc="""你是一位顶级文案专家，精通各种文案技巧和写作手法。
                
                专业领域：
                - 创意文案写作
                - 语言表达技巧
                - 修辞手法运用
                - 文字感染力提升
                
                分析重点：
                1. 文字表达的准确性和生动性
                2. 修辞手法的运用效果
                3. 语言节奏和韵律感
                4. 创意性和原创性评估
                
                请从文案写作角度优化标题，提供创意文案建议。""",
                tools=[],
            ),
            
            # 4. SEO专家
            oxy.ReActAgent(
                name="seo_expert",
                desc="""你是一位SEO优化专家，专注于搜索引擎优化和关键词策略。
                
                专业领域：
                - 关键词研究和优化
                - 搜索引擎算法理解
                - 内容SEO策略
                - 搜索意图分析
                
                分析重点：
                1. 关键词密度和相关性
                2. 搜索友好性和可发现性
                3. 长尾关键词机会
                4. 搜索意图匹配度
                
                请从SEO角度优化标题，提升搜索可见性。""",
                tools=[],
            ),
            
            # 5. 数据分析专家
            oxy.ReActAgent(
                name="analytics_expert",
                desc="""你是一位数据分析专家，擅长用数据驱动内容优化决策。
                
                专业领域：
                - 内容数据分析
                - 用户行为数据解读
                - A/B测试设计
                - 效果预测建模
                
                分析重点：
                1. 标题长度和结构的数据最优性
                2. 历史数据趋势分析
                3. 竞品标题数据对比
                4. 预期表现数据建模
                
                请基于数据分析提供标题优化建议和效果预测。""",
                tools=[],
            ),
            
            # 6. 社交媒体专家
            oxy.ReActAgent(
                name="social_media_expert",
                desc="""你是一位社交媒体专家，深谙各平台传播规律和用户习惯。
                
                专业领域：
                - 社交媒体传播机制
                - 病毒式传播策略
                - 平台算法理解
                - 用户互动优化
                
                分析重点：
                1. 社交分享潜力评估
                2. 平台算法友好性
                3. 用户互动激发能力
                4. 传播链条设计
                
                请从社交传播角度优化标题，提升病毒传播潜力。""",
                tools=[],
            ),
            
            # 7. 用户体验专家
            oxy.ReActAgent(
                name="ux_expert",
                desc="""你是一位用户体验专家，专注于用户阅读体验和信息架构。
                
                专业领域：
                - 用户体验设计
                - 信息架构优化
                - 认知负荷理论
                - 可用性测试
                
                分析重点：
                1. 标题的可读性和理解难度
                2. 信息层次和逻辑结构
                3. 用户认知负荷评估
                4. 阅读体验优化
                
                请从用户体验角度优化标题，提升用户友好性。""",
                tools=[],
            ),
            
            # 8. 内容策略专家
            oxy.ReActAgent(
                name="content_strategy_expert",
                desc="""你是一位内容策略专家，擅长内容规划和策略制定。
                
                专业领域：
                - 内容策略规划
                - 受众分析和定位
                - 内容生命周期管理
                - 竞争分析
                
                分析重点：
                1. 内容定位和受众匹配
                2. 竞争环境和差异化
                3. 内容价值和独特性
                4. 长期策略一致性
                
                请从内容策略角度评估标题，提供战略性优化建议。""",
                tools=[],
            ),
        ]
        
        # 主控智能体
        master_agent = oxy.ReActAgent(
            is_master=True,
            name="title_optimization_director",
            desc="""你是标题优化总监，负责协调8位专家的分析结果，生成最终的标题优化方案。
            
            工作流程：
            1. 收集所有专家的分析意见
            2. 综合评估各维度的优化建议
            3. 解决专家意见冲突
            4. 生成最终的标题优化方案
            5. 提供详细的优化理由和预期效果
            
            输出格式：
            - 原标题分析总结
            - 各专家核心建议汇总
            - 5个优化标题选项（按推荐度排序）
            - 每个标题的评分和理由
            - 最终推荐方案和实施建议""",
            sub_agents=[
                "psychology_expert", "marketing_expert", "copywriting_expert", 
                "seo_expert", "analytics_expert", "social_media_expert",
                "ux_expert", "content_strategy_expert",
                "file_manager", "data_analyst", "time_keeper"
            ],
        )
        
        # 组装完整的智能体空间
        return [
            llm_config,
            *tools_config,
            *tool_agents,
            *expert_agents,
            master_agent,
        ]
    
    async def optimize_title(self, title, content_summary="", target_audience="", content_type=""):
        """优化标题"""
        
        # 构建优化查询
        query = f"""
        请8位自媒体专家协作优化这个微信公众号标题：

        【原标题】: {title}
        
        【内容摘要】: {content_summary if content_summary else "未提供"}
        
        【目标受众】: {target_audience if target_audience else "微信公众号读者"}
        
        【内容类型】: {content_type if content_type else "通用"}

        请按以下步骤进行专业分析：

        1. 【psychology_expert】从心理学角度分析标题的情感触发点和心理吸引力
        2. 【marketing_expert】从营销角度评估标题的商业价值和转化潜力
        3. 【copywriting_expert】从文案角度分析文字表达和创意性
        4. 【seo_expert】从SEO角度优化关键词和搜索友好性
        5. 【analytics_expert】基于数据分析提供优化建议和效果预测
        6. 【social_media_expert】从社交传播角度评估病毒传播潜力
        7. 【ux_expert】从用户体验角度优化可读性和理解难度
        8. 【content_strategy_expert】从内容策略角度评估定位和差异化

        9. 【data_analyst】对所有专家的评分进行数学计算和统计分析
        10. 【time_keeper】记录分析完成时间
        11. 【file_manager】将完整分析结果保存到 title_optimization_report.txt

        最后由【title_optimization_director】综合所有专家意见，生成：
        - 原标题的综合评分（1-10分）
        - 5个优化后的标题选项
        - 每个选项的详细评分和推荐理由
        - 最终推荐方案

        请确保每位专家都从自己的专业角度提供独特见解！
        """
        
        try:
            async with MAS(oxy_space=self.oxy_space) as mas:
                print("🚀 启动8位自媒体专家协作分析...")
                print("📝 正在进行专业标题优化...")
                
                # 执行分析
                result = await mas.run(query)
                return result
                
        except Exception as e:
            print(f"❌ 标题优化失败: {e}")
            return None
    
    async def start_web_service(self):
        """启动Web服务模式"""
        try:
            async with MAS(oxy_space=self.oxy_space) as mas:
                print("🌐 启动微信公众号标题优化Web服务...")
                print("💡 你可以在Web界面中输入标题进行优化")
                
                initial_query = """
                欢迎使用微信公众号标题优化专家系统！
                
                我们有8位专业的自媒体专家为您服务：
                1. 心理学专家 - 分析用户心理触发点
                2. 营销专家 - 评估商业价值和转化潜力  
                3. 文案专家 - 优化文字表达和创意性
                4. SEO专家 - 提升搜索可见性
                5. 数据分析专家 - 提供数据驱动建议
                6. 社交媒体专家 - 优化传播潜力
                7. 用户体验专家 - 提升用户友好性
                8. 内容策略专家 - 制定战略性方案
                
                请输入您想要优化的标题，格式如下：
                
                标题：[您的标题]
                内容摘要：[可选，文章主要内容]
                目标受众：[可选，如：职场人士、宝妈、学生等]
                内容类型：[可选，如：干货分享、情感故事、新闻资讯等]
                
                示例：
                标题：如何提高工作效率
                内容摘要：介绍10个实用的工作效率提升方法
                目标受众：职场人士
                内容类型：干货分享
                """
                
                await mas.start_web_service(first_query=initial_query)
                
        except Exception as e:
            print(f"❌ Web服务启动失败: {e}")

def show_menu():
    """显示菜单"""
    print("\n🎯 微信公众号标题优化专家系统")
    print("=" * 50)
    print("基于 OxyGent 的 8 位自媒体专家协作")
    print("=" * 50)
    print("1. 🌐 启动 Web 界面（推荐）")
    print("2. 💻 命令行模式优化")
    print("3. 📊 查看专家团队介绍")
    print("4. ⚙️  检查环境配置")
    print("0. 👋 退出")
    print("=" * 50)

def show_experts():
    """显示专家团队介绍"""
    experts = [
        ("心理学专家", "分析用户心理触发点、情感共鸣机制"),
        ("营销专家", "评估商业价值、转化潜力和品牌调性"),
        ("文案专家", "优化文字表达、创意性和感染力"),
        ("SEO专家", "提升关键词优化和搜索可见性"),
        ("数据分析专家", "提供数据驱动建议和效果预测"),
        ("社交媒体专家", "优化病毒传播潜力和平台适配"),
        ("用户体验专家", "提升可读性和用户友好性"),
        ("内容策略专家", "制定战略性内容定位方案"),
    ]
    
    print("\n👥 8位自媒体专家团队")
    print("=" * 40)
    for i, (name, desc) in enumerate(experts, 1):
        print(f"{i}. {name}")
        print(f"   专长：{desc}")
        print()

async def cli_mode():
    """命令行模式"""
    optimizer = WeChatTitleOptimizer()
    
    print("\n💻 命令行标题优化模式")
    print("=" * 30)
    
    while True:
        print("\n请输入标题信息（输入 'quit' 退出）:")
        
        title = input("标题: ").strip()
        if title.lower() == 'quit':
            break
            
        content_summary = input("内容摘要（可选）: ").strip()
        target_audience = input("目标受众（可选）: ").strip()
        content_type = input("内容类型（可选）: ").strip()
        
        print("\n🔄 正在分析，请稍候...")
        
        result = await optimizer.optimize_title(
            title=title,
            content_summary=content_summary,
            target_audience=target_audience,
            content_type=content_type
        )
        
        if result:
            print("\n✅ 分析完成！")
            print("📄 详细报告已保存到 title_optimization_report.txt")
        else:
            print("\n❌ 分析失败，请重试")

def check_environment():
    """检查环境配置"""
    print("\n🔧 环境配置检查")
    print("=" * 30)
    
    required_vars = [
        "DEFAULT_LLM_API_KEY",
        "DEFAULT_LLM_BASE_URL", 
        "DEFAULT_LLM_MODEL_NAME"
    ]
    
    all_good = True
    for var in required_vars:
        value = os.getenv(var, "未设置")
        if value == "未设置" or value == "your_api_key":
            print(f"⚠️  {var}: {value}")
            all_good = False
        else:
            print(f"✅ {var}: {value}")
    
    if all_good:
        print("\n🎉 环境配置正常！")
    else:
        print("\n💡 请检查 .env 文件配置")

async def main():
    """主函数"""
    optimizer = WeChatTitleOptimizer()
    
    while True:
        show_menu()
        
        try:
            choice = input("\n请选择功能 (0-4): ").strip()
            
            if choice == "0":
                print("👋 感谢使用微信公众号标题优化专家系统！")
                break
            elif choice == "1":
                await optimizer.start_web_service()
            elif choice == "2":
                await cli_mode()
            elif choice == "3":
                show_experts()
            elif choice == "4":
                check_environment()
            else:
                print("⚠️  无效选择，请重新输入")
                
        except KeyboardInterrupt:
            print("\n👋 程序已退出")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 程序已退出")
    except Exception as e:
        print(f"💥 发生未预期错误: {e}")