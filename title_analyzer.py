#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
标题分析工具类
"""

import re
import jieba
from typing import List, Dict, Tuple
from config import TITLE_RULES, SCORING_CRITERIA

class TitleAnalyzer:
    """标题分析器"""
    
    def __init__(self):
        self.rules = TITLE_RULES
        self.criteria = SCORING_CRITERIA
        
    def analyze_basic_metrics(self, title: str) -> Dict[str, any]:
        """分析标题的基础指标"""
        return {
            "length": len(title),
            "word_count": len(jieba.lcut(title)),
            "has_numbers": bool(re.search(r'\d+', title)),
            "has_punctuation": bool(re.search(r'[！？。，、；：]', title)),
            "has_emoji": bool(re.search(r'[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF]', title)),
            "question_mark": '？' in title or '?' in title,
            "exclamation": '！' in title or '!' in title
        }
    
    def check_compliance(self, title: str) -> Dict[str, any]:
        """检查标题合规性"""
        issues = []
        
        # 长度检查
        if len(title) > self.rules["max_length"]:
            issues.append(f"标题过长（{len(title)}字符，建议不超过{self.rules['max_length']}字符）")
        elif len(title) < self.rules["min_length"]:
            issues.append(f"标题过短（{len(title)}字符，建议至少{self.rules['min_length']}字符）")
        
        # 禁用词检查
        for word in self.rules["forbidden_words"]:
            if word in title:
                issues.append(f"包含不建议使用的词汇：{word}")
        
        return {
            "is_compliant": len(issues) == 0,
            "issues": issues,
            "compliance_score": max(0, 1 - len(issues) * 0.2)
        }
    
    def extract_keywords(self, title: str) -> List[str]:
        """提取关键词"""
        # 使用jieba分词
        words = jieba.lcut(title)
        
        # 过滤停用词和标点符号
        stopwords = {'的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好', '自己', '这'}
        keywords = [word for word in words if len(word) > 1 and word not in stopwords and not re.match(r'^[^\w\s]+$', word)]
        
        return keywords
    
    def analyze_emotional_appeal(self, title: str) -> Dict[str, any]:
        """分析情感吸引力"""
        
        # 情感词典（简化版）
        positive_words = ['成功', '提升', '优秀', '完美', '高效', '轻松', '简单', '快速', '免费', '独家', '秘密', '技巧']
        negative_words = ['失败', '错误', '危险', '警告', '陷阱', '骗局', '后悔', '损失']
        curiosity_words = ['为什么', '如何', '怎么', '什么', '揭秘', '真相', '内幕', '秘密']
        urgency_words = ['立即', '马上', '紧急', '限时', '最后', '截止', '倒计时']
        
        emotional_score = 0
        emotional_elements = []
        
        for word in positive_words:
            if word in title:
                emotional_score += 0.1
                emotional_elements.append(f"积极词汇: {word}")
        
        for word in negative_words:
            if word in title:
                emotional_score += 0.05
                emotional_elements.append(f"负面词汇: {word}")
        
        for word in curiosity_words:
            if word in title:
                emotional_score += 0.15
                emotional_elements.append(f"好奇心触发: {word}")
        
        for word in urgency_words:
            if word in title:
                emotional_score += 0.1
                emotional_elements.append(f"紧迫感: {word}")
        
        return {
            "emotional_score": min(emotional_score, 1.0),
            "emotional_elements": emotional_elements,
            "has_emotional_trigger": len(emotional_elements) > 0
        }
    
    def predict_ctr(self, title: str) -> float:
        """预测点击率（简化算法）"""
        metrics = self.analyze_basic_metrics(title)
        compliance = self.check_compliance(title)
        emotional = self.analyze_emotional_appeal(title)
        
        # 基础分数
        base_score = 0.5
        
        # 长度因子
        if 10 <= metrics["length"] <= 25:
            base_score += 0.1
        
        # 数字因子
        if metrics["has_numbers"]:
            base_score += 0.05
        
        # 问号因子
        if metrics["question_mark"]:
            base_score += 0.1
        
        # 情感因子
        base_score += emotional["emotional_score"] * 0.2
        
        # 合规因子
        base_score *= compliance["compliance_score"]
        
        return min(base_score, 1.0)
    
    def comprehensive_analysis(self, title: str) -> Dict[str, any]:
        """综合分析"""
        return {
            "basic_metrics": self.analyze_basic_metrics(title),
            "compliance": self.check_compliance(title),
            "keywords": self.extract_keywords(title),
            "emotional_appeal": self.analyze_emotional_appeal(title),
            "predicted_ctr": self.predict_ctr(title)
        }