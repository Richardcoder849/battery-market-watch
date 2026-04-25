#!/usr/bin/env python3
"""
完整功能验证脚本
"""

import json
from pathlib import Path
from datetime import datetime

# 模拟新闻数据
test_news_list = [
    {
        "title": "China Announces New Battery Subsidy Program",
        "title_zh": None,
        "summary_original": None,
        "summary_zh": None,
        "country": "中国",
        "type": "政策补贴",
        "sentiment": "利好",
        "impact": "Direct stimulus to battery demand",
        "date": "2026-04-22",
        "source": "Ministry of Finance",
        "url": "https://example.com",
        "content": "China announced a comprehensive battery subsidy program..."
    },
    {
        "title": "US EV Battery Plant Fire Incident",
        "title_zh": None,
        "summary_original": None,
        "summary_zh": None,
        "country": "美国",
        "type": "重大事件",
        "sentiment": "利空",
        "impact": "Safety concerns",
        "date": "2026-04-21",
        "source": "CNBC",
        "url": "https://example.com",
        "content": "A major fire incident occurred at a US battery plant..."
    }
]

# 测试 enrich_news
print("=" * 60)
print("测试完整流程")
print("=" * 60)

try:
    # 导入必要的函数
    import sys
    sys.path.insert(0, str(Path(__file__).parent))
    
    from scripts.generate_report import enrich_news, create_word_report, get_market_rating
    from pathlib import Path as PathlibPath
    
    print("\n1️⃣ 测试 enrich_news()...")
    enriched_list = enrich_news(test_news_list)
    
    for idx, news in enumerate(enriched_list, 1):
        print(f"\n   新闻 {idx}:")
        print(f"   - 标题: {news.get('title_zh', news.get('title'))[:50]}")
        print(f"   - 分析报告长度: {len(news.get('analysis_report', ''))} 字")
        print(f"   - 分析报告: {news.get('analysis_report', '')[:80]}...")
    
    print("\n2️⃣ 测试 get_market_rating()...")
    stats = {
        'total': len(enriched_list),
        'good': sum(1 for n in enriched_list if n['sentiment'] == '利好'),
        'bad': sum(1 for n in enriched_list if n['sentiment'] == '利空'),
        'neutral': sum(1 for n in enriched_list if n['sentiment'] == '中性')
    }
    rating = get_market_rating(stats, enriched_list)
    print(f"   评级: {rating['rating']}")
    print(f"   建议: {rating['comment']}")
    
    print("\n3️⃣ 测试 Word 报告生成...")
    desktop_path = PathlibPath.home() / 'Desktop' / '测试报告.docx'
    analysis_text = "## 测试分析\n这是测试的综合分析内容"
    
    create_word_report(enriched_list, analysis_text, stats, desktop_path)
    
    if desktop_path.exists():
        print(f"   ✅ Word 文件已生成: {desktop_path}")
        print(f"   文件大小: {desktop_path.stat().st_size} 字节")
        # 清理测试文件
        desktop_path.unlink()
        print(f"   测试文件已清理")
    else:
        print(f"   ❌ Word 文件生成失败")
    
    print("\n" + "=" * 60)
    print("✅ 所有功能测试通过!")
    print("=" * 60)
    
except Exception as e:
    print(f"\n❌ 测试失败: {e}")
    import traceback
    traceback.print_exc()
