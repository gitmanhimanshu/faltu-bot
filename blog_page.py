"""Blog ke lekh. Page, cover aur sitemap banane ke liye:  python blog_cover.py  phir  python replies_page.py
Naya lekh lekh/*.txt mein jodo (file ki pehli line category ka naam hai):
    === slug | title          agli line: chhoti baat (description), uske baad lekh
Likhne ka tareeka: '## ' heading, '- ' copy karne wali line, [naam](/link) link, '![alt](/photo.jpg)' photo, baaki sab paragraph."""
import re
from pathlib import Path

from replies_page import B, e, page, raasta, ul

DEV = {"@type": "Person", "@id": "https://setu.mimanasa.online/himanshu-yadav#person", "name": "Himanshu Yadav", "url": "https://setu.mimanasa.online/himanshu-yadav"}
# (slug, tareekh, title, chhoti baat, lekh). Yeh 8 'Khaas lekh' hain, baaki lekh/ folder mein
BLOG = [
("whatsapp-par-funny-reply-kaise-de", "2026-12-28", "WhatsApp par funny reply kaise de: 5 aasan tareeke",
 "Funny hona talent nahi, aadat hai. Yeh 5 tareeke yaad rakho, joke khud ban jayega.",
"""Dost ne message kiya, tumne 'haha' likh diya. Baat khatam, dosti bhi lagbhag. Achha funny reply lamba nahi hota, bas ummeed se ulta hota hai. Neeche paanch tareeke hain, har ek ke saath example.

## 1. Sawaal ko sach maan lo
Log aadat se poochhte hain, jawaab sunne ke liye nahi. Tum poora jawaab de do.
- Kya kar rahe ho? Saans le raha hoon. Andar gayi, bahar aane wali hai.
- Kahan ho? Prithvi par. Thoda left.

## 2. Badi baat ko chhota, chhoti ko bada karo
Chhoti si cheez ko aise batao jaise news channel par chal rahi ho.
- Chai gir gayi. Do minute ka maun rakha hai ghar mein.
- Charger nahi mil raha. Police ko inform kar diya hai.

## 3. Aakhri shabd par palat do
Joke ka mazedaar hissa hamesha ant mein rakho. Pehle seedha chalo, phir mudo.
- Main tujhse kabhi naraaz nahi hota, bas number block kar deta hoon.
- Shaanti se baitha tha. Tha.

## 4. Apna mazaak pehle udao
Khud par joke karoge to koi bura nahi maanega, aur saamne wala khul jaata hai.
- Gym join kiya hai. Card wallet mein bahut fit lagta hai.

## 5. Chhota rakho
Ek line, ek joke. Joke samjhana pade to woh joke nahi, tuition hai.

## Kab funny reply nahi dena
Kisi ki tabiyat kharab ho, naukri gayi ho, ya woh sach mein pareshan ho, to pehle haal poochho. Mazaak kal bhi ho sakta hai.

Taiyaar jawaab chahiye? [Kya kar rahe ho ke funny reply](/funny-replies/kya-kar-rahe-ho) aur [kaise ho ke funny reply](/funny-replies/kaise-ho) copy kar lo. Practice karni ho to [bot se chat karo](/chat), woh bura nahi maanta."""),

("rishtedaar-ke-sawaal-ke-funny-jawaab", "2026-12-28", "Rishtedaar ke sawaalon ke funny jawaab: shaadi, naukri, salary",
 "Har function mein wahi teen sawaal. Is baar jawaab taiyaar rakho, aur plate bhi.",
"""Shaadi ho ya mundan, sawaal wahi rehte hain. Yahan har sawaal ke do tarah ke jawaab hain: ek jo mummy ke saamne chal jaye, aur ek jo cousins ke group ke liye hai.

## Shaadi kab kar rahe ho?
Mummy ke saamne:
- Aap ladka ladki dhoondho aunty, tent main laga deta hoon.
- Jis din catering free ho jaye.
Cousins ke group mein:
- Pehle phone ki EMI khatam ho, phir zindagi ki shuru karunga.
Aur jawaab [shaadi kab wale page](/funny-replies/shaadi-kab-kar-rahe-ho) par hain.

## Naukri lagi ya nahi?
- Lagi hai uncle, bas company ko abhi pata nahi hai.
- Interview dene mein itna experience ho gaya hai ki ab lene ja sakta hoon.

## Salary kitni hai?
Yeh sawaal asal mein poora mohalla poochh raha hota hai. Number mat batao, mausam batao.
- Itni ki mahine ki pehli tareekh ko main ameer hoon aur paanch ko philosopher.
Aur chahiye to [kitna kamate ho ke jawaab](/funny-replies/kitna-kamate-ho) dekho.

## Result kaisa aaya?
- Surprise tha. Teacher ke liye bhi.
- Percentage to aati jaati rehti hai, aap mithai lijiye.

## Teen niyam, taaki mazaak bhaari na pade
Pehla: muskura ke bolo. Wahi line bina muskuraye jhagda ban jaati hai.
Doosra: unki umar, bimari ya paise par joke mat karo.
Teesra: jawaab dete hi plate utha ke paneer ki taraf chal do. Doosra sawaal aane ka mauka hi mat do."""),

("seen-karke-reply-nahi-kiya-to-kya-bheje", "2026-12-28", "Seen karke reply nahi kiya? Yeh funny message bhejo",
 "Blue tick aa gaya, jawaab nahi. Rona mat, yeh bhej do.",
"""Message bheja. Do tick. Neele tick. Phir khamoshi. Ab do raaste hain: raat bhar DP dekho, ya ek halka sa message bhejo jisse baat phir shuru ho.

## Pehle thoda ruko
Log driving, meeting ya neend mein bhi message khol lete hain. Kuch ghante de do. Paanch minute mein doosra message bhejoge to woh funny nahi, notice lagta hai.

## Dost ke liye
- Neele tick mil gaye. Ab jawaab bhi bhej do, courier alag se laga hai kya?
- Tera reply raaste mein kho gaya lagta hai. FIR likhwa doon?
- Theek hai, mat bol. Main tera wala bhi khud likh leta hoon: 'Haan bhai, tu sahi hai.'

## Crush ke liye
Halka rakho, taana mat maaro.
- Lagta hai mera message itna achha tha ki shabd hi nahi mile.
- Koi baat nahi, aaram se. Main tab tak ek aur achha joke dhoondh leta hoon.

## Group ke liye
- 14 logon ne dekha, zero ne jawaab diya. Yeh group hai ya museum?

## Phir bhi jawaab na aaye to?
Ek baar funny message bhejo, bas ek. Uske baad bhi chuppi ho to maan lo ki abhi baat karne ka mann nahi hai, aur chhod do. Baar baar message karna mazaak nahi rehta, saamne wale ko pareshani hoti hai.

Aur agar tum khud woh insaan ho jo reply nahi karta, to bahaane yahan hain: [reply kyun nahi karte ke funny jawaab](/funny-replies/reply-kyun-nahi-karte). 'Hmm' bhejne walon ka ilaaj [hmm aur ok wale page](/funny-replies/hmm-ok) par hai."""),

("boring-chat-ko-mazedaar-kaise-banaye", "2026-12-28", "Boring chat ko mazedaar kaise banaye: 'aur batao' se aage",
 "'Aur batao' ka matlab hai ki dono ke paas kuch nahi hai. Yahan kuch hai.",
"""Hi. Hello. Kaise ho. Theek. Aur batao. Bas yahin chat ki aatma nikal jaati hai. Baat tab chalti hai jab sawaal aisa ho jiska jawaab ek shabd mein na aaye.

## 'Aur batao' ki jagah yeh bhejo
- Aaj ka sabse faltu kaam kya kiya? Sach bolna.
- Agar tujhe ek din ke liye mohalle ka CM bana dein to pehla niyam kya hoga?
- Samosa, momos ya golgappa: ek ko desh se nikaalna hai. Kisko?
- Tere phone ki sabse purani photo kaun si hai? Bina dekhe bata.

## Chhota sa game khelo
Do sach ek jhooth: teen baatein likho, ek jhoothi, saamne wala pakde.
Emoji se film: sirf emoji bhejo, woh film ka naam bataye.
Ek shabd kahani: dono baari baari ek shabd likho. Teesri line tak kahani mein haathi zaroor aa jaata hai.

## Apni baat bhi batao
Sirf sawaal poochhoge to chat nahi, interview hai. Ek sawaal, phir apna chhota sa kissa. Kissa jitna sharmnaak, chat utni lambi.

## Kab rukna hai
Jawaab chhote hote jaa rahe hain to saamne wala thak gaya hai. Hanste hue khatam karo, agli baar baat karne ka mann rahega.
- Chal, phone garam ho gaya. Baaki bakwaas kal.

Akele bore ho rahe ho? [Bore ho raha hoon ke funny jawaab](/funny-replies/bore-ho-raha-hoon) padho, ya seedha [Faltu Bot se chat](/chat) kar lo. Woh kabhi 'aur batao' nahi bolta."""),

("dost-ko-roast-kaise-kare-bina-dil-dukhaye", "2026-12-28", "Dost ko roast kaise kare bina dil dukhaye",
 "Achha roast woh hai jis par sabse zyada wahi hanse jiska hua hai.",
"""Roast aur beizzati mein ek chhota sa farak hai: roast ke baad dost chai pilata hai, beizzati ke baad nahi. Yeh farak samajh lo to group ke star tum ho.

## Kis cheez par roast karo
Un cheezon par jo dost khud chunta hai aur badal sakta hai: uski late aane ki aadat, driving, uski playlist, uske 'paanch minute mein pahuncha'.
- Bhai 'raaste mein hoon' tab bolta hai jab towel mein hota hai.
- Tu itna late aata hai ki teri birthday bhi agle mahine manani chahiye.
- Teri playlist sunke Bluetooth speaker ne khud disconnect kar liya.
- Bill aate hi iska phone bajta hai. Aaj tak pata nahi chala kaun karta hai.

## Kis cheez par bilkul nahi
Shakal, rang, wazan, haklaana, paise ki tangi, jaat, dharm, ghar ki pareshani. Yeh joke nahi hain, aur dost hans bhi de to raat ko yaad rakhta hai.

## Teen niyam
Pehla: ek joke uska, ek apna. Khud ko bhi roast karo.
Doosra: jahan uske boss, crush ya mummy papa hon wahan mat karo.
Teesra: chehra dekho. Hansi ruk gayi to tum bhi ruk jao aur seedha sorry bol do.

## Zyada ho gaya to?
Sirf 'mazaak tha yaar' mat bolo. Bolo ki galti ho gayi. Mooh phulaye dost ke liye [sorry wale page](/funny-replies/sorry) mein halke jawaab hain, par sach mein dil dukha ho to pehle seedhi maafi.

Roast sehne ki practice chahiye? [Bot se chat karo](/chat). Woh muft mein karta hai, aur sabke saath barabar."""),

("family-group-good-morning-message-ke-funny-jawaab", "2026-12-28", "Family group ke good morning message ke funny jawaab",
 "Subah 5:42 par gulaab ka phool aur suvichaar. Jawaab dena to banta hai.",
"""Har family group mein ek fufaji hote hain jinke phone mein gulaab ke phool ki godown hai. Subah 5:42 par pehla message, 5:43 par doosra. Chup rehna badtameezi hai, 'good morning' likhna bore. Beech ka raasta yahan hai.

## Badon ko bhejne layak
- Good morning! Aapka phool dekh ke alarm bhi sharma gaya.
- Suprabhat. Suvichaar padh liya, ab chai ke baad amal karunga.
- Namaste! Phool mil gaya, gamla kahan rakhna hai?

## Cousins ke group ke liye
- Good morning unko jo uth gaye. Baaki sab mere jaise hain.
- Subah achhi thi, phir phone khola.
- 5 baje good morning bhejne wale log sote kab hain? Yeh sarkar ko jaanchna chahiye.

## Jab din mein teesra suvichaar aaye
- Itna gyaan ek din mein nahi pachta. Baaki kal ke liye rakh dijiye.

## Ek kaam ki baat
Forward aane par use aage bhejne se pehle ek baar dekh lo. Phool aur suvichaar theek hain, par ilaaj ke nuskhe, bank ke link aur 'yeh message 10 logon ko bhejo' wale message ruk ke check karo. Joke se kisi ka nuksaan nahi hota, galat forward se ho jaata hai.

Aur jawaab chahiye to [good morning ke funny reply](/funny-replies/good-morning) aur [good night ke funny reply](/funny-replies/good-night-bye) copy kar lo. Fufaji bhi hansenge, phir ek aur phool bhejenge."""),

("bore-ho-rahe-ho-to-phone-par-kya-kare", "2026-12-28", "Bore ho rahe ho? Phone par karne layak 9 faltu kaam",
 "Kaam to hai, par karna nahi hai. Tab yeh list hai.",
"""Reels dekh dekh ke angootha thak gaya hai? Yeh nau kaam bhi utne hi faltu hain, par kam se kam alag to hain.

## Paanch minute wale
1. Gallery kholo aur 40 screenshot delete karo jinka matlab ab tumhe bhi nahi pata.
2. Contact list mein 'Raju AC wala 2' dhoondho. Uski kahani yaad karo.
3. Sabse purani chat kholo aur padho tum pehle kaise likhte the. Phir phone band kar do.

## Doston ke saath
4. Kisi ko sirf 'mujhe sab pata chal gaya' bhejo aur jawaab dekho. Do minute mein bata dena ki mazaak tha, kuch log sach mein darr jaate hain.
5. Emoji se film ka naam poochho. Haarne wala chai pilayega.
6. [Paise udhaar de do ke jawaab](/funny-replies/paise-udhaar-de-do) padho. Mahine ke ant mein kaam aayenge.

## Game wale
7. [Bhaag, Udhaar Aaya](/game) khelo: peeche udhaar wale, aage truck. Browser mein chalta hai, install kuch nahi karna. Apni photo bhi laga sakte ho, woh phone se bahar nahi jaati.
8. [Galat Jagah Laga](/teer) khelo: teer kheencho, nishana lagao, aur galat jagah lage to hanso.

## Aur sabse faltu
9. [Faltu Bot se chat karo](/chat) aur usse koi kaam ka jawaab nikalwane ki koshish karo. Hisaab ke sawaal chhod ke shayad hi milega.

## Aur agar bore hona roz ki baat ho
Kabhi kabhi bore hona theek hai. Par agar kai din se kisi cheez mein mann nahi lag raha, to kisi apne se baat karo. Tele-MANAS ka number 14416 hai, din raat, free."""),

("faltu-bot-kaise-bana", "2026-12-28", "Faltu Bot kaise bana: bina AI wala Hinglish chatbot",
 "Ek chatbot jo AI nahi hai, aur is baat par use garv hai. Himanshu Yadav ne ise kaise banaya.",
"""Aajkal har chatbot AI hai. Faltu Bot nahi hai. Yeh Python mein likha, niyam par chalne wala program hai jo hazaaron haath se likhe jokes mein se sahi waqt par sahi joke chunta hai. Ise [Himanshu Yadav](https://setu.mimanasa.online/himanshu-yadav) ne banaya hai.

## AI kyun nahi?
Mazaak mein timing chahiye, lamba jawaab nahi. AI model aksar madad karne lagta hai, aur Faltu Bot ka kaam hi madad na karna hai. Niyam wale bot mein jawaab turant aata hai, har line pehle se padhi hui hoti hai, aur har message par AI ka kharcha nahi lagta.

## Message aane par kya hota hai
Pehle bot dekhta hai ki baat gambhir to nahi. Khud ko nuksaan, hinsa, fraud ya bimari ki baat ho to joke band, aur sahi helpline ka number. Uske baad woh samajhta hai ki sawaal kis baare mein hai: khana, shaadi, padhai, ya bas 'hmm'. Phir us topic ke jokes mein se ek chunta hai jo tumne abhi tak nahi suna.

## Wahi joke dobara kyun nahi aata
Bot ek chhote se SQLite database mein yaad rakhta hai ki kis user ko kaun si line bol chuka hai. Isliye wahi sawaal dobara poochho to naya jawaab milta hai.

## Hinglish samajhna mushkil kyun hai
'Kya kar rahe ho' ko log 'kya kr rhe ho', 'kya kar rhe', 'क्या कर रहे हो' sab likhte hain. Bot ko yeh sab ek hi sawaal lagna chahiye. Isi hisse par sabse zyada test chalaye gaye hain.

## Kahan chalta hai
Server Python ki apni library par bana hai, koi bada framework nahi. Poora bot Oracle Cloud ke ek chhote free server par chalta hai jisme 1 GB RAM hai. Code [GitHub](https://github.com/gitmanhimanshu/faltu-bot) par khula hai.

## Banane wala aur kya banata hai
![Faltu Bot ka poster: developer Himanshu Yadav ki photo, chat ke jawaab aur do games](/faltu-bot-poster-himanshu-yadav.jpg)
Himanshu Yadav Full-Stack aur GenAI Engineer hain. Unka kaam wala project [Setu](https://setu.mimanasa.online/email-mcp-server) hai, ek email MCP server jo Claude, ChatGPT ya Cursor ko aapke apne Gmail se email bhejne deta hai. Ek project kaam karwata hai, doosra time barbaad. Hisaab barabar.

Ab khud dekh lo: [bot se chat karo](/chat)."""),
]
KAB = {}  # slug: tareekh, un lekhon ke liye jo 2026-12-28 ke baad jode jaayein


def padho():
    """[(category, [lekh, ...]), ...]"""
    out = [("Khaas lekh", BLOG)]
    for f in sorted(Path(__file__).with_name("lekh").glob("*.txt")):
        naam, *sab = f.read_text(encoding="utf-8").split("\n=== ")
        lekhs = []
        for x in sab:
            sir, baat, text = x.split("\n", 2)
            slug, title = sir.split(" | ", 1)
            lekhs.append((slug, KAB.get(slug, "2026-12-28"), title, baat, text))
        out.append((naam.strip(), lekhs))
    return out


VARG = padho()
SAB = [x for _, l in VARG for x in l]


def andar(t):
    """[naam](link) ko <a> banata hai, baaki sab escape."""
    out = ""
    for i, x in enumerate(re.split(r"(\[[^\]]+\]\([^)]+\))", t)):
        if i % 2:
            n, u = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", x).groups()
            out += f'<a href="{e(u)}">{e(n)}</a>'
        else:
            out += e(x, False)
    return out


def lekh(text):
    out, copy, khula = "", [], False
    for line in text.splitlines() + [""]:
        if line.startswith("- "):
            copy.append(line[2:])
            continue
        if copy:
            out, copy = out + ul(copy), []
        if line.startswith("## "):
            out += ("</section>" if khula else "") + f"<section><h2>{e(line[3:], False)}</h2>"
            khula = True
        elif m := re.fullmatch(r"!\[(.+)\]\((/.+)\)", line):
            out += f'<img class="cover" src="{m[2]}" alt="{e(m[1])}" loading="lazy">'
        elif line.strip():
            out += f"<p>{andar(line)}</p>"
    return out + ("</section>" if khula else "")


def kona(naam):
    return naam.lower().replace(",", "").replace(" ", "-")


def kadi(x):
    return f'<a href="/blog/{x[0]}">{e(x[2], False)}</a>'


def pages():
    """{path: (html, foto)}"""
    out = {}
    for v, (varg, lekhs) in enumerate(VARG):
        for k, (slug, din, title, baat, text) in enumerate(lekhs):
            path, foto = f"/blog/{slug}", f"/blog/{slug}.jpg"
            doosre = [VARG[(v + d) % len(VARG)][1] for d in (1, 2)]  # do lekh doosri category se bhi
            aage = [lekhs[(k + d) % len(lekhs)] for d in range(1, 5)] + [l[k % len(l)] for l in doosre]
            body = (f'<article class="lekh"><img class="cover" src="{foto}" alt="{e(title)}" width="1200" height="675">{lekh(text)}'
                    f'<p class="kisne">Likha: <a href="{DEV["url"]}" rel="author">Himanshu Yadav</a>, <time datetime="{din}">{din}</time></p></article>'
                    f'<section><h2>Aur padho</h2><div class="kadiyan">{"".join(map(kadi, aage))}</div></section>\n')
            ld = [{"@type": "BlogPosting", "headline": title, "description": baat, "datePublished": din, "dateModified": din, "url": B + path, "mainEntityOfPage": B + path,
                   "image": B + foto, "inLanguage": "hi-Latn", "articleSection": varg, "author": DEV, "publisher": DEV, "isPartOf": {"@id": B + "/#site"}},
                  raasta(("Faltu Bot", "/"), ("Blog", "/blog"), (title, path))]
            poora = f"{title} | Faltu Bot"
            out[path] = page(path, poora if len(poora) <= 70 else title, baat, e(title, False), e(baat, False), body, ld,
                             f'<p class="path"><a href="/blog">Blog</a> / <a href="/blog#{kona(varg)}">{varg}</a></p>', foto, 675), foto
    title = "Faltu Bot ka blog: funny status, caption, wishes aur jokes"
    baat = f"Hinglish mein {len(SAB)} lekh: WhatsApp status, caption, birthday wishes, office aur exam ke jokes, chat ke game. Padho, copy karo, bhejo."
    body = f'<nav aria-label="Category">{"".join(f"""<a href="#{kona(n)}">{n}</a>""" for n, _ in VARG)}</nav>\n'
    for n, l in VARG:  # har category mein ek hi photo: server ek IP se zyada request nahi leta
        s, _, t, b, _ = l[0]
        body += (f'<section id="{kona(n)}"><h2>{n}</h2><div class="suchi"><a href="/blog/{s}"><img src="/blog/{s}.jpg" alt="" width="1200" height="675" loading="lazy"></a>'
                 f'<a href="/blog/{s}"><b>{e(t, False)}</b><span>{e(b, False)}</span></a></div><div class="kadiyan">{"".join(map(kadi, l[1:]))}</div></section>\n')
    ld = [{"@type": "Blog", "name": title, "description": baat, "url": B + "/blog", "inLanguage": "hi-Latn", "author": DEV, "isPartOf": {"@id": B + "/#site"}}, raasta(("Faltu Bot", "/"), ("Blog", "/blog"))]
    out["/blog"] = page("/blog", title, baat, "Padhne ka mann hai? <span>Galat jagah aaye ho.</span>", e(baat, False), body, ld), None
    return out


def llms():
    return "## Blog\n\n" + "\n".join(f"### {n}\n\n" + "".join(f"- [{t}]({B}/blog/{s})\n" for s, _, t, *_ in l) for n, l in VARG) + "\n"
