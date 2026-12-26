"""Sawaal samajhna + har baar naya jawaab. Koi AI nahi, sirf logic."""
import ast
import operator
import random
import re
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from functools import lru_cache

from aur import jodo
from chidh import AAM, BATAYA, CHHODO, GHAR, HUKUM, HUKUM_RE, KHAAS as CHIDH_KHAAS, KISM, NARAM, SAWAAL as SAWAAL_RE, VISHAY as CHIDH_VISHAY
import natural
import ulta
from palat import AUR_EK, find_palat
from seedhe import NARMI, ZAROORI, find_seedha
import seedhe
import domain
from domain import find_domain
from answers import ADDRESS, AGAIN, CARE, FALLBACK, INTENTS
from duniya import AREAS, AUR, DHAANCHA, GAMBHEER, JAWAAB_SUNA, KYUN_BAAT, LOG_BAAT, PYAAR_SUNA, SIRF_AREA, SUNO, SUNO_BAAT
from haalat import AAPSE, HAALAT, KRIYA, find_haalat
from farmaish import GALAT, HAAR, MAAN_GAYA, PAHELIYAN, PAHELI_RE, SHABD, find_farmaish
from log import DOBARA, DUKH, KYA, LINES, LOG, PATTERNS, PUKAAR, m as KOI
from masala import MAST, MILESTONES, SCENES, WORDS
from natak import ANDAAZ, CLASS, PADHAO, SCENE, SCENE_LOG, SCENE_SAB, UDHAAR, YAAD_DILA
from poochh import DHANG, find_dhang
from sawaal import SAWAAL
from taal import AUR_JAWAAB, BAAT, BAS_KAR, KHAAS, NAYE
from yaad import Yaad

MATCH_THRESHOLD = 0.7
FOLLOW_CHANCE = 0.0   # doosri line kitni baar
ADDRESS_CHANCE = 0.1  # "Bhai, ..." kitni baar
SCENE_CHANCE = 0.08   # phansane wala scene kitni baar
AGAIN_CHANCE = 0.4    # teesri baar se "phir aa gaya?" kitni baar
EXTRA_CHANCE = 0      # bin maangi baat (udhaar, '10 message ho gaye'). Band: log ne jo poochha bas uska jawaab
EXTRA_GAP = 4         # do extra ke beech kam se kam itne message

# ---------- Chhote jawaab ----------
MAX_LEN = 60  # isse lambi line nahi bolega. Lambe jokes chahiye to 200 kar do.
LONG_OK = {"joke", "story", "song"}


def short(key, lines):
    return lines if key in LONG_OK else [x for x in lines if len(x) <= MAX_LEN]


MAST = {k: short(k, v) for k, v in MAST.items()}
WORDS = [(w, short("", v)) for w, v in WORDS]
SCENES = {k: [s for s in v if len(short(k, s)) == 2] for k, v in SCENES.items()}
INTENTS = {k: {**d, "pehla": list(dict.fromkeys(short(k, d["pehla"]) + MAST.get(k, []) + AUR_JAWAAB.get(k, [])))}
           for k, d in INTENTS.items()}
INTENTS.update({k: {**d, "phir": INTENTS["job"]["phir"]} for k, (_, d) in NAYE.items()})
SAWAAL = {**{k: q for k, (q, _) in NAYE.items()}, **SAWAAL}  # naye pehle, taaki "sahi jawab do" inhi ka ho
SCENES = {k: SCENE.get(k, []) + SCENES.get(k, []) for k in {**SCENES, **SCENE}}
jodo(INTENTS, BAAT, KHAAS, DHAANCHA, LINES)
FALLBACK = {k: {**d, "pehla": short(k, d["pehla"]) + AUR[k]} for k, d in FALLBACK.items()}


# ---------- Devanagari -> roman, taaki Hindi mein type kiya sawaal bhi match ho ----------
_CONS = dict(zip("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह",
    "k kh g gh n ch chh j jh n t th d dh n t th d dh n p ph b bh m y r l v sh sh s h".split()))
_VOWELS = dict(zip("अआइईउऊऋएऐओऔऑ", "a aa i i u u ri e ai o au o".split()))
_SIGNS = dict(zip("ािीुूृेैोौॉ", "a i i u u ri e ai o au o".split()))


def romanize(text):
    if not re.search(r"[\u0900-\u097F]", text):
        return text
    text = unicodedata.normalize("NFD", text).replace("\u093c", "")
    out = []
    for i, ch in enumerate(text):
        nxt = text[i + 1] if i + 1 < len(text) else " "
        if ch in _CONS:
            out.append(_CONS[ch])
            # shabd ke ant ka 'a' nahi bola jaata: "naam", not "naama"
            if nxt in _CONS or nxt in _VOWELS or nxt in "ंँः":
                out.append("ə")
        elif ch in _VOWELS:
            out.append(_VOWELS[ch])
        elif ch in _SIGNS:
            out.append(_SIGNS[ch])
        elif ch in "ंँ":
            out.append("n")
        elif ch in "्ः":
            pass
        elif "०" <= ch <= "९":
            out.append(str(ord(ch) - ord("०")))
        else:
            out.append(" " if ch in "।॥" else ch)
    c = "(?:[kgcjtdpbs]?h|[bcdfgjklmnprstvyz])"  # karate -> karte
    text = re.sub(f"([aeiouə]{c})ə(?={c}[aeiou])", r"\1", "".join(out))
    return text.replace("ə", "a")


# ---------- Normalise ----------
_CANON = {}
for target, words in {
    "you": "u yu", "are": "r", "your": "ur", "kya": "kia kyaa ky", "kaise": "kese kaisa kaisi kaisey kese",
    "tum": "tu aap ap tumhe tujhe tumko tujhko", "tera": "teri tere tumhara tumhari tumhare aapka aapki aapke apka apki",
    "mera": "meri mere", "hai": "h hain hoon hun hu ho hy hain hei", "kar": "karo kr", "karte": "karta karti krte krta krti", "karoge": "karega karegi kroge", "karna": "krna",
    "raha": "rahe rahi rha rhe rhi", "naam": "nam", "umar": "umr umra age", "kyun": "kyu kyon kyo kiyu q",
    "kitna": "kitne kitni", "kahan": "kaha kahaan", "kaun": "kon koun", "kab": "kb", "nahi": "nhi nahin nai nahee",
    "main": "mai mein men", "pyar": "pyaar", "sawal": "sawaal savaal saval", "jawab": "jawaab javaab",
    "shaadi": "shadi shaadee", "acha": "accha achha achchha", "theek": "thik tik", "kahani": "kahaani", "sunao": "suna sunaao sunaiye",
    "favourite": "favorite fav", "thanks": "thnx thankyou thanku", "what": "wht wat whats", "love": "luv",
    "paise": "paisa", "gaana": "gana gaanaa", "khaya": "khaaya", "bhookh": "bhukh bhook", "please": "plz pls",
    "chutkula": "chutakula", "hello": "helo hallo hellow", "bahut": "bohot bhot bahot", "haal": "hal", "saal": "sal",
    "banaya": "banaaya", "kisne": "kisane", "karun": "karoon karu", "baarish": "barish", "udaas": "udas",
    "naukri": "naukari", "hi": "hlo hlw hay hy", "joke": "jok", "time": "taim", "number": "nanbar nambar", "bye": "bay",
    "bore": "bor", "hobby": "hobi", "haan": "han haa ha", "exam": "pariksha", "family": "parivar", "photo": "pic pics foto",
    "bhej": "bhejo bhejna", "sorry": "sry", "i": "aai", "acha": "achchha", "theek": "thik", "gussa": "gusse",
    "kidhar": "kidher", "padhai": "padhayi", "jaoge": "jayega jaogi jaega", "aaoge": "aaogi aayega", "miloge": "milogi milega",
    "karun": "karu kru", "neend": "nind nend", "khana": "khaana", "pi": "pee", "samajh": "samaj samjh", "udhaar": "udhar", "batao": "bata btao", "ja": "jaa", "rehte": "rahte rahate rehta rahta", "janm": "janam",
}.items():
    for w in words.split():
        _CANON[w] = target

LIGHT = set("a an the is am are you your i me my to of in it do does did can will be how what when where who why "
            "kya kaise kab kahan kaun kyun kitna hai tum tera mera mujhe main raha kar ka ki ke ko se ne pe par ek "
            "so for and aur yeh ye woh wo this that these those there have has had was were koi kuch bhi hota "
            "which with on at if would could should us we they he she kisne kaunsa gaya gayi".split())
FILLER = set("bro bhai yaar please zara na to toh suno boss dude re arre abe sir ji bot batao bata tell just "
             "acha ok hmm".split())
GREET_WORDS = set("hi hello hey hii namaste namaskar hola yo".split())


def normalize(text):
    text = romanize(text).lower().replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9\s]", " ", text)


def tokens(text, vocab=None):
    out = []
    for w in normalize(text).split():
        if re.search(r"([a-z])\1{2,}", w):  # hiiii -> hi, goood -> good
            twice = re.sub(r"([a-z])\1{2,}", r"\1\1", w)
            w = twice if vocab and twice in vocab else re.sub(r"([a-z])\1{2,}", r"\1", w)
        out.append(_CANON.get(w, w))
    core = [w for w in out if w not in FILLER]
    return core or out


def weight(w):
    return 0.35 if w in LIGHT else 1.0


def same(a, b):
    if a == b:
        return True
    if a in VOCAB and b in VOCAB:  # dono alag asli shabd hain: kahan != kahani
        return False
    return (len(a) >= 4 and len(b) >= 4 and a[0] == b[0]
            and SequenceMatcher(None, a, b).ratio() >= 0.82)


PHRASES = [(name, list(dict.fromkeys(tokens(p)))) for name, ps in SAWAAL.items() for p in ps]
PHRASE_WORDS = {w for _, p in PHRASES for w in p}
EXACT = {}  # hubahu wahi sawaal; pehle asli likhawat, phir sudhri hui
for _clean in (lambda p: normalize(p).split(), tokens):
    for _name, _ps in SAWAAL.items():
        for _p in _ps:
            EXACT.setdefault(" ".join(_clean(_p)), _name)
KEYWORDS = {tokens(k)[0]: name for name, d in INTENTS.items() for k in d.get("keywords", []) if " " not in k}
VOCAB = {w for _, p in PHRASES for w in p} | set(KEYWORDS) | LIGHT


@lru_cache(maxsize=2000)
def find_intent(text, use_keywords=True, threshold=MATCH_THRESHOLD):
    """Sabse milta julta intent, ya None."""
    for exact in (" ".join(normalize(text).split()), " ".join(tokens(text, VOCAB))):
        if exact in EXACT:
            return EXACT[exact]
    msg = list(dict.fromkeys(tokens(text, VOCAB)))
    rest = [w for w in msg if w not in GREET_WORDS]
    if any(weight(w) == 1 for w in rest) or len(rest) >= 2:
        msg = rest  # "hi how old are you" mein asli sawaal umar ka hai
    if not msg:
        return None
    total = sum(map(weight, msg))
    near = {w for w in PHRASE_WORDS if any(same(w, m) for m in msg)}  # ek hi baar milao
    best, best_score = None, 0.0
    for name, phrase in PHRASES:
        hit = [w for w in phrase if w in near]
        if not hit:
            continue
        score = 2 * sum(map(weight, hit)) / (total + sum(map(weight, phrase)))
        if score > best_score:
            best, best_score = name, score
    if best_score >= threshold:
        return best
    for w in msg if use_keywords else ():
        for k, name in KEYWORDS.items():
            if same(w, k):
                return name
    return None


QUESTION_WORDS = [("why", {"why", "kyun"}), ("when", {"when", "kab"}), ("where", {"where", "kahan", "kidhar"}),
                  ("who", {"who", "kaun", "kisne", "whose", "kiska"}), ("howmany", {"kitna", "many", "much"}),
                  ("how", {"how", "kaise"}), ("what", {"what", "kya", "which", "kaunsa", "matlab"})]


WORD_LINES = {tokens(w)[0]: (i, lines) for i, (words, lines) in enumerate(WORDS) for w in words.split()}
VOCAB |= set(WORD_LINES)


@lru_cache(maxsize=2000)
def find_word(text):
    """User ne koi khaas shabd bola (gym, mummy, wifi...)? (number, lines) ya None."""
    words = [normalize(w).strip() for w in text.split()] + tokens(text, VOCAB)
    return next((WORD_LINES[w] for w in words if w in WORD_LINES and w not in FILLER), None)


YESNO_START = set("do does did can could will would is are should have has".split())


def question_type(text):
    first = tokens(text)
    if len(first) > 1 and first[0] == "do" and first[1] not in {"you", "i", "we", "they", "u"}:
        first = first[1:]  # "do din se ja raha hoon": do = 2
    if len(first) > 2 and (first[0] in YESNO_START or
                           first[0] == "kya" and first[1] not in {"hai", "kar", "hota", "matlab", "chal"}):
        return "yesno"
    words = set(tokens(text))
    return next((name for name, keys in QUESTION_WORDS if words & keys), "other")


NOT_TOPIC = (LIGHT | FILLER | GREET_WORDS | {w for _, ks in QUESTION_WORDS for w in ks}
             | set("""about know think explain karta banta milta hoga hogi liye matlab mean means bolo gives make get chahiye doge kho do de du dun lu lun le liya liye lo dena lena banaya banau banaye banana banate bane bana
             karke karu karna kare karte kaise karta sakta sakte sakti milega milegi milta milti mil aata aati aate aa aayega aayegi jaata
             jaati jaate jau jaun jaye jana hua hui hue hote hoti hoga hogi rahega chalaye chalate khelte seekhe hataye badhaye ghataye
             shuru possible door bada badi zyada jyada kam bahut sabse best better agar ho lagta lagti lagte lag gaye gayi gaya
             kisko kisi konsa kaunsi kaunse konsi mujhse tumse unka uska iska kahte kehte full form of spelling chhota lamba lambi
             acha achhe achhi khatam kholu khole chhode bhagaye jeete dikh dikha kitne aaya aayi aaye solid kuch le""".split()))


def find_topic(text):
    """Sawaal ka mukhya hissa, user ke hi shabdon mein."""
    words = re.findall(r"[^\W_]+(?:[\u0900-\u097F]+)*", text)
    if re.search(r"[\u0900-\u097F]", text):
        words = re.findall(r"[\w\u0900-\u0963]+", text)
    picked = []
    for w in words:
        t = (tokens(w) or [""])[0]
        if t and t not in NOT_TOPIC and len(t) > 1:
            picked.append(w)
        elif picked:
            break
    return " ".join(picked[:3])[:40]


# ---------- Maths (eval ke bina) ----------
MATH_RE = re.compile(r"(?<![\w.])\d{1,9}(?:\.\d{1,6})?(?:\s*[-+*/x×÷]\s*\d{1,9}(?:\.\d{1,6})?){1,8}(?![\w.]*\w)")
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def solve_math(text):
    text = re.sub(r"(?<=\d)\s+(plus|minus|into|times|divided by)\s+(?=\d)",
                  lambda m: {"plus": "+", "minus": "-", "into": "*", "times": "*"}.get(m[1].lower(), "/"), text, flags=re.I)
    found = MATH_RE.search(text)
    if not found:
        return None
    expr = found.group().strip()
    code = re.sub(r"\b0+(?=\d)", "", expr.replace("x", "*").replace("×", "*").replace("÷", "/"))

    def walk(node):
        if isinstance(node, ast.BinOp):
            return OPS[type(node.op)](walk(node.left), walk(node.right))
        return node.value
    try:
        value = walk(ast.parse(code, mode="eval").body)
    except ZeroDivisionError:
        return {"expr": expr, "result": "infinity, aur ek jala hua calculator"}
    except (SyntaxError, KeyError):
        return None
    return {"expr": expr, "result": f"{round(value, 4):,}".removesuffix(".0")}


NAME_RE = re.compile(r"(?:\bmy name is|\bmera naam|\bcall me|मेरा नाम)\s+([^\W\d_][\w\u0900-\u0963]{1,19})", re.I)


def find_name(text):
    if re.search(r"naam (galat|likh|batao?|bolo?|yaad|pata|kya|bhool|jaante|jante)\b", " ".join(normalize(text).split())):
        return None
    m = NAME_RE.search(text)
    if m and tokens(m[1])[0] not in LIGHT:
        return m[1][:1].upper() + m[1][1:]
    return None


# ---------- Jawaab banana ----------
ADVERB = set("aaj abhi kal ab phir kabhi roz subah shaam raat din itna itne bahut sab log koi kuch waise yeh woh wo ye "
             "sach asli india bharat please aur".split())


# Anjaan naam ke baad yeh ho to baat insaan ki hai
KOI_KYA = [("where", r"(kahan|kaha|kidhar) (gay[aie]|gayi|hai|h|hain)( hai)?"), ("food", r"(khana )?(khaya|khayi|kha liya)( kya| hai kya)?"),
           ("sleep", r"so (gay[aie]|gayi|raha hai|rahi hai)( kya| hai kya)?"), ("angry", r"(gussa|naraz) (hai|h|ho gaya|ho gayi)( kya)?"),
           ("how", r"(kais[aei]) (hai|h|hain)")]
NAAM = {"rohit", "virat", "sachin", "salman", "ranveer", "deepika", "alia", "kapil", "akshay"}


@lru_cache(maxsize=2000)
def find_person(text):
    """Baat kisi aur ki hai? (kaun, kya poochha, khaane) ya None."""
    words = normalize(text).split()
    who = [w for w in words if w in LOG]
    if len({LOG[w][0] for w in who}) > 1:  # "bhai papa kahan hai": bhai bas pukaar hai
        who = [w for w in who if w not in PUKAAR] or who
    kinds = {LOG[w][0] for w in who}
    if re.search(r"baap re|maa kasam", " ".join(words)):
        return None
    both = kinds == {"mummy", "papa"}
    if len(kinds) == 1 or both:
        w = who[0]
        i = words.index(w)
        j = i - 1 if i > 1 and re.fullmatch(r"ch?hot[aei]|bad[aei]|sag[aei]|pya+r[aei]|best|purana|nay[aei]", words[i - 1]) else i  # "mera chhota bhai"
        owned = j and _CANON.get(words[j - 1], words[j - 1]) in {"mera", "tera", "my", "your", "uska", "iska"}
        if w in PUKAAR and not owned and not (i + 1 < len(words) and words[i + 1] in {"ne", "ko", "ke", "ki", "ka", "se"}):
            return None
        kind, forms, shown = LOG[w]
        rest = [x for x in words if x not in LOG and _CANON.get(x, x) not in {"mera", "tera", "my", "your", "ji", "ne", "ko"}]
        plain = " ".join(rest)
        what = next((k for k, p in PATTERNS if re.search(p, plain)), None)
        what = what or KYA.get(find_intent(plain, use_keywords=False) if plain else None, "general")
        if what == "money" and not re.search(r"pais|udhaa?r|rupa|money|\\d", plain):
            what = "general"
        if what == "said" and not re.search(r"bol|said|kaha", " ".join(words)) and rest != ["kya", "hua"]:
            what = "general"
        whole = find_intent(text, use_keywords=False)
        if what == "general" and whole in {"friend", "single", "marry", "marry_me", "my_marriage"} or EXACT.get(" ".join(tokens(text))) == "creator":
            return None
        if both:
            return "dono", what, {**LOG["papa"][1], "p": "Mummy papa"}
        return kind, what, {**forms, "p": shown or w.capitalize()}
    if who:
        return None

    # Koi anjaan naam: "Rahul kya kar raha hai". Naam hatao to baaki poora sawaal hona chahiye.
    if len(words) < 3 or set(tokens(text)) & {"tum", "you", "tera", "your", "main", "mera"} or "ho" in words:
        return None
    for i, w in enumerate(words[:3]):
        t = _CANON.get(w, w)
        if len(w) < 3 or t in VOCAB and t not in WORD_LINES or t in ADVERB or t in FILLER or w.isdigit():
            continue
        ki = words[i + 1:i + 2] and words[i + 1] in {"ki", "ka"}  # "rahul ki umar"
        rest = " ".join(x for j, x in enumerate(words) if j != i and x not in {"ji", "ne"} and not (ki and j == i + 1))
        exact = EXACT.get(rest) or EXACT.get(" ".join(tokens(rest)))
        if re.search(r"\breh|\brah[aei]?t", rest):
            return None  # "sher kahan rehta hai"
        what = KYA.get(exact) or next((k for k, p in KOI_KYA if re.fullmatch(p, rest)), None)
        if what in ({"age", "job"} if ki else {"doing", "where", "how", "age", "food", "sleep", "angry", "job", "insult", "praise"}):
            if t in AREA_WORDS and what != "where" and AREA_WORDS[t] != "janwar" and t not in NAAM:
                return None  # "paris kaisa hai": Paris insaan nahi hai
            return "koi", what, {**KOI, "p": w.capitalize()}
        return None
    return None


AREA_WORDS = {}
for _name, (_words, _) in AREAS.items():
    for _w in _words:
        AREA_WORDS.setdefault(tokens(_w)[0], _name)


@lru_cache(maxsize=2000)
def find_area(text):
    """Sawaal kis vishay ka hai: science, khana, gaadi... ya None. Sabse zyada shabd jiske, woh."""
    hits = Counter()
    for w in tokens(text, VOCAB):
        if w in AREA_WORDS:
            hits[AREA_WORDS[w]] += 1
        elif len(w) >= 5 and w not in VOCAB:
            hits.update(AREA_WORDS[k] for k in AREA_WORDS if len(k) >= 5 and k[:2] == w[:2]
                        and SequenceMatcher(None, w, k).ratio() >= 0.9)
    # "zindagi", "log", "time" har jagah aate hain, isliye pakka vishay pehle
    if len(hits) > 1:
        hits.pop("gehri_baat", None)
    return max(hits, key=hits.get) if hits else None


SHAPES = [
    ("sabse", r"\bsabse\b|\bbest\b|\bbiggest|\bfastest|\brichest|\blongest|number (1|one)\b"),
    ("matlab", r"matlab|meaning|full form|spelling|kya kehte|kise kehte|definition|translate"),
    ("agar", r"^(agar|what if|maan lo|if)\b|\bagar\b|\b(jau|jaun|jaye|gaya|gayi) to$"),
    ("khoya", r"\bkho (ga|di|du)|nahi mil raha|nahi mil rahi|nahi mil rahe|gum ho|chori ho|\blost\b|bhool ga"),
    ("kharab", r"kharab|toot ga|tut ga|phat ga|fat ga|nahi (chal|ho) rah|kaam nahi kar|hang|puncture|slow (hai|ho)|atak|not working|broken|awaaz kar|jal ga|leak"),
    ("chahiye", r"\bchahiye|\bchaiye|\bchahie|\bi want|\bi need|lena hai|kharidna"),
    ("karun", r"^main \w+ kya$|\b(?!kitn|jitn|itn|apn|paan)\w+n[aei] hai$|\b\w+(un|oon|u|au|aau) kya$|\bkya \w+(un|oon|au|aun)( aaj| main)?$|\bkar(u|un|oon) (ya|kya)|should i|can i|\b(le|kar|chale|kha|so) (lu|lun|loon|jau|jaun)\b"),
    ("kaisa", r"\bkais[ai] (hai|h|hain|lagt\w*|actor|movie|\w+ hai)$|pasand hai|do you like|kaisa rahega|how is"),
    ("karke_do", r"(likh|bana|kar|bata|dhoondh|la|laa) (do|de|dena|ke do|ke de)$|\b(password|id|link) (do|de)$"),
    ("main", r"^(main|mai|mein|me|maine|mene|hum|i|i am|im)\b.*\b(hoon|hu|hun|raha|rahi|liya|kiya|gaya|gayi|hai|\w+ing)$|gaya hai mera"),
]


def find_choice(text):
    """"chai ya coffee" -> ("chai", "coffee")"""
    m = re.search(r"(.+?)\s+(?:ya|or|vs|versus|या)\s+(.+)", re.sub(r"[?!.,]", " ", text), re.I)
    if not m:
        return None
    skip = NOT_TOPIC | {"better", "acha", "best", "badhiya", "sahi", "banu", "lu", "du", "lun", "nahi", "chahiye", "jaun", "jau", "kaunsi", "zyada"}
    a = [w for w in m[1].split() if (tokens(w) or [""])[0] not in skip]
    b = [w for w in m[2].split() if (tokens(w) or [""])[0] not in skip]
    if a and re.search(r"\b(tu|tum|aap|you)\b", m[2]) or b and re.search(r"\b(tu|tum|aap|you)\b", m[1]):
        return ("tu", " ".join(a[-2:] or b[:2]))
    return (" ".join(a[-2:]), " ".join(b[:2])) if a and b else None


def find_shape(text):
    plain = " ".join(normalize(text).split())
    return next((k for k, p in SHAPES if re.search(p, plain)), None)


def find_baat(text, area=None):
    """Sawaal kis baat ka hai (khaana, keemat, kisne banaya)? (naam, lines) ya None."""
    msg = tokens(text, VOCAB)
    for i, (groups, lines) in enumerate(KHAAS):
        if all(any(same(tokens(w)[0], m) for w in g for m in msg) for g in groups):
            return f"khaas{i}", lines
    plain = " ".join(normalize(text).split())
    # "license kaise banega" mein kitchen wali line nahi chalegi
    return next(((k, lines) for k, p, lines in BAAT if re.search(p, plain)
                 and (k != "kaise_banta" or area == "khana_banana")), None)


STRONG = {"chuno", "khoya", "kharab", "sabse", "matlab", "chahiye", "karke_do", "karun", "mujhse_behtar", "agar"}  # inka apna jawaab hi sahi baithta hai


# ---------- Galat spelling: jo shabd kahin nahi hai, uska sabse paas wala asli shabd ----------
ASLI = Counter(w for ps in SAWAAL.values() for p in ps for w in normalize(p).split())
# haalat.py ke shabd sahi likhe hain, unhe mat badlo ("cancel" -> "cancer")
SAHI = {k.lstrip("=") for groups, _ in HAALAT for g in groups for k in g}
ASLI.update(set(AREA_WORDS) | set(LOG) | set(WORD_LINES) | VOCAB | {"suicide", "khudkushi", "hospital", "accident", "jeena", "marna", "maan", "mana"} | SHABD | seedhe.SHABD | domain.SHABD)


def ek_galti(w):
    """Ek akshar gayab / zyada / badla / ulta: saare mumkin shabd."""
    abc = "abcdefghijklmnopqrstuvwxyz"
    parts = [(w[:i], w[i:]) for i in range(len(w) + 1)]
    return ({a + b[1:] for a, b in parts if b} | {a + b[1] + b[0] + b[2:] for a, b in parts if len(b) > 1}
            | {a + c + b for a, b in parts for c in abc} | {a + c + b[1:] for a, b in parts if a and b for c in abc})


def samajh_aaya(text):
    area = find_area(text)
    return bool(find_farmaish(" ".join(normalize(text).split())) or find_person(text) or find_intent(text) or area or find_choice(text) or find_shape(text) or find_baat(text, area)
                or find_word(text) or find_dhang(" ".join(normalize(text).split())) or solve_math(text) or find_name(text))


@lru_cache(maxsize=2000)
def sudhar(text):
    """Spelling theek karke wapas do, par sirf tab jab usse baat sach mein samajh aaye."""
    words = normalize(text).split()
    if len(words) > 15:
        return text
    naye = [w if w in ASLI or w in SAHI or w in _CANON or len(w) < 3 or not w.isalpha() else
            max((x for x in ek_galti(w) if x in ASLI and len(x) > 1), key=lambda x: (ASLI[x], x), default=w) for w in words]
    if naye == words:
        return text
    new = " ".join(naye)
    if any(re.search(p, new) for p, _ in CARE + GAMBHEER + DUKH):
        return new
    if new in EXACT or " ".join(tokens(new)) in EXACT and " ".join(tokens(text)) not in EXACT or not samajh_aaya(text) and samajh_aaya(new):
        return new
    return text


TUM = {"tum", "tu", "tera", "you", "your", "aap"}
BOT_KI_BAAT = {"ignore", "treat", "age", "language", "going", "mera_birthday", "day_how", "rich", "meet"}  # yeh sawaal bot se hain, situation nahi
BAAT_CHANCE = 0.6  # anjaan baat ho to itni baar user ki baat dohra ke mazaak
SCENE_OK = {None, "yes", "no", "ack", "laugh", "please_tell", "what_only", "why_only", "aage", "pata_nahi"}
# Scene ke beech "kaun?" / "kya hua" naya sawaal nahi, usi scene ka jawaab hai
SCENE_ME = re.compile(r"(kaun|kya|kyun?|phir|kiska|kiski|kis|kab|kahan|kitn[aei]|kaise|kisne|kaunsa|bolo?|bata|batao|sunao?)( (hai|hua|tha|thi|sa|kya|bol|bolo|batao|bata|phir)){0,2}|kaun \w+")


def find_andaaz(text):
    """Likhne ka andaaz: (naam, jawaab ki jagah ya pehle?) ya None."""
    t = text.strip()
    letters = [c for c in t if c.isalpha()]
    if not letters and not any(c.isdigit() for c in t):
        return ("sawaal" if "?" in t else "emoji", True) if t.count("?") > 2 or any(ord(c) > 0x2000 for c in t) else None
    if re.search(r"bachao|help|madad|emergency|urgent", t.lower()):
        return None
    if re.fullmatch(r"[a-z]{5,}", t.lower()) and not find_intent(t) and (
            re.search(r"[bcdfghjklmnpqrstvwxyz]{5}|asdf|qwer|zxcv", t.lower())):
        return "mash", True
    if len(letters) >= 6 and all(c.isupper() for c in letters) and " " in t:
        return "caps", False
    if t.count("?") > 2:
        return "sawaal", False
    if re.search(r"([a-z])\1{3,}", t.lower()) and not re.search(r"(ha){2}|h{4}|x{4}|w{3}", t.lower()):
        return "khinch", False
    return None


PUKAAR_RE = re.compile(r"^(?:(?:btw|by the way|ek baat bata(?:o)?|sun|suno|arre|are|abe|oye|acha|accha|achha)(?: na| yaar| bhai)? |(?:bhai|yaar) (?=(?:mer[aie]|ter[aie]|tu|tum|tumhar[aie]|tumhe|tujhe|main|mai|mujhe|sun|btw|ek|kya)\b))+")

PEECHE_RE = re.compile(r"(?<=\w)(?: (?:yaar|yar|bhai|bro|please|plz|pls|na|jaldi bata(?:o)?|jaldi bolo?))+$")



def dohra(text):
    """User ki baat uske hi shabdon mein, lambi ho to kaat ke."""
    w = re.sub(r"[{}<>'\"]", "", text).split()
    chhota = " ".join(w[:7])[:48].strip(" .,!?")
    return chhota + ("..." if len(chhota) < len(" ".join(w).strip(" .,!?")) else "")


def seedha(plain):
    """Aage ki pukaar hatao: "btw bhai mera phone kho gaya" -> "mera phone kho gaya"."""
    bacha = PEECHE_RE.sub("", PUKAAR_RE.sub("", plain))
    return bacha if len(bacha.split()) >= 2 and plain not in EXACT and not (plain.startswith("bhai kya") and "kar" in plain) else plain


for (_k, _w), _v in [*GHAR.items(), *ulta.GHAR.items()]:
    LINES[_k].setdefault(_w, []).extend(_v)
CHIDH_CHANCE = 0.55   # sawaal ki khaas chidh, joke ki jagah (baaki baar usi baat ka joke)
ULTA_CHANCE = 0.6     # baat ulta poochhne wale par: "jo pehle message karega woh gadha"
KHEL_GAP = 5         # do shart ke beech kam se kam itne message
KHEL_CHANCE = 0.25     # usme se kitni baar shart/game wali
AAM_CHANCE = 0.35     # "Tera naukar hoon kya?" jaisi aam chidh
BATAYA_CHANCE = 0.12  # kuch bataya ho tab
# "hasi se mar jaunga" mazaak hai, "naukri nahi mil rahi mar jaunga" shayad nahi
MAR_JAUNGA = re.compile(r"\bmar (jaung[ai]|jaun|jau|jana hai|jaana hai)\b")
MUHAVRA = re.compile(r"\b(hasi|hansi|has|hans|hass?te|bhoo?kh?|garmi|thand|sardi|bore|sharam|pyaas|pyaar|pyar|neend|khushi|pyaa?s|bin|bina|chai|samosa|momos|biryani)\b")


class Session:
    """Ek user ki yaad: kya bol chuke hain, kya kitni baar poochha gaya."""

    def __init__(self, yaad=None):
        self.paheli, self.khel = None, False  # farmaish.py ki paheli
        self.palat, self.agli_shart = None, 0
        self.yaad = yaad if yaad is not None else Yaad()  # bol chuki lines, chat badalne par bhi
        self.seen = set()     # isi chat ke poore jawaab
        self.asked = Counter()
        self.punch = None     # chal rahe scene ki agli line
        self.kaksha = False
        self.bulaya = False   # bot ne abhi "aa jao" bola tha
        self.adhoora, self.poochha = False, False  # adhoora joke; bot ne abhi sawaal poochha tha (kis baat par)
        self.name = None
        self.count = 0
        self.chup = 0         # is number ke message tak extra mazaak band
        self.pending = []     # (kis message ke baad, lines): purani baat jo uchhaalni hai
        self.rs = 500
        self.abhi = []        # is jawaab ke liye chuni lines
        self.raasta = None    # pichhla jawaab kis vishay se aaya (hazaar_test.py ke liye)

    def fresh(self, items):
        """Ek jo is user ko kabhi nahi bola, ya None. Item line hai ya (line, punch)."""
        left = [i for i in items if (i if isinstance(i, str) else i[0]) not in self.yaad]
        if not left:
            return None
        item = random.choice(left)
        line = item if isinstance(item, str) else item[0]
        self.yaad.add(line)
        self.abhi.append(line)
        return item

    def reply(self, text):
        self.count += 1
        plain = " ".join(normalize(text[:500]).split())
        adhoora = self.adhoora and self.punch  # joke ya kahani beech mein hai
        self.abhi = []
        out = self.chidh(text, self.answer(text))
        if adhoora and self.raasta not in {"scene", "madad"} and not self.sad(text) and "\n\n" not in out:
            # user ne baat badal di: pehle joke poora karo, phir uska jawaab
            for line in adhoora:
                self.yaad.add(line)
            out = "Ruk, pehle woh baat poori: " + " ".join(adhoora) + "\n\n" + out
        self.poochha = out.rstrip().endswith("?") and (self.raasta or "")
        self.bulaya = self.raasta == "doing" and bool(re.search(r"\baa jao\b", out.lower()))
        if out in [m for _, m in CARE + GAMBHEER + DUKH]:
            self.chup, self.pending = float("inf"), []  # ab is chat mein bin maanga mazaak nahi
            return out
        if self.sad(text):
            self.chup, self.pending = max(self.chup, self.count + 6), []
            return out
        due = [p for p in self.pending if p[0] <= self.count]
        if self.chup != float("inf"):
            for pattern, lines in YAAD_DILA:
                if re.search(pattern, plain) and lines not in [x for _, x in self.pending]:
                    self.pending.append((self.count + random.randint(3, 8), lines))
        # ek baar mein do se zyada message nahi, aur bye ke baad kuch nahi
        if self.count < self.chup or "\n\n" in out or find_intent(text) == "bye":
            return out

        milestone = MILESTONES.get(self.count)
        extra = None
        if self.punch:
            pass  # scene chal raha hai, beech mein kuch aur nahi
        elif EXTRA_CHANCE and milestone and milestone not in self.yaad:
            self.yaad.add(milestone)
            extra = milestone
        elif self.count > 4 and random.random() < EXTRA_CHANCE:
            extra = self.extra(due)
        if extra:
            self.chup = self.count + EXTRA_GAP
            return out + "\n\n" + extra
        return out

    def chidh(self, text, out):
        """Chidha hua mood. Ek hi punch: ya chidh, ya asli joke. Dono kabhi nahi."""
        r = self.raasta or ""
        plain = " ".join(normalize(sudhar(text[:500])).split())
        if "\n\n" in out or self.punch or NARAM.search(plain) or self.sad(text) or not plain:
            return out
        if r == "palat" or r.startswith(("seedha:", "domain:")) or r.rstrip("-").endswith(":khoya"):
            return out
        line = self.ulta(text, plain, r)
        if line:
            return line
        if r in CHHODO:
            return out
        if r == "math":  # hisaab sahi, bas ek taane ke saath
            sums = solve_math(text) if random.random() < CHIDH_CHANCE else None
            line = sums and "result" in sums and self.fresh(CHIDH_KHAAS["math"] + ulta.KHAAS["math"])
            return self.badlo(f"{line} {sums['result']}.", line) if line else out
        aapse = r.startswith("haalat:") and AAPSE[int(r[7:])]
        # isi baat ke liye likha joke hai ("wifi ka password", "phone gir gaya"): aam chidh usse behtar nahi
        if aapse or r in {"joke", "story", "song"} or r.startswith(("haalat:", "dhang", "?baat:khaas")) or find_choice(text):
            return out
        hukum = HUKUM_RE.search(plain) and len(plain.split()) > 1
        kism = question_type(text)
        poocha = ("?" in text or kism != "other" or SAWAAL_RE.search(plain) or r in CHIDH_KHAAS
                  or set(tokens(text)) & TUM and re.search(r"\b(hai|h|ho|hain)$", plain))
        if not poocha and not hukum:
            pools = [BATAYA] if len(plain.split()) > 2 and random.random() < BATAYA_CHANCE else []
        elif r in CHIDH_KHAAS:
            pools = [CHIDH_KHAAS[r]] if random.random() < CHIDH_CHANCE else []
        elif r.startswith("log:"):
            pools = [HUKUM] if hukum and random.random() < CHIDH_CHANCE * 0.25 else []  # ghar walon ke apne jokes behtar
        else:
            vishay = next((v for p, v in CHIDH_VISHAY if p.search(plain)), [])
            pools = [vishay] if vishay and random.random() < CHIDH_CHANCE * 1.4 else []
            if not vishay and CHIDH_CHANCE and random.random() < AAM_CHANCE * (0.3 if r in ulta.KHAAS else 1):
                pools = [HUKUM if hukum else KISM.get(kism) or AAM, AAM]
        for pool in pools:
            line = self.fresh(pool)
            if line:
                return self.badlo(line, line)
        return out

    def ulta(self, text, plain, r):
        """Baat ghuma ke poochhne wale par. None matlab is baar nahi."""
        khaas = ulta.KHAAS.get(r)
        if r == "math" or random.random() >= ULTA_CHANCE or (r in CHHODO and not khaas) or r.startswith(("log:", "haalat:")) or find_choice(text):
            return None
        apna = r.startswith(("dhang", "?baat:khaas"))  # iska apna joke hai: kabhi kabhi hi, aur sirf vishay wali shart
        if apna and random.random() < 0.6:
            return None
        hukum = HUKUM_RE.search(plain) and len(plain.split()) > 1
        kism = question_type(text)
        poocha = "?" in text or kism != "other" or SAWAAL_RE.search(plain)
        if khaas:
            pools, kaam = [khaas], ulta.KAAM.get(r, [])
        elif poocha or hukum:
            n = next((i for i, (p, _) in enumerate(CHIDH_VISHAY) if p.search(plain)), None)
            aam = [ulta.HUKUM if hukum else ulta.KISM.get(kism) or ulta.AAM, ulta.AAM]
            pools = [] if apna else aam if n is None else [ulta.VISHAY[n]]
            kaam = ulta.KAAM["hukum" if hukum else "sawaal"] if n is None else ulta.KAAM_VISHAY[n]
        elif len(plain.split()) > 2 and not apna and random.random() < BATAYA_CHANCE:
            pools, kaam = [ulta.BATAYA], []
        else:
            return None
        if kaam and self.count >= self.agli_shart and (not pools or random.random() < KHEL_CHANCE):
            bani = ulta.khel(kaam, self.yaad)
            if bani:
                self.agli_shart = self.count + KHEL_GAP
                line, nishaan = bani
                for x in nishaan + [line]:
                    self.yaad.add(x)
                return self.badlo(line, line)
        for pool in pools:
            line = self.fresh(pool)
            if line:
                return self.badlo(line, line)
        return None

    def badlo(self, out, line):
        """Joke ki jagah chidh gayi: joke wapas pool mein, agli baar kaam aayega."""
        for x in self.abhi:
            if x != line:
                self.yaad.forget(x)
        return out

    @staticmethod
    def sad(text):
        return find_intent(text) in {"sad", "unwell"} or any(KEYWORDS.get(w) in {"sad", "unwell"} for w in tokens(text, VOCAB))

    def extra(self, due):
        """Purani baat ka taana, warna udhaar ka takaaza."""
        for item in due:
            self.pending.remove(item)
            line = self.fresh(item[1])
            if line:
                return line
        line = self.count > 7 and random.random() < 0.6 and self.fresh(UDHAAR)
        if line:
            self.rs += random.randint(3, 19) * 10
            return line.replace("{rs}", str(self.rs))
        return None

    def start(self, scenes):
        """Scene ki pehli line, ya None. Baaki lines agle message par."""
        scene = self.fresh(scenes)
        if not scene:
            return None
        self.punch, self.adhoora = list(scene[1:]), False
        self.kaksha = scene in CLASS  # class mein "maths" naya sawaal nahi, jawaab hai
        return scene[0]

    def answer(self, text):
        text = text.strip()[:500]
        plain = " ".join(normalize(text).split())
        text = text if find_andaaz(text) in {("mash", True), ("emoji", True)} else sudhar(text)
        theek = " ".join(normalize(text).split())
        for pattern, message in CARE + GAMBHEER:
            if re.search(pattern, plain) or re.search(pattern, theek):
                self.punch, self.raasta = None, "madad"
                return message

        if MAR_JAUNGA.search(plain) and not MUHAVRA.search(plain):
            self.punch, self.raasta = None, "madad"
            return next(m for p, m in CARE + GAMBHEER if re.search(p, "main marna chahta hoon"))

        plain = theek
        person = find_person(text)
        if any(w in LOG for w in plain.split()):
            akhir = PEECHE_RE.sub("", plain)  # "dada nahi rahe yaar"
            for pattern, message in DUKH:
                if re.search(pattern, plain) or re.search(pattern, akhir):
                    self.punch, self.raasta = None, "madad"
                    return message

        chhota = seedha(plain)
        if chhota != plain:
            text = plain = chhota
            person = find_person(text)

        if "sad" in {EXACT.get(plain), EXACT.get(" ".join(tokens(text)))}:
            person = None  # "mera koi dost nahi hai": dost ka joke nahi

        punch, self.punch = self.punch, None
        # paheli chal rahi hai: yeh message uska jawaab hai
        paheli, self.paheli = self.paheli, None
        if paheli and len(plain.split()) < 8 and not self.sad(text) and not find_farmaish(plain) and not PAHELI_RE.fullmatch(plain):
            self.raasta, self.khel = "palat", True
            return random.choice(MAAN_GAYA if HAAR.fullmatch(plain) else GALAT) + " " + PAHELIYAN[paheli]
        khel, self.khel = self.khel, False
        if PAHELI_RE.fullmatch(plain) or khel and AUR_EK.fullmatch(plain) and "joke" not in plain:
            self.paheli = self.fresh(list(PAHELIYAN))
            if self.paheli:
                self.raasta = "palat"
                return self.paheli
        # user ne naya sawaal poochh liya to uska jawaab do, purana punch chhodo
        naya = punch and (len(plain.split()) > 2 and (HUKUM_RE.search(plain) or find_area(text)) and not self.kaksha and not SCENE_ME.fullmatch(plain) or find_dhang(plain) or (find_haalat(plain) and not KRIYA[find_haalat(plain)[0]]))
        if punch and not person and not naya and (SCENE_ME.fullmatch(plain) or (find_intent(text) in SCENE_OK or self.kaksha and find_intent(text) in {"study", "language"} and len(plain.split()) < 4) and question_type(text) == "other") and not self.sad(text) and not solve_math(text) and not find_name(text):
            self.yaad.add(punch[0])
            self.punch = punch[1:] or None
            self.raasta = "scene"
            return punch[0]

        line = self.bulaya and self.fresh(natural.bulava(plain) or [])
        if line:
            self.raasta = "palat"
            return line

        # abhi bot ne kuch poochha tha: "Bartan bhi rakhe?" -> "haan"
        line = self.poochha and self.poochha not in {"madad", "scene"} and not self.chup > self.count and self.fresh(natural.haan_nahi(plain) or [])
        if line:
            self.raasta = "palat"
            return line
        palat = find_farmaish(plain) or find_palat(plain)
        if AUR_EK.fullmatch(plain):
            if self.palat and "joke" not in plain:
                palat = self.palat
            elif self.count > 1:
                text = plain = "joke sunao"
        self.palat = palat  # agle "aur ek" ke liye
        line = palat and self.fresh(palat)
        if line:
            self.raasta = "palat"
            return line

        kshetra = self.kshetra(text, plain, person)
        # dono jagah joke hai to baari baari: ek hi 4 line na ghoomein
        for kaam in (kshetra, None) if random.random() < 0.5 else (None, kshetra):
            line = self.domain(kaam) if kaam else self.seedha(text, plain, person)
            if line:
                return line

        line = re.search(PADHAO, plain) and self.start(CLASS)
        if line:
            self.raasta = "study"
            return line

        andaaz = self.count >= self.chup and find_andaaz(text)
        line = andaaz and self.fresh(ANDAAZ[andaaz[0]])
        if line:
            if andaaz[1]:
                self.raasta = "andaaz"
                return line
            if random.random() < 0.3:
                self.raasta = "andaaz"
                return line
            self.yaad.forget(line)
        return self.jawaab(text, plain, person)

    def kshetra(self, text, plain, person):
        """Politics, kanoon, business, vigyaan... (domain.py) ka sawaal hai to (domain, lines, n), warna None."""
        found = find_domain(plain)
        if not found or self.sad(text) or NARAM.search(plain) and not (found[0] == "career" and found[2] > 1) or re.search(PADHAO, plain) or solve_math(text) or find_name(text):
            return None
        if person and person[0] != "koi" and found[2] < 2 or bool(set(tokens(text)) & TUM) and find_dhang(plain):
            return None  # "papa news dekh rahe hain": papa ka joke; "tumhe cricket pasand hai": bot ki pasand
        haal = find_haalat(plain)
        if haal and not KRIYA[haal[0]] and any(l not in self.yaad for l in haal[1]) and (question_type(text) == "other" and len(HAALAT[haal[0]][0]) > 1 or random.random() < 0.4):
            return None  # poori situation par likha joke zyada sahi, jab tak woh khatam na ho
        return found

    def domain(self, found):
        khaas, sahi, sab = found[1]
        line = random.random() < 0.6 and self.fresh(khaas) or self.fresh(sahi) or self.fresh(sab)
        if line:
            self.raasta = "domain:" + found[0]
        return line

    def seedha(self, text, plain, person):
        """Roz ka seedha sawaal ("exam kab hai"): usi par likha ulta jawaab, ya None."""
        found = find_seedha(plain)
        if not found or self.sad(text) or re.search(PADHAO, plain) or solve_math(text) or find_name(text):
            return None
        if NARAM.search(plain) and found[0] not in NARMI:
            return None
        haal = find_haalat(plain)
        # dono jagah joke hai: kabhi yeh, kabhi woh. "@!" wala sawaal hamesha yahin.
        if haal and not KRIYA[haal[0]] and found[0] not in ZAROORI and random.random() < 0.5 or person and found[0] not in ZAROORI and not re.search(r"\b(bol|bolo|bolna|bana|banayeg[ai]|banaya|ban|bata do|keh do)\b", plain):
            return None  # poori situation ka joke, ya ghar wale ka: woh zyada sahi
        line = self.fresh(found[1])
        if line:
            self.raasta = f"seedha:{found[0]}"
        return line

    def haalat(self, text, plain, person):
        """Usi situation ke liye likha joke ("phone paani mein gir gaya"), ya None."""
        found = find_haalat(plain)
        if not found or bool(set(tokens(text)) & TUM) and not AAPSE[found[0]] or EXACT.get(plain) in BOT_KI_BAAT:
            return None
        akela = len(HAALAT[found[0]][0]) == 1  # sirf ek shabd mila: tab insaan ya "kab/kahan" zyada zaroori
        if akela and (person or question_type(text) in {"when", "where", "who", "howmany"}) or person and "birthday" in plain:
            return None
        if KRIYA[found[0]] and (person or question_type(text) != "other" or find_intent(text) or find_choice(text) or find_area(text) in SIRF_AREA
                                or find_shape(text) in STRONG - {"kharab"} and not re.search(r"n[aei] hai$", plain)):
            return None
        line = self.fresh(found[1])
        if line:
            self.raasta = f"haalat:{found[0]}"
        return line

    def dhang(self, text, plain):
        """Sawaal ka dhang ("tumhe X pasand hai", "best X kaunsa"), ya None."""
        if plain in EXACT or " ".join(tokens(text)) in EXACT or find_area(text) in SIRF_AREA:
            return None
        found = find_dhang(plain)
        if not found or find_intent(text, use_keywords=False, threshold=0.7 if found[0] in {"phool_do", "karoge", "kab_karoge", "roye"} else 0.92):
            return None
        name, lines, cheez = found
        line = self.fresh(lines)
        if not line:
            return None
        self.raasta = "dhang:" + name
        out = line.replace("{t}", cheez)
        return out[:1].upper() + out[1:]

    def jawaab(self, text, plain, person):

        fixed = {}
        name, sums = find_name(text), solve_math(text)
        mila = find_haalat(plain)
        # poori situation ka joke sabse pehle, par "~" wala aam joke sawaal ke dhang ke baad
        khaas = mila and not KRIYA[mila[0]]
        haal = None if name or sums else (khaas and self.haalat(text, plain, person)) or (not person and self.dhang(text, plain)) or self.haalat(text, plain, person)
        if haal:
            return haal
        if person:
            kind, what, fixed = person
            key = f"log:{kind}:{what}"
        elif name:
            key, fixed = "user_name", {"name": name}
            self.name = name
        elif sums:
            key, fixed = "math", sums
        else:
            # pakka match > khaas shabd > dheela match
            key = find_intent(text, use_keywords=False, threshold=0.8)
            if key == "are_you_bot" and re.search(r"\bkya (hai|h|hota hai|hoti hai)$", plain):
                key = None  # "ai kya hai" bot ke baare mein nahi hai
            if key in {"bye", "family"} and find_shape(text) == "main" and plain not in EXACT:
                key = None  # "main nahane ja raha hoon" alvida nahi hai
            if key in {"creator", "doing", "where_live", "how_are_you", "name", "age", "going"} and plain not in EXACT and find_area(text) and not set(tokens(text)) & TUM:
                key = None  # "computer kisne banaya" computer ke baare mein hai, bot ke nahi
            if key == "creator" and re.search(r"kaam kart[ai] (hai|h)$", plain):
                key = None  # "guitar kaise kaam karta hai"
            if key == "how_are_you" and re.search(r"chal rah[aie]", plain) and not re.search(r"\b(kais[aei]|kya|sab|kuch)\b", plain):
                key = None  # "training chal rahi hai" haal chaal nahi hai
            if key == "naya_liya" and find_shape(text) == "karun":
                key = None  # "naya phone kharid lu kya": abhi liya nahi hai
            if not key:
                key = next((KEYWORDS[w] for w in tokens(text, VOCAB) if KEYWORDS.get(w) in {"sad", "unwell"}), None)
            choice = None if key else find_choice(text)
            area = None if key or choice else find_area(text)
            shape = None if key else "chuno" if choice else find_shape(text)
            if choice and choice[0] == "tu":
                shape = "mujhse_behtar"
            if area in SIRF_AREA:
                shape = None
            # "kab / kahan / kaun / kitna" ka jawaab usi par hona chahiye, isliye tab khaas shabd wali line nahi
            asks = question_type(text) in {"when", "where", "who", "howmany"}
            baat = None if key or area in SIRF_AREA or shape in STRONG else find_baat(text, area)
            # "guitar kahan milega": baat cheez ki hai, bot ki nahi
            cheez = baat and find_topic(text) and not set(tokens(text)) & TUM and not re.search(r"\b(ho|hoon)\b", plain)
            if not key and not baat and (shape not in STRONG or re.search(r"na hai$", plain)) and not asks and (not area or question_type(text) == "other"):
                word = find_word(text)
                line = word and self.fresh(word[1])
                if line:
                    self.raasta = "shabd"
                    return line
            if not key and not choice and not area and not (baat and (baat[0].startswith(("khaas", "kaise_kaam")) or cheez)):
                key = find_intent(text, use_keywords=shape not in STRONG and not asks) if shape != "agar" else None
                if key in {"bye", "family"} and shape == "main":
                    key = None  # "main ghar pe hoon" khaandaan ka sawaal nahi
        if person:
            own, common = LINES.get(kind, {}).get(what, []), LINES["sab"][what]
            # us insaan ki khaas lines kaafi hain to wahi, warna sab wali bhi
            data = {"pehla": own if len(own) >= 3 else own + common, "aur": common, "phir": INTENTS["job"]["phir"], "dobara": DOBARA}
            topic_key = key
            if what == "general" and len(plain.split()) > 3 and question_type(text) == "other" and random.random() < BAAT_CHANCE:
                data = {**data, "pehla": LOG_BAAT, "aur": data["pehla"]}
                fixed = {**fixed, "baat": dohra(text)}
        elif key:
            data, topic_key = INTENTS[key], key
        else:
            kind, topic = question_type(text), find_topic(text)
            data, topic_key = FALLBACK[kind], "?" + plain
            key = f"?{area}:{shape or kind}"
            if choice:
                a, b = random.sample(choice, 2)
                fixed = {"a": a.capitalize(), "b": b}
                topic = choice[1] if choice[0] == "tu" else topic
            lines = DHAANCHA.get(shape, [])
            if shape in STRONG:
                pass
            elif baat and area not in SIRF_AREA:
                # taalna hai, par usi baat se jod ke
                key, lines = f"?baat:{baat[0]}:{area}", baat[1]
                if area and baat[0] in {"kya_hai", "kaise_kare"}:
                    lines = lines + AREAS[area][1]
            elif area and (not asks or area in SIRF_AREA):
                lines = lines + AREAS[area][1]
            elif not shape or asks:
                lines = data["pehla"] + (AREAS[area][1][:4] if area else [])
            # kisi ne kuch bataya, poochha nahi: vishay ka dheela joke nahi, uski baat par chhedo
            if kind == "other" and not baat and shape in {None, "main"} and area not in SIRF_AREA and len(plain.split()) > 2:
                lines = SUNO
            # bot ne abhi kuch poochha tha: "Itna pyar kahan se laata hai?" -> "dil se"
            suna = not natural.TU_SE.search(plain) and self.poochha is not False and kind == "other" and not baat and not area and shape in {None, "main"} and len(plain.split()) <= 4
            if suna:
                lines = PYAAR_SUNA if self.poochha in {"love", "love_me", "marry_me"} else JAWAAB_SUNA
            data = {**data, "pehla": lines}
            if not baat and shape in {None, "main"} and area not in SIRF_AREA and (lines is SUNO and (not area or random.random() < 0.7) or not area and (kind == "other" and not suna or natural.TU_SE.search(plain) and kind in {"other", "yesno"})):
                data = {**data, "pehla": natural.chuno(plain, shape), "aur": natural.AAM + SUNO}
            elif baat and baat[0] == "kyun" and not set(tokens(text)) & TUM and random.random() < BAAT_CHANCE:
                data = {**data, "pehla": KYUN_BAAT, "aur": lines}
            fixed = {**fixed, "baat": dohra(text)}
            if topic:
                fixed = {**fixed, "topic": topic}
            else:
                key += "-"
                data = {**data, "pehla": [t for t in data["pehla"] if "{topic}" not in t]}

        self.raasta = key
        if len(self.asked) > 5000:
            self.asked.clear()
        self.asked[topic_key] += 1
        times = self.asked[topic_key]
        # joke/story mein "dobara" nahi hai: wahan bas naya maal do. Anjaan sawaal par AGAIN.
        again = data.get("dobara") or (AGAIN if topic_key.startswith("?") else None)

        scold = again and (times == 2 or times > 2 and random.random() < AGAIN_CHANCE)
        if not scold:
            scenes = SCENES.get(key) or SCENE_LOG.get(key) or (SCENE_SAB if key.startswith("?") and area not in SIRF_AREA else [])
            line = random.random() < SCENE_CHANCE * (0.4 if scenes is SCENE_SAB else 1) and self.start(scenes)
            if line:
                self.adhoora = key in {"joke", "story"}
                return line

        pool = data["pehla"]
        line = None
        if scold:
            # doosri baar pehli "phir wahi?" line, uske baad koi bhi nayi
            line = times == 2 and self.fresh(again[:1]) or self.fresh(again)
        line = line or self.fresh(pool) or self.fresh(data.get("aur", []))
        if not line and times > 1 and not fixed.keys() & {"result", "name"}:
            line = self.fresh(again or []) or self.fresh(BAS_KAR) or self.fresh(AGAIN)
        if not line and times > 20 and not fixed.keys() & {"result", "name"}:
            line = self.fresh(natural.AAM + natural.CHHOTA)  # ek hi baat bees baar: ab bas reaction
        if not line:  # is baat par sab bol chuke: jo sabse pehle boli thi woh
            line = self.yaad.oldest(pool)
            self.yaad.add(line)

        for attempt in range(300):
            out = line
            if not person and random.random() < ADDRESS_CHANCE and out[0] != "{" and out.split()[0].strip(",.?!:") not in NO_ADDRESS:
                who = self.name if self.name and random.random() < 0.5 else random.choice(ADDRESS)
                out = f"{who}, {out if out[1:2] in ' ' or out[1:2].isupper() else out[0].lower() + out[1:]}"
            if attempt:  # isi chat mein bol chuke: peeche kuch aur jod ke
                out += " " + random.choice(data["phir"])
            for k, v in fixed.items():
                out = out.replace("{" + k + "}", v)
            if out not in self.seen:
                break
            line = random.choice(pool)
        if len(self.seen) > 50_000:
            self.seen.clear()
        self.seen.add(out)
        return re.sub(r"(?<!\.)([.?!] )([a-z])", lambda m: m[1] + m[2].upper(), out[:1].upper() + out[1:])


# In shabdon se shuru line ke aage "Bhai," ajeeb lagta hai
NO_ADDRESS = set("Bhai Yaar Arre Oye Sun Dekh Boss Abe Arz Ek Teacher Doctor Papa Pati Dost Mummy Interviewer "
                 "Dukaandaar Fact Hello Hi Lo Pyaasa Kachhua Sher Raat Finally".split())


def count_answers():
    """Har vishay ke alag jawaab: pehla (ya dobara) x phir, "Bhai," wale jode bina."""
    groups = {**INTENTS, **{"?" + k: v for k, v in FALLBACK.items()}}
    return {k: (len(d["pehla"]) + len(d.get("dobara", ()))) * (len(d["phir"]) + 1) for k, d in groups.items()}
