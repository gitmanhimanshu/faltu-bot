"""Blog ke cover (1200x675) banata hai:  python blog_cover.py   (sirf naye; sab dobara: --all. Chrome aur Pillow chahiye, server par nahi)"""
import html
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

from blog_page import VARG

WEB = Path(__file__).with_name("web")
CHROME = next(p for p in map(Path, ("C:/Program Files/Google/Chrome/Application/chrome.exe", "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe")) if p.exists())
RANG = (("#0f4c43", "#ffc83d", "#fff"), ("#ffc83d", "#0a352f", "#0a352f"), ("#b92d1c", "#ffc83d", "#fff"), ("#f3ecdc", "#b92d1c", "#0a352f"))
CSS = """*{margin:0;box-sizing:border-box}section{position:relative;width:1200px;height:675px;overflow:hidden;font-family:"Baloo 2",sans-serif}
h1{position:absolute;left:64px;top:64px;width:760px;font:400 62px/1.14 Bungee,Impact,sans-serif;text-wrap:balance}
.bot{position:absolute;right:-50px;bottom:-70px;width:470px;transform:rotate(-6deg)}
.varg{position:absolute;right:56px;top:40px;font:700 26px "Baloo 2",sans-serif}h1{margin-top:20px}
.dev{position:absolute;left:64px;bottom:52px;display:flex;align-items:center;gap:20px;font-size:30px;font-weight:700;line-height:1.2}.dev img{width:92px;height:92px;border-radius:50%;border:4px solid currentColor}.dev small{display:block;font-size:25px;font-weight:500}"""


def main():
    (WEB / "blog").mkdir(exist_ok=True)
    foto, logo = (WEB / "himanshu-yadav.jpg").as_uri(), (WEB / "logo.svg").as_uri()
    kaam = []
    for v, (varg, lekhs) in enumerate(VARG):
        for i, (slug, _, t, *_) in enumerate(lekhs):
            if "--all" not in sys.argv and (WEB / "blog" / f"{slug}.jpg").exists():
                continue
            bg, h, ink = RANG[(i + v) % len(RANG)]
            size = 62 if len(t) <= 56 else 54
            kaam.append((slug, f'<section style="background:{bg};color:{ink}"><div class="varg">{varg}</div><h1 style="color:{h};font-size:{size}px">{html.escape(t, False)}</h1>'
                               f'<img class="bot" style="transform:rotate({(-6, 5, -14, 11, 0)[i % 5]}deg)" src="{logo}"><div class="dev"><img src="{foto}"><span>Himanshu Yadav<small>faltu.mimanasa.online</small></span></div></section>'))
    for n in range(0, len(kaam), 12):  # Chrome bahut lambi photo nahi leta
        hissa = kaam[n:n + 12]
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
            d = Path(d)
            (d / "c.html").write_text('<!DOCTYPE html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700&family=Bungee" rel="stylesheet">'
                                      f"<style>{CSS}</style>{''.join(x for _, x in hissa)}", encoding="utf-8")
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={d / 'p'}", f"--window-size=1200,{675 * len(hissa)}",
                            "--virtual-time-budget=8000", f"--screenshot={d / 'c.png'}", (d / "c.html").as_uri()], capture_output=True, timeout=60, check=True)
            im = Image.open(d / "c.png").convert("RGB")
            for i, (slug, _) in enumerate(hissa):
                im.crop((0, 675 * i, 1200, 675 * (i + 1))).save(WEB / "blog" / f"{slug}.jpg", quality=82, optimize=True, progressive=True)
    print(len(kaam), "cover")


if __name__ == "__main__":
    main()
