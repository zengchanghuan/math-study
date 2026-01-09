#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微积分学习环境测试脚本
可以在 Cursor 中直接运行此脚本来测试环境
"""

print("="*60)
print("微积分学习环境测试")
print("="*60)

# 测试 1: 导入必要的库
print("\n【测试 1】导入必要的库")
print("-" * 60)
import sys
print(f"Python 版本: {sys.version.split()[0]}")

libraries = {
    'sympy': 'SymPy',
    'numpy': 'NumPy',
    'matplotlib': 'Matplotlib',
    'scipy': 'SciPy',
    'sklearn': 'scikit-learn'
}

results = {}
for module_name, display_name in libraries.items():
    try:
        module = __import__(module_name)
        version = getattr(module, '__version__', '未知版本')
        print(f"✓ {display_name} 版本: {version}")
        results[module_name] = True
    except ImportError as e:
        print(f"✗ {display_name} 导入失败: {e}")
        results[module_name] = False

# 测试 2: SymPy 符号运算
print("\n【测试 2】SymPy 符号运算")
print("-" * 60)
if results.get('sympy'):
    try:
        import sympy as sp
        x = sp.Symbol('x')
        
        # 测试基本运算
        expr = x**2 + 2*x + 1
        print(f"表达式: {expr}")
        print(f"展开: {sp.expand(expr)}")
        print(f"因式分解: {sp.factor(expr)}")
        
        # 测试求导
        f = x**3 + 2*x**2 + x
        df = sp.diff(f, x)
        print(f"\n函数: f(x) = {f}")
        print(f"导数: f'(x) = {df}")
        
        # 测试求积分
        integral = sp.integrate(x**2, x)
        print(f"\n积分: ∫x²dx = {integral} + C")
        print("✓ SymPy 符号运算测试通过")
    except Exception as e:
        print(f"✗ SymPy 测试失败: {e}")
else:
    print("⚠ 跳过 SymPy 测试（未安装）")

# 测试 3: NumPy 数值计算
print("\n【测试 3】NumPy 数值计算")
print("-" * 60)
if results.get('numpy'):
    try:
        import numpy as np
        arr = np.array([1, 2, 3, 4, 5])
        print(f"数组: {arr}")
        print(f"数组形状: {arr.shape}")
        print(f"数组类型: {arr.dtype}")
        
        x = np.linspace(0, 10, 100)
        y = x**2
        print(f"\n生成 0 到 10 的 100 个点")
        print(f"y = x² 的前 5 个值: {y[:5]}")
        print(f"y = x² 的后 5 个值: {y[-5:]}")
        print("✓ NumPy 数值计算测试通过")
    except Exception as e:
        print(f"✗ NumPy 测试失败: {e}")
else:
    print("⚠ 跳过 NumPy 测试（未安装）")

# 测试 4: Matplotlib 绘图（仅测试导入，不实际绘图）
print("\n【测试 4】Matplotlib 绘图功能")
print("-" * 60)
if results.get('matplotlib'):
    try:
        import matplotlib
        print(f"✓ Matplotlib 版本: {matplotlib.__version__}")
        print("✓ Matplotlib 绘图功能可用（在 notebook 中可正常绘图）")
    except Exception as e:
        print(f"✗ Matplotlib 测试失败: {e}")
else:
    print("⚠ 跳过 Matplotlib 测试（未安装）")

# 测试总结
print("\n" + "="*60)
print("测试结果总结")
print("="*60)

all_passed = all(results.values())
if all_passed:
    print("✓ 所有库都已安装，环境配置正确！")
    print("可以开始微积分学习了！")
else:
    print("⚠ 部分库未安装，请运行以下命令安装依赖：")
    print("  pip install -r requirements.txt")
    print("\n或者使用虚拟环境：")
    print("  python3 -m venv venv")
    print("  source venv/bin/activate  # macOS/Linux")
    print("  pip install -r requirements.txt")
    
    print("\n已安装的库：")
    for module_name, display_name in libraries.items():
        status = "✓" if results[module_name] else "✗"
        print(f"  {status} {display_name}")

print("="*60)
