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

TU_SE = re.compile(r"^(tu|tum|aap|tujhe|tumhe|tujhko|tumko|aapko|tera|teri|tere|tumhara|tumhari)\b")


def chuno(plain, shape):
    if TU_SE.search(plain):
        return TU
    if shape == "main" or re.match(r"(main|maine|mai|mera|meri|mere|mujhe|hum|humne)\b", plain):
        return MAIN
    return CHHOTA if len(plain.split()) <= 3 else AAM
