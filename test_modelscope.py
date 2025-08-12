#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试 ModelScope GLM-4.5 接口
"""

import asyncio
from openai_client import llm_client
from wechat_title_optimizer import optimize_title_quick

async def test_basic_connection():
    """测试基本连接"""
    print("🧪 测试 ModelScope GLM-4.5 基本连接...")
    
    test_prompt = "请简单介绍一下你自己，并说明你能为微信公众号标题优化提供什么帮助。"
    
    result = await llm_client.completion(
        prompt=test_prompt,
        provider="modelscope",
        temperature=0.7,
        max_tokens=500
    )
    
    if result["success"]:
        print("✅ 连接成功!")
        print(f"🤖 模型: {result.get('model', 'Unknown')}")
        print(f"💬 回复:\n{result['content']}")
        return True
    else:
        print("❌ 连接失败!")
        print(f"🚨 错误: {result['error']}")
        return False

async def test_title_optimization():
    """测试标题优化功能"""
    print("\n🎯 测试标题优化功能...")
    
    test_cases = [
        {
            "title": "如何提高工作效率",
            "summary": "介绍10个实用的工作效率提升方法"
        },
        {
            "title": "Python编程入门",
            "summary": "面向初学者的Python编程基础教程"
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n📝 测试案例 {i}: {case['title']}")
        
        try:
            result = await optimize_title_quick(
                case["title"], 
                case["summary"], 
                "modelscope"
            )
            
            print(f"✅ 优化完成!")
            print(f"📊 咨询了 {result['optimization_summary']['experts_consulted']} 位专家")
            print(f"🏆 推荐标题数量: {result['optimization_summary']['recommendations_count']}")
            
            if result['final_recommendations']:
                top_rec = result['final_recommendations'][0]
                print(f"🥇 最佳推荐: {top_rec['title']}")
                print(f"⭐ 评分: {top_rec['score']}/10")
            
        except Exception as e:
            print(f"❌ 优化失败: {e}")

async def test_batch_requests():
    """测试批量请求"""
    print("\n🔄 测试批量请求...")
    
    prompts = [
        "为标题'学习方法分享'提供一个优化建议",
        "为标题'健康生活指南'提供一个优化建议", 
        "为标题'投资理财技巧'提供一个优化建议"
    ]
    
    results = await llm_client.batch_completion(
        prompts, 
        provider="modelscope",
        temperature=0.7,
        max_tokens=200
    )
    
    success_count = sum(1 for r in results if r["success"])
    print(f"📊 批量请求结果: {success_count}/{len(prompts)} 成功")
    
    for i, result in enumerate(results, 1):
        if result["success"]:
            print(f"✅ 请求 {i}: {result['content'][:100]}...")
        else:
            print(f"❌ 请求 {i}: {result['error']}")

async def main():
    """主测试函数"""
    print("🚀 开始测试 ModelScope GLM-4.5 集成...")
    print("=" * 50)
    
    # 测试基本连接
    connection_ok = await test_basic_connection()
    
    if connection_ok:
        # 测试标题优化
        await test_title_optimization()
        
        # 测试批量请求
        await test_batch_requests()
    else:
        print("\n⚠️  基本连接失败，请检查配置:")
        print("1. 确认 API Key 是否正确设置")
        print("2. 确认网络连接是否正常")
        print("3. 确认 ModelScope 服务是否可用")
    
    print("\n" + "=" * 50)
    print("🏁 测试完成!")

if __name__ == "__main__":
    asyncio.run(main())