#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OxyGent 可视化演示脚本
展示完整的可视化调试功能
"""

import asyncio
import sys
from typing import Optional

def check_oxygent_availability():
    """检查 OxyGent 可用性"""
    try:
        from oxygent import Agent, MAS, Message, Role, OxySpace
        return True
    except ImportError as e:
        print(f"❌ OxyGent 导入失败: {e}")
        return False

def display_visual_info():
    """显示可视化界面信息"""
    print("🎨 OxyGent 可视化界面功能")
    print("=" * 50)
    print("✨ 主要特性:")
    print("   • 实时多智能体协作可视化")
    print("   • 智能体通信过程展示")
    print("   • 思考过程详细追踪")
    print("   • 调试工具和性能分析")
    print("   • 交互式聊天界面")
    print()
    print("🔧 调试功能:")
    print("   • 单步调试 (Step Forward/Backward)")
    print("   • 自动播放 (Autoplay)")
    print("   • 执行日志追踪")
    print("   • 性能和成本分析")
    print()
    print("🌐 Web界面:")
    print("   • 智能体结构图")
    print("   • 实时对话展示")
    print("   • 思考过程可视化")
    print("   • 文件管理工具")
    print("=" * 50)

async def start_visual_demo(port: int = 8080):
    """启动可视化演示"""
    
    if not check_oxygent_availability():
        print("💡 建议:")
        print("   1. 检查 OxyGent 安装: pip install oxygent")
        print("   2. 解决依赖冲突问题")
        print("   3. 使用简化版本: python simple_demo.py")
        return False
    
    try:
        from oxygent_visual_system import start_wechat_title_optimization_service
        
        print(f"🚀 启动可视化服务...")
        print(f"📡 端口: {port}")
        print(f"🌐 访问地址: http://localhost:{port}")
        print()
        print("⏳ 正在启动服务，请稍候...")
        print("💡 启动后会自动打开浏览器")
        print()
        
        # 准备演示查询
        demo_queries = [
            "请帮我优化这个标题：如何提高工作效率",
            "优化标题：Python编程入门教程",
            "帮我改进：投资理财的基本知识",
            "标题优化：健康生活方式指南"
        ]
        
        print("📝 预设演示查询:")
        for i, query in enumerate(demo_queries, 1):
            print(f"   {i}. {query}")
        
        print("\n" + "=" * 50)
        print("🎯 可视化界面使用指南:")
        print("=" * 50)
        print("1. 📊 结构视图 - 查看智能体组织结构")
        print("2. 💬 对话视图 - 实时查看智能体对话")
        print("3. 🧠 思考详情 - 深入了解LLM思考过程")
        print("4. 🔧 调试工具 - 单步调试和回放功能")
        print("5. 📈 性能分析 - 查看时间和成本统计")
        print("6. 💾 文件管理 - 保存和加载MAS配置")
        print()
        print("🎮 交互方式:")
        print("   • 在聊天框输入查询")
        print("   • 使用 @ 指定特定智能体")
        print("   • 上传图片或视频作为附件")
        print("   • 使用调试工具追踪执行过程")
        print("=" * 50)
        
        # 启动服务
        await start_wechat_title_optimization_service(
            port=port,
            first_query=demo_queries[0]
        )
        
        return True
        
    except Exception as e:
        print(f"❌ 可视化服务启动失败: {e}")
        print("\n🔍 可能的解决方案:")
        print("   1. 检查端口是否被占用")
        print("   2. 确认所有依赖已正确安装")
        print("   3. 尝试使用不同端口")
        print("   4. 查看详细错误日志")
        return False

def get_port_input() -> int:
    """获取端口输入"""
    try:
        port_input = input("请输入端口号 (默认8080): ").strip()
        if not port_input:
            return 8080
        port = int(port_input)
        if 1024 <= port <= 65535:
            return port
        else:
            print("⚠️  端口号应在1024-65535范围内，使用默认端口8080")
            return 8080
    except ValueError:
        print("⚠️  无效端口号，使用默认端口8080")
        return 8080

async def interactive_visual_demo():
    """交互式可视化演示"""
    display_visual_info()
    
    print("\n🎯 启动可视化演示")
    print("-" * 30)
    
    # 获取端口
    port = get_port_input()
    
    # 确认启动
    confirm = input(f"\n确认启动可视化服务 (端口{port})? (y/n): ").strip().lower()
    if confirm != 'y':
        print("👋 取消启动")
        return
    
    # 启动演示
    success = await start_visual_demo(port)
    
    if success:
        print("\n✅ 可视化演示完成")
    else:
        print("\n❌ 可视化演示失败")
        print("💡 建议使用简化版本: python simple_demo.py")

async def main():
    """主函数"""
    
    print("🎨 OxyGent 可视化演示系统")
    print("微信公众号标题优化专家")
    print("=" * 40)
    
    # 检查命令行参数
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
            await start_visual_demo(port)
        except ValueError:
            print("❌ 无效端口号")
            await interactive_visual_demo()
    else:
        await interactive_visual_demo()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 演示被用户中断")
    except Exception as e:
        print(f"\n💥 发生未预期错误: {e}")
        print("💡 请尝试使用简化版本: python simple_demo.py")