#!/usr/bin/env python3
"""
AI 配图生成工具
使用免费 AI API（Pollinations.ai）
用法：
    python image_gen.py "提示词" --output cover.png
    python image_gen.py --cover "文章标题" --topic "主题"
    python image_gen.py --batch prompts.json
"""
import argparse
import json
import sys
import urllib.request
from pathlib import Path
from urllib.parse import quote


def generate_image(prompt, output_path, width=1024, height=768):
    """使用 Pollinations.ai（免费，无需 API Key）生成图片"""
    encoded = quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded}?width={width}&height={height}&nologo=true&seed=42&enhance=true"

    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        })
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = resp.read()

        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(data)
        return str(output)
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        return None


def generate_cover(title, topic, output_dir="~/.writing_agent/output/images"):
    """为文章生成封面图"""
    out = Path(output_dir).expanduser()
    out.mkdir(parents=True, exist_ok=True)

    prompt = (f"Professional editorial illustration for article about {topic}, "
              f"clean modern design, minimal style, suitable for blog cover, "
              f"high quality, no text")

    path = out / "cover.png"
    result = generate_image(prompt, str(path))
    if result:
        print(f"封面: {result}")
    return result


def generate_section_image(section_title, topic, index, output_dir):
    """为章节生成配图"""
    out = Path(output_dir).expanduser()
    out.mkdir(parents=True, exist_ok=True)

    prompt = (f"Clean illustration about {section_title}, related to {topic}, "
              f"modern minimalist style, editorial design, high quality, no text")

    path = out / f"section_{index}.png"
    result = generate_image(prompt, str(path))
    if result:
        print(f"章节 {index}: {result}")
    return result


def main():
    parser = argparse.ArgumentParser(description="生成 AI 配图")
    parser.add_argument("prompt", nargs="?", help="图片提示词")
    parser.add_argument("--output", "-o", default="image.png", help="输出路径")
    parser.add_argument("--cover", help="根据文章标题生成封面")
    parser.add_argument("--topic", help="主题，用于上下文")
    parser.add_argument("--section", help="章节标题")
    parser.add_argument("--index", type=int, default=1, help="章节序号")
    parser.add_argument("--output-dir", default="~/.writing_agent/output/images")
    parser.add_argument("--batch", help="从 JSON 批量生成")
    args = parser.parse_args()

    if args.batch:
        with open(args.batch, encoding="utf-8") as f:
            items = json.load(f)
        for item in items:
            generate_image(item["prompt"], item["output"])
    elif args.cover:
        generate_cover(args.cover, args.topic or args.cover, args.output_dir)
    elif args.section:
        generate_section_image(args.section, args.topic or "", args.index, args.output_dir)
    elif args.prompt:
        generate_image(args.prompt, args.output)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
