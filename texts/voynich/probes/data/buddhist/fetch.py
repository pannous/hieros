"""fetch zh.wikisource pages (action=raw) into this folder: python3 fetch.py"""
import re, sys, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).parent
UA = {"User-Agent": "Mozilla/5.0 (research script)"}
def raw(title):
    url = "https://zh.wikisource.org/w/index.php?title=" + urllib.parse.quote(title) + "&action=raw"
    for _ in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode()
        except Exception:
            time.sleep(2)
    print("NOT FOUND:", title, file=sys.stderr)  # loud: an empty .raw file shrinks the genre without notice
    return ""
def follow(text):
    m = re.match(r"#(?:重定向|REDIRECT)\s*\[\[([^\]]+)\]\]", text.strip(), re.I)
    return raw(m.group(1)) if m else text
single = {"heart": "般若波羅蜜多心經 (玄奘譯)", "diamond": "金剛般若波羅蜜經 (鳩摩羅什)", "amitabha": "佛說阿彌陀經",
          "dabei": "大悲咒", "lengyan": "楞嚴經/楞嚴神咒", "qianziwen": "千字文", "lisao": "離騷", "jiuge": "九歌",
          "wangsheng": "往生咒", "butiange": "步天歌 (王希明)", "zhunti": "準提神咒", "xiaozai": "消災吉祥神咒"}
collections = {"shijing": ("詩經", r"\[\[/([^\]|]+)", "詩經/"), "tangshi": ("唐詩三百首", r"^#[^\[\n]*\[\[([^\]|]+)", "")}  # index page, its links, path before them
def missing(name):  # a page once fetched is not fetched again
    path = HERE / f"{name}.raw"
    return not path.exists() or not path.stat().st_size
for name, title in single.items():
    if missing(name):
        (HERE / f"{name}.raw").write_text(follow(raw(title)))
for name, (index, link, before) in collections.items():
    if missing(name):
        poems = re.findall(link, raw(index), re.M)
        (HERE / f"{name}.raw").write_text("\n".join(follow(raw(before + p)) for p in poems))
        print(name, len(poems), "poems")
