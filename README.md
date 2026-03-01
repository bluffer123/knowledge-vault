# Knowledge Vault 🧠

> AI 驱动的个人知识库管理工具 —— 一键收藏互联网文章和社媒帖子，自动提炼要点、分类打标、智能归档。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Mira Skill](https://img.shields.io/badge/Mira-Skill-purple.svg)](https://github.com/bluffer123/knowledge-vault)
[![Version](https://img.shields.io/badge/version-2.0.0-green.svg)](https://github.com/bluffer123/knowledge-vault/releases)

## ✨ 功能特性

| 功能 | 说明 |
|------|------|
| **智能抓取** | 输入任意 URL，自动抓取正文、标题、作者、图片 |
| **AI 要点提炼** | 从文章中提取 3-5 个关键论点 |
| **智能摘要** | 生成 3-5 句话的精炼摘要 |
| **自动打标** | AI 分析内容后推荐 3-5 个语义标签 |
| **智能归档** | 按标签自动创建分类目录 |
| **阅读评级** | 1-5 星内容质量评估 |
| **去重检测** | URL 哈希去重，防止重复保存 |
| **多平台** | 支持网页、公众号、Twitter/X、知乎、小红书、Reddit |

## 📦 安装

### 方式一：通过 URL 安装（推荐）

在 Mira 对话中输入：

```
帮我安装这个 Skill：https://github.com/bluffer123/knowledge-vault
```

### 方式二：手动下载

1. 从 [Releases](https://github.com/bluffer123/knowledge-vault/releases) 下载最新 zip 包
2. 将 zip 文件发送给 Mira
3. 输入"安装这个 Skill"

## 🚀 使用方法

### 基础用法
```
把这个链接存入我的知识库：https://example.com/great-article
```

### 批量保存
```
帮我保存这几篇文章到知识库：
https://example.com/article1
https://example.com/article2
```

### 自定义标签
```
保存这篇文章，标签：AI, 大模型, RAG
https://example.com/article-about-rag
```
## 📂 输出示例

### 目录结构
```
knowledge-vault/
├── articles/
│   ├── AI/
│   │   └── 2026-03-01_大模型最新进展.md
│   ├── 产品/
│   │   └── 2026-02-28_产品思维方法论.md
│   └── 商业/
│       └── 2026-02-27_创业趋势分析.md
├── _index.md
└── _tags.md
```

## 🏷️ 标签分类体系

| 大类 | 子标签示例 |
|------|-----------|
| 技术 | AI/ML、前端、后端、DevOps、数据库 |
| 产品 | 产品思维、用户体验、增长策略 |
| 商业 | 创业、融资、商业模式、市场趋势 |
| 设计 | UI/UX、视觉设计、设计系统 |
| 职场 | 管理、效率、职业发展 |
| 生活 | 健康、理财、阅读、旅行 |
| 学术 | 论文、研究、科学 |

## 📋 兼容性

- **Obsidian**：兼容 Front Matter 和双向链接
- **飞书文档**：Markdown 格式可直接导入
- **Notion**：可通过 Markdown 导入

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 License

[MIT License](LICENSE)

---

**Made with ❤️ by [bluffer123](https://github.com/bluffer123)**