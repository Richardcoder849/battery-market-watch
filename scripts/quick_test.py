#!/usr/bin/env python3
"""快速测试脚本"""
import subprocess
import sys


def run_script(name, script):
    print(f"\n{'='*50}")
    print(f" 运行 {name}...")
    print('='*50)
    try:
        subprocess.run([sys.executable, script], check=True)
    except subprocess.CalledProcessError as e:
        print(f"{name} 执行失败: {e}")
        return False
    return True


def main():
    base = "scripts"

    scripts = [
        ("搜索新闻", f"{base}/search_news.py"),
        ("抓取详情", f"{base}/fetch_detail.py"),
        ("情感分析", f"{base}/analyze_sentiment.py"),
        ("生成报告", f"{base}/generate_report.py"),
    ]

    for name, script in scripts:
        if not run_script(name, script):
            break

    print(f"\n{'='*50}")
    print("测试完成! 查看 data/ 目录下的输出文件")
    print('='*50)


if __name__ == "__main__":
    main()
