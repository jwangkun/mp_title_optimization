#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速标题优化器 - 简化版本
直接运行即可开始优化标题
"""

import asyncio
from wechat_title_experts import WeChatTitleOptimizer

async def quick_optimize():
    """快速优化标题"""
    print("🎯 微信公众号标题优化专家系统")
    print("8位专业自媒体专家为您服务")
    print("=" * 50)
    
    optimizer = WeChatTitleOptimizer()
    
    # 示例标题优化
    examples = [
        {
            "title": "如何提高工作效率",
            "content_summary": "介绍10个实用的工作效率提升方法，包括时间管理、工具使用、习惯养成等",
            "target_audience": "职场人士",
            "content_type": "干货分享"
        },
        {
            "title": "这个方法让我月入过万",
            "content_summary": "分享副业赚钱的实战经验和具体操作步骤",
            "target_audience": "想要增加收入的人群",
            "content_type": "经验分享"
        }
    ]
    
    print("🚀 启动Web界面模式（推荐）")
    print("💡 在Web界面中可以实时与8位专家互动")
    print("📝 你也可以尝试以下示例标题：")
    
    for i, example in enumerate(examples, 1):
        print(f"\n示例{i}:")
        print(f"  标题：{example['title']}")
        print(f"  内容：{example['content_summary']}")
        print(f"  受众：{example['target_audience']}")
    
    print("\n" + "="*50)
    
    try:
        await optimizer.start_web_service()
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        print("💡 请检查环境配置或尝试命令行模式")

if __name__ == "__main__":
    asyncio.run(quick_optimize())