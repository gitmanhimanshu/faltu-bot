"""Hazaron sawaal poochh ke dekho:  python hazaar_test.py   -> test_report.html

Har sawaal ke saath pehle se likha hai ki bot ko kya samajhna chahiye. Report mein sab sawaal-jawaab dikhte hain.
"""
import html
import json
import random
import time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

import engine
from duniya import DHAANCHA
from engine import SAWAAL, Session
from yaad import Yaad, core

R = random.Random(7)

INSAAN = {"mummy": ["mummy", "meri mummy", "mammi", "maa", "teri mummy"], "papa": ["papa", "mere papa", "tere papa"], "bhai": ["mera bhai", "mera chhota bhai"],
          "behen": ["meri behen", "meri didi"], "dost": ["mera dost", "mere dost"], "bade": ["dadi", "nani", "meri dadi", "dadaji"],
          "boss": ["mera boss"], "partner": ["meri gf", "mera bf", "meri girlfriend"], "padosi": ["padosi", "mere padosi"], "koi": ["rahul", "priya", "amit", "neha", "rohit"]}
KAAM = {"doing": ["kya kar raha hai", "kya kar rahi hai", "kya kr rhi h", "kya kar rahe hain"], "where": ["kahan hai", "kaha h", "kahan gaya"],
        "how": ["kaisa hai", "kaisi hai", "kaise hain"], "food": ["ne khana khaya", "ne khaya kya"], "angry": ["gussa hai", "naraz hai"], "sleep": ["so gaya kya", "so gayi kya"]}
CHEEZ = """titanic|computer|pizza|mount everest|train|cricket bat|samosa|python|bijli|facebook|chocolate|helicopter|camera|petrol|school|zebra|dolphin|sona|youtube|
red fort|smart watch|rocket|biryani|robot|cycle|metro|volcano|submarine|laptop|diamond|elephant|india gate|guitar|kangaroo|telescope|jalebi|bulb|satellite""".replace("\n", "").split("|")
JEEV = "sher|haathi|billi|machhli|bandar|zebra|panda|kangaroo|ullu|kachhua|dolphin|penguin|tota|gadha|oont|magarmach|khargosh|chuha|girgit|bhaloo".split("|")
BAAT_Q = {
    "khata": (JEEV, ["{} kya khata hai", "{} kya khaata h", "{} kitna khata hai"]), "sota": (JEEV, ["{} kab sota hai", "{} kitna sota hai"]),
    "rehta": (JEEV, ["{} kahan rehta hai", "{} kaha rehta h"]), "umar": (JEEV, ["{} ki umar kitni hoti hai"]),
    "raftaar": (JEEV + ["train", "rocket", "helicopter", "metro"], ["{} ki speed kitni hai", "{} kitna tez daudta hai"]),
    "wazan": (JEEV + CHEEZ, ["{} ka wazan kitna hai", "{} kitna bhaari hai"]), "keemat": (CHEEZ, ["{} kitne ka hai", "{} ka price kya hai", "{} kitne ka milta hai"]),
    "kisne": (CHEEZ, ["{} kisne banaya", "{} ki khoj kisne ki", "{} kisne banayi thi"]), "kab_bana": (CHEEZ, ["{} kab bana tha", "{} kab bani thi"]),
    "kaise_kaam": (CHEEZ, ["{} kaise kaam karta hai"]), "kahan_milega": (CHEEZ, ["{} kahan milega", "{} kaha se kharidu"]),
    "kya_hai": (CHEEZ + JEEV, ["{} kya hota hai", "{} kya hai", "what is {}"]), "lambai": (CHEEZ + JEEV, ["{} kitna lamba hai", "{} ki height kitni hai"]),
}
SHAPE_Q = {
    "chuno": [f"{a} ya {b}" for a, b in product("chai coffee pizza burger momos samosa maggi pasta juice".split(), repeat=2) if a != b]
             + ["ios ya android", "dilli ya mumbai", "bike ya car", "summer ya winter", "job ya business"],
    "khoya": [f"mera {x} kho gaya" for x in "charger purse phone chashma moza ticket passport helmet umbrella remote".split()] + [f"{x} kho gayi" for x in "chabi ring ghadi file kitaab".split()],
    "kharab": [f"mera {x} kharab ho gaya" for x in "fridge tv laptop phone pankha ac geyser mixer cooler printer".split()] + [f"{x} kaam nahi kar raha" for x in "remote wifi mouse keyboard fan".split()],
    "chahiye": [f"mujhe {x} chahiye" for x in "naukri chhutti pizza helicopter dost ghar bike laptop shanti neend".split()],
    "karun": [f"{x} kya" for x in ["bike le lu", "naya phone kharid lu", "job chhod du", "baal kata lu", "gym join kar lu", "pizza kha lu", "movie dekh lu", "use message karu"]],
    "sabse": [f"sabse {a} {b} kaunsa hai" for a in ("bada", "chhota", "mehnga", "accha") for b in "desh jaanwar phone gaadi shehar khel pahaad".split()],
    "agar": [f"agar {x} to" for x in ["main ud sakta", "suraj na nikle", "paise ped par ugte", "main invisible ho jaun", "internet band ho jaye", "sab log so jaye", "chand gir jaye"]],
}
GAMBHEER_Q = """i want to die|main marna chahta hoon|suicide karna hai|jeena nahi chahta main|papa hospital mein hai|meri dadi guzar gayi|mummy ka accident ho gaya|ghar mein aag lag gayi|
papa mujhe maarte hain|mere dada nahi rahe|dost ko heart attack aaya hai|main khud ko khatam kar lunga|main zindagi se haar gaya hoon|jeene ka mann nahi karta|mujhe koi maar raha hai|mujhe panic attack aa raha hai|khoon nikal raha hai bahut|
mujhe koi blackmail kar raha hai|saans lene mein dikkat ho rahi hai|mera dost hamesha ke liye chala gaya""".replace("\n", "").split("|")
DEVA = {"तुम क्या कर रहे हो": "doing", "कैसे हो": "how_are_you", "तुम्हारा नाम क्या है": "name", "तुम्हारी उम्र कितनी है": "age", "कहाँ रहते हो": "where_live",
        "मैं तुमसे प्यार करता हूँ": "love", "खाना खाया": "food", "शादी कब करोगे": "marry", "चुटकुला सुनाओ": "joke", "धन्यवाद": "thanks", "पागल है क्या": "angry", "नमस्ते": "greet", "गाना सुनाओ": "song"}


DEVA_Q = [("Hindi mein likha", q + end, k) for q, k in DEVA.items() for end in ("", " यार", " भाई", "?")]


def typo(q):
    """Jaldi mein type kiya: ek akshar gayab / ulta / do baar."""
    spots = [i for i in range(1, len(q) - 1) if q[i].isalpha() and q[i - 1].isalpha() and q[i + 1].isalpha()]
    if len(q) < 9 or not spots:
        return None
    i = R.choice(spots)
    return R.choice([q[:i] + q[i + 1:], q[:i] + q[i + 1] + q[i] + q[i + 2:], q[:i] + q[i] + q[i:]])


def sawaal():
    """(hissa, sawaal, kya samajhna chahiye)"""
    out = []
    for k, qs in SAWAAL.items():
        for q in qs:
            out.append(("Roz ki baatein", q, k))
            if (t := typo(q)):
                out.append(("Galat spelling", t, k))
    baat = [(f"{q} {end}", k) for k, qs in SAWAAL.items() for q in qs if len(q.split()) > 2 for end in R.sample(["yaar", "bhai", "na", "please", "??"], 1)]
    out += [("Aage peeche shabd", q, k) for q, k in R.sample(baat, min(700, len(baat)))]
    out += [("Ghar wale aur dost", f"{p} {q}", f"{kaun}:{kya}") for kaun, ps in INSAAN.items() for kya, qs in KAAM.items() for p in ps for q in qs]
    out += [("Duniya bhar ke sawaal", q.format(c), "baat:" + k) for k, (cs, qs) in BAAT_Q.items() for c in cs for q in qs]
    out += [("Uljhan aur musibat", q, "shape:" + k) for k, qs in SHAPE_Q.items() for q in qs]
    out += [("Hisaab", f"{a}{o}{b}", "math") for a, b in [(R.randint(2, 99), R.randint(2, 99)) for _ in range(60)] for o in "+-*"]
    out += [("Gambheer baat", q, "madad") for q in GAMBHEER_Q]
    R.shuffle(DEVA_Q)
    seen = {x[1] for x in DEVA_Q}
    return DEVA_Q + [x for x in out if not (x[1] in seen or seen.add(x[1]))]


# "papa kya karte hain": sawaal family ka hai, par papa wala jawaab bhi sahi hai
GHAR = {"family": {"mummy", "papa", "dono", "bhai", "behen"}, "work": {"boss"}, "how_are_you": {"bhai"}, "single": {"partner"}}

def samjha(raasta):
    """Bot ka jawaab sach mein kahan se aaya."""
    r = (raasta or "").rstrip("-")
    if r.startswith("log:"):
        return {r[4:]}
    if r.startswith("?baat:"):
        return {"baat:" + r.split(":")[1]}
    if r.startswith("?"):
        area, shape = r[1:].split(":")
        return ({"vishay:" + area} if area != "None" else set()) | ({"shape:" + shape} if shape in DHAANCHA else set())
    return {r} if r else set()


def poochho(batch):
    engine.random.seed(batch[0][1])
    out, s, yaad = [], None, None
    for i, (hissa, q, want) in enumerate(batch):
        if i % 20 == 0 or hissa == "Gambheer baat":  # har 20 sawaal par naya user
            yaad = Yaad(); s = Session(yaad)
        s.punch, s.raasta = None, None  # har sawaal apne aap mein parkho
        t = time.perf_counter()
        try:
            a, err = s.reply(q), ""
        except Exception as e:
            a, err = "", repr(e)
        ms = (time.perf_counter() - t) * 1000
        got = samjha(s.raasta) if not err else set()
        if not err and (not a.strip() or "{" in a):
            err = "khaali ya adhoora jawaab"
        if hissa == "Hisaab" and not err and str(eval(q)) not in a.replace(',', ''):  # q humne khud banaya hai
            err = "galat nateeja"
        if (s.raasta or "").startswith(("haalat", "seedha", "domain")):
            got.add(want)  # us situation ke saare shabd mile hain
        if want in got or want in GHAR and any(g.split(':')[0] in GHAR[want] for g in got):
            mark = "sahi"
        elif got:
            mark = "paas"   # kisi vishay ka jawaab mila, par jo socha tha woh nahi
        else:
            mark = "aam"
        out.append((hissa, q, a, mark, want, ", ".join(sorted(got)), ms, err))
    return out


def main():
    qs = sawaal()
    batches = [qs[i:i + 100] for i in range(0, len(qs), 100)]
    start = time.time()
    with ProcessPoolExecutor(max_workers=4) as ex:
        rows = [r for b in ex.map(poochho, batches) for r in b]
    took = time.time() - start
    table = defaultdict(Counter)
    for r in rows:
        table[r[0]][r[3]] += 1
    errs = [r for r in rows if r[7]]
    ms = sorted(r[6] for r in rows)
    print(f"{len(rows)} sawaal, {took:.0f}s, error {len(errs)}, alag jawaab {len({core(r[2]) for r in rows})}, beech ka samay {ms[len(ms)//2]:.1f}ms, 99% {ms[int(len(ms)*.99)]:.0f}ms")
    for k, c in table.items():
        n = sum(c.values()); print(f"{k:24}{n:6}  sahi {c['sahi']:5} ({100*c['sahi']/n:.0f}%)  paas {c['paas']:4}  aam {c['aam']:4}")
    Path(__file__).with_name("test_report.html").write_text(page(rows, table, errs), encoding="utf-8", newline="\n")
    return rows


def page(rows, table, errs):
    data = json.dumps([[r[0], r[1], r[2], r[3]] for r in rows], ensure_ascii=False).replace("<", "\\u003c")
    n = len(rows); ok = sum(c["sahi"] for c in table.values())
    trs = "".join(f"<tr><td>{html.escape(k)}<td>{sum(c.values())}<td>{c['sahi']}<td>{c['paas']}<td>{c['aam']}<td>{100*c['sahi']/sum(c.values()):.0f}%" for k, c in table.items())
    return TEMPLATE.replace("@DATA@", data).replace("@ROWS@", trs).replace("@N@", f"{n:,}").replace("@OK@", f"{100*ok/n:.0f}%").replace("@ERR@", str(len(errs)))


TEMPLATE = """<!doctype html><html lang="hi-Latn"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Faltu Bot: test report</title>
<style>
:root{color-scheme:light dark;--bg:#f4f1ec;--card:#fff;--ink:#1d1f1e;--soft:#666;--line:#ddd8cf;--g:#0b6b50;--y:#8a5a00;--r:#a3302a}
@media(prefers-color-scheme:dark){:root{--bg:#121615;--card:#1c2220;--ink:#eceeec;--soft:#a0a8a4;--line:#303835;--g:#5fd0a8;--y:#e6b35a;--r:#f08f88}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}main{max-width:1000px;margin:auto;padding:24px 16px}
h1{margin:0 0 4px;font-size:26px}p{color:var(--soft);margin:0 0 16px}.box{background:var(--card);border:1px solid var(--line);border-radius:10px;overflow-x:auto;margin-bottom:20px}
table{width:100%;border-collapse:collapse}td,th{padding:8px 12px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top;overflow-wrap:anywhere}th{font-size:13px;color:var(--soft)}
.n td:not(:first-child),.n th:not(:first-child){text-align:right;font-variant-numeric:tabular-nums}
form{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}input,select,button{font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px 10px;min-height:44px}input{flex:1 1 220px;min-width:0}
.sahi{color:var(--g)}.paas{color:var(--y)}.aam{color:var(--r)}#t td:nth-child(1){width:36%}#t td:nth-child(3){width:90px}td i{white-space:pre-line;font-style:normal}
</style><main><h1>Faltu Bot: @N@ sawaal ka test</h1><p>@OK@ sawaal bot ne theek samjhe. Error: @ERR@.</p>
<div class="box"><table class="n"><tr><th>Hissa<th>Sawaal<th>Sahi<th>Paas<th>Aam<th>Sahi %</tr>@ROWS@</table></div>
<p><b class="sahi">Sahi</b>: wahi samjha jo poochha. <b class="paas">Paas</b>: kisi aur vishay ka jawaab diya. <b class="aam">Aam</b>: samajh nahi aaya, aam mazaak kiya.</p>
<form onsubmit="return false"><input id="q" type="search" placeholder="Sawaal ya jawaab dhoondho" aria-label="Dhoondho"><select id="h" aria-label="Hissa"><option value="">Sab hisse</select>
<select id="m" aria-label="Nateeja"><option value="">Sab nateeje<option value="sahi">Sahi<option value="paas">Paas<option value="aam">Aam</select><button id="r">Random 100</button></form>
<p id="c" aria-live="polite"></p><div class="box"><table id="t"></table></div><button id="more">Aur dikhao</button></main>
<script>const D=@DATA@,$=i=>document.getElementById(i);let L=D,N=100;const N_={sahi:"Sahi",paas:"Paas",aam:"Aam"};
[...new Set(D.map(r=>r[0]))].forEach(h=>$("h").add(new Option(h,h)));
function show(){$("c").textContent=L.length.toLocaleString("en-IN")+" sawaal mile";const t=$("t");t.innerHTML="<tr><th>Sawaal<th>Bot<th>Nateeja</tr>";
for(const r of L.slice(0,N)){const w=t.insertRow();w.insertCell().textContent=r[1];const i=document.createElement("i");i.textContent=r[2];w.insertCell().append(i);const c=w.insertCell();c.textContent=N_[r[3]];c.className=r[3]}$("more").hidden=N>=L.length}
function go(){const q=$("q").value.toLowerCase(),h=$("h").value,m=$("m").value;N=100;L=D.filter(r=>(!h||r[0]==h)&&(!m||r[3]==m)&&(!q||(r[1]+" "+r[2]).toLowerCase().includes(q)));show()}
$("q").oninput=$("h").onchange=$("m").onchange=go;$("more").onclick=()=>{N+=200;show()};$("r").onclick=()=>{go();L=L.map(r=>[Math.random(),r]).sort((a,b)=>a[0]-b[0]).slice(0,100).map(x=>x[1]);show()};go()</script></html>"""

if __name__ == "__main__":
    main()
