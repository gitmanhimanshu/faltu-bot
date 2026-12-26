"""web/funny-replies.html banata hai:  python replies_page.py
Woh jokes jo koi bhi apne dost ko copy karke bhej sake. Bot ke apne maal se chune hue; naye yahin jodo."""
import html
import json
from pathlib import Path
from urllib.parse import quote

B = "https://faltu.mimanasa.online"
# (id, sawaal, chhoti baat, jawaab)
LIST = [
("kya-kar-rahe-ho", "Kya kar rahe ho?", "Sabse zyada poochha jaane wala sawaal, aur sabse kam sach bola jaane wala.", """Ek game khel raha tha: jo pehle message karega woh gadha.|Bewakoofon ki list bana raha tha. Spelling bata apne naam ki.|Shaanti se baitha tha. Tha.|Duniya ka sabse khaali insaan dhoondh raha tha. Mil gaya.|Wahi jo tu kar raha hai: kuch nahi. Bas main maan leta hoon.|Dua maang raha tha ki koi samajhdaar message kare. Dua reject ho gayi.|Museum ke liye namuna dhoondh raha tha. Hilna mat."""),
("kaise-ho", "Kaise ho?", "'Theek hoon' bol bol ke thak gaye ho to yeh lo.", """Theek tha, tere aane tak.|Bukhaar tha, utar gaya. Ab tu chadh gaya.|Doctor ne bola hai tension se door raho. Aur tu aa gaya.|Zinda hoon. Tere message ke baad guarantee nahi.|Haal poochhne wale do tarah ke hote hain: doctor aur khaali. Tu doctor to nahi hai.|Tu poochh raha hai to zaroor kuch kaam hai. Bol, paise nahi hain."""),
("hello", "Hi / Hello", "Seedha 'hello' bolna bahut mainstream hai.", """Shart lagi thi ki aaj pehla khaali insaan kaun aayega. Aaiye, trophy lijiye.|Hello. Kya bechne aaya hai?|Aa gaya? Main darwaza band karna bhool gaya kya?|Haan ji? Udhaar, rona ya gossip? Counter alag alag hain.|Phir tu? Main samjha koi achhi khabar hai."""),
("khana-khaya", "Khana khaya?", "Raat ko nau baje ka rashtriya sawaal.", """Haan. Bas dimaag khaana baaki tha, woh tu kha raha hai.|Kha hi raha tha, tune poochh ke nazar laga di.|Khaya. Bill tere naam pe likhwa diya hai, dhaba wala dhoondh raha hai tujhe.|Bhookh lagi thi. Tera message padh ke mar gayi.|Khaaya ya nahi, tujhe kya? Tu khilane wala tha?"""),
("shaadi-kab", "Shaadi kab kar rahe ho?", "Rishtedaaron ke liye khaas. Bhejne ke baad phone band kar lena.", """Rishta aaya tha. Aapki photo dekh ke padosi ka pakka kar gaye.|Khaana khaane ki itni jaldi hai?|Pandit ji ne patri dekhi, phir apni fees wapas kar di.|Jis din aap gift mein cash dene ka likh ke denge.|Pehle woh to mile jiski kismat itni kharab ho."""),
("udhaar", "Paise udhaar de do", "Dosti bhi bachegi, paise bhi.", """Tune pichhle wale lautaye the? Nahi na. Main bhi nahi bhoola.|Main tujhse maangne hi wala tha. Ek second se bach gaya tu.|Dekh, jeb khaali hai. Bilkul tere dimaag jaisi.|Tujhe udhaar dena matlab paise ko aakhri baar dekhna.|Abe, kal dunga. Yeh kal nahi aayega."""),
("i-love-you", "I love you", "Jab saamne wala mazaak kar raha ho. Sach mein bola ho to apna dimaag lagana.", """Yeh message galat chat mein bhej diya na?|Kitno ko copy paste kiya aaj?|Pakka? Kal tune yahi momos se bola tha.|Mujhe bhi. Tujhse nahi, mujhe bhi mujhse.|Teri pasand pe shak tha, ab yakeen ho gaya."""),
("pagal-ho", "Tum pagal ho", "Gussa mat ho, wapas bhej do.", """Apna parichay de raha hai? Nice to meet you.|Yeh message likhte waqt selfie camera khula tha kya?|Haan hoon. Sangat ka asar hai, tere aane se pehle theek tha.|Jo bolta hai wahi hota hai. Khel khatam, tu haara.|Itna sach bola apne baare mein, himmat chahiye."""),
("kahan-ho", "Kahan ja rahe ho?", "Location share karne se behtar.", """Wahan jahan tu na ho. Google Maps poori duniya dikha raha hai.|Tere liye dimaag lene. Dukaan wala bola itna chhota size nahi aata.|Himalaya, shaanti ke liye. Network nahi hai wahan, isliye chuna.|Nahi bataunga. Peeche peeche aa jayega.|Mandir. Tere sudharne ki mannat hai, lambi line lagegi."""),
("party", "Party kab de raha hai?", "Promotion, birthday ya naya phone: sawaal ek hi hai.", """Haan chal. Wallet tu la, main bhookh le aaunga.|Birthday pe tu phone band karke baitha tha, aur ab treat chahiye?|Tujhe khilaun? Tu to 'bas thoda sa' bol ke poori plate le jaata hai.|Kis khushi mein? Tujhe jhelne ki?"""),
("reply-kyun-nahi", "Reply kyun nahi karte?", "Seen karke bhool gaye the? Koi baat nahi.", """Seen kar ke chhod diya tha. Tujhse hi seekha.|Message padha, phir socha koi galti se bhej diya hoga.|Reply soch raha tha. Tere level ka sochna mushkil hai.|Yahin tha. Notification mein tera naam dekh ke chup baitha tha."""),
("bye", "Bye / Good night", "Jaate jaate ek aur.", """Jaa. Main ginti karta hoon, das tak nahi pahunchunga aur tu wapas.|Sach mein ja raha hai? Ruk, mithai baant ke aata hoon.|Phir milenge. Yeh dhamki hai ya waada, tu decide kar.|Theek hai. Ab mera din shuru hota hai.|Jaa jaa. Kal bhi yahi bola tha."""),
]
e = html.escape


def main():
    n = sum(len(j.split("|")) for *_, j in LIST)
    title, desc = f"{n}+ funny replies: 'kya kar rahe ho', 'kaise ho' ka mazaakiya jawaab", \
        "Dost ke 'kya kar rahe ho', 'kaise ho', 'khana khaya' aur 'shaadi kab' ke liye funny Hinglish replies. Copy karo, bhejo, phone rakh ke bhaag jao."
    title = title.replace("+", "")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": title, "description": desc, "url": B + "/funny-replies", "inLanguage": "hi-Latn",
         "isPartOf": {"@id": B + "/#site"}, "author": {"@type": "Person", "@id": B + "/#dev", "name": "Himanshu Yadav"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Faltu Bot", "item": B + "/"},
                                                        {"@type": "ListItem", "position": 2, "name": "Funny replies", "item": B + "/funny-replies"}]}]}
    menu = "".join(f'<a href="#{i}">{e(q)}</a>' for i, q, _, _ in LIST)
    body = ""
    for i, q, baat, j in LIST:
        li = "".join(f'<li><span>{e(x.strip())}</span><button type="button">Copy</button></li>' for x in j.split("|"))
        body += f'<section id="{i}"><h2>{e(q)} <small>ka funny reply</small></h2><p>{e(baat)}</p><ul>{li}</ul><a class="aur" href="/chat?q={quote(q.split(" / ")[0])}">Bot se yahi poochho, naya jawaab milega</a></section>\n'
    page = f"""<!DOCTYPE html>
<html lang="hi-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0a352f">
<title>{e(title, False)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{B}/funny-replies">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website"><meta property="og:site_name" content="Faltu Bot"><meta property="og:url" content="{B}/funny-replies">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{B}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700&family=Bungee&display=swap" rel="stylesheet">
<style>
  :root {{ --green:#0f4c43; --deep:#0a352f; --haldi:#ffc83d; --cream:#f3ecdc; --paper:#fffaf0; --ink:#1d2b27; --mute:#57635d; --red:#b92d1c; --line:#d8ccb2; --sign:"Bungee", Impact, "Arial Black", sans-serif; }}
  * {{ box-sizing:border-box; margin:0; }}
  html {{ scroll-behavior:smooth; -webkit-text-size-adjust:100%; }}
  body {{ background:var(--cream); color:var(--ink); font:500 18px/1.5 "Baloo 2", system-ui, "Segoe UI", sans-serif; }}
  .wrap {{ max-width:760px; margin:0 auto; padding-inline:16px; }}
  h1, h2 {{ font-family:var(--sign); font-weight:400; line-height:1.12; text-wrap:balance; }}
  h1 {{ font-size:clamp(28px, 6.4vw, 48px); }} h1 span {{ color:var(--haldi); }}
  h2 {{ font-size:clamp(22px, 4.6vw, 31px); }} h2 small {{ font:500 18px "Baloo 2", system-ui, sans-serif; color:var(--mute); white-space:nowrap; }}
  header {{ background:var(--green); color:#fff; padding:18px 0 36px; }}
  .home {{ display:inline-flex; align-items:center; gap:10px; min-height:48px; margin-bottom:22px; color:#fff; text-decoration:none; font-weight:700; }}
  header p {{ margin-top:14px; max-width:60ch; }}
  nav {{ display:flex; flex-wrap:wrap; gap:8px; padding-block:24px 0; }}
  nav a {{ display:inline-flex; align-items:center; min-height:44px; padding:2px 16px; border:2px solid var(--line); border-radius:9px; background:var(--paper); color:var(--ink); text-decoration:none; font-size:16px; }}
  nav a:hover {{ border-color:var(--green); }}
  section {{ padding-top:44px; scroll-margin-top:8px; }} section > p {{ color:var(--mute); margin-top:4px; }}
  ul {{ list-style:none; padding:0; margin:14px 0 10px; border-top:1px solid var(--line); }}
  li {{ display:flex; align-items:center; justify-content:space-between; gap:14px; padding:9px 0; border-bottom:1px solid var(--line); }}
  li button {{ flex:none; min-width:84px; min-height:44px; border:2px solid var(--green); border-radius:9px; background:none; color:var(--green); font:700 16px "Baloo 2", system-ui, sans-serif; cursor:pointer; }}
  li button:hover, li button.ho {{ background:var(--green); color:#fff; }}
  .aur {{ display:inline-block; padding:8px 0; color:var(--red); font-weight:700; }}
  .end {{ margin-top:56px; padding:44px 0; background:var(--deep); color:#fff; text-align:center; }}
  .btn {{ display:inline-flex; align-items:center; min-height:54px; margin-top:18px; padding:8px 24px; border-radius:10px; background:var(--haldi); color:var(--deep); font:400 18px/1.15 var(--sign); text-decoration:none; }}
  :focus-visible {{ outline:3px solid var(--red); outline-offset:3px; }} header :focus-visible, .end :focus-visible {{ outline-color:var(--haldi); }}
  footer {{ padding:22px 0; text-align:center; font-size:16px; color:var(--mute); }}
  @media (prefers-reduced-motion:reduce) {{ html {{ scroll-behavior:auto; }} }}
</style>
</head>
<body>
<header><div class="wrap">
  <a class="home" href="/"><img src="/logo.svg" alt="" width="44" height="44">Faltu Bot</a>
  <h1>Kya kar rahe ho? <span>Iska funny reply yahan hai.</span></h1>
  <p>'Kuch nahi, tum batao' bhejna band karo. Neeche {n} mazaakiya jawaab hain, roz ke sawaalon ke hisaab se. Copy karo, bhejo, aur phone rakh ke bhaag jao.</p>
</div></header>
<main>
<div class="wrap">
<nav aria-label="Sawaal chuno">{menu}</nav>
{body}</div>
<div class="end"><div class="wrap"><h2>Itne kam pad gaye?</h2><p>Bot ke paas hazaron aur hain. Bas izzat ghar pe chhod ke aana.</p><a class="btn" href="/chat">Bot se chat karo</a></div></div>
</main>
<footer><div class="wrap">Developed and maintained by Himanshu Yadav</div></footer>
<script>
document.querySelectorAll("li button").forEach(b => b.onclick = async () => {{
  const t = b.previousElementSibling;
  try {{ await navigator.clipboard.writeText(t.textContent); b.textContent = "Ho gaya"; }}
  catch {{ getSelection().selectAllChildren(t); b.textContent = "Ctrl+C"; }}
  b.classList.add("ho"); setTimeout(() => {{ b.textContent = "Copy"; b.classList.remove("ho"); }}, 1500);
}});
</script>
</body>
</html>
"""
    Path(__file__).with_name("web").joinpath("funny-replies.html").write_text(page, encoding="utf-8", newline="\n")
    print(n, "jawaab,", len(LIST), "sawaal")


if __name__ == "__main__":
    main()
