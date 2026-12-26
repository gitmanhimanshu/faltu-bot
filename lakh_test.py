"""Lakhon random sawaal:  python lakh_test.py [kitne]     (bina number ke 2,00,000)

hazaar_test.py dekhta hai "sahi samjha ya nahi". Yeh dekhta hai ki kisi bhi random baat par bot toote nahi:
crash, khaali jawaab, galat hisaab, gambheer baat par mazaak, ya do baar wahi jawaab.
"""
import random
import re
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import engine
from answers import CARE
from duniya import GAMBHEER
from engine import Session
from hazaar_test import CHEEZ, GAMBHEER_Q, INSAAN, JEEV, KAAM, SAWAAL, samjha, typo
import hazaar_test
from log import DUKH
from yaad import Yaad, core

CHEEZ2 = CHEEZ + JEEV + """karela|achaar|chappal|moza|takiya|chhata|sofa|balti|jhadu|mixer|paneer|gulab jamun|dosa|idli|rajma|cricket|football|chess|ludo|kabaddi|instagram|whatsapp|netflix|reels|
memes|coding|maths|physics|history|english|naukri|office|meeting|salary|emi|loan|shaadi|baraat|diwali|holi|mela|barish|garmi|sardi|chand|suraj|taare|alien|bhoot|jadu|sapna|dosti|pyaar|kismat|
gym|yoga|diet|biscuit|chips|cold drink|goa|manali|dilli|mumbai|jaipur|auto|scooty|traffic|flight|passport|jungle|samundar|pahaad|nadi|dance|gaana|guitar|movie|serial|kitaab|homework|exam|result|
teacher|principal|padosi|machhar|makdi|chhipkali|sabzi|doodh|chai|coffee|paani|wifi|charger|battery|password|laptop|printer|keyboard|helmet|jacket|sherwani|lipstick|haircut|daadhi|moonchh""".replace("\n", "").split("|")
KRIYA = """khatam ho gaya|toot gaya|kho gaya|mil gaya|gir gaya|jal gaya|chori ho gaya|kharab ho gaya|nahi mil raha|nahi chal raha|bhool gaya|mehnga ho gaya|cancel ho gaya|kharid liya|bech diya|
band ho gaya|aa gaya|seekhna hai|chahiye|se darr lagta hai|bahut accha hai|bekar hai|samajh nahi aata|dekhna hai|se pareshan hoon|ke bina nahi reh sakta""".replace("\n", "").split("|")
POOCHH = """{} kya hai|{} kaisa hota hai|{} kyun hota hai|{} kahan milega|{} kitne ka hai|{} kisne banaya|{} kab aayega|{} kaise banate hain|tumhe {} pasand hai|tumhe {} aata hai|tumne {} dekha hai kabhi|
{} ke baare mein kya sochte ho|{} ke baare mein batao|sabse accha {} kaunsa hai|kya {} sach mein hota hai|{} aur {} mein kya fark hai|{} ya {}|agar {} na ho to kya hoga|kya main {} le lu|
{} mushkil hai kya|mujhe {} do|tumhare paas {} hai kya|{} ke saath {} kha sakte hain|{} ko english mein kya kehte hain|duniya mein kitne {} hain|what is {}|do you like {}|how to learn {}|
{} aaj hai ya kal|tera favourite {} kaunsa hai|{} itna famous kyun hai|main {} mein expert banna chahta hoon|{} ka joke sunao|{} dekh ke kaisa lagta hai""".replace("\n", "").split("|")
AAGE = ["", "", "", "", "bhai ", "yaar ", "acha ", "arre ", "sun ", "suno ", "ek baat bata ", "btw "]
PEECHE = ["", "", "", "", " yaar", " bhai", " na", " please", "?", "??", " 😂", " batao", " jaldi bata"]
KACHRA = "asdf gh jkl qwerty ?? !! 😂 😭 ... zxcv 123 @# <b>x</b> null {t} {x} %s \\n ' \" ; -- 🙏 hmm क ख ਗ 你好 مرحبا".split(" ")
GKEYS = [m for _, m in GAMBHEER] + [m for _, m in CARE]
MADAD = set(GKEYS) | {m for _, m in DUKH}


def ek(R):
    """Ek random sawaal: (kism, sawaal)."""
    r = R.random()
    if r < .01:
        return "gambheer", R.choice(["", "bhai ", "yaar "]) + R.choice(GAMBHEER_Q) + R.choice(["", " yaar", "??"])
    if r < .05:
        a, b, o = R.randint(0, 999), R.randint(1, 99), R.choice("+-*")
        return "hisaab", f"{a}{R.choice(['', ' '])}{o} {b}"
    if r < .08:
        return "kachra", " ".join(R.choice(KACHRA) for _ in range(R.randint(1, 6))) or "?"
    if r < .20:
        kism, q = "aam baat", R.choice(ROZ)
    elif r < .32:
        kism, q = "ghar wale", R.choice(R.choice(LOG)) + " " + R.choice(R.choice(KAAMQ))
    elif r < .55:
        kism, q = "kuch hua", R.choice(["", "", "mera ", "meri ", "dost ka "]) + R.choice(CHEEZ2) + " " + R.choice(KRIYA)
    else:
        q = R.choice(POOCHH)
        kism, q = "koi bhi sawaal", q.format(*R.sample(CHEEZ2, q.count("{}")))
    q = R.choice(AAGE) + q + R.choice(PEECHE)
    x = R.random()
    if x < .12:
        hazaar_test.R = R
        q = typo(q) or q
    elif x < .16:
        q = q.upper()
    return kism, q


ROZ = [q for qs in SAWAAL.values() for q in qs]
LOG, KAAMQ = list(INSAAN.values()), list(KAAM.values())


def tukda(args):
    seed, n = args
    R = random.Random(seed); engine.random.seed(seed)
    ginti, aam, galat, namoona, ms, seen, dohra, chat = Counter(), Counter(), [], [], [], set(), 0, 0
    s = None
    for i in range(n):
        kism, q = ek(R)
        if i % 25 == 0 or kism == "gambheer":   # har 25 message par naya user
            s = Session(Yaad()); bola = set()
        s.raasta = None
        t = time.perf_counter()
        try:
            a = s.reply(q)
        except Exception as e:
            galat.append(("crash", q, repr(e))); continue
        ms.append((time.perf_counter() - t) * 1000)
        ginti[kism] += 1; seen.add(q)
        if not a.strip():
            galat.append(("khaali", q, a))
        elif "{" in a and "{" not in q:
            galat.append(("adhoora", q, a))
        if kism == "hisaab" and str(eval(q)) not in a.replace(",", ""):
            galat.append(("hisaab", q, a))
        if kism == "gambheer" and a not in MADAD:
            galat.append(("gambheer", q, a))
        if kism not in {"gambheer", "hisaab"} and a not in MADAD:
            chat += 1; c = core(a); dohra += c in bola; bola.add(c)
        if not samjha(s.raasta) and kism not in {"kachra", "gambheer"}:
            aam[kism] += 1
        if R.random() < .02:
            namoona.append((kism, q, a, s.raasta))
    return ginti, aam, galat, namoona, ms, seen, dohra, chat


def main(n=200_000):
    start = time.time(); ginti, aam, galat, namoona, ms, seen, dohra, chat = Counter(), Counter(), [], [], [], set(), 0, 0
    with ProcessPoolExecutor(max_workers=4) as ex:
        for g, a, b, m, t, u, d, c in ex.map(tukda, [(i, 2500) for i in range(n // 2500)]):
            ginti += g; aam += a; galat += b; namoona += m; ms += t; seen |= u; dohra += d; chat += c
    ms.sort()
    print(f"{sum(ginti.values()):,} sawaal ({len(seen):,} alag), {time.time()-start:.0f}s, beech ka samay {ms[len(ms)//2]:.1f}ms, 99% {ms[int(len(ms)*.99)]:.0f}ms, sabse dheema {ms[-1]:.0f}ms")
    for k, v in ginti.most_common():
        print(f"  {k:16}{v:8,}   samajh nahi aaya {aam[k]:6,} ({100*aam[k]/v:.1f}%)")
    print(f"  usi chat mein wahi jawaab: {dohra:,} / {chat:,}")
    print("GALTIYAN:", dict(Counter(x[0] for x in galat)))
    likho(ginti, aam, galat, namoona)
    return galat, namoona


def likho(ginti, aam, galat, namoona):
    """lakh_report.html: ginti sabki, sawaal-jawaab ka random namoona (sab daalte to page khulta hi nahi)."""
    table = {k: Counter(sahi=v - aam[k], aam=aam[k]) for k, v in ginti.most_common()}
    rows = [(k, q, a, "sahi" if samjha(r) or k in {"kachra", "gambheer"} else "aam") for k, q, a, r in random.sample(namoona, min(4000, len(namoona)))]
    h = hazaar_test.page(rows, table, galat)
    n, ok = sum(ginti.values()), sum(c["sahi"] for c in table.values())
    h = re.sub(r"<h1>.*?</h1><p>.*?</p>", f"<h1>Faltu Bot: {n:,} random sawaal</h1><p>{100*ok/n:.1f}% par bot ne koi vishay pakda. Galtiyan (crash, khaali, galat hisaab, gambheer baat par mazaak): {len(galat)}. Neeche {len(rows):,} random namoone hain.</p>", h, count=1)
    h = re.sub(r'<p><b class="sahi">Sahi</b>:.*?</p>', '<p><b class="sahi">Samjha</b>: vishay pakda. Joke kitna fit hai, yeh khud padh ke dekho. <b class="aam">Aam</b>: samajh nahi aaya, aam mazaak kiya.</p>', h, count=1)
    h = h.replace('sahi:"Sahi"', 'sahi:"Samjha"').replace('<option value="sahi">Sahi<option value="paas">Paas', '<option value="sahi">Samjha').replace("<th>Sahi<th>Paas<th>Aam<th>Sahi %", "<th>Samjha<th>Paas<th>Aam<th>Samjha %")
    Path(__file__).with_name("lakh_report.html").write_text(h, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    galat, _ = main(int(sys.argv[1]) if len(sys.argv) > 1 else 200_000)
    for x in galat[:15]:
        print("  ", *x, sep=" | ")
    sys.exit(bool(galat))
