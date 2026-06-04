# auto-writing-agent

Claude Code 自动化写作技能。13 阶段流水线将 AI 生成文本转化为像人写的文章。

## 安装

```bash
claude skills install <github用户名>/auto-writing-agent
```

或者直接安装 `.skill` 文件：

```bash
claude skills install auto-writing-agent.skill
```

## 依赖

```bash
pip install beautifulsoup4
```

其余脚本（AI 味检测、导出、配图）仅依赖 Python 标准库。

## 触发方式

自然对话中提及写作即可触发，或手动调用：

```
/auto-writing-agent
```

触发关键词：写作、写文章、写文案、去 AI 味、降低 AI 痕迹、写论文。

## 工作流

```
创意排水 → 调研 → 选题 → 风格加载 → 标题 →
初稿 → AI味检测 → 三遍审校 → 最终检测 → 首原则检查 → 导出
```

13 个阶段顺序执行，在选题、标题、大纲处停下来等用户确认。

## 脚本工具

| 脚本 | 用途 |
|------|------|
| `scripts/ai_detector.py` | 六维度 AI 味量化检测 |
| `scripts/convert_materials.py` | 多格式文档转纯文本（docx/HTML/PDF/epub/MD/TXT） |
| `scripts/export.py` | 导出 MD/HTML/TXT |
| `scripts/image_gen.py` | AI 配图生成（Pollinations.ai 免费 API） |
| `scripts/web_search.py` | 网络搜索（DuckDuckGo/Bing 双源） |

## 首次使用

技能会自动在 `~/.writing_agent/` 下创建素材库、知识库、风格画像和输出目录。建议准备 3-5 篇自己的文章放入 `~/.writing_agent/materials/`，技能会在阶段 4 分析写作风格并生成画像。
