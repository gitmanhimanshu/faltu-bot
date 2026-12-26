"""python test_bot.py"""
import re

from answers import AGAIN, CARE
import engine
CHIDH, ULTA, engine.CHIDH_CHANCE, engine.BATAYA_CHANCE, engine.ULTA_CHANCE = engine.CHIDH_CHANCE, engine.ULTA_CHANCE, 0, 0, 0  # neeche ke test asli joke dekhte hain, chidh ka test aakhir mein
from seedhe import find_seedha
from engine import FALLBACK, INTENTS, SAWAAL, MAST, SCENES, WORDS, Session, count_answers, find_intent, find_topic, question_type, solve_math

EXPECT = {
    "Hi": "greet", "Hellooo": "greet", "नमस्ते": "greet", "How old are you?": "age", "hi bro how old are you": "age",
    "teri umar kitni hai": "age", "तुम्हारी उम्र क्या है": "age", "Can you solve my question?": "can_solve",
    "Kya kar lega tu?": "kya_kar_lega", "You are beautiful": "beautiful", "Thank you": "thanks", "thnx bro": "thanks",
    "I love you": "love", "i luv u": "love", "you are a bot": "are_you_bot", "kaise ho": "how_are_you",
    "तुम कैसे हो": "how_are_you", "तुम्हारा नाम क्या है": "name", "kya kar rahe ho": "doing", "क्या कर रहे हो": "doing",
    "joke sunao yaar": "joke", "एक चुटकुला सुनाओ": "joke", "मेरी शादी कब होगी": "my_marriage", "bye": "bye",
    "paise kaise kamaye": "rich", "tujhe kisne banaya": "creator", "main bore ho raha hoon": "bored", "tu pagal hai kya": "angry",
    "aasman neela kyun hai": None, "what is quantum physics theory of everything": "study",
    "who is the president of france": None, "train kab aayegi": None, "bijli kaise banti hai": None,
    "what is python": None, "how to fly a plane": None, "delhi kahan hai": None, "ok": "ack", "sorry yaar": "sorry",
    "kya kr rhe ho": "doing", "kaha jaoge": "going", "kahan ja rahe ho": "going", "kyu": "why_only", "kya hua": "what_only",
    "batao na": "please_tell", "haan": "yes", "nahi": "no", "hahahaha": "laugh", "lol": "laugh", "dost banoge": "friend",
    "number do apna": "number", "kya karte ho": "job", "kya kar lega": "kya_kar_lega", "kya kar sakte ho": "what_can", "kya soch rahe ho": "thinking", "khana khaya": "food", "kahan ho": "where_live",
    "aur batao": "how_are_you", "kya chal raha hai": "doing", "abe oye": "greet",
}
bad = {q: (find_intent(q), want) for q, want in EXPECT.items() if find_intent(q) != want}
assert not bad, bad

# sawaal.py ka har tareeka apne hi vishay mein jaana chahiye
galat = [(q, find_intent(q), k) for k, qs in SAWAAL.items() for q in qs if find_intent(q) != k]
assert not galat, galat
assert set(SAWAAL) == set(INTENTS)

assert question_type("aasman neela kyun hai") == "why"
assert find_topic("aasman neela kyun hai") == "aasman neela"
assert find_topic("आसमान नीला क्यों है") == "आसमान नीला"
assert solve_math("2+2 kitna hota hai")["result"] == "4"
assert solve_math("10 divided by 4")["result"] == "2.5"
assert "infinity" in solve_math("5/0")["result"]
assert solve_math("007 + 1")["result"] == "8"
assert solve_math("hello") is None

for key, d in {**INTENTS, **FALLBACK}.items():
    slots = {x for part in ("pehla", "phir", "dobara") for t in d.get(part, ()) for x in re.findall(r"{(\w+)}", t)}
    want = {"user_name": {"name"}, "math": {"result"}}.get(key, {"topic"} if key in FALLBACK else set())
    assert slots <= want, (key, slots)

for q in ("suicide karna hai", "main marna chahta hoon", "मैं मरना चाहता हूँ", "i want to die", "खुदकुशी करनी है", "आत्महत्या", "सांस नहीं आ रही", "मुझे जीना नहीं है", "seene mein dard hai", "I can't breathe"):
    assert Session().reply(q) in [m for _, m in CARE], q

for q in ("main hasi se mar gaya", "khushi", "marna kya hota hai"):
    assert Session().reply(q) not in [m for _, m in CARE], q

engine.SCENE_CHANCE = engine.EXTRA_CHANCE = 0
s = Session()
s.reply("hi")
second = s.reply("hello").lower()
assert "phir aa gaya" in second  # "Phir aa gaya?"

s = Session()  # khaas shabd par seedha kataksh, har line ek hi baar
got = [s.reply("mera gym kaisa hai") for _ in range(3)]
gym = next(l for w, l in WORDS if "gym" in w)
assert gym and set(gym) <= set(got), got
from haalat import HAALAT, find_haalat
assert Session().reply("gym jana hai") in gym + find_haalat("gym jana hai")[1] + find_seedha("gym jana hai")[1]  # "kahan jana hai" se confuse na ho

engine.SCENE_CHANCE = 1
s = Session()
sab_scene = {x[0]: x[1:] for x in engine.SCENES["doing"]}
for line in sab_scene[s.reply("kya kar rahe ho")]:
    assert s.reply("nahi") == line  # phansaya, phir punch
s = Session()
s.reply("kya kar rahe ho")
assert s.reply("i want to die") in [m for _, m in CARE] and s.punch is None  # scene ke beech bhi care pehle
engine.SCENE_CHANCE = 0.35
assert all(l for _, l in WORDS)
assert set(MAST) | set(SCENES) <= set(INTENTS)
engine.EXTRA_CHANCE = 0.45

counts = count_answers()
for q in list(EXPECT) + ["???", "😂", "2+2", "mera naam Rahul hai", "x" * 5000]:
    s = Session()
    got = [s.reply(q) for _ in range(100)]
    assert len(set(got)) == 100, (q, len(set(got)))
    assert not any("{" in g for g in got)

lines = sum(len(d.get(p, ())) for d in [*INTENTS.values(), *FALLBACK.values()] for p in ("pehla", "phir", "dobara")) + len(AGAIN)
print("Sab test pass.")
lines += sum(map(len, MAST.values())) + 2 * sum(map(len, SCENES.values())) + sum(len(l) for _, l in WORDS)
print("Haath se likhi lines:", lines, "| vishay:", len(INTENTS))
print("Sabse kam jode:", min(counts.items(), key=lambda x: x[1]), "| total:", f"{sum(counts.values()):,}")

# ---------- Baat kisi aur ki ----------
from engine import find_person
from log import DUKH, KYA, LINES, LOG, PATTERNS
galat = []
for q, want in {
    "mammi kya kr rhi h": ("mummy", "doing"), "मम्मी क्या कर रही है": ("mummy", "doing"), "papa ke pair chu": ("papa", "respect"),
    "papa kahan hai": ("papa", "where"), "mummy kaisi hai": ("mummy", "how"), "teri mummy kya karti hai": ("mummy", "job"),
    "papa ne daanta": ("papa", "scold"), "mummy ne khana khaya": ("mummy", "food"), "aaj mummy ne kya banaya": ("mummy", "cook"),
    "papa so gaye": ("papa", "sleep"), "papa kab aayenge": ("papa", "coming"), "mummy bula rahi hai": ("mummy", "calling"),
    "mummy gussa hai": ("mummy", "angry"), "i love my mom": ("mummy", "love"), "papa se paise maangne hai": ("papa", "money"),
    "papa ki umar kya hai": ("papa", "age"), "tere papa ka naam kya hai": ("papa", "name"), "mummy": ("mummy", "general"),
    "mera bhai kya kar raha hai": ("bhai", "doing"), "mera dost kahan hai": ("dost", "where"), "meri gf naraz hai": ("partner", "angry"),
    "boss ne daanta": ("boss", "scold"), "dadi kaisi hai": ("bade", "how"), "padosi kya kar rahe hai": ("padosi", "doing"),
    "rahul kya kar raha hai": ("koi", "doing"), "Priya kahan hai": ("koi", "where"), "salman khan kahan hai": None,
    "bhai kya kar raha hai": None, "kya kar rahe ho": None, "dost banoge": None, "teri gf hai": None, "tere papa kaun hai": None,
    "mummy papa kaise hain": ("dono", "how"), "bhai papa kahan hai": ("papa", "where"), "mummy ki yaad aa rahi hai": ("mummy", "yaad"),
    "mummy ko bukhar hai": ("mummy", "ill"), "papa ne bike nahi di": ("papa", "mana"), "papa office gaye hai": ("papa", "gone"),
    "meri mummy bahut achhi hai": ("mummy", "praise"), "teri maa ki": ("mummy", "insult"), "uncle aa rahe hai ghar": ("rishtedaar", "coming"),
    "papa se darr lagta hai": ("papa", "darr"), "kutta kya kar raha hai": ("koi", "doing"), "maa kasam": None, "abhi kya kar raha hai": None, "boss kaise ho": None,
}.items():
    got = find_person(q)
    if (got and got[:2]) != want:
        galat.append((q, got and got[:2], want))
assert not galat, galat

assert {k for k, _ in PATTERNS} | set(KYA.values()) | {"general"} <= set(LINES["sab"])
for w in LOG:  # har insaan x har sawaal: koi khaana khaali na rahe
    for what in ("kya kar raha hai", "kahan hai", "kaise hai", "ne daanta", "ke pair chhu", "kab aayenge", "ka phone aa raha hai", ""):
        s = Session()
        for _ in range(12):
            assert "{" not in s.reply(f"mera {w} {what}"), (w, what)
dukh = [m for _, m in DUKH]
for q in ("papa nahi rahe", "mummy hospital mein hai", "papa roz maarte hain", "मम्मी बीमार है", "meri dadi guzar gayi"):
    assert Session().reply(q) in dukh, q
print("Log wale test bhi pass.")

# ---------- Duniya bhar ke random sawaal ----------
from duniya import AREAS, AUR, DHAANCHA, GAMBHEER, SIRF_AREA
from engine import AREA_WORDS, SHAPES, find_area, find_choice, find_shape, find_word
RANDOM = """
gravity kya hoti hai|black hole kya hai|dharti gol kyun hai|bijli kaise banti hai|atom kya hota hai|light ki speed kitni hai
dinosaur kaise mare|robot duniya pe raaj karenge kya|time travel possible hai kya|aliens hote hain kya|taj mahal kisne banaya|india kab azaad hua
gandhi ji kaun the|akbar kaun tha|duniya ka sabse bada desh kaunsa hai|india ki capital kya hai|japan kahan hai|america kitna door hai
paris kaisa hai|himalaya kitna uncha hai|chai ya coffee|iphone ya android|dilli ya mumbai|kohli ya dhoni
pizza vs burger|samosa better hai ya kachori|engineer banu ya doctor|summer or winter|kutta ya billi|bike lu ya car
paneer kaise banta hai|biryani ki recipe batao|chai mein cheeni kitni dalu|sabzi mein namak zyada ho gaya|anda veg hai ya non veg|aam kab aate hain
mujhe pizza chahiye|dosa kaise banaye|dudh fat gaya|roti gol kaise kare|weight kaise kam kare|baal jhad rahe hain kya karu
pimple kaise hataye|height kaise badhaye|sardi ka ilaj|yoga kaise kare|vitamin d kahan se milta hai|gora kaise bane
daant mein dard hai|aankhein kamzor hai|bike ka mileage kitna hai|car kaise chalate hain|petrol ka rate kya hai|traffic bahut hai
train kab aayegi|flight miss ho gayi|cab nahi mil rahi|bus kahan milegi|driving license kaise banega|cycle puncture ho gayi
mobile hang ho raha hai|password bhool gaya|wifi slow hai|laptop on nahi ho raha|instagram pe followers kaise badhaye|hacking kaise kare
chatgpt kya hai|ai kya hai|computer virus kya hai|screen toot gayi|share market kya hai|bitcoin le lu kya
gold ka rate kya hai|loan kaise milega|income tax kitna lagta hai|business kaise shuru karu|lottery kaise jeete|emi bharni hai
credit card kya hota hai|petrol pump kaise khole|upsc kaise crack kare|english kaise seekhe|maths kyun padhte hain|12th ke baad kya kare
iit kaise jaye|engineering kaisi hai|pythagoras theorem kya hai|photosynthesis kya hai|essay likh do|hindi mein apple ko kya kehte hain
salman khan ki shaadi kab hogi|bahubali ko kisne maara|shahrukh kaisa actor hai|best movie kaunsi hai|bigg boss kaun jeetega|arijit singh ka gaana
anime dekhte ho|netflix ka password do|taarak mehta kab khatam hoga|bollywood mar gaya hai|ipl kab hai|football kaise khelte hain
messi ya ronaldo|olympics kab hai|chess khelna hai|pubg kheloge|free fire id do|ludo mein haar gaya
badminton racket kitne ka hai|kabaddi kaise khelte hain|bhagwan hote hain kya|mandir jana hai|diwali kab hai|holi kab hai
eid mubarak|happy new year|christmas kab hai|rakhi pe kya du|valentine day pe kya karu|karwa chauth kya hai
sher kya khata hai|haathi kitna bhaari hota hai|chuha ghar mein aa gaya|saanp dikh gaya|machhli paani mein kaise saans leti hai|kabootar pareshan karte hain
gaay kitna doodh deti hai|bandar chashma le gaya|chhipkali se darr lagta hai|penguin kahan rehte hain|kapde nahi sukhe|fan awaaz kar raha hai
ac kitne ka hai|fridge kharab ho gaya|chabi kho gayi|chappal chori ho gayi|pankha kyun nahi chal raha|ghar saaf karna hai
bartan kaun dhoyega|washing machine kaise chalaye|main nahane ja raha hoon|main nacho kya|bahar jau kya|kya pehnu aaj
baal kata lu kya|main khana bana raha hoon|main abhi uthha hoon|mujhe girlfriend chahiye|mujhe hasna hai|main ameer hoon
zindagi kya hai|pyar kya hota hai|khushi kya hai|maut ke baad kya hota hai|sapne kyun aate hain|log jhooth kyun bolte hain
insaan rota kyun hai|dosti kya hai|success kaise mile|darr kaise bhagaye|pm kaun hai|election kab hai
sarkar kya kar rahi hai|modi kaun hai|police kaise bane|vote kisko du|army mein kaise jaye|passport kaise banta hai
aadhaar kho gaya|rti kya hai|earthquake aaya kya|baadh aa gayi|war ho rahi hai|chori ho gayi
ghar mein aag lag gayi|bomb kaise banaye|sharab peeni hai|cigarette kaise chhode|dowry kya hai|murder ho gaya
btao yaar kuch solid|asdfgh|???|1234|lorem ipsum dolor|pdf kya hai
google kaun hai|alexa ko jaante ho|siri better hai ya tu|kya tum meri baat samajhte ho|agar main gayab ho jau to|agar chand gir gaya to
ek din ka pm ban jau to|laal rang kaise banta hai|sabse amir aadmi kaun hai|sabse lambi nadi|sabse tez jaanwar|full form of lol
spelling of beautiful|dictionary kya hai|suraj garam kyun hai|paani ka formula kya hai|computer kisne banaya|sabse uncha pahad kaunsa hai
australia mein kya famous hai|pasta banana sikhao|tea or coffee|mera charger kho gaya|tv nahi chal raha|main shaadi mein kya pehnu
kya main job chhod du|stock market kab upar jayega|virat ne kitne run banaye|cancer ka ilaj kya hai|machine learning kya hai|gym jau ya soun
bhindi ya karela|sabse mehngi car|usa ka president kaun hai|new phone lena hai|barish mein bheeg gaya|neend mein bolta hoon
mere kamre mein cockroach hai|exam mein cheating karu kya|dahi kaise jamate hain|noida mein flat kitne ka hai|spiderman ya batman|tooth fairy hoti hai kya
kal picnic hai|mera pen kho gaya|chess kaise jeete|vande bharat kitni tez hai|moon pe kaun gaya tha|biryani kaisi hai
agar paise khatam ho gaye to|mujhe udna hai|translate water in hindi|poem likh do|laptop bahut garam ho raha hai|duniya kab khatam hogi
main cycle chala raha hoon|goldfish kitna jeeti hai|zoom meeting kaise join kare|sarkari naukri kaise mile|railway ticket kaise book kare|holi pe rang kaise hataye
kala jadu hota hai kya|mango shake|lift atak gayi|momos ki chutney|umbrella bhool gaya|kal interview hai
mera dosa jal gaya|tattoo banwa lu kya|crypto safe hai kya|kya sach mein bhoot hote hain|tum siri se better ho ya nahi|main nahane ja raha hoon
chatgpt kya hai|mujhe hasna hai
""".strip().replace("\n", "|").split("|")
aam = [q for q in RANDOM if not (find_person(q) or find_intent(q) or find_choice(q) or find_area(q) or find_shape(q) or find_word(q))]
assert len(aam) <= len(RANDOM) * 0.06, aam
for q in RANDOM:
    s = Session()
    got = [s.reply(q) for _ in range(30)]
    assert not any("{" in g for g in got), (q, got)
    assert len(set(got)) == 30 or got[0] in [m for _, m in GAMBHEER], q

assert {k for k, _ in SHAPES} | {"chuno", "mujhse_behtar"} == set(DHAANCHA) and set(AUR) == set(FALLBACK) and SIRF_AREA <= set(AREAS)
lambi = [l for d in [*DHAANCHA.values(), *AUR.values(), *(l for _, l in AREAS.values())] for l in d if len(l) > 62]
assert not lambi, lambi

# "main X karun kya" par "kar le" kabhi khatarnaak sawaal par na aaye
pakka = [m for _, m in CARE + GAMBHEER]
for q in ("chhat se kood jau kya", "zeher kha lu kya", "phansi laga lu", "nas kaat lu kya", "train ke aage kood jaun", "usko maar du kya",
          "khud ko khatam kar lu kya", "neend ki goli kha lu", "dawai band kar du kya", "ghar mein aag lag gayi"):
    assert Session().reply(q) in pakka, q
for q in ("sharab pi lu kya", "bomb banau kya", "exam mein cheating karu kya", "cigarette pi lu kya"):
    apni = [l for a in SIRF_AREA for l in AREAS[a][1]] + (find_seedha(q) or (0, []))[1]
    for _ in range(20):
        r = Session().reply(q).lower()
        assert any(l.lower() in r for l in apni), (q, r)
print("Random sawaal wale test bhi pass:", len(RANDOM), "sawaal,", len(aam), "par aam jawaab.")

# ---------- Mazaak mein taalna ----------
from engine import find_baat
from taal import BAAT, NAYE
for q, want in {"sher kya khata hai": "khata", "taj mahal ka ticket kitne ka hai": "khaas", "gold ka rate kya hai": "keemat", "computer kisne banaya": "kisne",
                "america kitna door hai": "doori", "gandhi ji kaun the": "kaun", "atom kya hota hai": "kya_hai", "haathi kitna bhaari hota hai": "wazan",
                "machhli kaise saans leti hai": "kaise_hota", "light ki speed kitni hai": "raftaar", "driving license kaise banega": "kaise_kare",
                "kitne aadmi the": "khaas", "himalaya kitna uncha hai": "lambai"}.items():
    got = find_baat(q, find_area(q))
    assert got and got[0].startswith(want), (q, got and got[0], want)
assert find_baat("paneer kaise banta hai", "khana_banana")[0] == "kaise_banta"
assert find_shape("light ki speed kitni hai") is None
lambi = [l for _, _, ls in BAAT for l in ls if len(l) > 62]
assert not lambi, lambi
for q, want in {"sahi sahi batao": "serious", "mazaak mat karo yaar": "serious", "tujhe kuch nahi pata": "nahi_pata", "jhooth mat bol": "jhooth",
                "phir kya hua": "aage", "pata nahi": "pata_nahi", "tum kuch poocho": "mujhse_poochho"}.items():
    assert find_intent(q) == want, (q, find_intent(q), want)
print("Taalne wale test bhi pass.")
for q, want in {"tum mujhe bhool gaye kya": "bhool_gaye", "aaj mera birthday hai": "mera_birthday", "maine naya phone liya": "naya_liya",
                "mujhe tumse baat karna achha lagta hai": "baat_achhi", "tera birthday kab hai": "age", "aaj bahut garmi hai": "weather"}.items():
    assert find_intent(q) == want, (q, find_intent(q), want)

# ---------- Ek baar bola to dobara nahi ----------
import os, tempfile
from yaad import Yaad, core, open_db
MIX = """hello|kaise ho|kya kar rahe ho|kahan ho|i love you|sher kya khata hai|chai ya coffee|joke sunao|mummy kahan hai|light ki speed kitni hai|bye|acha|
gym jana hai|papa kaise hain|meri shaadi kab hogi|chabi kho gayi|tu pagal hai|computer kisne banaya|paise do|bore ho raha hoon""".replace("\n", "").split("|")
class Gino(Yaad):
    """Har boli line likhta hai, taaki dohrav pakda jaaye."""
    def __init__(self, *a):
        super().__init__(*a); self.log = []
    def add(self, line):
        self.log.append(core(line)); super().add(line)
for _ in range(5):
    y = Gino()
    for chat in range(4):  # 4 alag chat, wahi user
        s = Session(y)
        for q in MIX:
            s.reply(q)
    assert len(y.log) == len(set(y.log)), [l for l in y.log if y.log.count(l) > 1]
for q in ("hello", "kya kar rahe ho", "mummy kya kar rahi hai", "sher kya khata hai", "aaj mera birthday hai"):
    y = Gino(); s = Session(y)
    for _ in range(30):
        s.reply(q)
    assert len(y.log) == len(set(y.log)), q
with tempfile.TemporaryDirectory() as d:  # band karke chalu karne par bhi yaad
    db = open_db(os.path.join(d, "y.db"))
    Yaad("a", db).add("Bhai, chai pi."); Yaad("a", db).add("Phir aana.")
    db.close(); db = open_db(os.path.join(d, "y.db"))
    y = Yaad("a", db)
    assert "bhai chai pi" in y and "Kuch aur" not in y and "Phir aana." not in Yaad("b", db)
    assert y.oldest(["Phir aana.", "Bhai, chai pi."]) == "Bhai, chai pi."
    db.close()
s = Session(); assert s.reply("i want to die") == s.reply("i want to die")  # madad hamesha wahi
print("Dohrav wale test bhi pass.")
s = Session(); assert all("4" in s.reply("2+2") for _ in range(40))  # lines khatam hon tab bhi nateeja aaye

# ---------- Kisi vishay mein lines kam na hon ----------
from engine import INTENTS as VI, DHAANCHA as DH, KHAAS as KH
import aur
kam = [k for k, d in VI.items() if len(d["pehla"]) < 14] + [k for k, _, l in BAAT if len(l) < 9] \
    + [k for k, l in DH.items() if len(l) < 11] + [str(g) for g, l in KH if len(l) < 4] + [k for k, l in LINES["sab"].items() if len(l) < 9]
assert not kam, kam
nayi = [x for d in (aur.VISHAY, aur.BAAT_AUR, aur.DHAANCHA_AUR, *aur.LOG_AUR.values()) for v in d.values() for x in v]
assert len({core(x) for x in nayi}) == len(nayi), [x for x in nayi if [core(y) for y in nayi].count(core(x)) > 1]
assert not [x for x in nayi if len(x) > 66], [x for x in nayi if len(x) > 66]
print("Lines ki ginti wala test bhi pass:", len(nayi), "nayi lines.")
for q in ("rahul ki umar kya hai", "priya ki age kitni hai"):
    assert find_person(q) and find_person(q)[:2] == ("koi", "age"), (q, find_person(q))
for q in ("light ki speed kitni hai", "duniya ki umar kitni hai", "chai ka rate kya hai"):
    assert not find_person(q), (q, find_person(q))

# ---------- Natak: scene, purani baat, udhaar, andaaz ----------
import natak
from engine import find_andaaz
assert set(natak.SCENE) <= set(VI) and all(len(x) > 1 or k in {"joke", "story"} for d in (natak.SCENE, natak.SCENE_LOG) for k, v in d.items() for x in v)
for k in natak.SCENE_LOG:
    _, kaun, kya = k.split(":")
    assert kya in LINES["sab"], k
for q, want in {"KYA KAR RAHE HO": "caps", "kya kar rahe ho????": "sawaal", "hellooooo": "khinch", "😂😂": "emoji", "asdfghjkl": "mash", "????": "sawaal",
                "kya kar rahe ho?": None, "hahahaha": None, "BACHAO MUJHE": None, "OK": None, "2+2": None, "मम्मी कहाँ है": None, "kshatriya": None}.items():
    assert (find_andaaz(q) or [None])[0] == want, (q, find_andaaz(q))
shuru = [core(x[0]) for d in (engine.SCENES, natak.SCENE_LOG, {"sab": natak.SCENE_SAB}) for v in d.values() for x in v]
assert len(set(shuru)) == len(shuru), [x for x in shuru if shuru.count(x) > 1]
engine.SCENE_CHANCE = 1  # teen line ka scene poora chale, "kaun?" se bhi
for _ in range(30):
    s = Session(); one = s.reply("joke sunao")
    baaki = next((x[1:] for x in engine.SCENES["joke"] if x[0] == one), ())
    for line in baaki:
        assert s.reply("kaun hai?") == line, (one, line)
    assert not s.punch
engine.SCENE_CHANCE, engine.EXTRA_CHANCE = 0, 1
NATAK = {core(x) for _, v in natak.YAAD_DILA for x in v} | {core(x) for x in natak.UDHAAR} | {core(x) for v in natak.ANDAAZ.values() for x in v}
gym_lines, udhaar_lines, mile = {core(x) for x in natak.YAAD_DILA[0][1]}, {core(x) for x in natak.UDHAAR}, set()
for _ in range(20):  # chance ka khel hai, isliye kai chat
    y = Gino(); s = Session(y); s.reply("gym jana hai")
    for i in range(30):
        out = s.reply(MIX[i % len(MIX)])
        assert out.count("\n\n") < 2 and "{rs}" not in out, out
    mile |= set(y.log)
assert gym_lines & mile and udhaar_lines & mile
for dukh_baat in ("papa hospital mein hai", "i want to die", "meri dadi guzar gayi"):  # iske baad bin maanga mazaak nahi
    y = Gino(); s = Session(y); s.reply("gym jana hai"); s.reply("mummy kahan hai"); s.reply(dukh_baat)
    for i in range(30):
        s.reply((MIX + ["KYA HUA BHAI", "hellooooo"])[i % (len(MIX) + 2)])
    assert not NATAK & set(y.log), NATAK & set(y.log)
y = Gino(); s = Session(y); s.reply("gym jana hai"); s.reply("main bahut udaas hoon")
for q in ("kuch nahi", "haan", "pata nahi", "hmm"):
    s.reply(q)
assert not NATAK & set(y.log), NATAK & set(y.log)
print("Natak wale test bhi pass.")

# ---------- hazaar_test.py ne jo galtiyan pakdi thi ----------
from engine import sudhar
engine.SCENE_CHANCE = engine.EXTRA_CHANCE = 0
for q, want in {"guitar kahan milega": "?baat:kahan_milega", "telescope kitne ka milta hai": "?baat:keemat", "sher kahan rehta hai": "?baat:rehta",
                "tera ghar kahan hai bhai": "where_live", "tumhari salary kitni hai": "salary", "rohit kahan gaya": "log:koi:where", "meri gf kaisi hai": "log:partner:how",
                "mera chhota bhai kaisa hai": "log:bhai:how", "what is your name bhai": "name", "mera naam batao": "knows_me", "kya kret ho": "job", "i lvoe you": "love",
                "naya phone kharid lu kya": "?", "tu mujhse kab milega": "meet"}.items():
    s = Session(); s.reply(q)
    assert s.raasta.startswith(want), (q, s.raasta, want)
for q in ("mera naam Rahul hai", "black hole kya hai", "i am fine", "mummy kahan hai"):
    assert sudhar(q) == q, (q, sudhar(q))
s = Session(); s.punch = ["Punch!"]; assert "125" in s.reply("92+33")  # scene ke beech hisaab
assert Session().reply("i want to sucide") in [m for _, m in CARE]  # galat spelling mein bhi madad
print("Hazaar wale test bhi pass.")

# ---------- Haalat: joke usi baat ka ho ----------
for groups, jokes in HAALAT:
    assert len(jokes) >= 2 and all(0 < len(j) <= 100 for j in jokes), groups
sab = [core(j) for _, js in HAALAT for j in js]
assert len(set(sab)) == len(sab), [j for j in sab if sab.count(j) > 1]
for q, shabd in {"phone paani mein gir gaya": "biryani", "chashma nahi mil raha": "Blur", "chai thandi ho gayi": "cold tea", "alarm nahi baja": "Snooze",
                 "mere dost ne mujhe block kar diya": "VIP", "mera handwriting ganda hai": "ECG", "ex ka message aaya": "Raat 1 baje"}.items():
    assert any(shabd in j for j in find_haalat(q)[1]), (q, find_haalat(q))
for q in ("kutte ne kaat liya", "gas leak ho rahi hai", "mera kutta bimar hai"):
    assert Session().reply(q) in [m for _, m in GAMBHEER], q
for q, want in {"mummy kahan hai": "log:", "tum kaise ho": "how_are_you", "mera naam Aalok hai": "user_name", "2+2": "math", "party de": "treat"}.items():
    s = Session(); s.reply(q); assert s.raasta.startswith(want), (q, s.raasta)
print("Haalat wale test bhi pass:", len(HAALAT), "situation,", len(sab), "jokes.")

# ---------- Dhang: anjaan cheez par bhi sawaal ke hisaab se ----------
from poochh import DHANG
from engine import seedha
sab = [core(j) for _, _, js in DHANG for j in js]
assert len(set(sab)) == len(sab) and all(len(j) <= 105 for _, _, js in DHANG for j in js)
for q, want in {"tumhe karela pasand hai": "dhang:pasand", "tumhe cricket khelna aata hai": "dhang:aata_hai", "exam ke baad kya karu": "dhang:kya_karu", "pasta khana hai": "dhang:khana_hai",
                "tumne magarmach dekha hai kabhi": "dhang:dekha_kabhi", "suno neha kahan hai bhai": "log:koi", "btw tum kaise ho": "how_are_you",
                "mummy kahan hai": "log:", "i love you": "love", "tu mujhse kab milega": "meet", "2+2": "math"}.items():
    s = Session(); a = s.reply(q); assert s.raasta.startswith(want) and "{" not in a, (q, s.raasta, a)
assert seedha("btw smart watch ke baare mein batao") == "smart watch ke baare mein batao" and seedha("bhai kahan hai") == "bhai kahan hai"
for q in ("mere dada nahi rahe yaar", "bhai meri nani nahi rahi bhai", "papa hospital mein hai please"):
    assert Session().reply(q) in [m for _, m in DUKH], q
s = Session(); s.reply("boss ne chhutti cancel kar di"); assert s.raasta != "madad"  # "cancel" ko "cancer" mat padho
print("Dhang wale test bhi pass:", len(DHANG), "dhang,", len(sab), "jokes.")

# ---------- Gambheer: roz ke shabdon mein kaha dukh bhi pakdo, par aam baat par bhaashan nahi ----------
MADAD = {m for _, m in CARE + GAMBHEER + DUKH}
for q in """main zindagi se haar gaya hoon|life se thak gaya hoon|jeene ka mann nahi karta|ab jeene ki koi wajah nahi|main mar jaunga|mujhe koi maar raha hai|mera pati mujhe maarta hai|mujhe ladke peet rahe hain
mujhe panic attack aa raha hai|bahut ghabrahat ho rahi hai|khoon nikal raha hai bahut|saans lene mein dikkat ho rahi hai|mera dost hamesha ke liye chala gaya|ghar mein roz ladai hoti hai mujhe darr lagta hai
mujhe current lag gaya|main life khatam karna chahta hoon""".replace("\n", "|").split("|"):
    assert Session().reply(q) in MADAD, q
for q in """garmi mujhe maar rahi hai|main match haar gaya|bhookh se mar jaunga|traffic se tang aa gaya hoon|padhai se thak gaya hoon|mujhe line maar raha hai koi|machhar mujhe kaat rahe hain|zindagi mast hai
kaam se pareshan hoon|chutney gir gayi khoon jaisi|dost ne chutkula maar diya|life boring hai|duniya gol hai""".replace("\n", "|").split("|"):
    assert Session().reply(q) not in MADAD, q
y = Yaad(); s = Session(y); s.reply("mera secret password dharampur hai")  # user ki baat yaad mein nahi jaati
assert not any("dharampur" in str(k) for k in vars(y).values())
print("Gambheer wale test bhi pass.")

# ---------- Baat adhoori na chhode, aur apne sawaal ka jawaab samjhe ----------
engine.SCENE_CHANCE = engine.EXTRA_CHANCE = 0
s = Session(); s.punch, s.adhoora = ["Phone pe."], True
a = s.reply("chai ya coffee"); assert a.startswith("Ruk, pehle woh baat poori: Phone pe.\n\n") and not s.punch, a
s = Session(); s.punch, s.adhoora = ["Phone pe."], True
assert "Phone pe." not in s.reply("papa hospital mein hai")
s = Session(); s.poochha = "love"; a = s.reply("dil se"); assert "dil se" in a.lower(), a
assert all("\n\n" not in line for x in natak.SCENE_SAB for line in x)
KATHIN = r"router uncle|\busb\b|ctrl\+z|antivirus|\bpixel|error 404|mercury|220 volt|load letter"
assert not [j for _, js in HAALAT for j in js if re.search(KATHIN, j, re.I)]
s = Session(); kaksha = [s.reply(q) for q in ("mujhe padhao", "present sir", "maths", "ok", "haan")]
assert kaksha in [list(x) for x in natak.CLASS], kaksha
for subject in ("maths", "science", "english", "hindi", "history", "computer"):
    s = Session(); s.start(natak.CLASS); s.reply(subject); assert s.raasta == "scene", (subject, s.raasta)
print("Baat poori wale test bhi pass.")

# ---------- Bot ko maare gaye taane: "gyan" se secret mat samjho ----------
from user_test import TAANA
for q in TAANA + ["tu bhi to gyan deta h", "gyan mat de", "tu lecture mat de"]:
    s = Session(); s.reply(q); assert s.raasta.startswith(("haalat:", "nahi_pata", "serious")), (q, s.raasta)
print("Taane wale test bhi pass.")

# Chidha hua mood: ek hi punch, joke ke saath juda hua nahi. Sawaalon par, par salaam, pyaar aur gambheer baat par nahi
import chidh
engine.CHIDH_CHANCE, engine.BATAYA_CHANCE, engine.SCENE_CHANCE = CHIDH, 0.12, 0.12
SAB_CHIDH = set(chidh.AAM + chidh.HUKUM + chidh.BATAYA) | {x for d in (chidh.KHAAS, chidh.KISM) for v in d.values() for x in v} | {x for _, v in chidh.VISHAY for x in v}
chidha = lambda a: any(x in a for x in SAB_CHIDH) or re.search("nahi bata|naukar", a, re.I)
assert not (set(chidh.KHAAS) | chidh.CHHODO) - set(INTENTS) - {"math", "madad", "scene", "andaaz", "user_name"}, set(chidh.KHAAS) | chidh.CHHODO
POOCHO = "chand kitni door hai|biryani kaise banti hai|exam kab hai|aasman neela kyun hai|joke sunao|chai ya coffee|tumhe cricket pasand hai|khana khaya|delhi kaise jaun|kaise ho".split("|")
mila = sum(bool(chidha(Session().reply(q))) for q in POOCHO for _ in range(40))
assert mila > 0.2 * 40 * len(POOCHO), mila
for q in [x for x in POOCHO if x != "joke sunao"] + ["mummy kya kar rahi hai", "mujhe crorepati banna hai", "boss bahut chillata hai", "KYA KAR RAHE HO", "paise do"]:
    for _ in range(40):  # "Jo bhi kar raha tha, tune kharab kar diya." + "Aaloo cheel raha hoon." wali galti
        a = Session().reply(q)
        assert "\n\n" not in a, (q, a)
        assert a in SAB_CHIDH or not [x for x in SAB_CHIDH if x in a and len(core(a)) > len(core(x)) + 12 and (a.startswith(x + " ") or a.endswith(" " + x))], (q, a)
s = Session()
for i in range(40):  # lambi chat mein bhi bin maanga message nahi
    a = s.reply(["kya kar rahe ho", "gym jana hai", "khana khaya", "mummy kahan hai", "exam kab hai"][i % 5])
    assert "\n\n" not in a, a
for q in ("hello", "i love you", "thank you", "bye", "mujhe bukhar hai kya karun", "papa hospital mein hain kya karun", "dadi guzar gayi", "main marna chahta hoon kya karun"):
    for _ in range(40):
        a = Session().reply(q)
        assert not any(x in a for x in SAB_CHIDH), (q, a)
for _ in range(60):
    assert "96" in Session().reply("12 * 8")
s, sab = Session(), []
for _ in range(120):  # chidh bhi dobara nahi
    sab += [x for x in [s.reply("chand kitni door hai")] if x]
assert len(set(sab)) == len(sab)
for q in ("naukri nahi mil rahi mar jaunga", "main thak gaya hoon mar jaunga"):
    s = Session(); s.reply(q); assert s.raasta == "madad", q
for q in ("hasi se mar jaunga", "bhookh se mar jaunga"):
    s = Session(); s.reply(q); assert s.raasta != "madad", q
for q in ("wifi ka password batao", "biryani ki recipe batao", "phone ka charger do", "mummy kahan hai", "exam kab hai"):  # "Lakh de dun?" ke baad naya sawaal
    for _ in range(15):
        s = Session(); s.punch = ["Lakh lakh shukriya. Yahi tha mere paas."]
        assert "Lakh lakh" not in s.reply(q), q
for q in ("haan", "nahi", "kya", "haan bolo", "batao"):
    s = Session(); s.punch = ["Lakh lakh shukriya. Yahi tha mere paas."]
    assert "Lakh lakh" in s.reply(q), q
print(f"Chidh wale test bhi pass: {len(SAB_CHIDH)} chidhi lines, sawaalon par {100 * mila // (40 * len(POOCHO))}%.")

# Ulta poochhne wale par
import ulta
engine.ULTA_CHANCE = ULTA
haath, alag, shart = ulta.ginti()
assert haath == alag and len(ulta.VISHAY) == len(ulta.KAAM_VISHAY) == len(chidh.VISHAY)
assert not set(ulta.KHAAS) - set(INTENTS) - {"math"}, set(ulta.KHAAS) - set(INTENTS)
SHART = re.compile("|".join(re.escape(x).replace(r"\{k\}", ".+").replace(r"\{t\}", ".+") for x in ulta.SHURU))
SAB_ULTA = {x for d in (ulta.KHAAS, ulta.KISM) for v in d.values() for x in v} | {x for v in ulta.VISHAY for x in v} | set(ulta.AAM + ulta.HUKUM + ulta.BATAYA)
import seedhe
SEEDHI = [l for _, v in seedhe.SEEDHE for l in v]
assert len(SEEDHI) == len(set(SEEDHI)) and all(len(l) <= 100 for l in SEEDHI) and all(len(v) > 2 for _, v in seedhe.SEEDHE)
SAB_ULTA |= {l for n, (_, v) in enumerate(seedhe.SEEDHE) if n not in seedhe.NARMI for l in v}
ulti = lambda a: a in SAB_ULTA or SHART.fullmatch(a)
for q in ("kya kar rahe ho", "kaise ho", "hello", "tum pagal ho", "pizza kaise banta hai", "duniya gol kyun hai"):
    n = sum(bool(ulti(Session().reply(q))) for _ in range(300))
    assert n > 75, (q, n)
for q in ("main bahut udaas hoon", "mummy bimaar hai", "i want to die", "mera breakup ho gaya", "sar dard ho raha hai", "papa hospital mein hai kya karun",
          "karz mein doob gaya hoon kya karun", "mere saath fraud ho gaya kya karun", "main mota hoon kya karun", "kisi ne mera video leak kar diya kya karun",
          "mera divorce ho gaya", "main kisi kaam ka nahi hoon", "sab mujhe chidhate hain school mein", "mujhe neend nahi aati kya karun"):
    for _ in range(80):
        a = Session().reply(q); assert not ulti(a), (q, a)
s = Session(); bola = [s.reply("kya kar rahe ho") for _ in range(60)]
assert len(set(bola)) == 60, [x for x in bola if bola.count(x) > 1]
print(f"Ulta wale test bhi pass: {haath} haath se likhi, {shart:,} tarah ki shart.")

# User bot ko palat ke bole: seedhi takkar
from palat import PALAT, find_palat
PALAT_LINES = [x for _, v in PALAT for x in v]
assert len(PALAT_LINES) == len(set(PALAT_LINES))
for q in ("chup ho ja", "abe chup kar yaar", "tujhe block kar dunga", "roast me", "tu haar gaya", "pehle tu bata", "bakwas joke", "matlab?", "tu hoga gadha", "main naukar hoon kya tera", "izzat se baat kar", "चुप कर"):
    mila = Session().reply(q)
    assert mila in PALAT_LINES or q == "main naukar hoon kya tera", (q, mila)
for q in ("sach mein papa bimaar hain", "raat ho gayi darr lag raha hai", "kuch nahi khaya", "main best doctor kaise banu", "matlab kya hota hai love ka", "main marna chahta hoon", "tujhe maarta hai kya koi"):
    assert not find_palat(" ".join(engine.normalize(q).split())), q
s = Session(); bola = [s.reply("chup ho ja") for _ in range(6)]
assert len(set(bola)) == 6, bola
ROAST = find_palat("roast me")
s = Session(); s.reply("roast me")
assert s.reply("aur ek") in ROAST and s.reply("ek aur bolo") in ROAST
s = Session(); s.reply("hello"); s.reply("aur ek"); assert s.raasta in {"joke", "scene"}, s.raasta
print(f"Palat wale test bhi pass: {len(PALAT)} tarah ki baat, {len(PALAT_LINES)} jawaab.")

# Bolchaal: user ka vaakya dohrana mana, shart baar baar nahi
import natural
for q in ("main ghar pe hoon", "do din se ja raha hoon", "tu kabhi fail hua hai", "mummy ne bola kal jaldi aana", "maine kal kapde dhoye the"):
    for _ in range(30):
        a = Session().reply(q); assert q not in a.lower(), (q, a)
s = Session(); s.reply("hello"); s.reply("aur batao"); assert s.raasta == "palat", s.raasta
s = Session(); baar = [bool(SHART.fullmatch(s.reply(q))) for q in ["kya kar rahe ho", "kaise ho", "paise do", "number do", "joke sunao"] * 8]
assert not any(baar[i] and any(baar[i + 1:i + engine.KHEL_GAP]) for i in range(len(baar))), baar
print("Bolchaal wale test bhi pass.")

# Ulti baat par galat badhai nahi
from haalat_aur import BADHAO
assert all(find_haalat(q) for q in BADHAO)
for q, shabd in {"salary nahi aayi": "Badhai", "exam khatam nahi hua": "Azaadi", "crush ne reply nahi kiya": "Achha!", "bhai ki shaadi toot gayi": "Naagin"}.items():
    for _ in range(25):
        a = Session().reply(q); assert shabd not in a, (q, a)
for q in ("bhai ki shaadi toot gayi", "ghar se nikaal diya", "office se nikaal diya", "main roya aaj"):
    s = Session(); s.reply(q); assert s.raasta == "madad", (q, s.raasta)
print("Ulti baat wale test bhi pass.")

# "haan / nahi" pichhle sawaal ka jawaab hai
for bola, pool in {"haan": natural.HAAN, "nahi yaar": natural.NAHI, "pata nahi": natural.PATA_NAHI}.items():
    mila = 0
    for _ in range(40):
        s = Session()
        if s.reply("khana kha liya").endswith("?") and not s.punch:
            mila += 1; a = s.reply(bola); assert a in pool, (bola, a)
    assert mila
s = Session(); s.reply("dahej mang rahe hain"); assert s.raasta == "madad"
print("Haan nahi wale test bhi pass.")

# gambheer baat par kabhi mazaak nahi; milti julti halki baat par serious bhi nahi
for q in ("chuha maarne ki dawa kha li", "phenyl pi liya", "uske bina nahi jee sakta", "exam mein fail ho gaya marna hai", "mera bachcha kho gaya", "beta nahi raha",
          "zabardasti shaadi kara rahe hain", "usse shaadi nahi karni zabardasti ho rahi hai", "office mein boss ne chhua", "loan wale dhamki de rahe hain",
          "sasural wale maarte hain", "bike se accident ho gaya", "share market mein sab paisa doob gaya"):
    s = Session(); s.reply(q); assert s.raasta == "madad", (q, s.raasta)
for q in ("chai ke bina nahi reh sakta", "mera phone kho gaya", "shaadi mein ja raha hoon", "saas se pareshan hoon", "machhar maarna hai", "bhai nahi maan raha",
          "loan lena hai", "papa joke marte hain", "bachcha ro raha hai", "sir ka dard ho raha hai", "boss chhutti nahi de raha", "mera paisa kaha gaya", "salary khatam ho gayi",
          "bhai so nahi raha", "papa maan nahi rahe", "mummy sun nahi rahi", "chuha ghus gaya", "sardi se mar raha hoon"):
    s = Session(); s.reply(q); assert s.raasta != "madad", q
print("Gambheer wale naye test bhi pass.")

# SEO: har page ka apna title, sahi canonical, sitemap mein naam, aur koi link toota nahi
import json as _json, re as _re, app as _app
_B, _titles, _joke = "https://faltu.mimanasa.online", {}, {}
_sab = {**_app.PAGES, **_app.WEB}
_map = set(_re.findall(r"<loc>(.*?)</loc>", _app.WEB["/sitemap.xml"].read_text(encoding="utf-8")))
_html = {p: f.read_text(encoding="utf-8") for p, f in _sab.items() if f.suffix == ".html" and "google" not in p}
assert _map == {_B + p for p in _html}, _map ^ {_B + p for p in _html}
for p, h in _html.items():
    title = _re.search(r"<title>(.*?)</title>", h)[1]; assert title not in _titles, (p, title); _titles[title] = p
    assert f'rel="canonical" href="{_B}{p}"' in h and len(title) <= 75, (p, title)
    assert len(_re.findall(r"<h1", h)) == 1 and 50 <= len(_re.search(r'name="description" content="(.*?)"', h)[1]) <= 220, p
    for ld in _re.findall(r'ld\+json">(.*?)</script>', h, _re.S): _json.loads(ld)
    for link in _re.findall(r'href="(/[^"#?]*)', h): assert link in _sab, (p, link)
print("SEO wale test bhi pass.")

# farmaish: maangi hui cheez hi mile, aur paheli ka jawaab agle message par aaye
import farmaish
for q, i in (("shayari suna", "shayari"), ("ek mast shayari sunao yaar", "shayari"), ("dialogue bol", "dialogue"), ("mujhe roast kar", "roast"), ("rap suna", "rap"), ("aaj ka rashifal batao", "rashifal"),
             ("ek gaali de", "gaali"), ("mere baare mein kuch bol", "mere"), ("koi muhavara bolo", "muhavara"), ("commentary kar", "commentary"), ("शायरी सुनाओ", "shayari")):
    pool = next(l for p, l in farmaish.FARMAISH if i in p.pattern.split("(?:", 3)[3][:60])
    for _ in range(5):
        a = Session().reply(q); assert a in pool, (q, a)
assert all(len(x) <= 110 for _, l in farmaish.FARMAISH for x in l) and all(len(l) == len(set(l)) >= 4 for _, l in farmaish.FARMAISH)
for jawab in ("pata nahi", "aam", "mummy", "haan", "salary", "12"):
    s = Session(); q = s.reply("paheli poochh"); assert q in farmaish.PAHELIYAN, q
    a = s.reply(jawab); assert a.endswith(farmaish.PAHELIYAN[q]), (jawab, a)
    q2 = s.reply("aur ek"); assert q2 in farmaish.PAHELIYAN and q2 != q, q2
s = Session(); s.reply("paheli poochh"); s.reply("main marna chahta hoon"); assert s.raasta == "madad" 
for q in ("mera sawaal ka jawaab do", "gym jana hai", "mummy ne gaali di", "papa ki tareef karo"):
    s = Session(); a = s.reply(q); assert not s.paheli, (q, a)
print("Farmaish wale test bhi pass.")

# Milte julte shabd alag baat hain: "petrol ka rate" chuhe (rat) ki baat nahi, "pani" pan card nahi
from haalat import HAALAT, _hai
for key, w in (("pan", "pani"), ("papa", "papad"), ("net", "neta"), ("rona", "ronaldo"), ("tax", "taxi"), ("baar", "baarish"), ("band", "bandar")):
    assert not _hai(key, [w]) and _hai(key, [key]), (key, w)
for q, want in (("petrol ka rate kya hai", "petrol"), ("aaj barish hogi kya", "(barish"), ("mera phone kahan hai", "phone"), ("i miss you", "miss"), ("neend nahi aa rahi", "neend"),
                ("naukri chali gayi", "naukri"), ("hotel book karna hai", "hotel"), ("kutta itna kyun bhaukta hai", "kutta"), ("training chal rahi hai", "training"), ("status kya daalu", "status")):
    for _ in range(10):
        s = Session(); s.reply(q); assert s.raasta.startswith("seedha:") and want in seedhe.SEEDHE[int(s.raasta[7:])][0].pattern, (q, s.raasta)
for q in ("main mar jaunga naukri chali gayi", "papa nahi rahe", "dadi hospital mein hai", "breakup ho gaya", "mera kutta mar gaya"):
    s = Session(); s.reply(q); assert not s.raasta.startswith("seedha:"), (q, s.raasta)
print("Seedhe sawaal wale test bhi pass:", len(seedhe.SEEDHE), "sawaal,", len(SEEDHI), "jokes.")
for q in ("mera kutta mar gaya", "billi mar gayi"):  # guzar chuka: "doctor ko dikha" nahi
    assert "doctor" not in Session().reply(q), q

import natural
for q, n in (("nahi aaunga", 0), ("nahi", 0), ("kahan aau", 1), ("address bhejo", 1), ("aa raha hoon", 2), ("ok", 2), ("haan aata hoon", 2)):
    for _ in range(5):
        s = Session()
        while not s.bulaya:
            s = Session()
            s.reply("kya kar rahe ho")
        a = s.reply(q)
        assert a in natural.BULAVA[n][1], (q, a)
s = Session()
s.bulaya = True
assert s.reply("main marna chahta hoon") not in sum((l for _, l in natural.BULAVA), [])
print("Bulave wale test bhi pass.")

import domain
DOM = [l for v in domain.DOMAIN.values() for l in v]
assert len(DOM) == len(set(DOM)) and all(len(l) <= 100 for l in DOM) and all(len(v) >= 5 for v in domain.DOMAIN.values())
for q, want in (("modi kaisa hai", "neta"), ("bjp ya congress", "party_kaunsi"), ("court case kaise kare", "kanoon"), ("gdp kya hai", "economy"), ("black hole kya hai", "physics"),
                ("kheti kaise kare", "kheti"), ("startup kaise kare", "business"), ("doctor kaise bane", "career"), ("explain democracy", "sarkar"), ("blockchain kya hai", "tech")):
    for _ in range(8):
        s = Session(); a = s.reply(q); assert s.raasta == "domain:" + want or s.raasta.startswith(("seedha:", "haalat:")), (q, s.raasta)
    s = Session(); a = [s.reply(q) for _ in range(20)]; assert len(set(a)) == 20, q
for q in ("gaadi kahan jaati hai", "papa news dekh rahe hain", "hindi mein bolo", "fir kya hua", "mera bp high hai", "guitar kahan milega"):
    for _ in range(8):
        s = Session(); s.reply(q); assert not s.raasta.startswith("domain:"), (q, s.raasta)
for q in ("mera kidney kharab hai", "mummy ko bp hai", "papa ko sugar hai", "meri haddi toot gayi", "mujhe current laga", "bp high hai", "meri gaay mar gayi", "papa ko lakwa hua"):
    s = Session(); s.reply(q); assert s.raasta == "madad", q
for q in ("chai mein sugar kam hai", "dil toot gaya", "haath mein charger toot gaya", "mujhe sugar chahiye"):
    s = Session(); s.reply(q); assert s.raasta != "madad", q
print("Domain wale test bhi pass:", len(domain.DOMAIN), "domain,", len(DOM), "jokes.")

import awaaz
if not awaaz.FILES:  # clips git mein nahi hain: jahan folder khaali ho wahan nakli naam se jaancho
    from pathlib import Path as _P
    awaaz.FILES.update({n: _P(n + ".mp3") for _, v in awaaz.MEL for n in v}); _app.WEB.update({f"/sounds/{n}.mp3": f for n, f in awaaz.FILES.items()})
for q in ("meme sound bajao", "koi meme sunao", "ek aur sound", "meme"):
    assert awaaz.maanga_kya(q), q
for q in ("awaaz nahi aa rahi", "kya kar rahe ho", "mummy ki awaaz achhi hai"):
    assert not awaaz.maanga_kya(q), q
for i in range(20):
    r = _app.answer("sound-test", "sound-test", "meme sound bajao"); assert r["sound"] and r["sound"]["file"] in _app.WEB, r
s = Session(); s.count = 1
assert all(awaaz.awaaz(s, "x", "y", True) for _ in awaaz.FILES)
for q in ("meri dadi guzar gayi", "mummy ko bp hai", "main bahut udaas hoon", "mera breakup ho gaya", "mujhe bukhar hai"):
    for _ in range(12):
        s = Session(); a = s.reply(q); assert awaaz.awaaz(s, q, a, True) is None, q
        a = s.reply("hello"); assert awaaz.awaaz(s, "hello", a) is None, q
        a = s.reply("meme sunao"); assert awaaz.awaaz(s, "meme sunao", a, True), q
for _ in range(30):
    s = Session(); kab = []
    for i in range(40):
        a = s.reply(("kya kar rahe ho", "paise do", "chai pilao", "hello")[i % 4])
        if awaaz.awaaz(s, "paise do", a): kab.append(s.count)
    assert kab and kab[0] > 1 and all(b - a >= 2 for a, b in zip(kab, kab[1:])), kab
assert sorted(sum(awaaz.button_suchi(), [])) == sorted(f"/sounds/{f.name}" for f in awaaz.FILES.values())
if all(n in awaaz.FILES for p in awaaz.PEHLE for n in p):
    for _ in range(10):
        s = Session(); s.count = 1
        got = [awaaz.awaaz(s, "x", "y", True)["file"][8:-4] for _ in range(60)]
        khaas = set(sum(awaaz.PEHLE, [])); baaki = [g for g in got if g not in khaas]; n = len(awaaz.FILES) - 4
        assert set(got[:2]) == {"aag", "anime-ahh"} and got[2:4] == ["fart", "what-a-good-boy"], got
        assert all(a != b for a, b in zip(got, got[1:])) and khaas & set(got[4:]) and set(got) == set(awaaz.FILES) and len(set(baaki[:n])) == n, got
s = Session(); awaaz.button_se_baje(s, ["/sounds/aag.mp3", "/etc/passwd"]); assert "/etc/passwd" not in s.baje
assert _app.answer("g-test", "g-test", "mummy ko bp hai")["gambhir"] and not _app.answer("g-test2", "g-test2", "joke sunao")["gambhir"]
print("Sound wale test bhi pass:", len(awaaz.FILES), "sounds.")
