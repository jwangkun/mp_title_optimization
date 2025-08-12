#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置文件
"""

import os

# 尝试加载环境变量
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # 如果没有安装 python-dotenv，跳过

# OxyGent 配置
OXYGENT_CONFIG = {
    "model": "gpt-4",  # 或其他支持的模型
    "temperature": 0.7,
    "max_tokens": 2000,
    "timeout": 30
}

# ModelScope OpenAI 兼容接口配置
MODELSCOPE_CONFIG = {
    "base_url": "https://api-inference.modelscope.cn/v1",
    "model": "ZhipuAI/GLM-4.5",
    "api_key": "3717d211-da38-4208-a322-f70f5a9438af",  # 请替换为实际的 API Key
    "temperature": 0.7,
    "max_tokens": 2000,
    "timeout": 30
}

# 模型提供商配置
MODEL_PROVIDERS = {
    "oxygent": OXYGENT_CONFIG,
    "modelscope": MODELSCOPE_CONFIG
}

# 默认使用的模型提供商
DEFAULT_PROVIDER = "modelscope"  # 可选: "oxygent" 或 "modelscope"

# 专家权重配置
EXPERT_WEIGHTS = {
    "用户心理专家": 0.15,
    "数据分析专家": 0.15, 
    "内容营销专家": 0.15,
    "语言文字专家": 0.15,
    "社交媒体专家": 0.10,
    "行业趋势专家": 0.10,
    "用户体验专家": 0.10,
    "创意策略专家": 0.10
}

# 标题优化规则
TITLE_RULES = {
    "max_length": 30,  # 微信公众号标题最大长度
    "min_length": 8,   # 最小长度
    "forbidden_words": ["点击", "震惊", "不看后悔"],  # 禁用词汇
    "recommended_patterns": [
        "如何...",
        "为什么...", 
        "...的N个方法",
        "...必知的...",
        "深度解析..."
    ]
}

# 评分标准
SCORING_CRITERIA = {
    "吸引力": 0.25,
    "准确性": 0.20,
    "传播性": 0.20,
    "实用性": 0.15,
    "创新性": 0.10,
    "合规性": 0.10
}