"""Jab user bas kuch bata raha ho: dost jaisa chhota reaction. User ka vaakya dohrana mana hai.
Har line kisi bhi baat par baithni chahiye. Nayi line: bas | laga ke likh do."""
import re


def _l(text):
    return [x.strip() for x in text.replace("\n", " ").split("|") if x.strip()]


# "main ghar pe hoon", "maine kal kapde dhoye"
MAIN = _l("""Achha. Phir?|Haan to?|To main kya karun, naachun?|Shabaash. Ab?|Tu aur yeh? Chal jhootha.|Mummy ko pata hai?|Phir se?|Kisne bola tha karne ko?|Badi baat hai. Tere liye.|Isme bhi tera hi haath hoga.|
Khush hai ya rona hai, pehle yeh bata.|Theek hai. Main kisi ko nahi bataunga. Sabko bataunga.|Tujhse aur umeed bhi kya thi.|Haan haan, aur main Shahrukh hoon.|Achha hai. Ab chai pila.|Yeh kab hua? Mujhe kisi ne bataya nahi.|
Sun ke achha laga. Jhooth bol raha hoon.|Chal, kuch to kiya tune zindagi mein.|Aur tu yeh mujhe kyun bata raha hai?|Pehle bata deta, main popcorn le aata.|Hmm. Aur batao, ghar pe sab theek?|Tera roz ka hai yeh.|
Saboot hai? Photo dikha.|Main hota to so jaata.|Itna bol ke chup kyun ho gaya? Aage bol.|Waah re himmat.|Phir kya hua? Sach sach bata.|Haan, dikh raha hai teri baaton se.|Aaj hi yaad aaya tujhe?|Achha beta.""")

# "tu kabhi fail hua hai", "tu bhi aa", "tujhe jalan ho rahi hai"
TU = _l("""Main? Kabhi nahi. Achha ek baar. Theek hai, teen baar.|Mera chhod, tu apna dekh.|Haan. Nahi. Ruk, sochne de.|Kisne bola tujhse yeh?|Tujhe kaise pata? Peecha karta hai mera?|Jhooth hai yeh. Thoda sa sach hai.|Main kyun bataun?|
Apni baat kar rahe the na hum?|Haan to? Tujhe kya dikkat hai?|Mummy ne mana kiya hai yeh sab batane ko.|Itna mat dekh mujhe, nazar lag jayegi.|Tu bolega to karunga? Bilkul nahi.|Haan bol dun to khush ho jayega?|Aaj nahi. Aaj mood nahi hai.|
Mujhpe baat aayi to network kharab ho jaata hai.|Main aisa dikhta hoon kya tujhe?|Pehle tu, phir main.|Sochna padega. Sochne mein bhi time lagta hai.""")

# do-teen shabd, na sawaal na kahani: "bas thoda sa", "40 ka"
CHHOTA = _l("""Matlab? Poora bol na.|Haan, phir?|Bas itna hi?|Achha. Aur?|Aadhi baat bol ke kahan chala?|Kya matlab iska ab?|Theek hai, maan liya.|Hmm. Shak ho raha hai mujhe.|Sach?|Tu bol raha hai to hoga.|Kisse poochh ke?|Arre waah.|
Chal chal.|Ruk, yeh naya hai.|Itna hi likhna tha to emoji bhej deta.|Uff.|Haan bhai, sun raha hoon.|Phir mat bolna bataya nahi.""")

# baaki sab: "mummy ne bola kal aana", "aaj traffic zyada tha"
AAM = _l("""Achha? Phir kya hua?|Yeh to hona hi tha.|Maine to pehle hi bola tha. Nahi bola tha? Ab bol diya.|Teri galti hogi.|Chal koi na, chai pi.|Mujhe pehle se pata tha. Shakal dekh ke.|Yeh sab tere saath hi kyun hota hai?|Sach mein? Kasam kha.|
Haan to isme naya kya hai?|Kya zamana aa gaya hai.|Ruk ruk, shuru se bata.|Aur tu khada dekh raha tha?|Phir tune kya bola?|Main hota to bhaag jaata.|Haan, suna tha maine bhi. Nahi suna tha.|Theek hai. Ab isme mera kya role hai?|
Hasu ya rona hai? Ishaara kar.|Itna serious mat ho, bill thodi aaya hai.|Chhod na, khaana kha.|Achha. Isme mera hissa kitna hai?|Yeh sunke meri chai thandi ho gayi.|Tension mat le. Dusron ko de.|Yeh baat kisi aur ko mat bolna, has denge.|
Chal, aaj ka gossip mil gaya.|Hota hai, hota hai. Mere saath nahi hota.""")

# bot ne kuch poochha tha, user bola "haan" ya "nahi"
HAAN = _l("""Dekha! Pata tha mujhe.|Itni jaldi maan gaya? Main to tukka maar raha tha.|Sach bol diya. Pehli baar. Date note kar.|Shakal pe likha tha, bas confirm kar raha tha.|Aur bola bhi kitne garv se.|Haan haan, tujhse yahi umeed thi.|
Yeh baat mummy tak pahunch gayi to?|Chal, kam se kam jhooth to nahi bola.|Hahaha. Main hota to mana kar deta.|Theek hai, yeh raaz mere paas safe hai. Do ghante.|Bas isi 'haan' ka intezaar tha. Ab chhedunga roz.""")
NAHI = _l("""Jhooth. Itni jaldi 'nahi' sirf chor bolta hai.|Pakka? Main gawaah bulaun?|Achha, matlab haan.|Nahi? Phir muskura kyun raha hai?|Theek hai, maan liya. Dil se nahi maana.|Yeh 'nahi' thoda kamzor tha. Dobara bol.|
Chal phir mera poora joke barbaad kar diya tune.|Tu kabhi seedha haan bolega ya court jaana padega?|Hmm. Aankhein kuch aur bol rahi hain.|Nahi bola to nahi. Itna gussa kyun?""")
PATA_NAHI = _l("""Apni hi baat nahi pata? Kamaal hai.|Tujhe nahi pata, mujhe nahi pata, chal chai peete hain.|Yaad kar. Main ruka hoon. Meter chalu hai.|Yeh jawaab exam mein bhi likhta tha na?""")
HAAN_RE = re.compile(r"(haan|ha|han|haa|yes|yess|ji|haan ji|ji haan|bilkul|sahi|hmm|hm)( yaar| bhai| na| to| bilkul| sahi)*")
NAHI_RE = re.compile(r"(nahi|nhi|na|no|nope|kabhi nahi|bilkul nahi)( yaar| bhai| to| re| ji)*")
PATA_RE = re.compile(r"(pata nahi|nahi pata|mujhe nahi pata|shayad|maybe)( yaar| bhai)*")


def haan_nahi(plain):
    return next((v for p, v in ((HAAN_RE, HAAN), (NAHI_RE, NAHI), (PATA_RE, PATA_NAHI)) if p.fullmatch(plain)), None)


TU_SE = re.compile(r"^(tu|tum|aap|tujhe|tumhe|tujhko|tumko|aapko|tera|teri|tere|tumhara|tumhari)\b")


def chuno(plain, shape):
    if TU_SE.search(plain):
        return TU
    if shape == "main" or re.match(r"(main|maine|mai|mera|meri|mere|mujhe|hum|humne)\b", plain):
        return MAIN
    return CHHOTA if len(plain.split()) <= 3 else AAM


# bot ne "aaloo cheel raha hoon, aa jao" bola tha, yeh uska jawaab hai
BULAVA = [(re.compile(p), [x.strip() for x in l.split("|")]) for p, l in [
    (r"(nahi|nhi|na|no|nope|kyun?|mat)( (aa|aana|aaunga|aaungi|aunga|aungi|aa raha|aa rahi|aa sakta|aa sakti|yaar|bhai|hai|hoon|mujhe|main|aau|aaun))*|(main |mai |mujhe )?(nahi|nhi) (aa|aana|aaunga|aaungi|aunga|aungi|aa raha|aa rahi|aa sakta|aa sakti)( hoon| hai)?",
     "Pata tha. Kaam ka naam sunte hi pair dard karte hain tere.|Theek hai, phir khaane ke time bhi mat aana.|Haan haan, khaana banega tab sabse pehle pahunchega.|Mat aa. Do minute ka kaam tha, tu aata to do ghante lagte."),
    (r"(main |mai |mein )?(kahan|kidhar|kaha)( pe| par)?( aau| aaun| aana| aana| aa jau| aa jaun| aana hai| aao| hai| ho)?( main)?|address( do| bhejo| bhej| de| batao)?|location( do| bhejo| bhej| de| batao)?",
     "Seedha aa ja. Jahan se kaam karne ki awaaz aaye, wahi ghar hai.|Pehle haan bol. Address sunke log mukar jaate hain.|Nukkad pe aake phone kar. Main uthaunga nahi, par kar."),
    (r"(haan |ok |okay |theek hai |achha |ruk |ruko |chal |chalo )*(main |mai |mein )?(abhi )?(aa|aata|aati|aaya|aayi|aaunga|aaungi|aunga|aungi|pahunch|nikal|aa gaya|aa gayi)( (raha|rahi|rha|rhi|gaya|gayi|jata|jati|jaunga|jaungi))?( (hoon|hu|hun|abhi|bas|ruk|ruko|bhai|yaar))*|(haan|ok|okay|theek hai|achha|thik hai|chalo|chal|done|sure)( (bhai|yaar|chalo|chal|theek hai|ok))*",
     "Jaldi aa. Aur khaali haath mat aana, samose le aana.|Sach mein aa raha hai? Main to mazaak kar raha tha, ghar bikhra pada hai.|Aa ja. Kaam bacha ke rakha hai tere liye, poora ka poora.|Pichhli baar bhi yahi bola tha. Raaste mein hi so gaya tha kya?"),
]]


def bulava(plain):
    return next((lines for p, lines in BULAVA if p.fullmatch(plain)), None)
