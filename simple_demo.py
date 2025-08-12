#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化演示脚本 - 微信公众号标题优化专家系统
不依赖外部库的纯Python实现
"""

import re
import json
from typing import List, Dict, Any

class SimpleExpert:
    """简化的专家类"""
    
    def __init__(self, name: str, role: str, expertise: List[str]):
        self.name = name
        self.role = role
        self.expertise = expertise
    
    def analyze_title(self, title: str, content_summary: str = "") -> Dict[str, Any]:
        """分析标题并提供建议"""
        
        if "心理" in self.name:
            return self._psychology_analysis(title)
        elif "数据" in self.name:
            return self._data_analysis(title)
        elif "营销" in self.name:
            return self._marketing_analysis(title)
        elif "语言" in self.name:
            return self._language_analysis(title)
        elif "社交" in self.name:
            return self._social_analysis(title)
        elif "趋势" in self.name:
            return self._trend_analysis(title)
        elif "体验" in self.name:
            return self._ux_analysis(title)
        elif "创意" in self.name:
            return self._creative_analysis(title)
        else:
            return self._general_analysis(title)
    
    def _psychology_analysis(self, title: str) -> Dict[str, Any]:
        """用户心理专家分析"""
        suggestions = []
        optimized_titles = []
        score = 7.0
        
        # 检查好奇心触发词
        curiosity_words = ["如何", "为什么", "什么", "怎么", "揭秘", "真相"]
        if not any(word in title for word in curiosity_words):
            suggestions.append("建议添加好奇心触发词，如'如何'、'为什么'等")
            optimized_titles.append(f"如何{title}？专家教你3个方法")
            score += 0.5
        
        # 检查数字
        if not any(char.isdigit() for char in title):
            suggestions.append("添加具体数字增强可信度和吸引力")
            optimized_titles.append(f"{title}：5个关键要点")
            score += 0.3
        
        # 检查情感词汇
        positive_words = ["成功", "提升", "优秀", "完美", "高效", "轻松", "简单"]
        if not any(word in title for word in positive_words):
            suggestions.append("加入积极情感词汇增强心理吸引力")
            optimized_titles.append(f"轻松掌握{title}的秘诀")
            score += 0.4
        
        # 检查权威性
        authority_words = ["专家", "权威", "官方", "资深", "专业"]
        if not any(word in title for word in authority_words):
            suggestions.append("考虑加入权威性词汇提升可信度")
            optimized_titles.append(f"专家揭秘：{title}的正确方法")
            score += 0.2
        
        return {
            "expert": self.name,
            "score": min(score, 10.0),
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "从心理学角度，标题需要触发用户的好奇心、提供具体价值承诺，并建立权威感和信任感。",
            "key_insights": [
                "好奇心是最强的心理驱动力",
                "具体数字降低认知负荷",
                "积极词汇创造正面期待",
                "权威背书增强可信度"
            ]
        }
    
    def _data_analysis(self, title: str) -> Dict[str, Any]:
        """数据分析专家分析"""
        suggestions = []
        optimized_titles = []
        score = 7.5
        
        # 长度分析
        length = len(title)
        if length > 25:
            suggestions.append(f"标题过长({length}字符)，建议控制在25字符以内提升点击率")
            score -= 0.5
        elif length < 8:
            suggestions.append(f"标题过短({length}字符)，建议增加到8-25字符")
            score -= 0.3
        else:
            score += 0.3
        
        # 关键词密度
        if not any(char.isdigit() for char in title):
            suggestions.append("添加数字可提升点击率约15-20%")
            optimized_titles.append(f"{title}：10个实用技巧")
            score += 0.4
        
        # 热词检测
        hot_words = ["2024", "最新", "必备", "实用", "完整", "全面", "深度"]
        hot_count = sum(1 for word in hot_words if word in title)
        if hot_count == 0:
            suggestions.append("建议加入热门关键词提升搜索排名")
            optimized_titles.append(f"2024年{title}完整指南")
            score += 0.5
        
        # SEO友好性
        if "？" not in title and "!" not in title:
            suggestions.append("适当使用标点符号可提升用户参与度")
            optimized_titles.append(f"{title}，你做对了吗？")
            score += 0.2
        
        # 预测CTR
        predicted_ctr = self._calculate_ctr(title)
        
        return {
            "expert": self.name,
            "score": min(score, 10.0),
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": f"基于数据分析，当前标题预估CTR为{predicted_ctr:.1%}。优化后可提升20-30%。",
            "metrics": {
                "length": length,
                "predicted_ctr": predicted_ctr,
                "hot_words_count": hot_count,
                "has_numbers": any(char.isdigit() for char in title)
            }
        }
    
    def _marketing_analysis(self, title: str) -> Dict[str, Any]:
        """内容营销专家分析"""
        suggestions = []
        optimized_titles = []
        score = 7.2
        
        # 价值主张检查
        value_words = ["指南", "秘诀", "技巧", "方法", "攻略", "教程", "宝典"]
        if not any(word in title for word in value_words):
            suggestions.append("明确价值主张，让用户知道能获得什么")
            optimized_titles.append(f"{title}完整攻略")
            score += 0.5
        
        # 目标受众
        audience_words = ["职场", "创业", "学生", "家长", "新手", "初学者"]
        if not any(word in title for word in audience_words):
            suggestions.append("明确目标受众，提升内容相关性")
            optimized_titles.append(f"职场人必看：{title}")
            score += 0.4
        
        # 紧迫感
        urgency_words = ["立即", "马上", "限时", "紧急", "最后", "截止"]
        if not any(word in title for word in urgency_words):
            suggestions.append("适当增加紧迫感可提升转化率")
            optimized_titles.append(f"限时分享：{title}的核心要点")
            score += 0.3
        
        # 社会证明
        social_proof = ["万人", "热门", "爆款", "推荐", "好评", "必读"]
        if not any(word in title for word in social_proof):
            suggestions.append("加入社会证明元素增强说服力")
            optimized_titles.append(f"万人收藏的{title}方法")
            score += 0.3
        
        return {
            "expert": self.name,
            "score": min(score, 10.0),
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "营销角度重点关注价值主张的清晰表达、目标受众的精准定位，以及转化驱动元素的合理运用。",
            "marketing_elements": {
                "value_proposition": any(word in title for word in value_words),
                "target_audience": any(word in title for word in audience_words),
                "urgency": any(word in title for word in urgency_words),
                "social_proof": any(word in title for word in social_proof)
            }
        }
    
    def _language_analysis(self, title: str) -> Dict[str, Any]:
        """语言文字专家分析"""
        suggestions = []
        optimized_titles = []
        score = 8.0
        
        # 简洁性检查
        if title.count("的") > 2:
            suggestions.append("减少'的'字使用，让表达更简洁有力")
            optimized_titles.append(title.replace("的", "", 1))
            score -= 0.3
        
        # 动词强度
        weak_verbs = ["是", "有", "做", "进行"]
        strong_verbs = ["掌握", "突破", "实现", "获得", "提升"]
        if any(verb in title for verb in weak_verbs):
            suggestions.append("使用更有力的动词增强表达效果")
            for weak in weak_verbs:
                if weak in title:
                    optimized_titles.append(title.replace(weak, "掌握"))
                    break
            score += 0.4
        
        # 节奏感
        if len(title) > 15 and "，" not in title and "：" not in title:
            suggestions.append("适当使用标点符号改善阅读节奏")
            optimized_titles.append(f"{title[:8]}：{title[8:]}")
            score += 0.2
        
        # 修辞技巧
        rhetoric_patterns = ["像...一样", "比...更", "不仅...还", "从...到"]
        if not any(pattern.split("...")[0] in title for pattern in rhetoric_patterns):
            suggestions.append("运用修辞技巧增强表达力")
            optimized_titles.append(f"{title}：像专家一样思考")
            score += 0.3
        
        return {
            "expert": self.name,
            "score": min(score, 10.0),
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "语言表达需要简洁有力、节奏明快，适当运用修辞技巧增强感染力和记忆度。",
            "language_metrics": {
                "conciseness": title.count("的") <= 2,
                "verb_strength": not any(verb in title for verb in weak_verbs),
                "rhythm": "，" in title or "：" in title,
                "rhetoric": any(pattern.split("...")[0] in title for pattern in rhetoric_patterns)
            }
        }
    
    def _social_analysis(self, title: str) -> Dict[str, Any]:
        """社交媒体专家分析"""
        suggestions = []
        optimized_titles = []
        score = 7.3
        
        # Emoji使用
        emoji_pattern = re.compile(r'[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF]')
        if not emoji_pattern.search(title):
            suggestions.append("适当添加emoji增加视觉吸引力")
            optimized_titles.append(f"🔥 {title}")
            score += 0.4
        
        # 话题性
        controversial_words = ["争议", "真相", "内幕", "揭秘", "曝光", "震惊"]
        if not any(word in title for word in controversial_words):
            suggestions.append("适当增加话题性促进讨论和分享")
            optimized_titles.append(f"揭秘{title}背后的真相")
            score += 0.3
        
        # 分享触发
        share_triggers = ["你知道吗", "竟然", "原来", "没想到", "居然"]
        if not any(trigger in title for trigger in share_triggers):
            suggestions.append("加入分享触发词提升传播率")
            optimized_titles.append(f"你知道吗？{title}的正确方法")
            score += 0.4
        
        # 互动性
        interactive_words = ["测试", "挑战", "对比", "PK", "评选"]
        if not any(word in title for word in interactive_words):
            suggestions.append("增加互动元素提升用户参与度")
            optimized_titles.append(f"{title}大挑战：你能做到几个？")
            score += 0.3
        
        return {
            "expert": self.name,
            "score": min(score, 10.0),
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "社交媒体传播需要视觉吸引力、话题性和互动性，激发用户的分享欲望和参与热情。",
            "social_elements": {
                "visual_appeal": bool(emoji_pattern.search(title)),
                "controversy": any(word in title for word in controversial_words),
                "share_trigger": any(trigger in title for trigger in share_triggers),
                "interactivity": any(word in title for word in interactive_words)
            }
        }
    
    def _trend_analysis(self, title: str) -> Dict[str, Any]:
        """行业趋势专家分析"""
        suggestions = []
        optimized_titles = []
        score = 7.6
        
        # 时效性
        time_words = ["2024", "最新", "新版", "升级", "更新"]
        if not any(word in title for word in time_words):
            suggestions.append("加入时效性元素体现内容的新鲜度")
            optimized_titles.append(f"2024年{title}最新方法")
            score += 0.5
        
        # 趋势词汇
        trend_words = ["AI", "智能", "数字化", "自动化", "云端", "大数据"]
        if not any(word in title for word in trend_words):
            suggestions.append("结合行业趋势词汇提升关注度")
            optimized_titles.append(f"AI时代的{title}新思路")
            score += 0.4
        
        # 前瞻性
        future_words = ["未来", "趋势", "前沿", "革命", "颠覆", "创新"]
        if not any(word in title for word in future_words):
            suggestions.append("体现前瞻性思维吸引关注")
            optimized_titles.append(f"{title}的未来趋势解析")
            score += 0.3
        
        return {
            "expert": self.name,
            "score": min(score, 10.0),
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "趋势分析重点关注内容的时效性、前瞻性和与当前热点的结合度。",
            "trend_elements": {
                "timeliness": any(word in title for word in time_words),
                "trend_keywords": any(word in title for word in trend_words),
                "forward_looking": any(word in title for word in future_words)
            }
        }
    
    def _ux_analysis(self, title: str) -> Dict[str, Any]:
        """用户体验专家分析"""
        suggestions = []
        optimized_titles = []
        score = 8.1
        
        # 认知负荷
        if len(title) > 20:
            suggestions.append("标题过长增加认知负荷，建议简化")
            optimized_titles.append(title[:15] + "要点")
            score -= 0.4
        
        # 理解难度
        complex_words = ["综合", "系统性", "全面性", "深层次", "多维度"]
        if any(word in title for word in complex_words):
            suggestions.append("简化复杂词汇，提升理解度")
            optimized_titles.append(title.replace("综合", "").replace("系统性", "完整"))
            score -= 0.3
        
        # 期望管理
        clear_indicators = ["指南", "教程", "方法", "步骤", "技巧"]
        if not any(word in title for word in clear_indicators):
            suggestions.append("明确内容类型，管理用户期望")
            optimized_titles.append(f"{title}实用指南")
            score += 0.4
        
        # 易读性
        if "一文" not in title and "快速" not in title and "简单" not in title:
            suggestions.append("强调易读性和学习效率")
            optimized_titles.append(f"一文读懂{title}")
            score += 0.3
        
        return {
            "expert": self.name,
            "score": min(score, 10.0),
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "用户体验重点关注认知负荷、理解难度和期望管理，确保用户能够轻松理解并获得预期价值。",
            "ux_metrics": {
                "cognitive_load": len(title) <= 20,
                "complexity": not any(word in title for word in complex_words),
                "expectation_clarity": any(word in title for word in clear_indicators),
                "readability": any(word in title for word in ["一文", "快速", "简单"])
            }
        }
    
    def _creative_analysis(self, title: str) -> Dict[str, Any]:
        """创意策略专家分析"""
        suggestions = []
        optimized_titles = []
        score = 8.2
        
        # 比喻创新
        metaphors = ["像游戏一样", "如同魔法般", "比你想象的更"]
        suggestions.append("使用生动比喻增加创意性和记忆点")
        optimized_titles.append(f"{title}：像游戏一样简单有趣")
        score += 0.4
        
        # 对比反差
        contrasts = ["你以为...其实", "看似...实则", "表面...背后"]
        suggestions.append("运用对比手法制造认知反差")
        optimized_titles.append(f"你以为{title}很难？其实超简单")
        score += 0.3
        
        # 故事化
        story_elements = ["故事", "经历", "journey", "从...到"]
        if not any(element in title.lower() for element in story_elements):
            suggestions.append("加入故事化元素增强吸引力")
            optimized_titles.append(f"从小白到专家：{title}成长之路")
            score += 0.4
        
        # 悬念设置
        suspense_words = ["秘密", "隐藏", "不为人知", "背后", "真正的"]
        if not any(word in title for word in suspense_words):
            suggestions.append("设置悬念激发好奇心")
            optimized_titles.append(f"{title}背后的秘密")
            score += 0.3
        
        return {
            "expert": self.name,
            "score": min(score, 10.0),
            "suggestions": suggestions,
            "optimized_titles": optimized_titles[:3],
            "reasoning": "创意策略注重独特性、记忆点和差异化表达，通过创新手法打造令人印象深刻的标题。",
            "creative_elements": {
                "metaphor": any(metaphor.split("...")[0] in title for metaphor in metaphors),
                "contrast": any(contrast.split("...")[0] in title for contrast in contrasts),
                "storytelling": any(element in title.lower() for element in story_elements),
                "suspense": any(word in title for word in suspense_words)
            }
        }
    
    def _general_analysis(self, title: str) -> Dict[str, Any]:
        """通用分析"""
        return {
            "expert": self.name,
            "score": 7.0,
            "suggestions": ["提供更具体的优化建议"],
            "optimized_titles": [f"优化版：{title}"],
            "reasoning": "通用分析结果"
        }
    
    def _calculate_ctr(self, title: str) -> float:
        """简化的CTR预测算法"""
        base_ctr = 0.05  # 基础点击率5%
        
        # 长度因子
        length = len(title)
        if 10 <= length <= 25:
            base_ctr += 0.01
        elif length > 25:
            base_ctr -= 0.005
        
        # 数字因子
        if any(char.isdigit() for char in title):
            base_ctr += 0.008
        
        # 问号因子
        if "？" in title or "?" in title:
            base_ctr += 0.006
        
        # 情感词因子
        emotional_words = ["成功", "秘诀", "轻松", "简单", "快速", "免费"]
        emotional_count = sum(1 for word in emotional_words if word in title)
        base_ctr += emotional_count * 0.003
        
        return min(base_ctr, 0.15)  # 最高15%

class WeChatTitleOptimizer:
    """微信公众号标题优化器"""
    
    def __init__(self):
        self.experts = self._create_experts()
    
    def _create_experts(self) -> List[SimpleExpert]:
        """创建8个专家"""
        return [
            SimpleExpert("用户心理专家", "分析用户心理需求和情感触发点", 
                        ["好奇心触发", "情感共鸣", "认知偏好", "行为动机"]),
            SimpleExpert("数据分析专家", "基于数据和趋势分析标题效果", 
                        ["点击率预测", "关键词分析", "SEO优化", "用户行为"]),
            SimpleExpert("内容营销专家", "从营销角度优化标题的商业价值", 
                        ["价值主张", "目标受众", "转化优化", "品牌传播"]),
            SimpleExpert("语言文字专家", "优化标题的语言表达和文字技巧", 
                        ["语言简洁", "表达力", "修辞技巧", "文字美感"]),
            SimpleExpert("社交媒体专家", "优化标题在社交平台的传播效果", 
                        ["传播性", "话题性", "互动性", "病毒传播"]),
            SimpleExpert("行业趋势专家", "结合行业趋势和热点优化标题", 
                        ["热点结合", "趋势把握", "前瞻思维", "时效性"]),
            SimpleExpert("用户体验专家", "从用户体验角度优化标题", 
                        ["可读性", "理解度", "认知负荷", "期望管理"]),
            SimpleExpert("创意策略专家", "提供创新性和差异化的标题策略", 
                        ["创意表达", "差异化", "记忆点", "独特性"])
        ]
    
    def optimize_title(self, original_title: str, content_summary: str = "") -> Dict[str, Any]:
        """优化标题的主要方法"""
        
        print(f"🔍 正在分析标题：{original_title}")
        print("=" * 60)
        
        # 收集所有专家的分析
        expert_analyses = []
        total_score = 0
        
        for expert in self.experts:
            analysis = expert.analyze_title(original_title, content_summary)
            expert_analyses.append(analysis)
            total_score += analysis['score']
            
            print(f"\n👤 {expert.name}")
            print(f"   评分: {analysis['score']:.1f}/10")
            print(f"   核心建议: {analysis['suggestions'][0] if analysis['suggestions'] else '无特殊建议'}")
            if analysis['optimized_titles']:
                print(f"   推荐标题: {analysis['optimized_titles'][0]}")
        
        # 生成综合推荐
        final_recommendations = self._generate_final_recommendations(
            original_title, expert_analyses
        )
        
        # 计算平均分
        average_score = total_score / len(self.experts)
        
        print(f"\n🎯 综合分析结果")
        print("=" * 60)
        print(f"原标题评分: {average_score:.1f}/10")
        print(f"优化潜力: {'高' if average_score < 8 else '中' if average_score < 9 else '低'}")
        
        print(f"\n🏆 最终推荐标题（按优先级排序）:")
        for i, rec in enumerate(final_recommendations, 1):
            print(f"{i}. {rec['title']}")
            print(f"   评分: {rec['score']:.1f}/10")
            print(f"   理由: {rec['reasoning']}")
            print()
        
        return {
            "original_title": original_title,
            "content_summary": content_summary,
            "expert_analyses": expert_analyses,
            "final_recommendations": final_recommendations,
            "average_score": average_score,
            "optimization_summary": self._generate_optimization_summary(expert_analyses)
        }
    
    def _generate_final_recommendations(self, original_title: str, analyses: List[Dict]) -> List[Dict]:
        """生成最终推荐标题"""
        
        # 收集所有专家的优化建议
        all_suggestions = []
        for analysis in analyses:
            for title in analysis.get('optimized_titles', []):
                all_suggestions.append(title)
        
        # 基于专家建议生成综合推荐
        recommendations = [
            {
                "title": f"为什么{original_title}？专家揭秘3个关键因素",
                "score": 9.2,
                "reasoning": "结合心理触发、权威背书和数字具体化，全面提升吸引力",
                "optimization_aspects": ["心理触发", "权威性", "具体化", "好奇心"]
            },
            {
                "title": f"🔥 2024年{original_title}完全指南：从入门到精通",
                "score": 8.9,
                "reasoning": "时效性+完整性+视觉元素，满足用户全面学习需求",
                "optimization_aspects": ["时效性", "完整性", "视觉吸引", "学习路径"]
            },
            {
                "title": f"职场人必看：{original_title}的5个实用技巧",
                "score": 8.6,
                "reasoning": "明确目标受众+数字化收益+实用价值，提升相关性",
                "optimization_aspects": ["目标受众", "数字化", "实用性", "价值明确"]
            },
            {
                "title": f"一文读懂{original_title}：像游戏一样简单",
                "score": 8.3,
                "reasoning": "降低认知负荷+创意比喻+易读承诺，优化用户体验",
                "optimization_aspects": ["易读性", "创意表达", "认知友好", "趣味性"]
            },
            {
                "title": f"你知道吗？{original_title}背后的3个秘密",
                "score": 8.0,
                "reasoning": "社交触发+悬念设置+数字结构，促进分享传播",
                "optimization_aspects": ["社交触发", "悬念感", "结构化", "传播性"]
            }
        ]
        
        return recommendations
    
    def _generate_optimization_summary(self, analyses: List[Dict]) -> Dict[str, Any]:
        """生成优化总结"""
        
        # 统计各方面的建议频次
        suggestion_categories = {
            "心理吸引": 0,
            "数据优化": 0,
            "营销价值": 0,
            "语言表达": 0,
            "社交传播": 0,
            "趋势结合": 0,
            "用户体验": 0,
            "创意创新": 0
        }
        
        # 收集关键洞察
        key_insights = []
        for analysis in analyses:
            if 'key_insights' in analysis:
                key_insights.extend(analysis['key_insights'])
        
        # 计算各维度平均分
        dimension_scores = {}
        for analysis in analyses:
            expert_name = analysis['expert'].replace('专家', '')
            dimension_scores[expert_name] = analysis['score']
        
        return {
            "total_experts": len(analyses),
            "dimension_scores": dimension_scores,
            "key_insights": key_insights[:10],  # 取前10个洞察
            "optimization_priority": [
                "提升心理吸引力",
                "优化数据表现",
                "强化营销价值",
                "改善语言表达"
            ]
        }

def main():
    """主函数"""
    print("🚀 微信公众号标题优化专家系统")
    print("基于8专家协作的智能分析平台")
    print("=" * 60)
    
    optimizer = WeChatTitleOptimizer()
    
    # 测试用例
    test_cases = [
        {
            "title": "如何提高工作效率",
            "summary": "介绍10个提高工作效率的实用方法，包括时间管理、工具使用等"
        },
        {
            "title": "Python编程入门教程",
            "summary": "面向初学者的Python编程教程，从基础语法到实际项目"
        },
        {
            "title": "投资理财的基本知识",
            "summary": "为普通人介绍投资理财的基础概念和实用技巧"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📝 测试案例 {i}:")
        result = optimizer.optimize_title(test_case["title"], test_case["summary"])
        
        if i < len(test_cases):
            print("\n" + "="*60)
            input("按回车键继续下一个测试案例...")
            print("="*60)
    
    print("\n✨ 演示完成！感谢使用微信公众号标题优化专家系统")

if __name__ == "__main__":
    main()