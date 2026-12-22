"""Check the rendered course, citation targets and published Colab links."""
import ast
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE = Path("_site").resolve()
COLAB = "https://colab.research.google.com/github/satellite-image-deep-learning/course/blob/main/"
errors = []


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.citations = set()
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        self.citations.update(attrs.get("data-cites", "").split())
        for key in ("src", "href"):
            if attrs.get(key):
                self.links.append(attrs[key])


def check_lab(path):
    notebook = json.loads(path.read_text())
    for cell in notebook["cells"]:
        source = "".join(cell["source"])
        if cell["cell_type"] == "code" and not source.startswith("%pip"):
            ast.parse(source, filename=str(path))
    if COLAB + path.as_posix() not in path.read_text():
        errors.append(f"{path}: missing self-link")


pages = {p: Page(p) for p in SITE.glob("*.html")}
for source in Path(".").glob("*.qmd"):
    if SITE / source.with_suffix(".html") not in pages:
        errors.append(f"{source}: page missing")
for path, page in pages.items():
    for citation in page.citations:
        if f"ref-{citation}" not in page.ids:
            errors.append(f"{path.name}: unresolved citation {citation}")
    for link in page.links:
        url = urlsplit(link)
        if url.netloc == "colab.research.google.com" and not url.path.startswith("/assets/"):
            notebook = Path(link.removeprefix(COLAB))
            if not link.startswith(COLAB) or not notebook.is_file():
                errors.append(f"{path.name}: invalid notebook {link}")
        if url.scheme or url.netloc:
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        if target.is_dir():
            target /= "index.html"
        if not target.is_relative_to(SITE) or not target.is_file():
            errors.append(f"{path.name}: missing {link}")
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append(f"{path.name}: missing anchor {link}")

lessons = {
    "dataset-creation": (["dataset-creation"], ["roberts2017", "mcfeeters1996"]),
    "prediction": (["prediction"], ["akyon2022", "kerner2024", "cheng2014"]),
    "super-resolution": (["super-resolution"], ["aybar2024opensr", "donike2025"]),
    "clouds": (["clouds"], ["aybar2022", "aybar2024", "ronneberger2015"]),
    "data-fusion": (["data-fusion"], ["bonafilia2020", "xu2006", "ronneberger2015"]),
    "sar": (["sar"], ["bonafilia2020", "ronneberger2015"]),
    "foundation-models": (["foundation-models"], ["olmoearth12", "garnot2022"]),
    "regression": (["regression"], ["fogel2024", "ronneberger2015"]),
    "time-series": (["time-series"], ["garnot2021", "garnot2022", "hochreiter1997"]),
    "instance-segmentation": (["instance-segmentation"], ["kerner2024", "ronneberger2015"]),
    "object-detection": (["object-detection"], ["cheng2014", "ren2015", "robinson2025"]),
    "change-detection": (["change-detection"], ["chen2020levir", "daudt2018"]),
    "classification": (["classification", "classification-torchgeo"], ["helber2019"]),
    "image-preprocessing": (["image-preprocessing"], ["aybar2024"]),
    "segmentation": (["segmentation"], ["boguszewski2021", "ronneberger2015"]),
}
for lesson, (labs, sources) in lessons.items():
    chapter = pages.get(SITE / f"{lesson}.html")
    for name in labs:
        lab = Path(f"notebooks/{name}.ipynb")
        check_lab(lab)
        if not chapter or COLAB + str(lab) not in chapter.links:
            errors.append(f"Missing link to {lab}")
    for source in sources:
        if not chapter or source not in chapter.citations:
            errors.append(f"Missing citation in {lesson}: {source}")
if errors:
    raise SystemExit("\n".join(sorted(set(errors))))
print(f"Checked {len(pages)} pages and {sum(len(labs) for labs, _ in lessons.values())} notebooks")
