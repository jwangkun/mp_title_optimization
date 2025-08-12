#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号标题优化专家系统 - 统一启动器
支持多种运行模式和自动依赖检测
"""

import asyncio
import sys
import os
import subprocess
from typing import Dict, Any, Optional

class SystemLauncher:
    """系统启动器"""
    
    def __init__(self):
        self.available_modes = {}
        self._check_dependencies()
    
    def _check_dependencies(self):
        """检查依赖和可用模式"""
        
        # 检查基础依赖
        basic_deps = ['jieba']
        basic_available = all(self._check_import(dep) for dep in basic_deps)
        
        # 检查 OxyGent
        oxygent_available = self._check_import('oxygent')
        
        # 检查 OpenAI
        openai_available = self._check_import('openai')
        
        # 设置可用模式
        self.available_modes = {
            'simple': {
                'name': '简化演示',
                'description': '纯Python实现，无外部依赖',
                'available': basic_available,
                'script': 'simple_demo.py',
                'function': self._run_simple
            },
            'visual': {
                'name': 'OxyGent可视化',
                'description': '完整的可视化调试界面',
                'available': oxygent_available and basic_available,
                'script': 'visual_demo.py',
                'function': self._run_visual
            },
            'demo': {
                'name': '交互式演示',
                'description': 'OxyGent交互式命令行演示',
                'available': oxygent_available and basic_available,
                'script': 'oxygent_demo.py',
                'function': self._run_demo
            },
            'test': {
                'name': '系统测试',
                'description': '完整的系统功能测试',
                'available': oxygent_available and basic_available,
                'script': 'test_oxygent_system.py',
                'function': self._run_test
            },
            'web': {
                'name': 'Web界面',
                'description': 'Streamlit Web界面',
                'available': self._check_import('streamlit') and basic_available,
                'script': 'web_interface.py',
                'function': self._run_web
            }
        }
    
    def _check_import(self, module_name: str) -> bool:
        """检查模块是否可导入"""
        try:
            if module_name == 'oxygent':
                # 特殊处理 OxyGent，因为它可能有依赖冲突
                import oxygent
                # 尝试导入核心组件
                from oxygent import Agent, MAS, Message, Role
                return True
            else:
                __import__(module_name)
                return True
        except (ImportError, AttributeError, Exception):
            return False
    
    def display_welcome(self):
        """显示欢迎信息"""
        print("🚀 微信公众号标题优化专家系统")
        print("基于多智能体协作的智能标题优化平台")
        print("=" * 60)
        print("✨ 系统特色:")
        print("   • 8位专业领域专家协作分析")
        print("   • 多维度标题优化评估")
        print("   • 实时可视化调试界面")
        print("   • 支持多种内容类型和受众")
        print("=" * 60)
    
    def display_modes(self):
        """显示可用模式"""
        print("\n📋 可用运行模式:")
        print("-" * 40)
        
        for i, (mode_key, mode_info) in enumerate(self.available_modes.items(), 1):
            status = "✅" if mode_info['available'] else "❌"
            print(f"{i}. {status} {mode_info['name']}")
            print(f"   {mode_info['description']}")
            if not mode_info['available']:
                print(f"   💡 需要安装相关依赖")
            print()
        
        print("0. 👋 退出程序")
        print("-" * 40)
    
    def get_recommended_mode(self) -> str:
        """获取推荐模式"""
        # 按优先级推荐
        priority = ['visual', 'demo', 'simple', 'web', 'test']
        
        for mode in priority:
            if self.available_modes[mode]['available']:
                return mode
        
        return 'simple'  # 默认返回简化模式
    
    async def _run_simple(self):
        """运行简化演示"""
        try:
            # 直接导入并运行，避免subprocess的问题
            import simple_demo
            await simple_demo.main() if hasattr(simple_demo, 'main') else simple_demo.main()
            return True
        except Exception as e:
            print(f"❌ 简化演示启动失败: {e}")
            # 备用方案：使用subprocess
            try:
                result = subprocess.run([sys.executable, "simple_demo.py"], 
                                      capture_output=False, text=True)
                return result.returncode == 0
            except Exception as e2:
                print(f"❌ 备用启动方案也失败: {e2}")
                return False
    
    async def _run_visual(self):
        """运行可视化界面"""
        try:
            from visual_demo import main as visual_main
            await visual_main()
            return True
        except ImportError as e:
            print(f"❌ 可视化模块导入失败: {e}")
            return False
        except Exception as e:
            print(f"❌ 可视化界面启动失败: {e}")
            return False
    
    async def _run_demo(self):
        """运行交互式演示"""
        try:
            from oxygent_demo import main as demo_main
            await demo_main()
            return True
        except ImportError as e:
            print(f"❌ 演示模块导入失败: {e}")
            return False
        except Exception as e:
            print(f"❌ 交互式演示启动失败: {e}")
            return False
    
    async def _run_test(self):
        """运行系统测试"""
        try:
            from test_oxygent_system import main as test_main
            result = await test_main()
            return result == 0
        except ImportError as e:
            print(f"❌ 测试模块导入失败: {e}")
            return False
        except Exception as e:
            print(f"❌ 系统测试启动失败: {e}")
            return False
    
    async def _run_web(self):
        """运行Web界面"""
        try:
            result = subprocess.run([
                sys.executable, "-m", "streamlit", "run", "web_interface.py"
            ], capture_output=False, text=True)
            return result.returncode == 0
        except Exception as e:
            print(f"❌ Web界面启动失败: {e}")
            return False
    
    def install_dependencies(self):
        """安装依赖"""
        print("\n🔧 安装依赖包...")
        
        try:
            result = subprocess.run([
                sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ 依赖安装成功")
                print("🔄 重新检测依赖...")
                self._check_dependencies()
                return True
            else:
                print("❌ 依赖安装失败")
                print(f"错误信息: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ 安装过程出错: {e}")
            return False
    
    def show_dependency_info(self):
        """显示依赖信息"""
        print("\n📦 依赖状态:")
        print("-" * 30)
        
        deps = {
            'jieba': '中文分词库',
            'oxygent': 'OxyGent多智能体框架',
            'openai': 'OpenAI API客户端',
            'streamlit': 'Web界面框架',
            'python-dotenv': '环境变量管理'
        }
        
        for dep, desc in deps.items():
            status = "✅" if self._check_import(dep) else "❌"
            print(f"{status} {dep:<15} - {desc}")
        
        print("\n💡 安装建议:")
        print("   pip install -r requirements.txt")
    
    async def run_interactive(self):
        """交互式运行"""
        self.display_welcome()
        
        while True:
            self.display_modes()
            
            try:
                choice = input("\n请选择运行模式 (0-5): ").strip()
                
                if choice == "0":
                    print("👋 感谢使用，再见！")
                    break
                
                # 特殊选项
                if choice.lower() == 'deps':
                    self.show_dependency_info()
                    continue
                elif choice.lower() == 'install':
                    self.install_dependencies()
                    continue
                
                # 转换选择
                mode_keys = list(self.available_modes.keys())
                try:
                    mode_index = int(choice) - 1
                    if 0 <= mode_index < len(mode_keys):
                        mode_key = mode_keys[mode_index]
                    else:
                        print("❌ 无效选择")
                        continue
                except ValueError:
                    print("❌ 请输入有效数字")
                    continue
                
                mode_info = self.available_modes[mode_key]
                
                if not mode_info['available']:
                    print(f"❌ {mode_info['name']} 不可用")
                    print("💡 输入 'install' 安装依赖或 'deps' 查看依赖状态")
                    continue
                
                print(f"\n🚀 启动 {mode_info['name']}...")
                print("-" * 40)
                
                success = await mode_info['function']()
                
                if success:
                    print(f"\n✅ {mode_info['name']} 执行完成")
                else:
                    print(f"\n❌ {mode_info['name']} 执行失败")
                
                input("\n按回车键返回主菜单...")
                
            except KeyboardInterrupt:
                print("\n👋 程序被用户中断")
                break
            except Exception as e:
                print(f"❌ 发生错误: {e}")
                input("按回车键继续...")
    
    async def run_direct(self, mode: str):
        """直接运行指定模式"""
        if mode not in self.available_modes:
            print(f"❌ 未知模式: {mode}")
            print(f"💡 可用模式: {', '.join(self.available_modes.keys())}")
            return False
        
        mode_info = self.available_modes[mode]
        
        if not mode_info['available']:
            print(f"❌ {mode_info['name']} 不可用，缺少依赖")
            print("💡 请先安装依赖: pip install -r requirements.txt")
            return False
        
        print(f"🚀 启动 {mode_info['name']}...")
        return await mode_info['function']()

async def main():
    """主函数"""
    launcher = SystemLauncher()
    
    # 检查命令行参数
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        
        # 特殊命令
        if mode == 'help':
            launcher.display_welcome()
            launcher.display_modes()
            launcher.show_dependency_info()
            return
        elif mode == 'install':
            launcher.install_dependencies()
            return
        elif mode == 'deps':
            launcher.show_dependency_info()
            return
        
        # 运行指定模式
        success = await launcher.run_direct(mode)
        return 0 if success else 1
    else:
        # 交互式模式
        await launcher.run_interactive()
        return 0

if __name__ == "__main__":
    try:
        exit_code = asyncio.run(main())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n👋 程序被用户中断")
        sys.exit(0)
    except Exception as e:
        print(f"\n💥 发生未预期错误: {e}")
        sys.exit(1)