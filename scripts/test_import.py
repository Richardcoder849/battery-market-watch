#!/usr/bin/env python3
"""
测试导入和基本功能
"""

import sys
from pathlib import Path

# 添加当前目录到 Python 路径
sys.path.insert(0, str(Path(__file__).parent))

# 测试导入
try:
    from analyze_sentiment import generate_professional_insight, call_local_llm, generate_template_insight
    print("✅ 成功导入 analyze_sentiment 中的函数")
except ImportError as e:
    print(f"❌ 导入失败: {e}")
    sys.exit(1)

# 测试模板备用方案
test_news = {
    "title": "China Battery Subsidy Program",
    "title_zh": "中国电池补贴计划",
    "summary_original": "China announced a new subsidy program for battery manufacturing",
    "summary_zh": "中国宣布了新的电池制造补贴计划",
    "country": "中国",
    "type": "政策补贴",
    "sentiment": "利好",
    "impact": "直接刺激电池产品需求"
}

print("\n测试 generate_template_insight()...")
result = generate_template_insight(test_news)
print(f"✅ 生成的模板解读长度: {len(result)} 字")
print(f"内容摘要: {result[:100]}...")

print("\n测试 generate_professional_insight()...")
result2 = generate_professional_insight(test_news)
print(f"✅ 生成的解读长度: {len(result2)} 字")
print(f"内容摘要: {result2[:100]}...")

print("\n✅ 所有测试通过!")
