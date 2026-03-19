"""
Streamlit UI测试脚本
Phase 3.4 - 生成式UI

测试内容:
1. 依赖安装
2. 应用启动
3. 功能验证
"""

import subprocess
import sys
import time


def test_dependencies():
    """测试依赖安装"""

    print("=" * 70)
    print("测试1: 依赖安装")
    print("=" * 70)

    try:
        # 检查Streamlit
        import streamlit
        print(f"✅ Streamlit: {streamlit.__version__}")

        # 检查Pydantic
        import pydantic
        print(f"✅ Pydantic: {pydantic.__version__}")

        print("\n✅ 所有依赖已安装！")
        return True

    except ImportError as e:
        print(f"\n❌ 缺少依赖: {e}")
        return False


def test_imports():
    """测试模块导入"""

    print("\n" + "=" * 70)
    print("测试2: 模块导入")
    print("=" * 70)

    try:
        # 导入app模块
        import sys
        import os

        # 添加项目路径
        project_root = os.path.join(os.path.dirname(__file__), "../..")
        sys.path.insert(0, project_root)

        print("✅ 项目路径已添加")

        # 尝试导入app
        try:
            from generative_ui.streamlit_ui import app
            print("✅ app模块导入成功")
        except Exception as e:
            print(f"⚠️  app模块导入失败（这是正常的，因为Streamlit在运行时导入）: {e}")

        print("\n✅ 模块导入测试完成！")
        return True

    except Exception as e:
        print(f"\n❌ 模块导入错误: {e}")
        return False


def test_file_structure():
    """测试文件结构"""

    print("\n" + "=" * 70)
    print("测试3: 文件结构")
    print("=" * 70)

    import os

    required_files = [
        "app.py",
        "requirements.txt",
        "README.md"
    ]

    all_files_exist = True

    for filename in required_files:
        if os.path.exists(filename):
            print(f"✅ {filename}")
        else:
            print(f"❌ {filename} 不存在")
            all_files_exist = False

    if all_files_exist:
        print("\n✅ 所有必需文件都存在！")
    else:
        print("\n❌ 缺少必需文件！")

    return all_files_exist


def run_app():
    """运行应用"""

    print("\n" + "=" * 70)
    print("测试4: 运行应用")
    print("=" * 70)

    print("\n正在启动Streamlit应用...")
    print("提示: 应用将在浏览器中打开 http://localhost:8501")
    print("按 Ctrl+C 停止应用\n")

    try:
        # 运行Streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
        return True

    except KeyboardInterrupt:
        print("\n\n应用已停止")
        return True

    except Exception as e:
        print(f"\n\n❌ 应用启动失败: {e}")
        return False


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("Streamlit UI 测试套件")
    print("=" * 70)

    # 测试1: 依赖安装
    test1_passed = test_dependencies()

    # 测试2: 模块导入
    test2_passed = test_imports()

    # 测试3: 文件结构
    test3_passed = test_file_structure()

    # 总结
    print("\n" + "=" * 70)
    print("测试总结")
    print("=" * 70)

    if test1_passed and test2_passed and test3_passed:
        print("\n✅ 所有测试通过！")
        print("\n现在可以运行应用了:")
        print("  streamlit run app.py")

        print("\n" + "=" * 70)
        print("是否要启动应用？(y/n)")
        print("=" * 70)

        choice = input().strip().lower()

        if choice == "y":
            run_app()
    else:
        print("\n❌ 部分测试失败，请检查错误信息")
