---
name: knowledge-vault
description: 智能文章收藏工具，将互联网文章转换为结构化Markdown并自动归档到个人知识库。支持飞书和Obsidian兼容格式。
---

# Knowledge Vault - 个人知识库文章收藏 Skill

## 概述

**Knowledge Vault** 是一个智能文章收藏工具，帮助你将互联网上的优质文章和视频内容转换为结构化的 Markdown 文件，并自动归档到个人知识库。支持飞书和 Obsidian 兼容格式，实现跨平台编辑。

## 支持平台

| 平台 | 内容类型 | 抓取方式 |
|------|----------|----------|
| 飞书文档 | 文章 | `read_lark_content` API 读取 || 小红书 | 图文笔记 / 视频笔记 | web_builtin_fetch 抓取 + 视频下载转录 |
| Twitter/X | 推文 / 长推 | vxtwitter API (`api.vxtwitter.com`) |
| 微信公众号 | 公众号文章 | web_builtin_fetch 抓取 |
| B站 | 视频 | 视频下载 + B站API字幕 / FunASR转录 |
| YouTube | 视频 | yt-dlp 下载 + 字幕API / Whisper转录 |
| 抖音 | 短视频 | 专用下载器 + FunASR转录 |
| 通用网页 | 文章 / 博客 | web_builtin_fetch 抓取 |

## 核心功能

### 1. 智能抓取与转换
- 输入 URL，自动识别内容类型（文章 / 视频）
- 文章：提取标题、正文、图片等核心信息
- 视频：下载视频 → 提取字幕/转录 → AI 总结
- 转换为结构化的 Markdown 格式

### 2. AI 增强处理
- **自动摘要**：生成 3-5 句话的 AI 摘要
- **智能标签**：基于内容推荐分类标签
- **元数据生成**：自动创建 Front Matter 头信息
- **视频大纲**：为视频内容生成结构化大纲（v2.2 新增）

### 3. 高价值信息提取（v2.1+）
- **关键链接**：提取文中所有有价值的外部链接和工具推荐
- **方法论提炼**：识别并结构化提炼可复用的方法论/框架
- **可复用模板**：提取文中的 Prompt 模板、工作流模板、架构模式等
- **数据亮点**：标注关键统计数据和量化结论
### 4. 视频内容处理（v2.2 新增）
- **视频下载**：支持 B站、YouTube、抖音、小红书等平台视频下载
- **智能字幕提取**：四级降级策略（平台API字幕 → 内嵌字幕 → OCR烧录字幕 → ASR语音转录）
- **内容总结**：基于字幕/转录文本，AI 生成视频内容总结
- **视频大纲**：提取视频结构化大纲（含时间戳）

### 5. Obsidian 自动导入（v2.1+）
- 生成的 Markdown 文件自动写入 Obsidian Vault 目录
- 自动更新索引文件（`_index.md`、`_tags.md`）
- 通过 `obsidian://` URI 自动打开新保存的文章
- 支持 Obsidian 双向链接格式 `[[]]`

### 6. 智能归档
- 按 AI 推荐标签自动分目录保存
- 支持批量收藏（一次传入多个 URL）
- 生成全局索引文件

## 使用方式

### 收藏文章
```
收藏到知识库：https://example.com/great-article
```

### 收藏视频（v2.2 新增）
```
收藏到知识库：https://www.bilibili.com/video/BVxxxxxxx
收藏到知识库：https://www.youtube.com/watch?v=xxxxx
收藏到知识库：https://v.douyin.com/xxxxx
```
### 批量收藏
```
收藏到知识库：
https://example.com/article1
https://example.com/article2
```

### 指定标签（可选）
```
收藏到知识库：https://example.com/article --tags AI,技术趋势
```

### 触发词
以下关键词都可以触发本 Skill：
- `收藏到知识库`
- `保存到知识库`
- `/save-article`
- `帮我总结这个链接`（也会保存到知识库）

## 执行流程

### 文章类内容（8步）

```
1. URL 输入 & 平台识别
2. 内容抓取（按平台选择抓取策略）
3. 内容清洗 & 正文提取
4. AI 分析（摘要 + 标签推荐）
5. 高价值信息提取（链接 / 方法论 / 模板 / 数据）
6. 生成结构化 Markdown（含 Front Matter）
7. 文件归档（写入 sandbox → 上传到 Obsidian Vault）
8. 索引更新 & 完成反馈（含 obsidian:// 打开链接）
```
### 视频类内容（10步，v2.2 新增）

```
1.  URL 输入 & 平台识别（检测为视频类）
2.  视频元信息获取（标题、作者、时长）
3.  视频下载（按平台选择下载策略）
4.  智能字幕提取（四级降级策略）
    ├─ L0: 平台API字幕（B站API / YouTube字幕API）
    ├─ L1: 内嵌字幕流提取（ffprobe + ffmpeg）
    ├─ L2: 烧录字幕OCR（RapidOCR）
    └─ L3: 语音转录ASR（FunASR paraformer-zh）
5.  转录文本清洗 & 分段
6.  AI 内容总结（基于完整转录文本）
7.  视频大纲提取（含时间戳的结构化大纲）
8.  高价值信息提取（链接 / 方法论 / 模板）
9.  生成结构化 Markdown（视频专用模板）
10. 文件归档 & 索引更新 & 完成反馈
```

## 视频处理技术细节（v2.2）

### 视频类 URL 识别规则

以下 URL 模式自动识别为视频内容：

| 平台 | URL 特征 |
|------|----------|
| B站 | `bilibili.com/video/` 或 `b23.tv/` |
| YouTube | `youtube.com/watch` 或 `youtu.be/` |
| 抖音 | `douyin.com/video/` 或 `v.douyin.com/` |
| 小红书视频 | `xiaohongshu.com/explore/` 且页面含视频标签 |
| 通用视频 | URL 以 `.mp4`、`.webm` 等视频格式结尾 |
### 视频下载策略

| 平台 | 下载方式 | 脚本依赖 |
|------|----------|----------|
| B站 | yt-dlp | `yt-dlp -f bestvideo+bestaudio` |
| YouTube | yt-dlp | `yt-dlp -f bestvideo+bestaudio` |
| 抖音 | 专用下载器 | `scripts/download_douyin.py`（解析无水印链接）|
| 小红书 | 专用下载器 | `scripts/xiaohongshu_downloader.py` |

### 字幕提取四级降级策略

```
Level 0 — 平台 API 字幕（速度最快，质量最高）
  ├─ B站：调用 bilibili API 获取 AI 字幕（需 cookies）
  ├─ YouTube：调用 youtube-transcript-api 获取字幕
  └─ 成功率：~70%（取决于平台是否有字幕）

Level 1 — 内嵌字幕流（速度快，质量高）
  ├─ ffprobe 检测视频内 subtitle stream
  ├─ ffmpeg 提取为 SRT 格式
  └─ 成功率：~20%（部分视频有内嵌字幕）

Level 2 — 烧录字幕 OCR（速度中等，质量中等）
  ├─ 截取关键帧 → RapidOCR 检测是否有烧录字幕
  ├─ 如有，每2秒截帧 → OCR 提取文字
  └─ 成功率：~50%（取决于字幕清晰度）

Level 3 — 语音转录 ASR（速度较慢，兜底方案）
  ├─ ffmpeg 提取音频（PCM 16kHz mono）
  ├─ FunASR paraformer-zh 转录（含 VAD + 标点恢复）
  └─ 成功率：~95%（几乎所有有语音的视频）
```
### 依赖的脚本（来自 video-expert-analyzer Skill）

本 Skill 的视频处理功能复用 `video-expert-analyzer` Skill 中的以下脚本：

```
/skills/video-expert-analyzer/scripts/
├── download_douyin.py            # 抖音视频下载（无水印）
├── xiaohongshu_downloader.py     # 小红书视频下载
├── fetch_bilibili_subtitle.py    # B站API字幕获取
├── extract_subtitle_funasr.py    # 智能字幕提取（四级降级）
└── pipeline_enhanced.py          # 完整视频分析管线（可选引用）
```

调用方式：
```bash
# 1. 抖音视频下载
python3 scripts/download_douyin.py "<抖音链接>" output.mp4

# 2. B站字幕获取
python3 scripts/fetch_bilibili_subtitle.py "<BV号或URL>" output.srt

# 3. 智能字幕提取（自动四级降级）
python3 scripts/extract_subtitle_funasr.py <视频文件> output.srt [视频URL]

# 4. 小红书视频下载
python3 -c "
from xiaohongshu_downloader import XiaohongshuDownloader
d = XiaohongshuDownloader()
d.download('<小红书URL>', 'output.mp4')
"
```
### AI 视频内容总结提示词

基于提取的字幕/转录文本，使用以下 prompt 结构生成总结和大纲：

```
你是一位专业的内容分析师。以下是一个视频的完整字幕/转录文本。
请完成以下任务：

1. **内容总结**（200-400字）：
   概括视频的核心主题、主要论点和关键信息。

2. **视频大纲**（含时间戳）：
   提取视频的结构化大纲，格式如下：
   - [00:00] 开场/引入
   - [01:23] 第一部分：xxx
   - [05:00] 第二部分：xxx
   ...

3. **关键要点**（5-10条）：
   列出视频中最有价值的信息点。

4. **高价值信息**：
   - 提及的工具/资源/链接
   - 可复用的方法论或框架
   - 关键数据和结论
```

## 输出格式

### 文件结构
```
knowledge-vault/
├── articles/
│   ├── AI/
│   │   ├── 2026-03-14_大模型最新进展.md
│   │   └── 2026-03-12_RAG技术详解.md
│   ├── 设计/
│   │   └── 2026-03-11_双城之战灯光分析.md
│   ├── 技术/
│   │   └── 2026-03-11_字节云Skills-Market发布.md
│   └── 效率/
│       ├── 2026-03-11_Vibe-Coding-UI组件词典.md
│       └── 2026-03-14_0成本Vibe-Coding全流程实操.md
├── _index.md          ← 自动生成的文章索引
└── _tags.md           ← 标签索引
```
### 文章类 Markdown 模板
```markdown
---
title: "文章标题"
source: "https://原始链接"
author: "作者名"
platform: "小红书"
content_type: "article"
date_saved: "2026-03-14"
date_published: "2026-03-10"
tags: [AI, 技术趋势, 大模型]
summary: "AI 生成的 3-5 句话摘要..."
---

# 文章标题

> **摘要**: AI 生成的文章摘要...

---

## 正文

正文内容（Markdown 格式）...

---

## 🔗 高价值信息

### 关键链接
| # | 链接 | 说明 |
|---|------|------|
| 1 | [工具名](URL) | 用途说明 |

### 方法论 / 框架
> **方法论名称**
> 步骤说明...

### 可复用模板
模板内容...

### 数据亮点
- 📊 关键数据点 1
- 📊 关键数据点 2

---

## 📝 我的笔记

<!-- 在此添加你的阅读感想和笔记 -->
```
### 视频类 Markdown 模板（v2.2 新增）
```markdown
---
title: "视频标题"
source: "https://原始视频链接"
author: "UP主/创作者"
platform: "B站"
content_type: "video"
duration: "12:34"
date_saved: "2026-03-14"
tags: [技术, 教程, AI]
summary: "AI 生成的视频内容摘要..."
subtitle_source: "bilibili_api"
---

# 🎬 视频标题

> **来源**: [作者名](原始链接) | **时长**: 12:34 | **平台**: B站

---

## 📋 内容总结

AI 生成的视频内容总结（200-400字）...

---

## 🗂️ 视频大纲
| 时间 | 章节 | 内容要点 |
|------|------|----------|
| 00:00 | 开场引入 | 介绍主题背景... |
| 01:23 | 第一部分 | 核心概念讲解... |
| 05:00 | 第二部分 | 实操演示... |
| 10:30 | 总结回顾 | 关键要点复盘... |

---

## 💡 关键要点

1. 要点一：xxx
2. 要点二：xxx
3. 要点三：xxx
4. 要点四：xxx
5. 要点五：xxx

---

## 🔗 高价值信息

### 提及的工具/资源
| # | 名称 | 链接 | 说明 |
|---|------|------|------|
| 1 | 工具名 | URL | 用途 |

### 方法论 / 框架
> **方法论名称**
> 步骤说明...
### 关键数据
- 📊 数据点 1
- 📊 数据点 2

---

## 📜 完整转录文本

<details>
<summary>展开查看完整字幕/转录文本</summary>

[00:00:00] 字幕内容第一段...
[00:00:05] 字幕内容第二段...
...

</details>

---

## 📝 我的笔记

<!-- 在此添加你的观看感想和笔记 -->
```

## 配置说明

### Obsidian Vault 路径
- 用户 Vault 路径存储在 Memory 中（首次使用时询问）
- 默认结构：`{Vault路径}/knowledge-vault/articles/{分类}/`
### 图片处理策略
- 保留原始图片链接（不下载到本地）
- 支持 Markdown 标准图片语法：`![alt](url)`

### 视频文件处理（v2.2）
- 视频文件下载为临时文件，提取字幕后删除
- 仅保留文本内容（转录/字幕），不保留视频文件
- 如需保留视频文件，使用 `video-expert-analyzer` Skill

### 标签处理
1. AI 自动分析内容推荐 3-5 个标签
2. 按第一个标签作为主分类目录
3. 用户可传入自定义标签覆盖 AI 推荐

## 注意事项

### 1. 网络依赖
- 需要能够访问目标 URL
- 部分网站可能有反爬虫机制
- 视频下载需要 yt-dlp 等工具可用

### 2. 视频处理限制
- 视频下载和转录需要较长处理时间（1-5分钟）
- 超长视频（>30分钟）建议使用 `video-expert-analyzer` Skill 进行深度分析
- FunASR 首次运行需下载 2-3GB 模型文件
- 部分平台 API 字幕获取需要浏览器登录状态（cookies）

### 3. 内容质量
- 文章质量依赖网页结构解析
- 视频转录质量依赖音频清晰度和语言类型
- ASR 转录目前主要支持中文（FunASR paraformer-zh）
### 4. 标签准确性
- AI 推荐的标签基于内容理解
- 复杂主题可能需要人工调整

## 故障排除

### 常见问题

| 问题 | 可能原因 | 解决方案 |
|------|----------|----------|
| 文章抓取失败 | 网站反爬虫 | 尝试手动复制内容 |
| 标签不准确 | 内容复杂 | 传入自定义标签 |
| 图片显示问题 | 原始链接失效 | 截图保存到本地 |
| 视频下载失败 | 平台限制/网络问题 | 检查 yt-dlp 版本，或手动下载后提供本地路径 |
| 字幕提取为空 | 视频无语音/纯音乐 | 标注为"无语音内容"，仅保存视频元信息 |
| B站字幕获取失败 | 未登录/无AI字幕 | 自动降级到 FunASR 语音转录 |
| FunASR 转录失败 | 模型未安装 | 运行 `pip install funasr modelscope` |
| 转录内容质量差 | 背景噪音/多人说话 | 在笔记中标注转录可能不准确 |
| Obsidian 未打开文件 | Vault 路径不匹配 | 检查 Memory 中的 Vault 路径配置 |

### 视频处理降级说明
当某个字幕提取级别失败时，系统会自动尝试下一级别：
1. 平台API字幕失败 → 尝试内嵌字幕
2. 内嵌字幕失败 → 尝试OCR烧录字幕
3. OCR失败 → 使用FunASR语音转录
4. 全部失败 → 仅保存视频元信息（标题、作者、时长），标注"转录失败"
## 更新日志

### v2.2.0 (2026-03-14)
- **新增视频内容支持**：支持B站、YouTube、抖音、小红书等平台视频
- 新增视频下载功能（多平台专用下载器）
- 新增智能字幕提取（四级降级策略）
- 新增视频内容AI总结和大纲提取
- 新增视频类专用 Markdown 模板
- 复用 video-expert-analyzer Skill 的下载和转录脚本

### v2.1.0 (2026-03-11)
- **新增高价值信息提取**：关键链接、方法论、可复用模板、数据亮点
- **新增 Obsidian 自动导入**：自动写入 Vault + obsidian:// URI 打开
- 新增索引文件自动更新（_index.md、_tags.md）

### v2.0.0 (2026-03-01)
- 支持更多平台（飞书文档、小红书、Twitter/X）
- vxtwitter API 集成
- 飞书文档 read_lark_content API 读取

### v1.0.0 (2026-02-28)
- 初始版本发布
- 支持基础文章抓取和转换
- 实现 AI 摘要和标签推荐
- 建立智能目录归档系统

---

**Knowledge Vault** - 构建你的个人数字图书馆 📚🎬