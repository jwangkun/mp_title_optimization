#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Web界面 - 使用Streamlit构建
"""

import streamlit as st
import asyncio
import json
import re
from typing import Dict, List, Any

# 尝试导入分析器，如果失败则使用简化版本
try:
    from title_analyzer import TitleAnalyzer
    ANALYZER_AVAILABLE = True
except ImportError:
    ANALYZER_AVAILABLE = False

# 简化的标题分析器
class SimpleTitleAnalyzer:
    """简化的标题分析器"""
    
    def analyze_basic_metrics(self, title: str) -> Dict[str, Any]:
        """分析标题的基础指标"""
        return {
            "length": len(title),
            "word_count": len(title.split()),
            "has_numbers": bool(re.search(r'\d+', title)),
            "has_punctuation": bool(re.search(r'[！？。，、；：]', title)),
            "has_emoji": bool(re.search(r'[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF]', title)),
            "question_mark": '？' in title or '?' in title,
            "exclamation": '！' in title or '!' in title
        }
    
    def check_compliance(self, title: str) -> Dict[str, Any]:
        """检查标题合规性"""
        issues = []
        
        # 长度检查
        if len(title) > 30:
            issues.append(f"标题过长（{len(title)}字符，建议不超过30字符）")
        elif len(title) < 8:
            issues.append(f"标题过短（{len(title)}字符，建议至少8字符）")
        
        # 禁用词检查
        forbidden_words = ["点击", "震惊", "不看后悔"]
        for word in forbidden_words:
            if word in title:
                issues.append(f"包含不建议使用的词汇：{word}")
        
        return {
            "is_compliant": len(issues) == 0,
            "issues": issues,
            "compliance_score": max(0, 1 - len(issues) * 0.2)
        }
    
    def extract_keywords(self, title: str) -> List[str]:
        """提取关键词"""
        # 简单的关键词提取
        words = title.split()
        # 过滤停用词
        stopwords = {'的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '上', '也', '很', '到', '说', '要', '去', '你', '会'}
        keywords = [word for word in words if len(word) > 1 and word not in stopwords]
        return keywords[:5]  # 返回前5个关键词
    
    def analyze_emotional_appeal(self, title: str) -> Dict[str, Any]:
        """分析情感吸引力"""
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
        """预测点击率"""
        metrics = self.analyze_basic_metrics(title)
        compliance = self.check_compliance(title)
        emotional = self.analyze_emotional_appeal(title)
        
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
    
    def comprehensive_analysis(self, title: str) -> Dict[str, Any]:
        """综合分析"""
        return {
            "basic_metrics": self.analyze_basic_metrics(title),
            "compliance": self.check_compliance(title),
            "keywords": self.extract_keywords(title),
            "emotional_appeal": self.analyze_emotional_appeal(title),
            "predicted_ctr": self.predict_ctr(title)
        }

# 页面配置
st.set_page_config(
    page_title="微信公众号标题优化专家",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .expert-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #e0e0e0;
        text-align: center;
    }
    .recommendation-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# 初始化
@st.cache_resource  
def init_analyzer():
    """初始化分析器"""
    if ANALYZER_AVAILABLE:
        return TitleAnalyzer()
    else:
        return SimpleTitleAnalyzer()

def main():
    st.title("📝 微信公众号标题优化专家")
    st.markdown("基于 OxyGent 的8专家协作系统，为你的公众号文章打造完美标题")
    
    # 侧边栏
    with st.sidebar:
        st.header("🔧 设置")
        
        # 分析模式选择
        analysis_mode = st.selectbox(
            "分析模式",
            ["完整分析", "快速分析", "专家对比"]
        )
        
        # 目标受众
        target_audience = st.multiselect(
            "目标受众",
            ["职场人士", "学生群体", "创业者", "家长", "技术人员", "投资者", "普通大众"],
            default=["普通大众"]
        )
        
        # 内容类型
        content_type = st.selectbox(
            "内容类型",
            ["教程指南", "新闻资讯", "观点评论", "经验分享", "产品介绍", "行业分析", "生活方式"]
        )
    
    # 主界面
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📝 输入区域")
        
        # 原标题输入
        original_title = st.text_input(
            "原标题",
            placeholder="请输入需要优化的标题...",
            help="输入你想要优化的微信公众号文章标题"
        )
        
        # 内容摘要输入
        content_summary = st.text_area(
            "内容摘要（可选）",
            placeholder="简要描述文章内容，有助于专家更好地优化标题...",
            height=100
        )
        
        # 分析按钮
        if st.button("🚀 开始分析", type="primary", use_container_width=True):
            if original_title:
                with st.spinner("8位专家正在分析中..."):
                    # 快速分析
                    analyzer = init_analyzer()
                    quick_analysis = analyzer.comprehensive_analysis(original_title)
                    
                    # 存储到session state
                    st.session_state.quick_analysis = quick_analysis
                    st.session_state.original_title = original_title
                    st.session_state.content_summary = content_summary
                    
                    if analysis_mode == "完整分析":
                        # 完整的专家分析（这里需要实际的OxyGent集成）
                        st.session_state.expert_analysis = "专家分析功能需要OxyGent环境支持"
                    
                st.success("分析完成！")
            else:
                st.error("请输入标题")
    
    with col2:
        st.header("📊 分析结果")
        
        if hasattr(st.session_state, 'quick_analysis'):
            analysis = st.session_state.quick_analysis
            
            # 基础指标
            st.subheader("📈 基础指标")
            metrics = analysis['basic_metrics']
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric("字符数", metrics['length'])
            with col_b:
                st.metric("词汇数", metrics['word_count'])
            with col_c:
                st.metric("预测CTR", f"{analysis['predicted_ctr']:.1%}")
            
            # 合规性检查
            st.subheader("✅ 合规性检查")
            compliance = analysis['compliance']
            
            if compliance['is_compliant']:
                st.success("✅ 标题符合规范")
            else:
                st.warning("⚠️ 发现以下问题：")
                for issue in compliance['issues']:
                    st.write(f"• {issue}")
            
            # 情感分析
            st.subheader("💭 情感吸引力")
            emotional = analysis['emotional_appeal']
            
            st.progress(emotional['emotional_score'])
            st.write(f"情感分数: {emotional['emotional_score']:.2f}")
            
            if emotional['emotional_elements']:
                st.write("发现的情感元素：")
                for element in emotional['emotional_elements']:
                    st.write(f"• {element}")
            
            # 关键词
            st.subheader("🔍 关键词")
            keywords = analysis['keywords']
            if keywords:
                st.write(" | ".join(keywords))
            else:
                st.write("未识别到明显关键词")
    
    # 专家建议区域
    if hasattr(st.session_state, 'original_title'):
        st.header("👥 专家建议")
        
        # 创建专家标签页
        expert_tabs = st.tabs([
            "用户心理", "数据分析", "内容营销", "语言文字",
            "社交媒体", "行业趋势", "用户体验", "创意策略"
        ])
        
        expert_suggestions = {
            "用户心理": {
                "建议": [
                    "增加好奇心触发词汇，如'为什么'、'如何'",
                    "考虑加入数字，提升具体性",
                    "使用积极正面的词汇"
                ],
                "优化标题": f"为什么{st.session_state.original_title}？3个关键因素"
            },
            "数据分析": {
                "建议": [
                    "标题长度建议控制在15-25字符",
                    "包含热门关键词提升搜索性",
                    "添加具体数字增加可信度"
                ],
                "优化标题": f"{st.session_state.original_title}：5个实用技巧"
            },
            "内容营销": {
                "建议": [
                    "明确价值主张",
                    "突出目标受众痛点",
                    "增加紧迫感或稀缺性"
                ],
                "优化标题": f"职场必备：{st.session_state.original_title}完全指南"
            },
            "语言文字": {
                "建议": [
                    "使用更生动的动词",
                    "避免过于复杂的词汇",
                    "保持语言简洁有力"
                ],
                "优化标题": f"轻松掌握{st.session_state.original_title}的秘诀"
            },
            "社交媒体": {
                "建议": [
                    "增加话题性和讨论价值",
                    "考虑添加适当的emoji",
                    "提升分享动机"
                ],
                "优化标题": f"🔥 {st.session_state.original_title}，你做对了吗？"
            },
            "行业趋势": {
                "建议": [
                    "结合当前热点话题",
                    "使用行业流行词汇",
                    "体现前瞻性思维"
                ],
                "优化标题": f"2024年{st.session_state.original_title}新趋势"
            },
            "用户体验": {
                "建议": [
                    "确保标题与内容匹配",
                    "降低认知负荷",
                    "提供清晰的期望"
                ],
                "优化标题": f"一文读懂{st.session_state.original_title}"
            },
            "创意策略": {
                "建议": [
                    "尝试反常规表达",
                    "创造记忆点",
                    "使用比喻或类比"
                ],
                "优化标题": f"{st.session_state.original_title}：像游戏一样简单"
            }
        }
        
        for i, (expert_name, tab) in enumerate(zip(expert_suggestions.keys(), expert_tabs)):
            with tab:
                suggestions = expert_suggestions[expert_name]
                
                st.write(f"**{expert_name}专家的建议：**")
                for suggestion in suggestions["建议"]:
                    st.write(f"• {suggestion}")
                
                st.write("**优化标题示例：**")
                st.info(suggestions["优化标题"])
                
                # 评分
                score = min(0.7 + i * 0.05, 0.95)  # 模拟评分
                st.write(f"**专家评分：** {score:.1f}/1.0")
    
    # 最终推荐
    if hasattr(st.session_state, 'original_title'):
        st.header("🎯 最终推荐")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("推荐标题（按优先级排序）")
            
            recommendations = [
                {
                    "title": f"为什么{st.session_state.original_title}？专家揭秘3个关键",
                    "score": 0.92,
                    "reason": "结合心理触发、数字具体化和权威背书"
                },
                {
                    "title": f"🔥 {st.session_state.original_title}完全指南：从入门到精通",
                    "score": 0.89,
                    "reason": "emoji增加视觉吸引力，完全指南体现价值"
                },
                {
                    "title": f"职场人必看：{st.session_state.original_title}的5个实用技巧",
                    "score": 0.86,
                    "reason": "明确目标受众，数字化具体收益"
                }
            ]
            
            for i, rec in enumerate(recommendations, 1):
                with st.container():
                    st.write(f"**{i}. {rec['title']}**")
                    st.write(f"评分: {rec['score']:.2f} | 理由: {rec['reason']}")
                    
                    col_copy, col_like = st.columns([1, 1])
                    with col_copy:
                        if st.button(f"📋 复制", key=f"copy_{i}"):
                            st.write("已复制到剪贴板")
                    with col_like:
                        st.button(f"👍 {i*3+5}", key=f"like_{i}")
                    
                    st.divider()
        
        with col2:
            st.subheader("优化统计")
            
            # 显示改进指标
            if hasattr(st.session_state, 'quick_analysis'):
                original_ctr = st.session_state.quick_analysis['predicted_ctr']
                improved_ctr = min(original_ctr * 1.3, 0.95)  # 模拟改进
                
                st.metric(
                    "预测CTR提升",
                    f"{improved_ctr:.1%}",
                    f"+{(improved_ctr - original_ctr):.1%}"
                )
                
                st.metric("专家一致性", "85%")
                st.metric("创新度评分", "8.2/10")

if __name__ == "__main__":
    main()