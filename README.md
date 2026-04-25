# Battery Market Watch 🔋

> 电池行业国际市场动态监控系统

## 功能

监控中国、美国、印度、俄罗斯、韩国五国的电池行业动态：

- **政策补贴** — 补贴政策、税收优惠、扶持计划
- **法规动态** — 电池法规、安全标准、进出口限制
- **安全事件** — 电池火灾、召回、事故
- **行业投资** — 扩产计划、新建工厂、并购

## 特点

- 三层数据策略：官方 RSS → Google News RSS → 搜索引擎兜底
- 非中文新闻保留原文摘要 + 中文翻译
- 每条新闻带单条行业解读
- 生成证券研究简报风格的周报（Markdown + Word）

## 安装

```bash
clawhub install battery-market-watch
```

## 使用

```
"运行电池市场监控"
"做五国电池政策/事故周报"
"追踪国际电池政策补贴新闻"
```

## 依赖

```
pip install -r requirements.txt
```

## 输出

- 周报：`data/周报_YYYYMMDD.md` / `.docx`
- 分析结果：`data/news_analyzed_YYYYMMDD.json`
- 词云图：`data/wordcloud_*.png`

## License

MIT
