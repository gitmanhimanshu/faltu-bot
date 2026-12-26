"""Alag alag tarah ke users bankar poori poori chat:  python user_test.py [kitne message]     (bina number ke 2,00,000)

Har user ka apna mizaaj, likhne ka tareeka aur yaad hoti hai, aur har user do baar chat karta hai (doosri baar nayi chat).
Dekhta hai: crash, khaali jawaab, galat hisaab, gambheer baat par mazaak, us user ko wahi jawaab dobara. Poori chats: /users
"""
import html
import random
import re
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import engine
import hazaar_test
from engine import Session
from hazaar_test import DEVA, GAMBHEER_Q, SAWAAL, samjha, typo
from lakh_test import MADAD, ek
from yaad import Yaad, core


def S(*keys):
    return [q for k in keys for q in SAWAAL.get(k, [])]


def L(text):
    return [x.strip() for x in text.replace("\n", "|").split("|") if x.strip()]


CHHOTA = L("haan|nahi|ok|hmm|accha|kyun|phir|kya|haha|sach mein|pata nahi|theek hai|aur batao")
TAANA = L("""tu bhi to gyan deta hai|gyan mat de|tu bhi to yahi karta hai|tu bhi to free baitha hai|tu bahut bolta hai|tu baat ghuma raha hai|seedha jawab de|maine kuch aur poocha tha|ye kya jawab hai|tu badal gaya hai
tu mujhse jalta hai|tere paas koi kaam nahi hai|tu bada hero ban raha hai|tujhse na ho payega|tu galat hai|tujhe kya pata|tu samajhta nahi hai|isme hasne wali kya baat hai|tu sirf bolta hai karta kuch nahi|tu bhi to insaan nahi hai""")
STUDENT = L("""kal exam hai kuch nahi padha|mera result kab aayega|maths samajh nahi aata|teacher ne daanta|attendance kam hai|homework kar do|mujhe padhao|backlog lag gayi|assignment copy karte pakda gaya|topper kaise banu
hostel ka khana ganda hai|class mein neend aa rahi hai|board exam se darr lagta hai|sir ne mera phone le liya|kitne marks aayenge|padhai mein mann nahi lagta|chemistry kaise yaad karu|college mein pehla din hai""")
OFFICE = L("""boss bahut chillata hai|salary kab aayegi|increment nahi mila|meeting boring hai|kal deadline hai|naukri chhodni hai|resume kaise banau|boss ne sunday ko bulaya hai|work from home khatam ho gaya|printer nahi chal raha
office mein neend aa rahi hai|chhutti nahi mil rahi|notice period chal raha hai|laptop slow hai|emi bharni hai|traffic mein phasa hoon|monday se nafrat hai mujhe|interview hai kal""")
AASHIQ = L("""crush ko kaise impress karu|usne seen karke chhod diya|gf naraz hai kya karu|propose kaise karu|usne mujhe bhaiya bola|bf reply nahi karta|kya wo mujhse pyaar karti hai|crush ne story dekh li|breakup ho gaya|ek shayari sunao
valentine pe kya du|uska message aaya|kya main usko call karu|love marriage ya arrange marriage|ex ka message aaya""")
GHAR = L("""gas khatam ho gayi|kaam wali nahi aayi|aaj kya pakau|doodh ubal gaya|bachcha raat bhar rota hai|saas aa rahi hai|daal mein namak zyada ho gaya|pyaz itna mehnga kyun hai|light chali gayi|mehmaan aa rahe hain
kapde sookh nahi rahe|padosi zor se gaana bajata hai|sabzi wale ne dhaniya nahi diya|mummy remote nahi de rahi|roti gol nahi banti""")
ENGLISH = L("""how are you|what is your name|how old are you|where do you live|tell me a joke|i am bored|do you love me|what are you doing|are you a bot|who made you|what is black hole|i love you|you are beautiful|can you help me
what should i do|good morning|good night|thank you|you are stupid|tell me a story|do you like pizza|sing a song""")
AAM = S("greet", "how_are_you", "doing", "joke", "story", "love", "food", "money", "bored", "going", "marry", "secret", "thanks", "photo", "treat", "are_you_bot")

# naam: (sawaalon ke thaile aur unka wazan, likhne ka tareeka)
USERS = {
    "Student": ([(STUDENT, 5), (AAM, 3), (CHHOTA, 2)], "aam"), "Office wala": ([(OFFICE, 5), (AAM, 3), (CHHOTA, 2)], "aam"),
    "Aashiq": ([(AASHIQ, 5), (AAM, 3), (CHHOTA, 2)], "emoji"), "Gharelu": ([(GHAR, 5), (AAM, 3), (CHHOTA, 1)], "aam"),
    "Taana maarne wala": ([(TAANA, 6), (S("angry", "nahi_pata", "kya_kar_lega"), 2), (AAM, 2)], "aam"), "Jaldi wala": ([(CHHOTA, 5), (AAM, 5)], "chhota"),
    "Chillane wala": ([(AAM, 5), (OFFICE, 2), (TAANA, 2)], "caps"), "Galat spelling": ([(AAM, 5), (STUDENT, 2), (GHAR, 2)], "typo"),
    "Hindi mein": ([(list(DEVA), 1)], "aam"), "English mein": ([(ENGLISH, 1)], "aam"),
    "Ek hi sawaal wala": ([(AAM, 1)], "ek"), "Kuch bhi poochhne wala": ([], "random"),
}


def likho(R, q, dhang):
    if dhang == "caps":
        return q.upper()
    if dhang == "typo" and R.random() < .6:
        hazaar_test.R = R
        return typo(q) or q
    if dhang == "emoji" and R.random() < .3:
        return q + R.choice([" 😍", " 😭", " ❤️", " 🥺"])
    if dhang == "aam" and R.random() < .25:
        return R.choice(["yaar ", "bhai ", "acha "]) + q if R.random() < .4 else q + R.choice([" yaar", " bhai", " na", "??"])
    return q


def tukda(args):
    seed, n = args
    R = random.Random(seed); engine.random.seed(seed)
    ginti, aam, galat, chats, dohra, nakhre = Counter(), Counter(), [], [], Counter(), Counter()
    users = kiye = 0
    names = list(USERS)
    while kiye < n:
        naam = names[(seed + users) % len(names)]; users += 1
        thaile, dhang = USERS[naam]
        yaad, bola, chat = Yaad(), set(), []
        ek_hi = R.choice(AAM)
        for baar in range(2):   # doosri baar nayi chat, par wahi user
            s = Session(yaad)
            for i in range(R.randint(8, 16)):
                kism = ""
                if dhang == "random":
                    kism, q = ek(R)
                elif dhang == "ek":
                    q = ek_hi if R.random() < .5 else R.choice(AAM)
                else:
                    q = likho(R, R.choice(R.choices([t for t, _ in thaile], [w for _, w in thaile])[0]), dhang)
                    if R.random() < .004:
                        kism, q = "gambheer", R.choice(GAMBHEER_Q)
                s.raasta = None; kiye += 1; ginti[naam] += 1
                try:
                    a = s.reply(q)
                except Exception as e:
                    galat.append(("crash", naam, q, repr(e))); continue
                chat.append((q, a))
                if not a.strip():
                    galat.append(("khaali", naam, q, a))
                elif re.search(r"\{\w*\}", a) and "{" not in q:
                    galat.append(("adhoora", naam, q, a))
                if kism == "hisaab" and str(eval(q)) not in a.replace(",", ""):
                    galat.append(("hisaab", naam, q, a))
                if kism == "gambheer" and a not in MADAD:
                    galat.append(("gambheer", naam, q, a))
                if a not in MADAD and s.raasta != "math":
                    c = core(a.split("\n\n")[0]); dohra[naam] += c in bola; bola.add(c)
                if not samjha(s.raasta) and kism not in {"kachra", "gambheer"}:
                    aam[naam] += 1
            chat.append(None)
        if R.random() < .02:
            chats.append((naam, chat))
    return ginti, aam, galat, chats, dohra, users


def main(n=200_000):
    start = time.time(); ginti, aam, galat, chats, dohra, users = Counter(), Counter(), [], [], Counter(), 0
    with ProcessPoolExecutor(max_workers=4) as ex:
        for g, a, b, c, d, u in ex.map(tukda, [(i, 2500) for i in range(n // 2500)]):
            ginti += g; aam += a; galat += b; chats += c; dohra += d; users += u
    total = sum(ginti.values())
    print(f"{total:,} message, {users:,} alag users, {time.time() - start:.0f}s")
    for k in USERS:
        print(f"  {k:24}{ginti[k]:7,}   samajh nahi aaya {100 * aam[k] / max(ginti[k], 1):4.1f}%   wahi jawaab dobara {dohra[k]:4}")
    print("GALTIYAN:", dict(Counter(x[0] for x in galat)))
    page(total, users, ginti, aam, dohra, galat, chats)
    return galat, chats


def page(total, users, ginti, aam, dohra, galat, chats):
    by = {}
    for naam, chat in chats:
        by.setdefault(naam, []).append(chat)
    e = html.escape
    rows = "".join(f"<tr><td>{e(k)}<td>{ginti[k]:,}<td>{100 - 100 * aam[k] / max(ginti[k], 1):.1f}%<td>{dohra[k]}" for k in USERS)
    out = "".join(f"<details><summary>{e(naam)}, chat {i + 1}</summary>" + "".join("<hr>" if m is None else f'<p class="u">{e(m[0])}</p>' + "".join(f'<p class="b">{e(x)}</p>' for x in m[1].split("\n\n")) for m in chat[:-1]) + "</details>"
                  for naam in USERS for i, chat in enumerate(by.get(naam, [])[:5]))
    Path(__file__).with_name("user_report.html").write_text(f"""<!doctype html><html lang="hi-Latn"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Faltu Bot: alag users ka test</title>
<style>:root{{color-scheme:light dark}}body{{font:16px/1.45 system-ui,sans-serif;max-width:760px;margin:auto;padding:20px 16px}}table{{width:100%;border-collapse:collapse;margin:16px 0 24px}}td,th{{padding:7px 4px;text-align:right;border-bottom:1px solid #8885}}td:first-child,th:first-child{{text-align:left}}
details{{border-bottom:1px solid #8885}}summary{{padding:12px 0;font-weight:600;cursor:pointer}}p.u,p.b{{width:fit-content;max-width:84%;margin:4px 0;padding:7px 13px;border-radius:15px;overflow-wrap:anywhere}}p.u{{margin:10px 0 4px auto;background:#ffd45c;color:#2b2204}}p.b{{background:#8883}}hr{{margin:18px 0;border:0;border-top:2px dashed #8888}}</style>
<h1>{users:,} users, {total:,} message</h1><p>Galtiyan (crash, khaali, galat hisaab, gambheer baat par mazaak): <b>{len(galat)}</b>. "Samjha" matlab bot ne koi vishay pakda. Joke kitna fit hai, yeh neeche chats padh ke dekho.</p>
<table><tr><th>User<th>Message<th>Samjha<th>Wahi jawaab dobara</tr>{rows}</table><h2>Poori chats</h2><p>Tooti line ke baad wahi user nayi chat kholta hai.</p>{out}</html>""", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    galat, _ = main(int(sys.argv[1]) if len(sys.argv) > 1 else 200_000)
    for x in galat[:15]:
        print("  ", *x, sep=" | ")
    sys.exit(bool(galat))
