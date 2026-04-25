version = 1

trigger = """
每周五 09:00 自动触发，或手动执行 "运行电池市场监控"
"""

workflow "电池市场动态监控" {
  stage "search" {
    script = "scripts/search_news.py"
    description = "搜索五国电池行业相关新闻"
  }

  stage "fetch" {
    script = "scripts/fetch_detail.py"
    description = "抓取新闻详情并分类"
    depends_on = ["search"]
  }

  stage "analyze" {
    script = "scripts/analyze_sentiment.py"
    description = "情感分析和影响评估"
    depends_on = ["fetch"]
  }

  stage "report" {
    script = "scripts/generate_report.py"
    description = "生成周报(Markdown + Word)"
    depends_on = ["analyze"]
  }
}
