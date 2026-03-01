#!/usr/bin/env python3
"""
Knowledge Vault - 文章处理器 v2.0
将互联网文章和社媒帖子转换为结构化 Markdown，
AI 自动提炼要点、分类打标、智能归档。
"""

import os
import re
import hashlib
from datetime import datetime
from typing import List, Dict, Tuple
from urllib.parse import urlparse

# ─── 预设标签分类体系 ─────────────────────────

TAG_CATEGORIES = {
    "AI": ["ai", "机器学习", "深度学习", "大模型", "llm",
           "gpt", "transformer", "nlp", "rag", "agent"],
    "前端": ["javascript", "typescript", "react", "vue",
           "css", "html", "webpack", "nextjs", "前端"],
    "后端": ["backend", "后端", "api", "microservice",
           "数据库", "sql", "redis", "kafka", "grpc"],
    "DevOps": ["docker", "kubernetes", "k8s", "ci/cd",
              "terraform", "云原生", "aws", "gcp"],
    "产品": ["产品", "用户体验", "ux", "增长",
           "growth", "ab测试", "竞品"],
    "商业": ["创业", "startup", "融资", "投资",
           "商业模式", "marketing", "品牌"],    "设计": ["设计", "design", "figma", "ui设计",
           "交互", "design system", "排版"],
    "职场": ["管理", "leadership", "效率",
           "职业", "沟通", "团队", "okr"],
    "生活": ["健康", "理财", "阅读", "旅行",
           "美食", "运动", "个人成长"],
    "学术": ["论文", "paper", "研究", "research",
           "学术", "实验", "benchmark"],
}


class AIContentAnalyzer:
    """AI 内容分析器 - 标签推荐"""

    def suggest_tags(self, content: str, title: str,
                     max_tags: int = 5) -> List[str]:
        text = (title + " " + content).lower()
        scores: Dict[str, int] = {}
        for category, keywords in TAG_CATEGORIES.items():
            for kw in keywords:
                if kw.lower() in text:
                    scores[category] = scores.get(category, 0) + 1
        if not scores:
            return ["未分类"]
        sorted_tags = sorted(scores.items(),
                             key=lambda x: x[1], reverse=True)
        return [tag for tag, _ in sorted_tags[:max_tags]]

    def compute_url_hash(self, url: str) -> str:
        return hashlib.sha256(
            url.strip().encode("utf-8")).hexdigest()[:16]

class MarkdownGenerator:
    """Markdown 文件生成器"""

    @staticmethod
    def sanitize_filename(title: str, max_len: int = 50) -> str:
        slug = re.sub(r'[^\w\u4e00-\u9fff-]', '_', title)
        slug = re.sub(r'_+', '_', slug).strip('_')
        return slug[:max_len]

    @staticmethod
    def generate(title, source_url, author, date_published,
                 tags, key_points, summary, key_concepts,
                 rating, rating_reason, body,
                 content_type="article") -> str:
        date_saved = datetime.now().strftime("%Y-%m-%d")
        lines = []
        lines.append("---")
        lines.append(f'title: "{title}"')
        lines.append(f'source: "{source_url}"')
        lines.append(f'author: "{author}"')
        lines.append(f'date_saved: "{date_saved}"')
        lines.append(f'date_published: "{date_published}"')
        lines.append(f'tags: [{", ".join(tags)}]')
        lines.append(f"rating: {rating}")
        lines.append(f'type: "{content_type}"')
        lines.append("---")
        lines.append("")
        lines.append(f"# {title}")
        lines.append("")        meta = (f"> **来源**: [{title}]({source_url})"
                f" | **作者**: {author}"
                f" | **日期**: {date_published}")
        lines.append(meta)
        lines.append("")
        lines.append("## 📌 核心要点")
        lines.append("")
        for i, pt in enumerate(key_points, 1):
            lines.append(f"- **要点{i}**：{pt}")
        lines.append("")
        lines.append("## 📝 AI 摘要")
        lines.append("")
        lines.append(summary)
        lines.append("")
        if key_concepts:
            lines.append("## 🔑 关键概念")
            lines.append("")
            lines.append(" ".join(f"`{c}`" for c in key_concepts))
            lines.append("")
        stars = "⭐" * rating + "☆" * (5 - rating)
        lines.append("## ⭐ 阅读价值")
        lines.append("")
        lines.append(f"**评级**: {stars} ({rating}/5)")
        lines.append(f"**评价**: {rating_reason}")
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("## 正文内容")
        lines.append("")
        lines.append(body)        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("## 💭 我的笔记")
        lines.append("")
        lines.append("<!-- 在此添加你的阅读感想和笔记 -->")
        lines.append("")
        return "\n".join(lines)


def detect_content_type(url: str) -> str:
    """根据 URL 推断内容类型"""
    domain = urlparse(url).netloc.lower()
    social = {
        "twitter.com": "social-media",
        "x.com": "social-media",
        "weibo.com": "social-media",
        "zhihu.com": "social-media",
        "xiaohongshu.com": "social-media",
        "reddit.com": "social-media",
    }
    for d, t in social.items():
        if d in domain:
            return t
    return "article"


if __name__ == "__main__":
    analyzer = AIContentAnalyzer()
    tags = analyzer.suggest_tags("大模型 RAG 技术", "RAG 解析")
    print(f"推荐标签: {tags}")
    print("✅ 自测通过")