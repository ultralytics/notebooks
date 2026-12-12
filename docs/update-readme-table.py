# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license
"""Generate both notebook catalogs from docs/notebooks-data.yml."""

from pathlib import Path

import yaml

groups = yaml.safe_load(Path("docs/notebooks-data.yml").read_text(encoding="utf-8"))
resources = {
    "documentation": ("Guide", "文档"),
    "youtube": ("Video", "视频"),
    "blog": ("Blog", "博客"),
    "discussion": ("Discussion", "讨论"),
    "arxiv": ("Paper", "论文"),
    "github": ("GitHub", "GitHub"),
}
sections = {
    "Train a detector or segmenter": "训练检测或分割模型",
    "Validate and predict": "验证与预测",
    "Analyze video": "视频分析",
    "Vision and language": "视觉与语言",
}

for lang, path in enumerate((Path("README.md"), Path("README.zh-CN.md"))):
    catalog = []
    for group, notebooks in groups.items():
        catalog.extend((f"## {sections[group] if lang else group}", ""))
        for notebook in notebooks:
            file = notebook["file"]
            if not Path(file).is_file():
                raise FileNotFoundError(file)
            source = f"ultralytics/notebooks/blob/main/{file}"
            links = [
                f"[Colab](https://colab.research.google.com/github/{source})",
                f"[Kaggle](https://kaggle.com/kernels/welcome?src=https://github.com/{source})",
                f"[Studio Lab](https://studiolab.sagemaker.aws/import/github/{source})",
            ]
            links.extend(
                f"[{labels[lang]}]({notebook[key]})"
                for key, labels in resources.items()
                if notebook.get(key)
            )
            catalog.append(f"- **[{notebook['title']}]({file})** · {' · '.join(links)}")
        catalog.append("")

    readme = path.read_text(encoding="utf-8")
    start = readme.index("<!-- TABLE_START -->") + len("<!-- TABLE_START -->")
    end = readme.index("<!-- TABLE_END -->", start)
    path.write_text(
        readme[:start] + "\n\n" + "\n".join(catalog) + "\n" + readme[end:],
        encoding="utf-8",
    )
