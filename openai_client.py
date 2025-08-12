#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenAI 兼容客户端
支持 ModelScope 的 GLM-4.5 模型
"""

import asyncio
import json
from typing import Dict, Any, Optional, List
from openai import AsyncOpenAI
from config import MODELSCOPE_CONFIG, MODEL_PROVIDERS, DEFAULT_PROVIDER

class ModelScopeClient:
    """ModelScope OpenAI 兼容客户端"""
    
    def __init__(self, provider: str = DEFAULT_PROVIDER):
        """初始化客户端
        
        Args:
            provider: 模型提供商，可选 "oxygent" 或 "modelscope"
        """
        self.provider = provider
        self.config = MODEL_PROVIDERS.get(provider, MODELSCOPE_CONFIG)
        
        if provider == "modelscope":
            self.client = AsyncOpenAI(
                base_url=self.config["base_url"],
                api_key=self.config["api_key"]
            )
        else:
            # 如果使用其他提供商，可以在这里扩展
            raise ValueError(f"不支持的提供商: {provider}")
    
    async def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        **kwargs
    ) -> Dict[str, Any]:
        """发送聊天完成请求
        
        Args:
            messages: 消息列表，格式为 [{"role": "user", "content": "..."}]
            **kwargs: 其他参数
            
        Returns:
            API 响应结果
        """
        try:
            # 合并配置参数
            params = {
                "model": self.config["model"],
                "messages": messages,
                "temperature": kwargs.get("temperature", self.config["temperature"]),
                "max_tokens": kwargs.get("max_tokens", self.config["max_tokens"]),
            }
            
            # 发送请求
            response = await self.client.chat.completions.create(**params)
            
            return {
                "success": True,
                "content": response.choices[0].message.content,
                "usage": response.usage.dict() if response.usage else None,
                "model": response.model,
                "provider": self.provider
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "provider": self.provider
            }
    
    async def single_completion(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """单次完成请求（便捷方法）
        
        Args:
            prompt: 提示文本
            **kwargs: 其他参数
            
        Returns:
            API 响应结果
        """
        messages = [{"role": "user", "content": prompt}]
        return await self.chat_completion(messages, **kwargs)

class UnifiedLLMClient:
    """统一的 LLM 客户端，支持多个提供商"""
    
    def __init__(self):
        self.clients = {}
        self._init_clients()
    
    def _init_clients(self):
        """初始化所有可用的客户端"""
        for provider in MODEL_PROVIDERS.keys():
            try:
                if provider == "modelscope":
                    self.clients[provider] = ModelScopeClient(provider)
                # 可以在这里添加其他提供商的客户端
            except Exception as e:
                print(f"初始化 {provider} 客户端失败: {e}")
    
    async def completion(
        self, 
        prompt: str, 
        provider: str = DEFAULT_PROVIDER,
        **kwargs
    ) -> Dict[str, Any]:
        """统一的完成接口
        
        Args:
            prompt: 提示文本
            provider: 指定使用的提供商
            **kwargs: 其他参数
            
        Returns:
            API 响应结果
        """
        if provider not in self.clients:
            return {
                "success": False,
                "error": f"不支持的提供商: {provider}",
                "provider": provider
            }
        
        client = self.clients[provider]
        return await client.single_completion(prompt, **kwargs)
    
    async def batch_completion(
        self, 
        prompts: List[str], 
        provider: str = DEFAULT_PROVIDER,
        **kwargs
    ) -> List[Dict[str, Any]]:
        """批量完成请求
        
        Args:
            prompts: 提示文本列表
            provider: 指定使用的提供商
            **kwargs: 其他参数
            
        Returns:
            API 响应结果列表
        """
        tasks = [
            self.completion(prompt, provider, **kwargs) 
            for prompt in prompts
        ]
        return await asyncio.gather(*tasks)

# 全局客户端实例
llm_client = UnifiedLLMClient()

# 使用示例
async def test_client():
    """测试客户端功能"""
    
    # 测试单次请求
    print("🧪 测试 ModelScope GLM-4.5 模型...")
    
    test_prompt = """
    请帮我优化这个微信公众号标题：
    
    原标题：如何提高工作效率
    
    请从以下角度分析并提供3个优化建议：
    1. 用户心理吸引力
    2. 点击率预测
    3. 传播潜力
    
    每个建议请包含具体的标题和理由。
    """
    
    result = await llm_client.completion(
        prompt=test_prompt,
        provider="modelscope",
        temperature=0.7,
        max_tokens=1000
    )
    
    if result["success"]:
        print("✅ 请求成功!")
        print(f"📝 模型: {result.get('model', 'Unknown')}")
        print(f"🔧 提供商: {result['provider']}")
        print(f"💬 回复内容:\n{result['content']}")
        if result.get('usage'):
            print(f"📊 Token 使用: {result['usage']}")
    else:
        print("❌ 请求失败!")
        print(f"🚨 错误: {result['error']}")

if __name__ == "__main__":
    asyncio.run(test_client())