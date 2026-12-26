"""Kab kaunsa meme sound baje. web/sounds/ mein jo bhi mp3 rakho (udti-chappal.mp3) woh apne aap random list mein aa jaati hai."""
import random
import re
from pathlib import Path

from chidh import NARAM

FOLDER = Path(__file__).with_name("web") / "sounds"
FILES = {f.stem: f for f in sorted(FOLDER.glob("*.mp3"))}
PEHLE = [["aag", "anime-ahh"], ["fart"], ["what-a-good-boy"]]  # music button par pehle yeh, isi order mein; phir baaki random
SIRF_MEL = {"dexter", "indian-song", "romance", "anime-wow", "what-a-good-boy", "zhostkii-ston", "anime-ahh"}  # bina wajah nahi: baat se mel khaye ya user maange tabhi
CHUP = {"madad", "sad", "unwell"}

# message ya jawaab mein yeh ho to yeh sound zyada baithta hai
MEL = [(re.compile(rf"\b({p})"), s.split()) for p, s in (
    ("aag|garmi|jal ga|mirch|gym|roast", "aag"), ("paise|paisa|udhaar|emi|loan|bill|exam|homework|bhool", "are-baap-re-yaad-aaya fahhh"), ("shaadi|shadi|rishta|dulha|dulhan|dance|naach|party|gaana", "indian-song"),
    ("bhoot|raaz|sach bol|shak|chugli|kahan", "dexter"), ("love|pyaar|crush|dil|girlfriend|boyfriend|date", "romance anime-wow anime-ahh zhostkii-ston"), ("shabash|achha bachcha|naukri|kaam|padh", "what-a-good-boy"), ("kya matlab|samajh|matlab|kyun|kaise", "huh-cat"),
    ("mummy|papa|boss|chillat|darr|monday|result|fail", "scream fahhh"), ("sundar|smart|handsome|wow|mast|badhai", "anime-wow"), ("khana|khaana|chai|maggi|dal|gas|pet", "fart"))]

MAANGA = re.compile(r"\b(meme|memes|sound|sounds|music|mp3|awaaz|awaz|aawaz|dhun)\b.*\b(baja|bajao|bajaao|suna|sunao|play|laga|lagao|chala|chalao|do|de)\b|\b(play|baja|bajao|sunao|ek aur) (ek |koi |ek aur )?(meme|sound|music|awaaz|dhun)\b|^(meme|memes|sound|meme sound)$")
LINES = ["Le sun. Padosi bhi sunenge, tera kya.", "Volume badha. Phir mummy ko samjhana.", "Yeh le, tere level ka sangeet.", "Baja diya. Earphone nahi lagaya na? Ab bhugat.", "Sun aur ro. Ya has. Mujhe kya.",
         "DJ samjha hai mujhe? Achha theek hai, le.", "Office mein hai to abhi bhaag.", "Yeh teri entry ka music hai. Bura mat maan.", "Isko ringtone mat bana lena.", "Bajaya maine, badnaam tu hoga."]


def gambhir(session, message):
    """Dukh, bimari ya khatre ki baat: na sound, na music ka hint."""
    return session.raasta in CHUP or bool(NARAM.search(message.lower())) or bool(session.sad(message))


def awaaz(session, message, jawaab, maanga=False):
    """Is jawaab ke saath bajne wala sound {"file", "naam"}, ya None.

    Maza achanak mein hai: do sound ke beech 1 se 3 message ka gap (har baar alag), aur baat se mel khaye to chance zyada."""
    plain, n = message.lower(), session.count
    if gambhir(session, message):
        session.sound_agla = n + 6  # dukh ki baat ke thodi der baad tak bhi nahi
        return None
    if not FILES or not maanga and n < getattr(session, "sound_agla", 2):
        return None
    baje = getattr(session, "baje", [])  # sabse naya aakhir mein
    abhi_baje = baje[-(len(FILES) // 2):] if len(FILES) > 1 else []
    bache = [s for s in FILES if s not in abhi_baje]
    baat = plain + " " + jawaab.lower()
    fit = [s for s in bache if any(s in naam and p.search(baat) for p, naam in MEL) or len(s) > 2 and re.search(rf"\b{re.escape(s.lower())}\b", baat)]
    if not maanga:
        if random.random() > (0.85 if fit else 0.55):
            return None
        khaas = [s for p in PEHLE for s in p if s in FILES and s not in baje[-3:]]
        khaas_abhi = baje and baje[-1] in sum(PEHLE, [])
        if khaas and not khaas_abhi and random.random() < (0.4 if fit else 0.7):
            bache = khaas  # top 4 chat mein bhi zyada
        else:
            bache = fit or [s for s in bache if s not in SIRF_MEL]
        if not bache:
            return None
    else:
        khaas = [s for p in PEHLE for s in p if s in FILES]
        laute = sorted((s for s in khaas if s not in baje[-4:]), key=lambda s: baje[::-1].index(s) if s in baje else 999, reverse=True)[:2]  # jo sabse der se nahi baje
        naya = next((g for g in ([s for s in p if s in FILES and s not in baje] for p in PEHLE) if g), None)
        if naya:
            bache = naya
        elif laute and baje[-1] not in khaas and random.random() < 0.6:
            bache = laute  # khaas wale beech beech mein laut-te rahein
        else:
            baaki = [s for s in FILES if s not in khaas] or khaas
            aakhri = [s for s in baje if s in baaki][-(len(baaki) - 1):] if len(baaki) > 1 else []
            bache = [s for s in baaki if s not in aakhri]
    s = random.choice(bache)
    session.baje = baje + [s]
    session.sound_agla = n + random.randint(2, 4)
    return {"file": f"/sounds/{FILES[s].name}", "naam": s.replace("-", " ").replace("_", " ")}


def button_suchi():
    """Music button ke liye: [[pehle], [phir], ..., [baaki]] file ke raaste."""
    khaas = [[s for s in p if s in FILES] for p in PEHLE]
    baaki = [s for s in FILES if not any(s in p for p in khaas)]
    return [[f"/sounds/{FILES[s].name}" for s in g] for g in khaas + [baaki] if g]


def button_se_baje(session, raaste):
    """Button se jo baj chuke, chat mein turant dobara na bajein."""
    naam = {f"/sounds/{f.name}": s for s, f in FILES.items()}
    session.baje = getattr(session, "baje", []) + [naam[r] for r in raaste if r in naam]


def maanga_kya(message):
    return bool(MAANGA.search(" ".join(re.findall(r"[a-z0-9]+", message.lower()))))
