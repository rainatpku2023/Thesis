# -*- coding: utf-8 -*-
"""把合并报告渲染成带样式的 .html（MathJax 渲染公式）。"""

import os

import mistune

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "图3.1-3.7_球谐分解与AMOC.md")
OUT = os.path.join(HERE, "图3.1-3.7_球谐分解与AMOC_网页版.html")

md_text = open(SRC, encoding="utf-8-sig").read()

try:
    renderer = mistune.create_markdown(escape=False, plugins=["table", "strikethrough"])
    body = renderer(md_text)
except TypeError:
    body = mistune.markdown(md_text, escape=False)

CSS = """
body { max-width: 1050px; margin: 2em auto; padding: 0 1.2em;
       font-family: "Microsoft YaHei", "Segoe UI", sans-serif;
       line-height: 1.75; color: #222; font-size: 15px; }
h1 { border-bottom: 3px solid #2c3e50; padding-bottom: .3em; }
h2 { border-bottom: 1px solid #ccc; padding-bottom: .2em; margin-top: 2em; }
h3 { margin-top: 1.4em; color: #2c3e50; }
table { border-collapse: collapse; margin: 1em 0; font-size: 14px; }
th, td { border: 1px solid #bbb; padding: 5px 10px; }
th { background: #eef2f5; }
tr:nth-child(even) td { background: #fafafa; }
code { background: #f4f4f4; padding: 2px 5px; border-radius: 3px; font-size: 13px; }
pre { background: #f6f8fa; padding: 12px; border-radius: 5px; overflow-x: auto; }
img { max-width: 100%; display: block; margin: 1em auto; border: 1px solid #ddd; }
blockquote { border-left: 4px solid #f39c12; margin: 1em 0; padding: .4em 1em;
             background: #fdf6e3; color: #555; }
hr { border: none; border-top: 1px solid #ddd; margin: 2em 0; }
"""

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>球谐分解与 AMOC：图 3.1—3.7</title>
<script>
MathJax = {{ tex: {{ inlineMath: [['$','$']], displayMath: [['$$','$$']] }},
            svg: {{ fontCache: 'global' }} }};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js" async></script>
<style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>
"""

open(OUT, "w", encoding="utf-8").write(html)
print("wrote", OUT, "%.1f KB" % (os.path.getsize(OUT) / 1024))
