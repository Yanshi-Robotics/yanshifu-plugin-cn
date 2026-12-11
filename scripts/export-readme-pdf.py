#!/usr/bin/env python3
"""将 yanshifu README.md 独立导出为 A4 出版级 PDF 产品手册（不依赖、不改动 03-落地指南/工具/build.py）。

用法：
    python3 scripts/export-readme-pdf.py --check-only
    python3 scripts/export-readme-pdf.py --out temp/yanshifu-v1.0.0-guide-preview.pdf
    python3 scripts/export-readme-pdf.py --input README.md --out temp/preview.pdf

特性：
  1. 自动剥离顶部在线徽章块，避免离线 PDF 出现破图或杂乱标牌；
  2. 正常解析 `# H1` 为封面标题，并根据 `## H2` 自动生成页内章节目录；
  3. 执行严格 `layout_hazards` 版面防缩页门禁（拦截列表内嵌套代码块、未解析围栏、GitHub Alerts、Mermaid）；
  4. 注入 A4 出版 CSS（含表格代码折行规则与 Claude 经典拒服警示框红边卡片样式）；
  5. 调用本机 Chrome / Chromium Headless 输出带页码页脚的 A4 PDF，并可选调用外部压缩脚本。
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

import markdown

REPO_ROOT = Path(__file__).resolve().parents[1]

BADGE_TOKEN_RE = re.compile(
    r"(?:!\[[^\]]*\]\(https?://img\.shields\.io/[^)]+\)|"
    r"\[!\[[^\]]*\]\(https?://img\.shields\.io/[^)]+\)\]\([^)]+\))"
)
GITHUB_ALERT_RE = re.compile(r"\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]")
ASCII_DIAGRAM_LINE_RE = re.compile(r"(?:^[=\-]{16,}$|[├└]──)")

CSS = """
@page {
  size: A4 portrait;
  margin: 16mm 15mm 18mm 15mm;
  @bottom-center {
    content: "__FOOTER__ · 第 " counter(page) " 页 / 共 " counter(pages) " 页";
    font-family: "HarmonyOS Sans SC", "Noto Sans CJK SC", "Microsoft YaHei", sans-serif;
    font-size: 8.5pt;
    color: #666666;
  }
}
:root {
  --ink: #1b1d21;
  --muted: #586069;
  --accent: #b5452c;
  --danger: #b42318;
  --danger-bg: #fff5f5;
  --rule: #d8d2c8;
  --shade: #f5f2ec;
  --code: #f0ece4;
}
html, body { margin: 0; padding: 0; }
body {
  font-family: "LXGW WenKai", "HarmonyOS Sans SC", "Noto Sans CJK SC", "PingFang SC", sans-serif;
  font-size: 10.4pt;
  line-height: 1.60;
  color: var(--ink);
  text-align: justify;
  text-justify: inter-ideograph;
}
p.has-code { text-align: left; }
.masthead {
  font-family: "HarmonyOS Sans SC", "Noto Sans CJK SC", sans-serif;
  font-size: 8.6pt;
  color: var(--muted);
  border-bottom: 1px solid var(--rule);
  padding-bottom: 4pt;
  margin-bottom: 11pt;
  display: flex;
  justify-content: space-between;
}
h1 {
  font-family: "HarmonyOS Sans SC", "Noto Sans CJK SC", sans-serif;
  font-weight: 900;
  font-size: 18pt;
  line-height: 1.28;
  margin: 0 0 9pt 0;
  color: #111111;
}
.toc-box {
  background: var(--shade);
  border: 1px solid var(--rule);
  border-left: 4pt solid var(--accent);
  border-radius: 5px;
  padding: 8pt 11pt;
  margin: 8pt 0 13pt 0;
  break-inside: avoid;
}
.toc-title {
  font-family: "HarmonyOS Sans SC", "Noto Sans CJK SC", sans-serif;
  font-weight: 700;
  font-size: 10.6pt;
  color: var(--accent);
  margin: 0 0 4pt 0;
}
.toc-list {
  margin: 0;
  padding-left: 0;
  list-style: none;
  font-size: 9.5pt;
  line-height: 1.55;
  columns: 2;
  column-gap: 16pt;
}
.toc-list li { break-inside: avoid; margin-bottom: 1.5pt; }
.toc-list a { color: var(--ink); text-decoration: none; }
h2 {
  font-family: "HarmonyOS Sans SC", "Noto Sans CJK SC", sans-serif;
  font-weight: 900;
  font-size: 14pt;
  line-height: 1.32;
  margin: 16pt 0 7pt 0;
  padding-left: 8.5pt;
  border-left: 4pt solid var(--accent);
  break-after: avoid;
}
h3 {
  font-family: "HarmonyOS Sans SC", "Noto Sans CJK SC", sans-serif;
  font-weight: 700;
  font-size: 11.4pt;
  line-height: 1.38;
  margin: 11pt 0 4.5pt 0;
  color: #222222;
  break-after: avoid;
}
h4 {
  font-family: "HarmonyOS Sans SC", "Noto Sans CJK SC", sans-serif;
  font-weight: 700;
  font-size: 10.4pt;
  color: var(--accent);
  margin: 9pt 0 3.5pt 0;
  break-after: avoid;
}
p { margin: 0 0 6.5pt 0; orphans: 2; widows: 2; }
h2 + p, h3 + p, h4 + p { break-before: avoid; }
ul, ol { margin: 3.5pt 0 7pt 0; padding-left: 17pt; }
li { margin-bottom: 2pt; }
blockquote {
  margin: 7pt 0 9pt 0;
  padding: 5.5pt 9.5pt;
  border-left: 3pt solid var(--accent);
  background: var(--shade);
  border-radius: 0 4px 4px 0;
  font-size: 9.8pt;
}
blockquote p:last-child { margin-bottom: 0; }
code {
  font-family: "DejaVu Sans Mono", "Noto Sans Mono CJK SC", "HarmonyOS Sans SC", monospace;
  font-size: 8.8pt;
  background: var(--code);
  border-radius: 3px;
  padding: 0 3px;
  white-space: nowrap;
}
h1 code, h2 code, h3 code {
  font-size: 0.88em;
  padding: 1px 5px;
}
pre {
  background: var(--code);
  border: 1px solid #dfd8cc;
  border-radius: 4px;
  padding: 6.5pt 8.5pt;
  margin: 5.5pt 0 9pt 0;
  font-size: 8.3pt;
  line-height: 1.42;
  text-align: left;
  break-inside: avoid;
}
pre code {
  display: block;
  text-align: left;
  white-space: pre-wrap;
  overflow-wrap: break-word;
  word-break: normal;
  background: none;
  padding: 0;
  font-size: 8.3pt;
}
pre.claude-refusal {
  background: var(--danger-bg);
  border: 1.8pt solid var(--danger);
  border-left: 6pt solid var(--danger);
  color: #7a1212;
  box-shadow: 0 1px 3px rgba(180, 35, 24, 0.08);
}
pre.claude-refusal code {
  color: #6b1111;
  font-weight: 600;
}
table {
  width: 100%;
  table-layout: auto;
  border-collapse: collapse;
  font-size: 8.9pt;
  line-height: 1.42;
  margin: 5pt 0 9.5pt 0;
  text-align: left;
}
thead { display: table-header-group; }
tr { break-inside: avoid; }
th, td {
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
  padding: 3.5pt 5pt;
  vertical-align: top;
  overflow-wrap: break-word;
  word-break: normal;
}
th:first-child, td:first-child {
  min-width: 5.5em;
}
th {
  font-family: "HarmonyOS Sans SC", "Noto Sans CJK SC", sans-serif;
  font-weight: 700;
  background: var(--shade);
  border-bottom: 1.5px solid #bdb3a4;
}
td code, th code {
  white-space: normal;
  overflow-wrap: break-word;
  word-break: normal;
  font-size: 8.2pt;
}
hr { border: none; border-top: 1px solid var(--rule); margin: 11pt 0; }
a { color: #1a4d8f; text-decoration: none; overflow-wrap: anywhere; }
"""


def _display_width(text: str) -> int:
    return sum(2 if unicodedata.east_asian_width(ch) in ("F", "W") else 1 for ch in text)


def _is_badge_only_line(stripped: str) -> bool:
    if "img.shields.io" not in stripped:
        return False
    remainder = BADGE_TOKEN_RE.sub("", stripped).strip()
    return remainder == ""


def strip_top_badges(md_text: str) -> str:
    """剥离文档顶部（首个非徽章正文段前）的在线 shields.io 徽章行（支持单行多徽章）。"""
    lines = md_text.splitlines()
    out: list[str] = []
    in_header_zone = True
    seen_h1 = False
    for line in lines:
        stripped = line.strip()
        if not seen_h1 and stripped.startswith("# "):
            seen_h1 = True
            out.append(line)
            continue
        if in_header_zone and seen_h1:
            if not stripped:
                out.append(line)
                continue
            if _is_badge_only_line(stripped):
                continue
            in_header_zone = False
        out.append(line)
    cleaned: list[str] = []
    for line in out:
        if line == "" and cleaned and cleaned[-1] == "":
            continue
        cleaned.append(line)
    return "\n".join(cleaned) + "\n"


def add_toc_and_anchors(body_html: str) -> str:
    """为所有 H2 生成稳定锚点，并在首个 H1 后插入双栏章节目录。"""
    toc_items: list[tuple[str, str]] = []
    idx = 0

    def repl_h2(match: re.Match) -> str:
        nonlocal idx
        idx += 1
        inner = match.group(1)
        plain = re.sub(r"<[^>]+>", "", inner).strip()
        anchor = f"sec-{idx}"
        toc_items.append((anchor, plain))
        return f'<h2 id="{anchor}">{inner}</h2>'

    body_html = re.sub(r"<h2>(.*?)</h2>", repl_h2, body_html, flags=re.S)
    if not toc_items:
        return body_html
    lis = "".join(f'<li><a href="#{a}">{html.escape(t)}</a></li>' for a, t in toc_items)
    toc_html = f'<div class="toc-box"><div class="toc-title">目录 · Contents</div><ul class="toc-list">{lis}</ul></div>'
    if "</h1>" in body_html:
        return body_html.replace("</h1>", f"</h1>\n{toc_html}", 1)
    return toc_html + "\n" + body_html


def style_claude_refusal_blocks(body_html: str) -> str:
    """为包含 Claude 经典拒服警告框的 <pre> 块加上红边警示卡片样式。"""
    def repl(match: re.Match) -> str:
        block = match.group(0)
        if "CLAUDE CODE / CLAUDE MODEL BLOCKED" in block or "I'm sorry, I can't assist with that." in block:
            return block.replace("<pre>", '<pre class="claude-refusal">', 1)
        return block

    return re.sub(r"<pre><code.*?</pre>", repl, body_html, flags=re.S)


def build_html(md_text: str, version: str = "1.0.0") -> str:
    cleaned_md = strip_top_badges(md_text)
    h1_match = re.search(r"^#\s+(.+)$", cleaned_md, re.M)
    doc_title = re.sub(r"`([^`]*)`", r"\1", h1_match.group(1).strip()) if h1_match else f"yanshifu v{version} 产品手册"
    body = markdown.markdown(cleaned_md, extensions=["tables", "fenced_code"], output_format="html5")
    body = add_toc_and_anchors(body)
    body = style_claude_refusal_blocks(body)
    body = re.sub(r"<p>(?=(?:(?!</p>).)*<code>)", '<p class="has-code">', body, flags=re.S)
    footer = f"yanshifu v{version} 产品指南"
    masthead = f"<span>Yanshi Robotics · yanshifu v{version}</span><span>具身智能全流程开发插件指南（A4 出版版）</span>"
    return (
        '<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
        f"<title>{html.escape(doc_title)}</title>\n"
        f"<style>{CSS.replace('__FOOTER__', html.escape(footer))}</style>\n"
        "</head>\n<body>\n"
        f'<div class="masthead">{masthead}</div>\n'
        f"{body}\n"
        "</body>\n</html>\n"
    )


def layout_hazards(page_html: str) -> list[str]:
    """与出版规范一致的版面防缩页检查：查到任何会把 A4 撑宽或破坏 ASCII 盒图/树图的写法立即拦截。"""
    found: list[str] = []
    if 'class="language-mermaid"' in page_html:
        found.append("检测到 Mermaid 代码块（PDF 渲染不支持 Mermaid，请改用 <=72 字符 ASCII 图）")
    for pre_inner in re.findall(r"<pre[^>]*><code[^>]*>(.*?)</code></pre>", page_html, flags=re.S):
        plain_block = html.unescape(pre_inner)
        if not any(ASCII_DIAGRAM_LINE_RE.search(ln) for ln in plain_block.splitlines()):
            continue
        for ln in plain_block.splitlines():
            w = _display_width(ln)
            if w > 72:
                found.append(f"ASCII 框图/目录树行宽 {w} > 72（A4 打印会折行错位）：{ln[:48]!r}")
    rest = re.sub(r"<pre[^>]*>.*?</pre>", "", page_html, flags=re.S)
    for m in re.findall(r"<code>((?:(?!</code>).)*\n(?:(?!</code>).)*)</code>", rest, flags=re.S):
        found.append(f"行内 code 含换行（常见于列表内嵌套代码块导致页面被撑宽）：{html.unescape(m)[:60]!r}")
    if "```" in rest:
        found.append("正文残留未转换的 ``` 代码围栏（请检查代码块是否放在列表外部）")
    if GITHUB_ALERT_RE.search(rest):
        found.append("检测到 GitHub 专属 Alert 语法（[!NOTE]/[!WARNING] 等），PDF 中会退化为裸文本")
    return found


def read_package_version(root: Path) -> str:
    pkg = root / "package.json"
    if pkg.is_file():
        try:
            return str(json.loads(pkg.read_text(encoding="utf-8")).get("version") or "1.0.0")
        except (OSError, ValueError):
            pass
    return "1.0.0"


def main(argv: list[str] | None = None) -> int:
    default_ver = read_package_version(REPO_ROOT)
    parser = argparse.ArgumentParser(description="将 README.md 导出为 A4 PDF 并执行版面防缩页检查")
    parser.add_argument("--input", default=str(REPO_ROOT / "README.md"), help="输入 Markdown 文件（默认 README.md）")
    parser.add_argument("--out", default=str(REPO_ROOT / "temp" / f"yanshifu-v{default_ver}-guide-preview.pdf"), help="输出 PDF 路径")
    parser.add_argument("--check-only", action="store_true", help="仅做 HTML 转换与 layout_hazards 检查，不调用 Chrome")
    parser.add_argument("--compress-tool", default=os.environ.get("PDF_COMPRESS_DIR", ""), help="可选：外部 PDF-Compress 工具目录")
    args = parser.parse_args(argv)

    in_path = Path(args.input).resolve()
    if not in_path.is_file():
        print(f"⛔ 找不到输入文件：{in_path}", file=sys.stderr)
        return 1

    version = read_package_version(in_path.parent)
    md_text = in_path.read_text(encoding="utf-8")
    page_html = build_html(md_text, version=version)
    hazards = layout_hazards(page_html)
    if hazards:
        print("⛔ layout_hazards 检查未通过，已停止导出：", file=sys.stderr)
        for h in hazards:
            print("  - " + h, file=sys.stderr)
        return 1

    if args.check_only:
        print(f"✅ layout_hazards 零风险通过（{in_path.name}，HTML {len(page_html)} 字符）")
        return 0

    chrome = shutil.which("google-chrome") or shutil.which("google-chrome-stable") or shutil.which("chromium")
    if not chrome:
        print("⛔ 找不到 google-chrome / chromium，无法无头打印 PDF", file=sys.stderr)
        return 1

    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="yanshifu-pdf-") as tmpdir:
        tmp = Path(tmpdir)
        html_path = tmp / "readme.html"
        html_path.write_text(page_html, encoding="utf-8")
        cmd = [
            chrome,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            f"--user-data-dir={tmp / 'chrome-profile'}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={out_path}",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if res.returncode != 0 or not out_path.is_file():
            print("⛔ Chrome Headless 导出失败：", res.stderr or res.stdout, file=sys.stderr)
            return 1

    size_kb = out_path.stat().st_size / 1024.0
    print(f"✅ 已导出 A4 PDF：{out_path}（{size_kb:.1f} KB）")

    if shutil.which("pdfinfo"):
        info = subprocess.run(["pdfinfo", str(out_path)], capture_output=True, text=True)
        for line in info.stdout.splitlines():
            if line.startswith(("Pages:", "Page size:", "Title:")):
                print("   " + line)

    if args.compress_tool:
        tool_dir = Path(args.compress_tool).expanduser().resolve()
        cli = tool_dir / "compress_pdf.py"
        if cli.is_file():
            comp_out = out_path.with_name(out_path.stem + "-compressed.pdf")
            cr = subprocess.run([sys.executable, str(cli), str(out_path), str(comp_out)], capture_output=True, text=True)
            if cr.returncode == 0 and comp_out.is_file():
                print(f"✅ 已生成压缩版：{comp_out}（{comp_out.stat().st_size / 1024.0:.1f} KB）")
            else:
                print(f"⚠️ 可选压缩未完成（保留原版）：{cr.stderr.strip()[:160]}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    sys.exit(main())
