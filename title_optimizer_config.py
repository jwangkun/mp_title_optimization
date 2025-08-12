#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
标题优化器配置文件
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class TitleOptimizerConfig:
    """标题优化器配置类"""
    
    # LLM 配置
    LLM_API_KEY = os.getenv("DEFAULT_LLM_API_KEY", "3717d211-da38-4208-a322-f70f5a9438af")
    LLM_BASE_URL = os.getenv("DEFAULT_LLM_BASE_URL", "https://api-inference.modelscope.cn/v1")
    LLM_MODEL_NAME = os.getenv("DEFAULT_LLM_MODEL_NAME", "ZhipuAI/GLM-4.5")
    
    # 专家配置
    EXPERTS = {
        "psychology_expert": {
            "name": "心理学专家",
            "focus": "用户心理触发点和情感共鸣",
            "weight": 1.2  # 权重稍高，因为心理因素很重要
        },
        "marketing_expert": {
            "name": "营销专家", 
            "focus": "商业价值和转化潜力",
            "weight": 1.1
        },
        "copywriting_expert": {
            "name": "文案专家",
            "focus": "文字表达和创意性",
            "weight": 1.0
        },
        "seo_expert": {
            "name": "SEO专家",
            "focus": "搜索优化和关键词",
            "weight": 0.9
        },
        "analytics_expert": {
            "name": "数据分析专家",
            "focus": "数据驱动和效果预测", 
            "weight": 1.0
        },
        "social_media_expert": {
            "name": "社交媒体专家",
            "focus": "病毒传播和社交分享",
            "weight": 1.1
        },
        "ux_expert": {
            "name": "用户体验专家",
            "focus": "可读性和用户友好性",
            "weight": 0.8
        },
        "content_strategy_expert": {
            "name": "内容策略专家",
            "focus": "内容定位和战略规划",
            "weight": 0.9
        }
    }
    
    # 标题优化标准
    TITLE_STANDARDS = {
        "min_length": 8,    # 最小长度
        "max_length": 30,   # 最大长度
        "optimal_length": 15,  # 最佳长度
        "min_score": 6.0,   # 最低可接受分数
        "target_score": 8.0  # 目标分数
    }
    
    # 评分权重
    SCORING_WEIGHTS = {
        "psychology": 0.20,      # 心理吸引力
        "marketing": 0.15,       # 营销价值
        "copywriting": 0.15,     # 文案质量
        "seo": 0.10,            # SEO友好性
        "analytics": 0.10,       # 数据表现
        "social_media": 0.15,    # 社交传播
        "ux": 0.10,             # 用户体验
        "content_strategy": 0.05 # 内容策略
    }
    
    @classmethod
    def validate_config(cls):
        """验证配置"""
        issues = []
        
        if cls.LLM_API_KEY == "your_api_key":
            issues.append("LLM API Key 未设置")
            
        if not cls.LLM_BASE_URL:
            issues.append("LLM Base URL 未设置")
            
        if not cls.LLM_MODEL_NAME:
            issues.append("LLM Model Name 未设置")
            
        # 检查权重总和
        weight_sum = sum(cls.SCORING_WEIGHTS.values())
        if abs(weight_sum - 1.0) > 0.01:
            issues.append(f"评分权重总和不等于1.0: {weight_sum}")
            
        return issues
    
    @classmethod
    def get_expert_list(cls):
        """获取专家列表"""
        return list(cls.EXPERTS.keys())
    
    @classmethod
    def get_expert_info(cls, expert_key):
        """获取专家信息"""
        return cls.EXPERTS.get(expert_key, {})

# 验证配置
if __name__ == "__main__":
    issues = TitleOptimizerConfig.validate_config()
    if issues:
        print("⚠️  配置问题:")
        for issue in issues:
            print(f"   - {issue}")
    else:
        print("✅ 配置验证通过")
        
    print(f"\n📊 专家团队 ({len(TitleOptimizerConfig.EXPERTS)} 位):")
    for key, info in TitleOptimizerConfig.EXPERTS.items():
        print(f"   {info['name']}: {info['focus']} (权重: {info['weight']})")