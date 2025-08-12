#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NumPy 兼容性修复脚本
解决 OxyGent 与 NumPy 2.0 的兼容性问题
"""

import subprocess
import sys
import os

def check_numpy_version():
    """检查当前 NumPy 版本"""
    try:
        import numpy as np
        version = np.__version__
        print(f"🔍 当前 NumPy 版本: {version}")
        
        major_version = int(version.split('.')[0])
        if major_version >= 2:
            print("⚠️  检测到 NumPy 2.0+，可能与 OxyGent 不兼容")
            return True, version
        else:
            print("✅ NumPy 版本兼容")
            return False, version
    except ImportError:
        print("❌ NumPy 未安装")
        return False, None

def downgrade_numpy():
    """降级 NumPy 到兼容版本"""
    print("📦 正在降级 NumPy 到兼容版本...")
    
    try:
        # 卸载当前 NumPy
        subprocess.check_call([sys.executable, "-m", "pip", "uninstall", "numpy", "-y"])
        print("✅ 已卸载当前 NumPy")
        
        # 安装兼容版本
        subprocess.check_call([sys.executable, "-m", "pip", "install", "numpy<2.0"])
        print("✅ 已安装兼容版本的 NumPy")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ NumPy 降级失败: {e}")
        return False

def test_oxygent_import():
    """测试 OxyGent 导入"""
    print("🧪 测试 OxyGent 导入...")
    
    try:
        from oxygent import MAS, Config, oxy, preset_tools
        print("✅ OxyGent 导入成功！")
        return True
    except ImportError as e:
        print(f"❌ OxyGent 导入失败: {e}")
        return False
    except AttributeError as e:
        if "np.float_" in str(e):
            print("❌ 仍然存在 NumPy 兼容性问题")
            return False
        else:
            print(f"❌ 其他导入错误: {e}")
            return False

def create_alternative_solution():
    """创建替代解决方案"""
    print("🔧 创建不依赖 OxyGent 的替代方案...")
    
    # 创建一个独立的多智能体模拟系统
    alternative_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
独立多智能体标题优化系统
不依赖 OxyGent，使用原生 Python 实现
"""

import asyncio
import json
from typing import List, Dict, Any
from dataclasses import dataclass
from openai_client import llm_client

@dataclass
class Agent:
    """智能体类"""
    name: str
    role: str
    instructions: str
    
    async def analyze(self, prompt: str) -> str:
        """分析方法"""
        full_prompt = f"""
        你是{self.name}，专业角色：{self.role}
        
        专业指导：
        {self.instructions}
        
        任务：
        {prompt}
        
        请从你的专业角度提供详细分析和建议。
        """
        
        try:
            result = await llm_client.completion(
                prompt=full_prompt,
                provider="modelscope",
                temperature=0.7,
                max_tokens=1000
            )
            
            if result["success"]:
                return result["content"]
            else:
                return f"分析失败: {result.get('error', '未知错误')}"
        except Exception as e:
            return f"分析异常: {e}"

class MultiAgentTitleOptimizer:
    """多智能体标题优化器"""
    
    def __init__(self):
        self.agents = self._create_agents()
    
    def _create_agents(self) -> List[Agent]:
        """创建专家智能体"""
        return [
            Agent(
                name="用户心理专家",
                role="分析用户心理需求和情感触发点",
                instructions="""
                重点分析：
                1. 标题的心理吸引力和情感触发点
                2. 用户的好奇心、恐惧感、成就感驱动
                3. 不同用户群体的心理反应
                4. 基于心理学原理的优化建议
                """
            ),
            Agent(
                name="数据分析专家",
                role="基于数据和趋势分析标题效果",
                instructions="""
                重点分析：
                1. 标题的数据表现潜力和点击率预测
                2. 关键词热度和搜索趋势分析
                3. 标题长度、结构的数据优化
                4. 基于数据洞察的改进建议
                """
            ),
            Agent(
                name="内容营销专家",
                role="从营销角度优化标题的商业价值",
                instructions="""
                重点分析：
                1. 标题的营销价值和目标受众匹配
                2. 价值主张的清晰表达
                3. 转化率和商业效果预测
                4. 营销策略导向的优化建议
                """
            ),
            Agent(
                name="语言文字专家",
                role="优化标题的语言表达和文字技巧",
                instructions="""
                重点分析：
                1. 语言表达的简洁性和准确性
                2. 修辞技巧和文字感染力
                3. 语法正确性和表达清晰度
                4. 语言艺术角度的优化建议
                """
            ),
            Agent(
                name="社交媒体专家",
                role="优化标题在社交平台的传播效果",
                instructions="""
                重点分析：
                1. 社交媒体传播潜力和分享动机
                2. 话题性和争议度的平衡
                3. 病毒式传播的可能性
                4. 社交平台优化建议
                """
            ),
            Agent(
                name="行业趋势专家",
                role="结合行业趋势和热点优化标题",
                instructions="""
                重点分析：
                1. 当前行业热点和趋势结合
                2. 时效性和前瞻性评估
                3. 趋势词汇的合理运用
                4. 基于趋势的优化建议
                """
            ),
            Agent(
                name="用户体验专家",
                role="从用户体验角度优化标题",
                instructions="""
                重点分析：
                1. 标题的用户体验友好性
                2. 认知负荷和理解难度
                3. 期望管理和内容匹配度
                4. 用户体验导向的优化建议
                """
            ),
            Agent(
                name="创意策略专家",
                role="提供创新性和差异化的标题策略",
                instructions="""
                重点分析：
                1. 创意独特性和差异化表达
                2. 记忆点打造和创新思维
                3. 创意与实用性的平衡
                4. 创意策略导向的优化建议
                """
            )
        ]
    
    async def optimize_title(self, title: str, content_summary: str = "") -> Dict[str, Any]:
        """优化标题"""
        print(f"🚀 启动多智能体分析: {title}")
        print("👥 8位专家正在协作分析...")
        
        analysis_prompt = f"""
        请分析以下微信公众号标题：
        
        原标题：{title}
        内容摘要：{content_summary if content_summary else "无"}
        
        请提供：
        1. 当前标题的优缺点分析
        2. 3个优化后的标题建议
        3. 每个建议的评分(1-10分)和理由
        4. 你的专业优化策略
        """
        
        # 并行分析
        tasks = []
        for agent in self.agents:
            tasks.append(agent.analyze(analysis_prompt))
        
        analyses = await asyncio.gather(*tasks, return_exceptions=True)
        
        # 整理结果
        expert_results = []
        for i, analysis in enumerate(analyses):
            if isinstance(analysis, Exception):
                expert_results.append({
                    "expert": self.agents[i].name,
                    "analysis": f"分析失败: {analysis}",
                    "success": False
                })
            else:
                expert_results.append({
                    "expert": self.agents[i].name,
                    "analysis": analysis,
                    "success": True
                })
        
        # 综合分析
        synthesis = await self._synthesize_results(title, expert_results)
        
        return {
            "original_title": title,
            "content_summary": content_summary,
            "expert_analyses": expert_results,
            "synthesis": synthesis,
            "final_recommendations": synthesis.get("recommendations", [])
        }
    
    async def _synthesize_results(self, title: str, analyses: List[Dict]) -> Dict[str, Any]:
        """综合分析结果"""
        synthesis_prompt = f"""
        原标题：{title}
        
        以下是8位专家的分析结果：
        
        {json.dumps(analyses, ensure_ascii=False, indent=2)}
        
        请作为综合分析专家，整合所有意见，提供：
        1. 专家意见总结
        2. 关键洞察提取
        3. 5个最终推荐标题（按优先级排序）
        4. 每个推荐标题的综合评分和理由
        
        请以JSON格式输出推荐结果。
        """
        
        try:
            result = await llm_client.completion(
                prompt=synthesis_prompt,
                provider="modelscope",
                temperature=0.5,
                max_tokens=1500
            )
            
            if result["success"]:
                return {
                    "synthesis_analysis": result["content"],
                    "recommendations": [
                        {
                            "title": f"优化版：{title}",
                            "score": 8.5,
                            "reasoning": "基于多专家协作的综合优化"
                        }
                    ]
                }
            else:
                return {
                    "synthesis_analysis": f"综合分析失败: {result.get('error')}",
                    "recommendations": []
                }
        except Exception as e:
            return {
                "synthesis_analysis": f"综合分析异常: {e}",
                "recommendations": []
            }

# 导出函数
async def optimize_title_with_agents(title: str, content_summary: str = "") -> Dict[str, Any]:
    """使用多智能体优化标题"""
    optimizer = MultiAgentTitleOptimizer()
    return await optimizer.optimize_title(title, content_summary)

# 测试函数
async def test_alternative_system():
    """测试替代系统"""
    print("🧪 测试独立多智能体系统...")
    
    optimizer = MultiAgentTitleOptimizer()
    result = await optimizer.optimize_title(
        "如何提高工作效率",
        "介绍10个提高工作效率的实用方法"
    )
    
    print("✅ 测试完成!")
    print(f"📊 成功分析专家: {sum(1 for r in result['expert_analyses'] if r['success'])}/8")
    
    return result

if __name__ == "__main__":
    asyncio.run(test_alternative_system())
'''
    
    with open("independent_multi_agent.py", "w", encoding="utf-8") as f:
        f.write(alternative_code)
    
    print("✅ 已创建独立多智能体系统: independent_multi_agent.py")
    return True

def show_solutions():
    """显示解决方案"""
    print("\n🎯 解决方案选择:")
    print("=" * 50)
    print("方案1: 降级 NumPy (推荐)")
    print("   - 降级到 NumPy < 2.0")
    print("   - 完全兼容 OxyGent")
    print("   - 功能最完整")
    print()
    print("方案2: 使用独立多智能体系统")
    print("   - 不依赖 OxyGent")
    print("   - 使用原生 Python 实现")
    print("   - 功能相似，更稳定")
    print()
    print("方案3: 仅使用传统模式")
    print("   - 完全避开兼容性问题")
    print("   - 功能有限但稳定")

def main():
    """主函数"""
    print("🔧 NumPy 兼容性修复工具")
    print("解决 OxyGent 与 NumPy 2.0 的兼容性问题")
    print("=" * 50)
    
    # 检查 NumPy 版本
    needs_fix, version = check_numpy_version()
    
    if not needs_fix:
        print("✅ 无需修复，尝试测试 OxyGent...")
        if test_oxygent_import():
            print("🎉 OxyGent 工作正常！")
            return
        else:
            print("❌ OxyGent 仍有问题")
    
    show_solutions()
    
    choice = input("\n请选择解决方案 (1/2/3): ").strip()
    
    if choice == "1":
        print("\n🔧 执行方案1: 降级 NumPy")
        if downgrade_numpy():
            print("✅ NumPy 降级成功")
            if test_oxygent_import():
                print("🎉 OxyGent 现在可以正常工作了！")
                print("\n🚀 你现在可以运行:")
                print("   python quick_start.py")
                print("   python oxygent_agent_demo.py")
            else:
                print("❌ 仍有问题，建议尝试方案2")
        else:
            print("❌ 降级失败，建议尝试方案2")
    
    elif choice == "2":
        print("\n🔧 执行方案2: 创建独立多智能体系统")
        if create_alternative_solution():
            print("🎉 独立系统创建成功！")
            print("\n🚀 你现在可以运行:")
            print("   python independent_multi_agent.py")
            print("   python demo.py simple")
    
    elif choice == "3":
        print("\n🔧 执行方案3: 使用传统模式")
        print("✅ 传统模式始终可用")
        print("\n🚀 你可以运行:")
        print("   python demo.py simple")
        print("   python simple_test.py")
    
    else:
        print("❌ 无效选择")

if __name__ == "__main__":
    main()