#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复 OxyGent 依赖问题的脚本
"""

import subprocess
import sys
import os

def check_numpy_version():
    """检查 NumPy 版本"""
    try:
        import numpy as np
        version = np.__version__
        print(f"当前 NumPy 版本: {version}")
        
        # 检查是否是 2.0+ 版本
        major_version = int(version.split('.')[0])
        if major_version >= 2:
            print("⚠️  NumPy 2.0+ 与 OxyGent 存在兼容性问题")
            return True
        else:
            print("✅ NumPy 版本兼容")
            return False
    except ImportError:
        print("❌ NumPy 未安装")
        return False

def downgrade_numpy():
    """降级 NumPy 到兼容版本"""
    print("🔧 尝试降级 NumPy 到兼容版本...")
    
    try:
        # 卸载当前 NumPy
        result1 = subprocess.run([
            sys.executable, "-m", "pip", "uninstall", "numpy", "-y"
        ], capture_output=True, text=True)
        
        if result1.returncode == 0:
            print("✅ 成功卸载当前 NumPy")
        
        # 安装兼容版本
        result2 = subprocess.run([
            sys.executable, "-m", "pip", "install", "numpy<2.0"
        ], capture_output=True, text=True)
        
        if result2.returncode == 0:
            print("✅ 成功安装兼容版本的 NumPy")
            return True
        else:
            print("❌ NumPy 安装失败")
            print(f"错误信息: {result2.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ 降级过程出错: {e}")
        return False

def install_compatible_packages():
    """安装兼容的包版本"""
    print("📦 安装兼容的包版本...")
    
    compatible_packages = [
        "numpy<2.0",
        "elasticsearch<8.0",
        "oxygent>=0.1.0"
    ]
    
    for package in compatible_packages:
        try:
            print(f"安装 {package}...")
            result = subprocess.run([
                sys.executable, "-m", "pip", "install", package
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"✅ {package} 安装成功")
            else:
                print(f"❌ {package} 安装失败: {result.stderr}")
                
        except Exception as e:
            print(f"❌ 安装 {package} 时出错: {e}")

def test_oxygent_import():
    """测试 OxyGent 导入"""
    print("🧪 测试 OxyGent 导入...")
    
    try:
        from oxygent import Agent, MAS, Message, Role, OxySpace
        print("✅ OxyGent 导入成功！")
        return True
    except ImportError as e:
        print(f"❌ OxyGent 导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 其他错误: {e}")
        return False

def create_virtual_env_script():
    """创建虚拟环境脚本"""
    script_content = """#!/bin/bash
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
"""
    
    with open("create_oxygent_env.sh", "w") as f:
        f.write(script_content)
    
    # 设置执行权限
    os.chmod("create_oxygent_env.sh", 0o755)
    print("📝 已创建虚拟环境脚本: create_oxygent_env.sh")

def main():
    """主函数"""
    print("🔧 OxyGent 依赖修复工具")
    print("=" * 40)
    
    # 检查 NumPy 版本
    needs_fix = check_numpy_version()
    
    if needs_fix:
        print("\n🛠️  修复选项:")
        print("1. 自动降级 NumPy (可能影响其他包)")
        print("2. 创建独立虚拟环境 (推荐)")
        print("3. 手动修复")
        print("0. 退出")
        
        choice = input("\n请选择修复方式 (0-3): ").strip()
        
        if choice == "1":
            if downgrade_numpy():
                test_oxygent_import()
            else:
                print("❌ 自动修复失败")
                
        elif choice == "2":
            create_virtual_env_script()
            print("\n💡 请运行以下命令创建独立环境:")
            print("   bash create_oxygent_env.sh")
            
        elif choice == "3":
            print("\n📋 手动修复步骤:")
            print("1. 创建新的虚拟环境:")
            print("   python -m venv oxygent_env")
            print("   source oxygent_env/bin/activate  # Linux/Mac")
            print("   oxygent_env\\Scripts\\activate     # Windows")
            print()
            print("2. 安装兼容版本:")
            print("   pip install numpy==1.24.3")
            print("   pip install elasticsearch==7.17.9")
            print("   pip install oxygent>=0.1.0")
            print()
            print("3. 测试导入:")
            print("   python -c \"from oxygent import Agent, MAS\"")
            
        else:
            print("👋 退出修复工具")
    else:
        # 直接测试导入
        if test_oxygent_import():
            print("🎉 OxyGent 环境正常，可以直接使用！")
            print("💡 运行命令: python oxygent_web_service.py")
        else:
            print("❌ 存在其他问题，建议创建独立环境")
            create_virtual_env_script()

if __name__ == "__main__":
    main()