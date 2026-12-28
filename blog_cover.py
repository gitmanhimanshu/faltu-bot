"""Blog ke cover (1200x675) banata hai:  python blog_cover.py   (Chrome aur Pillow chahiye, server par nahi)"""
import html
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

from blog_page import BLOG

WEB = Path(__file__).with_name("web")
CHROME = next(p for p in map(Path, ("C:/Program Files/Google/Chrome/Application/chrome.exe", "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe")) if p.exists())
RANG = (("#0f4c43", "#ffc83d", "#fff"), ("#ffc83d", "#0a352f", "#0a352f"), ("#b92d1c", "#ffc83d", "#fff"), ("#f3ecdc", "#b92d1c", "#0a352f"))
CSS = """*{margin:0;box-sizing:border-box}section{position:relative;width:1200px;height:675px;overflow:hidden;font-family:"Baloo 2",sans-serif}
h1{position:absolute;left:64px;top:64px;width:760px;font:400 62px/1.14 Bungee,Impact,sans-serif;text-wrap:balance}
.bot{position:absolute;right:-50px;bottom:-70px;width:470px;transform:rotate(-6deg)}
.dev{position:absolute;left:64px;bottom:52px;display:flex;align-items:center;gap:20px;font-size:30px;font-weight:700;line-height:1.2}.dev img{width:92px;height:92px;border-radius:50%;border:4px solid currentColor}.dev small{display:block;font-size:25px;font-weight:500}"""


def main():
    (WEB / "blog").mkdir(exist_ok=True)
    foto, logo = (WEB / "himanshu-yadav.jpg").as_uri(), (WEB / "logo.svg").as_uri()
    body = ""
    for i, (_, _, t, *_) in enumerate(BLOG):
        bg, h, ink = RANG[i % len(RANG)]
        body += (f'<section style="background:{bg};color:{ink}"><h1 style="color:{h}">{html.escape(t, False)}</h1><img class="bot" src="{logo}">'
                 f'<div class="dev"><img src="{foto}"><span>Himanshu Yadav<small>faltu.mimanasa.online</small></span></div></section>')
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        d = Path(d)
        (d / "c.html").write_text('<!DOCTYPE html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700&family=Bungee" rel="stylesheet">'
                                  f"<style>{CSS}</style>{body}", encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={d / 'p'}", f"--window-size=1200,{675 * len(BLOG)}",
                        "--virtual-time-budget=8000", f"--screenshot={d / 'c.png'}", (d / "c.html").as_uri()], capture_output=True, timeout=60, check=True)
        im = Image.open(d / "c.png").convert("RGB")
        for i, (slug, *_) in enumerate(BLOG):
            im.crop((0, 675 * i, 1200, 675 * (i + 1))).save(WEB / "blog" / f"{slug}.jpg", quality=84, optimize=True, progressive=True)
    print(len(BLOG), "cover")


if __name__ == "__main__":
    main()
