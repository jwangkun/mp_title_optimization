#!/bin/bash
# 创建 OxyGent 兼容的虚拟环境

echo "🚀 创建 OxyGent 兼容环境..."

# 创建虚拟环境
python -m venv oxygent_env

# 激活虚拟环境
source oxygent_env/bin/activate

# 安装兼容版本的包
pip install numpy==1.24.3
pip install elasticsearch==7.17.9
pip install oxygent>=0.1.0
pip install jieba
pip install streamlit
pip install python-dotenv

echo "✅ 环境创建完成！"
echo "💡 使用方法："
echo "   source oxygent_env/bin/activate"
echo "   python oxygent_web_service.py"
