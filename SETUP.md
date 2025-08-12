# ModelScope GLM-4.5 集成设置指南

## 概述

本项目现已支持 ModelScope 的 GLM-4.5 模型，通过 OpenAI 兼容接口提供强大的 AI 标题优化功能。

## 功能特性

- ✅ 支持 ModelScope GLM-4.5 大语言模型
- ✅ OpenAI 兼容接口，易于集成
- ✅ 8位专家协作分析
- ✅ 批量请求支持
- ✅ 交互式和演示模式
- ✅ 向下兼容原有功能

## 安装依赖

```bash
pip install -r requirements.txt
```

主要新增依赖：
- `openai>=1.0.0` - OpenAI 客户端库

## 配置 API Key

### 方法1：修改配置文件

编辑 `config.py` 文件，找到 `MODELSCOPE_CONFIG` 部分：

```python
MODELSCOPE_CONFIG = {
    "base_url": "https://api-inference.modelscope.cn/v1",
    "model": "ZhipuAI/GLM-4.5",
    "api_key": "your-api-key-here",  # 替换为你的实际 API Key
    "temperature": 0.7,
    "max_tokens": 2000,
    "timeout": 30
}
```

### 方法2：环境变量 (推荐)

创建 `.env` 文件：

```bash
MODELSCOPE_API_KEY=your-actual-api-key-here
```

然后修改 `config.py` 使用环境变量：

```python
import os
from dotenv import load_dotenv

load_dotenv()

MODELSCOPE_CONFIG = {
    "base_url": "https://api-inference.modelscope.cn/v1",
    "model": "ZhipuAI/GLM-4.5", 
    "api_key": os.getenv("MODELSCOPE_API_KEY", "your-api-key-here"),
    "temperature": 0.7,
    "max_tokens": 2000,
    "timeout": 30
}
```

## 获取 API Key

1. 访问 [ModelScope](https://www.modelscope.cn/)
2. 注册并登录账户
3. 进入 API 管理页面
4. 创建新的 API Key
5. 复制 API Key 到配置文件

## 使用方法

### 1. 快速测试连接

```bash
python test_modelscope.py
```

### 2. 运行演示程序

```bash
# 主菜单模式
python demo.py

# 直接运行 AI 演示
python demo.py ai

# 交互式 AI 模式
python demo.py ai-interactive

# 测试连接
python demo.py test
```

### 3. 在代码中使用

```python
import asyncio
from wechat_title_optimizer import optimize_title_quick

async def main():
    result = await optimize_title_quick(
        title="如何提高工作效率",
        content_summary="介绍提升工作效率的方法",
        provider="modelscope"
    )
    
    print(f"最佳推荐: {result['final_recommendations'][0]['title']}")

asyncio.run(main())
```

### 4. 使用统一客户端

```python
import asyncio
from openai_client import llm_client

async def main():
    result = await llm_client.completion(
        prompt="请优化这个标题：如何学习Python",
        provider="modelscope",
        temperature=0.7,
        max_tokens=1000
    )
    
    if result["success"]:
        print(result["content"])
    else:
        print(f"错误: {result['error']}")

asyncio.run(main())
```

## 项目结构

```
├── config.py                 # 配置文件 (包含 ModelScope 配置)
├── openai_client.py          # OpenAI 兼容客户端
├── wechat_title_optimizer.py # 标题优化器 (支持 LLM)
├── demo.py                   # 演示程序 (多模式支持)
├── test_modelscope.py        # ModelScope 测试脚本
├── title_analyzer.py         # 标题分析工具
├── web_interface.py          # Web 界面
└── requirements.txt          # 依赖列表
```

## 专家系统

ModelScope 版本包含以下 AI 专家：

1. **用户心理专家** - 分析心理吸引力和情感触发
2. **数据分析专家** - 基于数据预测点击率和传播效果
3. **内容营销专家** - 优化商业价值和转化潜力
4. **语言文字专家** - 提升语言表达和文字技巧
5. **社交媒体专家** - 增强社交传播效果
6. **综合分析专家** - 整合所有专家意见提供最终方案

## 性能优化

- 支持批量请求处理
- 异步并发调用
- 智能错误重试
- 结果缓存机制

## 故障排除

### 常见问题

1. **连接失败**
   - 检查网络连接
   - 确认 API Key 正确
   - 验证 ModelScope 服务状态

2. **导入错误**
   - 确认已安装所有依赖
   - 检查 Python 版本 (推荐 3.8+)

3. **API 调用失败**
   - 检查 API Key 权限
   - 确认请求参数格式
   - 查看错误日志详情

### 调试模式

启用详细日志：

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 更新日志

### v2.0.0
- ✅ 新增 ModelScope GLM-4.5 支持
- ✅ OpenAI 兼容接口集成
- ✅ 多模式演示程序
- ✅ 批量处理功能
- ✅ 交互式 AI 模式

### v1.0.0
- ✅ 基础标题分析功能
- ✅ 8专家模拟系统
- ✅ Web 界面支持

## 许可证

本项目采用 MIT 许可证。

## 支持

如有问题，请：
1. 查看本文档的故障排除部分
2. 检查 GitHub Issues
3. 提交新的 Issue 描述问题

---

🎉 现在你可以使用强大的 AI 来优化微信公众号标题了！