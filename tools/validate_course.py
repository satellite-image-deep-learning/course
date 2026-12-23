"""Check the rendered course, citation targets and published Colab links."""
import ast
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE = Path("_site").resolve()
PUBLIC_ROOT = "https://satellite-image-deep-learning.github.io/course/"
COLAB = "https://colab.research.google.com/github/satellite-image-deep-learning/course/blob/main/"
errors = []


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.neighbours = {}
        self.in_main = False
        self.seen_image = False
        self.in_video_template = False
        self.in_paragraph = False
        self.in_code = False
        self.links = []
        self.ids = set()
        self.citations = set()
        self.meta = {}
        self.answers = 0
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "main":
            self.in_main = True
        if tag == "meta":
            key = attrs.get("property") or attrs.get("name")
            self.meta[key] = (attrs.get("content") or "").strip()
        classes = attrs.get("class", "").split()
        if tag == "img" and (self.in_main or "sidebar-logo" in classes):
            if not (attrs.get("alt") or "").strip():
                errors.append(f"{self.path.name}: missing alt text on {attrs.get('src')}")
        if self.in_main and tag == "summary":
            self.answers += 1
        if self.in_main and "callout-header" in classes and attrs.get("data-bs-toggle") == "collapse":
            errors.append(f"{self.path.name}: use a keyboard-accessible details/summary instead of a collapsed callout")
        if tag == "img" and self.in_main:
            expected = "lazy" if self.seen_image else "eager"
            if attrs.get("loading", "eager") != expected:
                errors.append(f"{self.path.name}: expected {expected} loading for {attrs.get('src')}")
            self.seen_image = True
        if tag == "template":
            self.in_video_template = "youtube-player" in classes
        if tag == "iframe" and "youtube.com/embed/" in attrs.get("src", ""):
            if not (attrs.get("title") or "").strip():
                errors.append(f"{self.path.name}: missing video title for {attrs['src']}")
            if not self.in_video_template or attrs.get("loading") != "lazy":
                errors.append(f"{self.path.name}: expected a lazy YouTube player for {attrs['src']}")
        if tag == "link" and attrs.get("rel") in ("prev", "next"):
            self.neighbours[attrs["rel"]] = Path(attrs["href"]).name
        if tag == "p":
            self.in_paragraph = True
        if tag == "code":
            self.in_code = True
        if "id" in attrs:
            self.ids.add(attrs["id"])
        self.citations.update(attrs.get("data-cites", "").split())
        for key in ("src", "href"):
            if attrs.get(key):
                self.links.append(attrs[key])

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        if tag == "template":
            self.in_video_template = False
        if tag == "p":
            self.in_paragraph = False
        if tag == "code":
            self.in_code = False

    def handle_data(self, data):
        if self.in_paragraph and not self.in_code:
            heading = re.search(r"(?<!\S)#{2,6}\s+[^\n]+", data)
            if heading:
                errors.append(f"{self.path.name}: unrendered heading {heading[0][:80]}")


def check_reading_order():
    # Quarto builds the previous/next links from the sidebar. Compare them
    # with the independently maintained numbered questions on Welcome.
    guide = re.findall(r"^(\d+)\. \[.+?\]\(([-\w]+)\.qmd\)", Path("index.qmd").read_text(), re.M)
    if [int(number) for number, _ in guide] != list(range(1, len(lessons) + 1)):
        errors.append("index.qmd: number the course guide consecutively from 1")
    if sorted(name for _, name in guide) != sorted(lessons):
        errors.append("index.qmd: include each lesson once in the course guide")
    order = ["index.html", *(f"{name}.html" for _, name in guide), "glossary.html"]
    for left, right in zip(order, order[1:]):
        for name, rel, expected in ((left, "next", right), (right, "prev", left)):
            page = pages.get(SITE / name)
            if page and page.neighbours.get(rel) != expected:
                errors.append(f"{name}: expected {rel} link to {expected} in course guide order")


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
    page = pages.get(SITE / source.with_suffix(".html"))
    if page is None:
        errors.append(f"{source}: page missing")
        continue
    if not page.meta.get("description"):
        errors.append(f"{source}: missing page description")
    for prefix in ("og", "twitter"):
        for field in ("title", "description", "image:alt"):
            if not page.meta.get(f"{prefix}:{field}"):
                errors.append(f"{source}: missing {prefix}:{field}")
        image = page.meta.get(f"{prefix}:image", "")
        if not image.startswith(PUBLIC_ROOT) or not (SITE / image.removeprefix(PUBLIC_ROOT)).is_file():
            errors.append(f"{source}: expected published {prefix} image under {PUBLIC_ROOT}")
    if source.stem not in ("index", "glossary") and not page.answers:
        errors.append(f"{source}: missing exercise disclosure")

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
    "uncertainty": (["uncertainty"], ["helber2019", "guo2017calibration", "lakshminarayanan2017", "ovadia2019", "geifman2017"]),
    "dataset-creation": (["dataset-creation"], ["roberts2017", "mcfeeters1996"]),
    "prediction": (["prediction"], ["akyon2022", "kerner2024", "cheng2014"]),
    "super-resolution": (["super-resolution"], ["aybar2024opensr", "donike2025"]),
    "cloud-removal": (["cloud-removal"], ["requena2021earthnet", "stucker2023utilise", "ebel2023uncrtaints"]),
    "clouds": (["clouds"], ["aybar2022", "aybar2024", "ronneberger2015"]),
    "data-fusion": (["data-fusion"], ["bonafilia2020", "xu2006", "ronneberger2015"]),
    "sar": (["sar"], ["bonafilia2020", "ronneberger2015"]),
    "vision-language-models": (["vision-language-models"], ["helber2019", "radford2021clip", "liu2024remoteclip"]),
    "active-learning": (["active-learning"], ["olmoearth12", "garnot2022", "sener2018"]),
    "foundation-models": (["foundation-models"], ["olmoearth12", "garnot2022"]),
    "regression": (["regression"], ["fogel2024", "ronneberger2015"]),
    "time-series": (["time-series"], ["garnot2021", "garnot2022", "hochreiter1997"]),
    "instance-segmentation": (["instance-segmentation"], ["kerner2024", "ronneberger2015"]),
    "object-detection": (["object-detection", "rotated-boxes"], ["cheng2014", "ren2015", "robinson2025"]),
    "change-detection": (["change-detection"], ["chen2020levir", "daudt2018"]),
    "classification": (["classification", "classification-torchgeo"], ["helber2019"]),
    "augmentation": (["augmentation"], ["bonafilia2020", "ronneberger2015", "illarionova2021"]),
    "image-registration": (["image-registration"], ["aybar2024opensr", "hansch2026sn9", "sun2021loftr", "tuzcuoglu2024xoftr", "corley2026registration"]),
    "image-preprocessing": (["image-preprocessing"], ["aybar2024"]),
    "segmentation": (["segmentation"], ["boguszewski2021", "ronneberger2015"]),
}
check_reading_order()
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
