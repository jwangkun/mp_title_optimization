#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OxyGent 框架配置文件
"""

import os
from typing import Dict, Any

# 尝试加载环境变量
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# OxyGent 基础配置
OXYGENT_CONFIG = {
    # 模型配置
    "model": {
        "provider": "openai",  # 或其他支持的提供商
        "model_name": "gpt-4",
        "temperature": 0.7,
        "max_tokens": 2000,
        "timeout": 30
    },
    
    # MAS (Multi-Agent System) 配置
    "mas": {
        "max_concurrent_agents": 8,
        "communication_timeout": 60,
        "retry_attempts": 3,
        "enable_logging": True
    },
    
    # 智能体配置
    "agent": {
        "default_memory_size": 1000,
        "enable_context_sharing": True,
        "max_message_history": 50
    }
}

# 专家智能体权重配置
EXPERT_WEIGHTS = {
    "psychology_expert": 0.15,    # 用户心理专家
    "data_expert": 0.15,          # 数据分析专家
    "marketing_expert": 0.15,     # 内容营销专家
    "language_expert": 0.15,      # 语言文字专家
    "social_expert": 0.10,        # 社交媒体专家
    "trend_expert": 0.10,         # 行业趋势专家
    "ux_expert": 0.10,            # 用户体验专家
    "creative_expert": 0.10       # 创意策略专家
}

# 标题优化规则
TITLE_OPTIMIZATION_RULES = {
    # 长度限制
    "length": {
        "min_chars": 8,
        "max_chars": 30,
        "optimal_range": (12, 25)
    },
    
    # 禁用词汇
    "forbidden_words": [
        "点击", "震惊", "不看后悔", "标题党", "假的", "骗人"
    ],
    
    # 推荐模式
    "recommended_patterns": [
        "如何...",
        "为什么...",
        "...的N个方法",
        "...必知的...",
        "深度解析...",
        "一文读懂...",
        "完全指南..."
    ],
    
    # 情感词汇
    "emotional_words": {
        "positive": ["成功", "提升", "优秀", "完美", "高效", "轻松", "简单", "快速"],
        "curiosity": ["秘密", "真相", "内幕", "揭秘", "为什么", "如何"],
        "urgency": ["立即", "马上", "限时", "紧急", "最后机会"]
    }
}

# 评分标准
SCORING_CRITERIA = {
    "attractiveness": 0.25,      # 吸引力
    "accuracy": 0.20,            # 准确性
    "shareability": 0.20,        # 传播性
    "practicality": 0.15,        # 实用性
    "creativity": 0.10,          # 创新性
    "compliance": 0.10           # 合规性
}

# 目标受众配置
TARGET_AUDIENCES = {
    "职场人士": {
        "keywords": ["职场", "工作", "效率", "管理", "技能"],
        "pain_points": ["时间管理", "职业发展", "工作压力", "技能提升"],
        "preferred_tone": "专业实用"
    },
    "学生群体": {
        "keywords": ["学习", "考试", "技能", "成长", "未来"],
        "pain_points": ["学习方法", "时间规划", "就业准备", "技能学习"],
        "preferred_tone": "轻松易懂"
    },
    "创业者": {
        "keywords": ["创业", "商业", "机会", "成功", "创新"],
        "pain_points": ["资金筹集", "团队管理", "市场开拓", "风险控制"],
        "preferred_tone": "激励鼓舞"
    },
    "家长": {
        "keywords": ["教育", "孩子", "成长", "家庭", "育儿"],
        "pain_points": ["教育方法", "亲子关系", "孩子发展", "家庭和谐"],
        "preferred_tone": "温馨关怀"
    },
    "技术人员": {
        "keywords": ["技术", "编程", "开发", "工具", "效率"],
        "pain_points": ["技术学习", "工具使用", "项目管理", "职业发展"],
        "preferred_tone": "专业深入"
    },
    "广泛用户群体": {
        "keywords": ["生活", "实用", "方法", "技巧", "经验"],
        "pain_points": ["生活质量", "个人成长", "实用技能", "知识获取"],
        "preferred_tone": "通俗易懂"
    }
}

# 内容类型配置
CONTENT_TYPES = {
    "教程指南": {
        "title_patterns": ["如何...", "...教程", "...指南", "...攻略"],
        "key_elements": ["步骤", "方法", "技巧", "实操"],
        "optimization_focus": ["实用性", "可操作性", "结构清晰"]
    },
    "新闻资讯": {
        "title_patterns": ["最新...", "...动态", "...消息", "...报道"],
        "key_elements": ["时效", "热点", "影响", "分析"],
        "optimization_focus": ["时效性", "权威性", "关注度"]
    },
    "观点评论": {
        "title_patterns": ["...观点", "...看法", "...分析", "...评论"],
        "key_elements": ["观点", "分析", "见解", "思考"],
        "optimization_focus": ["独特性", "深度", "争议性"]
    },
    "经验分享": {
        "title_patterns": ["...经验", "...心得", "...分享", "...总结"],
        "key_elements": ["经验", "心得", "感悟", "收获"],
        "optimization_focus": ["真实性", "共鸣", "启发性"]
    },
    "产品介绍": {
        "title_patterns": ["...介绍", "...评测", "...体验", "...推荐"],
        "key_elements": ["特点", "优势", "体验", "对比"],
        "optimization_focus": ["吸引力", "可信度", "转化率"]
    },
    "行业分析": {
        "title_patterns": ["...分析", "...趋势", "...报告", "...洞察"],
        "key_elements": ["数据", "趋势", "分析", "预测"],
        "optimization_focus": ["专业性", "前瞻性", "价值性"]
    },
    "生活方式": {
        "title_patterns": ["...生活", "...方式", "...习惯", "...品质"],
        "key_elements": ["生活", "品质", "习惯", "享受"],
        "optimization_focus": ["共鸣", "向往", "实用性"]
    }
}

# 优化策略配置
OPTIMIZATION_STRATEGIES = {
    "提升点击率": {
        "tactics": ["数字化标题", "好奇心触发", "权威背书", "紧迫感营造"],
        "weight": 0.3
    },
    "增强传播性": {
        "tactics": ["话题性", "争议度", "情感共鸣", "社交触发"],
        "weight": 0.25
    },
    "优化用户体验": {
        "tactics": ["简洁明了", "期望管理", "认知友好", "信息层次"],
        "weight": 0.25
    },
    "提升转化率": {
        "tactics": ["价值明确", "行动召唤", "信任建立", "风险降低"],
        "weight": 0.2
    }
}

# 平台特性配置
PLATFORM_CHARACTERISTICS = {
    "微信公众号": {
        "title_length_limit": 30,
        "audience_behavior": "深度阅读",
        "sharing_mechanism": "朋友圈分享",
        "algorithm_factors": ["阅读完成率", "分享率", "评论率"],
        "content_preferences": ["实用性", "深度", "专业性"]
    },
    "微博": {
        "title_length_limit": 20,
        "audience_behavior": "快速浏览",
        "sharing_mechanism": "转发评论",
        "algorithm_factors": ["转发量", "评论量", "点赞量"],
        "content_preferences": ["时效性", "话题性", "娱乐性"]
    },
    "知乎": {
        "title_length_limit": 25,
        "audience_behavior": "深度思考",
        "sharing_mechanism": "收藏分享",
        "algorithm_factors": ["赞同数", "收藏数", "评论质量"],
        "content_preferences": ["专业性", "深度", "逻辑性"]
    }
}

def get_config() -> Dict[str, Any]:
    """获取完整配置"""
    return {
        "oxygent": OXYGENT_CONFIG,
        "expert_weights": EXPERT_WEIGHTS,
        "optimization_rules": TITLE_OPTIMIZATION_RULES,
        "scoring_criteria": SCORING_CRITERIA,
        "target_audiences": TARGET_AUDIENCES,
        "content_types": CONTENT_TYPES,
        "optimization_strategies": OPTIMIZATION_STRATEGIES,
        "platform_characteristics": PLATFORM_CHARACTERISTICS
    }

def get_audience_config(audience: str) -> Dict[str, Any]:
    """获取特定受众配置"""
    return TARGET_AUDIENCES.get(audience, TARGET_AUDIENCES["广泛用户群体"])

def get_content_type_config(content_type: str) -> Dict[str, Any]:
    """获取特定内容类型配置"""
    return CONTENT_TYPES.get(content_type, CONTENT_TYPES["教程指南"])

def validate_title(title: str) -> Dict[str, Any]:
    """验证标题是否符合规则"""
    rules = TITLE_OPTIMIZATION_RULES
    issues = []
    
    # 长度检查
    length = len(title)
    if length < rules["length"]["min_chars"]:
        issues.append(f"标题过短（{length}字符），建议至少{rules['length']['min_chars']}字符")
    elif length > rules["length"]["max_chars"]:
        issues.append(f"标题过长（{length}字符），建议不超过{rules['length']['max_chars']}字符")
    
    # 禁用词检查
    for word in rules["forbidden_words"]:
        if word in title:
            issues.append(f"包含不建议使用的词汇：{word}")
    
    return {
        "is_valid": len(issues) == 0,
        "issues": issues,
        "length": length,
        "compliance_score": max(0, 1 - len(issues) * 0.2)
    }