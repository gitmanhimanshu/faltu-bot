"""Jab baat bot ki nahi, kisi aur ki ho: mummy, papa, dost, Rahul, koi bhi.

LINES[kaun][kya poochha] = jawaab. "sab" wali lines har insaan par chalti hain.
{p} = naam. Baaki khaane us insaan ke hisaab se bharte hain:
  {raha} rahi hain / rahe hain / raha hai     {gaya} gayi hain / gaye hain / gaya hai
  {hai} hain / hai   {ta} ti / te / ta   {a} i / e / a   {un} un / us   {unhone} unhone / usne
"""

F, M, f, m = (
    {"raha": "rahi hain", "gaya": "gayi hain", "hai": "hain", "ta": "ti", "a": "i", "un": "un", "unhone": "unhone"},
    {"raha": "rahe hain", "gaya": "gaye hain", "hai": "hain", "ta": "te", "a": "e", "un": "un", "unhone": "unhone"},
    {"raha": "rahi hai", "gaya": "gayi hai", "hai": "hai", "ta": "ti", "a": "i", "un": "us", "unhone": "usne"},
    {"raha": "raha hai", "gaya": "gaya hai", "hai": "hai", "ta": "ta", "a": "a", "un": "us", "unhone": "usne"},
)

# shabd: (kaun, roop, dikhne wala naam ya None = jaisa user ne likha)
LOG = {}
for words, info in {
    "mummy mammi mummi mumy mommy mom mumma mamma maa ma ammi amma mata mataji mummyji mother mum": ("mummy", F, "Mummy"),
    "papa papaji dad daddy pita pitaji abbu baap bapu father pappa": ("papa", M, "Papa"),
    "dadi nani dadiji naniji grandmother": ("bade", F, None),
    "dada nana dadaji nanaji grandfather": ("bade", M, None),
    "saas aunty chachi mami bua mausi aunti maasi tai": ("rishtedaar", F, None),
    "uncle chacha mama fufa mausa kaka tau rishtedaar relatives sasur": ("rishtedaar", M, None),
    "behen behan bahan sister didi": ("behen", f, "Behen"),
    "bhai bhaiya brother": ("bhai", m, "Bhai"),
    "dost friend bestie": ("dost", m, "Dost"),
    "gf girlfriend wife biwi patni crush ex": ("partner", f, None),
    "bf boyfriend husband pati": ("partner", m, None),
    "teacher principal madam maam boss manager": ("boss", M, None),
    "padosi neighbour neighbor": ("padosi", M, "Padosi"),
}.items():
    for w in words.split():
        LOG[w] = info
# Inse log bot ko bhi bulate hain ("bhai kya kar raha hai"), isliye mera/tera lagne par hi alag insaan
PUKAAR = {"bhai", "bhaiya", "boss", "dada", "kaka", "didi", "madam"}

L = lambda s: [x.strip() for x in s.split("|")]
LINES = {
"sab": {
  "doing": "{p} se hi poochh, main CCTV nahi hoon.|Teri burai kar {raha}. Mere saath.|Aaram kar {raha}, tu bhi kar.|Wahi jo tujhe karna chahiye tha. Kaam.|{p} ka to pata nahi, tu time waste kar raha hai.|Kuch khaa {raha}, tujhe bata nahi {raha}.|Chhup ke phone chala {raha}.|Nahi bataunga, {p} ne mana kiya hai.",
  "where": "Tere peeche. Mazaak tha, dekh mat.|{p}? Mere paas nahi hai, kasam se.|Wahin jahan tune chhoda tha.|Udhaar walon se chhup {raha}.|Bol {raha} 'raaste mein hoon'. Matlab ghar pe.|Nahi bataunga, {p} ne mana kiya hai.|Dhoondh le, chhupan chhupai chal rahi hai.",
  "how": "{p} badhiya {hai}. Tu apni bata.|Theek {hai}, jab tak tu nahi mila.|Mast. Tension sirf teri hai {un}ko.|Tujhse to behtar hi {hai}.|{p} ko phone kar ke poochh, kanjoos.|Theek {hai}. Recharge khatam {hai} bas.",
  "age": "Itni ki tujhe daant sakein.|Poochh ke dekh, phir bhaagna mat.|{p} se poochh, mujhe maar khani hai kya?|Birthday yaad nahi na tujhe? Sharm kar.|Tujhse zyada, akal bhi.",
  "food": "Haan. Tera wala bhi.|Khaa liya, tujhe bataya nahi? Oops.|{p} ne khaya, bartan tere liye rakhe {hai}.|Tu poochh raha hai ya bhookh lagi hai?|Nahi, tera wait chal raha hai. Bill ke liye.",
  "sleep": "So {raha}. Dheere type kar.|{p} so {gaya}, ab fridge khol le.|Kharraate sun, jawaab mil gaya.|Jaag {raha}, tera screen time gin {raha}.|Sone ka natak hai. Sab sun {raha}.",
  "angry": "Gussa tune hi dilaya hoga.|Bhaag. Baad mein poochhna kyun.|Momos khila de, maan jaayenge sab.|{p} ka gussa 5 minute ka, tera kaand life ka.|Sorry bol de. Galti kiski, baad mein dekhenge.",
  "name": "{p} ka naam mujhse poochhega? Waah.|{p}. Bas, itna kaafi hai.|Bhool gaya? Ab main bata dun {un}ko?|Wahi jo contact mein save hai.",
  "job": "Tujhe jhelna. Full time.|{p} se poochh, mujhe bhi referral chahiye.|Kaam. Tujhe is shabd ka pata nahi hoga.|Tere hisse ka bhi wahi kar{ta} {hai}.",
  "love": "{p} ko bol, mujhe kyun bata raha hai?|Aww. Ab yeh {un}ke saamne bol. Himmat hai?|Udhaar chahiye hoga {p} se. Pakda.|Cute. Screenshot {p} ko bhej dun?",
  "praise": "{p} ko bol, khush ho jaayenge. Phir paise maang.|Sahi baat. Tujhpe nahi gaya yeh gun.|Makkhan mujhe nahi, {p} ko laga.",
  "insult": "{p} ko forward kar dun yeh?|Himmat hai to {un}ke saamne bol.|Screenshot le liya. Ab chai pila.|Aaina dekh ke bol raha hai kya?",
  "money": "{p} se maang, main beech mein nahi aata.|Pehle pichhle wale lauta {p} ke.|{p} ka bhi mahine ka end chal raha hai.|Try kar. Awaaz meethi rakhna.",
  "coming": "Aa {raha}. Kamra saaf kar, jaldi!|Bas 5 minute mein. Wahi wala 5 minute.|{p} aa jaayenge, tu nikal mat lena.|Raaste mein. Tera time khatam hota hai ab.",
  "calling": "Utha le, warna ghar pe class lagegi.|{p} ka phone? Awaaz neend wali bana.|Ja, pehle sun ke aa. Main yahin hoon.|Missed call mat hone de, mehnga padega.",
  "said": "Jo bola sahi bola. Main {p} ki side hoon.|{unhone} bola aur tune suna? Pehli baar.|Ek kaan se sun, doosre se nikaal. Expert hai tu.|Maan le, warna dobara bolenge.",
  "scold": "Galti teri hi hogi, main {p} ki side.|Daant pach jaati hai, khana kha le.|Sharma ji ka ladka yaad dilaya hoga na?|Muh latka ke baith ja, maan jaayenge.",
  "respect": "Jeete raho. Ab {p} se 100 rupaye bhi le le.|Itne sanskaar? Paise chahiye na?|Aashirwad mil gaya, ab kaand mat karna.|Waah sanskaari! Screenshot le lun?",
  "gift": "Card pe apna naam bada likhna.|Gift chhota, wrapper bada. Trick hai.|Bhool gaya tha na? Maine yaad dilaya bolna.|Jo khud ko chahiye wahi de de.",
  "who": "{p}? Wahi jinse tu darta hai.|Mujhse poochh raha hai? Tera hi to {hai}.|Aadhaar card nikaal, sab likha hai.",
  "yaad": "Phone laga le, abhi. Khush ho jaayenge.|{p} bhi yaad kar {raha}. Pakka.|Mujhe chhod, {p} ko call kar. Ja.|Aww. Ek call kar de, main yahin hoon.",
  "ill": "{p} ko paani de, aaram karne de. Phir bak bak.|Dawai di? Doctor ko dikhaya? Pehle woh.|Aaj {p} ka kaam tu kar. Haan, tu.|Paas baith thodi der. Phone baad mein.",
  "mana": "Sahi kiya. Main bhi nahi deta tujhe.|Muh latka ke ghoom, do din mein mil jayega.|{p} ne mana kiya? Kaaran tu hai.|Emotional drama kar. Khana mat chhodna par.",
  "gone": "Waah, ghar khaali! Volume badha.|Azaadi! {p} aane tak.|Ab fridge tera. Jaldi kar.|Kamra saaf kar le, laut ke {p} dekhenge.",
  "darr": "Sabko lagta hai. Main to online bhi darta hoon.|Kaand kiya hai na? Bata, bata.|Achha hai. Darr se hi ghar chalta hai.|Baat kar ke dekh, {p} itne bhi khatarnaak nahi.",
  "general": "{p} ka naam mat le, aa jaayenge.|{p} ko pata hai tu yahan hai?|{p} sahi {hai}, galat tu hi hoga.|Yeh baat {p} ko bataun?|Achha? {p} ne permission di yeh bolne ki?|{p} ka number de, confirm karta hoon.|Theek hai, {p} jeet gay{a}, tu haara.",
},
"dono": {
  "doing": "Teri shaadi discuss kar rahe hain. Chup reh.|Remote ke liye lad rahe hain.|Decide kar rahe hain tu kis pe gaya hai.|Ek bol rahe hain, ek 'hmm' kar rahe hain.",
  "how": "Dono theek hain. Dono tujhse pareshan.|Mast. Ek chai mein, ek serial mein.|Achhe hain. Phone kiya tune? Nahi na.",
  "where": "Ghar pe. Tu kahan hai, woh poochh rahe hain.|Shaadi mein gaye. Khana tera fridge mein.|Balcony mein, teri burai chal rahi hai.",
  "general": "Dono ek team hain. Tu akela hai.|Ek se bach bhi gaya to doosra khada hai.|Dono ko bataun kya tu kya kar raha hai?|Mummy papa same side pe? Bhaag ja.",
},
"mummy": {
  "ill": "Aaj bartan tu dho. Aur chai bhi bana.|Unko aaram karne de. Aaj ki mummy tu hai.|Dawai de, paani de, aur zyada bak bak nahi.|Doctor ko dikhaya? Woh khud nahi bolengi.",
  "insult": "Maa pe mat ja. Bartan kaun dhoyega phir?|Yeh unke saamne bol. Chappal ready hai.|Mummy pe nahi. Seedha report card pe aa.",
  "praise": "Haan hain. Ab bartan dho ke saabit kar.|Mummy best hain. Tu bas theek theek.|Unko bol yeh. Khana double milega.",
  "mana": "Mummy ne mana kiya? Papa se mat poochh, same hai.|Bartan dho de, shaam tak mil jayega.|'Nahi' matlab nahi. 'Dekhenge' matlab bhi nahi.",
  "doing": "Chappal dhoondh rahi hain. Bhaag!|Teri shaadi ke liye photo chhaant rahi hain.|Kitchen mein. Ja, bartan pakad.|Phone pe hain. 'Bas rakhti hoon' bole 40 minute hue.|Serial dekh rahi hain, remote mat maangna.|Tera kamra dekh ke gehri saans le rahi hain.|Dhaniya free maang rahi hain sabzi wale se.|Mausi se teri burai. Live chal raha hai.",
  "where": "Kitchen mein. Hamesha kitchen mein.|Tere peeche, chappal ke saath.|Padosi ke gate pe. 'Bas do minute.'|Sabzi mandi mein, 10 rupaye ke liye lad rahi hain.|Awaaz de, 'kya hai' sunai dega. Wahin hain.",
  "how": "Theek hain. Tera kamra dekha nahi hai abhi.|Kamar dard, phir bhi pocha. Ja, help kar.|Badhiya. Bas tere baal pasand nahi unko.|Khud poochh le, 2 ghante ki baat milegi.",
  "food": "Sabko khila ke khayengi. Tu pehle poochh le.|Tera intezaar kar rahi hain. Ghar ja.|Khaya. Aur tere liye lauki rakhi hai.|Unse poochha? Khush ho jayengi, sach mein.",
  "cook": "Lauki. Naatak mat kar, kha le.|Jo bhi bana hai, 'wah' bolna. Safety hai.|Jo tujhe pasand nahi. Hamesha wahi.|Khushboo achhi hai to mehmaan aa rahe hain.",
  "sleep": "Aankhein band hain, kaan nahi. Sambhal ke.|So rahi hain. Fridge dheere khol.|Mummy sota nahi, standby pe jaati hain.",
  "angry": "'Kuch nahi hua' bola? Bhaag jaldi.|Bartan zor se rakh rahi hain? Matlab haan.|Tauliya bed pe chhoda hoga tune.|Poora naam lekar bulaya? Khatam tu.",
  "scold": "Chappal lagi ya nishaana chooka?|Phone ki wajah se? Hamesha phone.|Do minute mein khud bolengi 'khana kha le'.|Sharma ji ka ladka aaya hoga beech mein.",
  "respect": "Jeete raho! Ab bartan bhi dho de.|Mummy bhi shock mein hain. Kya toda tune?|Pair chhue? Paise chahiye ya result aaya hai?",
  "job": "24 ghante duty, zero chhutti. Boss hain.|CEO of ghar. Tu intern hai.|Tera khoya hua saamaan dhoondhna.",
  "love": "Yeh unko ja ke bol. Pehle poochhengi 'kya toda?'|Mummy best hain. Main bhi maanta hoon.|Bol de unko. Phir 500 maang lena.",
  "said": "Mummy ne bola to final hai.|'Ruk tere papa ko aane de' bola kya?|'Phone chhod' bola hoga. Chhoda? Nahi na.",
  "calling": "Ja! Teesri awaaz pe chappal aati hai.|'Aaya mummy' bol ke baitha hai na ab tak?|Pehli baar mein sun le aaj.",
  "coming": "Aa rahi hain! Bartan dho, jaldi!|Chawal chadhane bola tha na? Yaad aaya?|Phone chhupa, kitaab khol. Go go go!",
  "general": "Mummy ko bataun tu kya kar raha hai?|Mummy sahi hain. Baat khatam.|Mummy ka naam liya, main seedha baith gaya.|Mummy se panga? Main nahi hoon tere saath.|Chappal ki range mein hai tu abhi.",
},
"papa": {
  "mana": "'Kya karega leke?' bola na? Pata tha.|Result dikha, phir maang. Risk tera.|Mummy se bol. Asli permission wahin hai.",
  "gone": "Azaadi! Remote tera, sofa tera.|TV pe news nahi! Jashn mana!|Scooter ki awaaz pe kaan rakhna bas.",
  "praise": "Hain. Bas unko bolna mat, 'hmm' milega.|Papa best hain, bijli bill ke alawa.|Bol de unko. Aankh mein kachra jayega unki.",
  "doing": "News dekh rahe hain, aankhein band karke.|Light band kar rahe hain. Sab kamron ki.|Tera screen time dekh ke chup hain. Darr.|Bijli ka bill padh rahe hain. Mat ja paas.|Balcony se gaadi parking pe gyaan de rahe hain.|Phone ko door karke message padh rahe hain.|WhatsApp pe good morning bhej rahe hain. Shaam ko.",
  "where": "Sofe pe. Remote ke malik wahin hote hain.|Scooter saaf kar rahe hain. Sunday spirit.|Tere peeche. Phone chhupa!|Bank. Passbook entry karane, shauk hai.|Nukkad pe, politics solve kar rahe hain.",
  "how": "Theek hain. Bijli ka bill aane tak.|'Hmm' bola unhone. Matlab khush hain.|Ghutne mein dard, chalana phir bhi khud hai.|Achhe hain. Result mat dikhana bas.",
  "food": "Khaya. Aur bole 'namak kam hai'.|Haan, aur meetha chhupa ke khaya.|Chai baaki hai. Paanchvi.|Tu poochh le ja ke, 'hmm' milega.",
  "sleep": "So rahe hain. TV band kiya to jaag jayenge.|'Main dekh raha hoon' bolke so rahe hain.|Kharraate? Woh background music hai.",
  "angry": "Chup hain? Yeh zyada khatarnaak hai.|AC khula chhoda hoga tune.|Mummy ke peeche chhup ja. Tested hai.|Chai le ja. Bina bole rakh ke bhaag.",
  "scold": "'Humare zamane mein' se shuru hua hoga.|Sir jhuka, 'ji' bol, khatam.|Paidal school jaane wali kahani aayi kya?|Mummy ko bula, wahi bachayengi.",
  "respect": "Jeete raho beta! Kitne paise chahiye?|Chhu liye? Ab bike ki chaabi maang.|Papa ro denge. Phir poochhenge 'kya toda?'|Sanskaari nikla tu! Result aaya hai kya?|Chhu, par jeb pe nazar mat rakh.",
  "job": "Kamaate hain, tu udaata hai. Team work.|Tera data pack bharte hain.|ATM hain. Password mummy ke paas hai.",
  "love": "Bol de unko. 'Hmm' bolenge, andar se royenge.|Papa bhi karte hain. Bas bolte nahi.|Unko bol. Pehle poochhenge 'kitne chahiye?'",
  "said": "'Dekhte hain' bola? Matlab nahi.|'Mummy se poochh' bola? Woh bhi nahi hai.|Papa ne bola to sun le, bill wahi bharte hain.",
  "calling": "Utha! 'Kahan hai?' ka jawaab soch ke rakh.|Bol 'raaste mein hoon'. Phir sach mein nikal.|Papa call? Chhota hoga. 'Hmm. Theek hai. Rakh.'",
  "coming": "Scooter ki awaaz aayi? Kitaab khol!|TV band kar, garam hai to phoonk maar.|Aa rahe hain. Sofa khaali kar, unka hai.",
  "money": "Pehle pair daba, phir maang.|'Kal hi to diye the' sunne ko taiyaar reh.|Mummy ke through ja. Direct mat ja.",
  "general": "Papa aa rahe hain, phone chhupa!|Papa ko pata hai tu yahan hai?|Papa se panga? Wifi ka bill yaad hai?|Papa ka 'hmm' samajh le, wahi jawaab hai.",
},
"dost": {
  "doing": "Tere paise pe aish kar raha hai.|'Raaste mein hoon' bol ke naha raha hai.|Tera screenshot group mein daal raha hai.|So raha hai. Tera kaam yaad nahi usko.",
  "where": "Bola 'mod pe hoon'. Matlab bistar pe.|Jahan bill nahi dena padta.|Naye dost ke saath. Jal gaya na?",
  "general": "Dost hai ya udhaar account?|Usse mera 500 bhi maang lena.|Dosti pakki, bill alag alag.",
},
"partner": {
  "doing": "'Kuch nahi' bola na? Kuch to hai.|Teri last seen dekh ke judge kar {raha}.|Typing... typing... aur kuch nahi bheja.|So {gaya} bola tha. Online hai. Hmm.",
  "where": "Tere dil mein. Location off hai par.|Busy {hai}. Bola to yahi tha.|Dost ke saath. 'Bas dost hai' wala dost.",
  "angry": "'I am fine' bola? Tu gaya.|Sorry bol. Kis baat ka, baad mein sochna.|Tareekh bhool gaya na koi? Soch, jaldi.",
  "general": "Yeh matter mere syllabus se bahar hai.|Pehle sorry bol, phir baat karte hain.|Reply aaya? Nahi? Chal momos khate hain.|Screenshot bhej, main bhi judge karunga.",
},
"boss": {
  "doing": "Meeting ki meeting plan kar {raha}.|Tera naam padh {raha}. Attendance mein.|Shaam 6 baje ka 'chhota sa kaam' likh {raha}.",
  "where": "Theek tere peeche. Excel khol!|Jab kaam na kar raha ho, tab saamne.",
  "general": "Namaste bol aur busy dikh.|{p} yeh padh {raha}. Main tujhe nahi jaanta.|Pet dard bol de. Classic hai.",
},
"padosi": {
  "doing": "Parde ke peeche se tujhe dekh rahe hain.|Tera wifi use kar rahe hain.|Drill chala rahe hain. Sunday subah 7 baje.",
  "general": "Unko sab pata hai. Mujhse bhi pehle.|Unka wifi password pata kar, phir baat kar.|Cheeni maangne aayenge, ready reh.",
},
"rishtedaar": {
  "doing": "Tera salary ka andaza laga {raha}.|Teri shaadi plan kar {raha}. Bina bataye.",
  "coming": "Aa {raha}. Kamra lock kar, so ja.|Biscuit chhupa! Namkeen bhi!",
  "general": "'Beta aage kya socha hai?' aane wala hai.|'Kitna bada ho gaya' bolenge. Taiyaar reh.|{p} se bach, shaadi ki baat karenge.",
},
"bade": {
  "doing": "Purani kahani yaad kar {raha}. 14vi baar.|Chashma dhoondh {raha}. Sir pe hai.",
  "general": "{p} ke paas baith, toffee aur 100 milenge.|{p} best {hai}. Mummy se bhi bacha lete hain.",
},
"bhai": {
  "doing": "Tera charger use kar raha hai.|Tera chips kha raha hai. Bhaag, abhi!|Mummy ko teri shikayat laga raha hai.",
  "general": "Remote kiske paas hai? Wahi jeeta.|Mummy ka favourite wahi hai, tu nahi.|Bhai hai, dushman ki zaroorat hi nahi.",
},
"behen": {
  "doing": "Teri T-shirt pehen ke ghoom rahi hai.|Mummy ko teri shikayat laga rahi hai.|Tera secret bechne ka rate soch rahi hai.",
  "general": "Usko tere saare raaz pata hain. Darr.|Chocolate de, muh band rakhegi.|Aapas mein lado, bahar walon ki khair nahi.",
},
}
for _who in LINES.values():
    for _k in _who:
        _who[_k] = L(_who[_k])
LINES["sab"]["cook"] = ["Jo bhi bana hai, tere hisse mein bartan hain.", "Maggi. Jawaab hamesha Maggi hai.",
                        "{p} ne banaya to 'wah' bol, warna kal tu banayega."]

# find_intent ka vishay -> yahan ka vishay
KYA = {"doing": "doing", "where_live": "where", "going": "where", "been": "where", "how_are_you": "how", "age": "age",
       "food": "food", "eat_what": "food", "hungry": "food", "bot_sleep": "sleep", "sleep": "sleep", "naraz": "angry",
       "angry": "insult", "name": "name", "job": "job", "love": "love", "love_me": "love", "beautiful": "praise",
       "smart": "praise", "money": "money", "salary": "job", "meet": "coming", "call": "calling", "what_only": "said",
       "day_how": "doing", "work": "job"}

# Seedhe shabd se pehchaan (find_intent se pehle). Kram zaroori hai.
PATTERNS = [
    ("where", r"\b(kahan|kaha|kidhar) (gay|hai|h\b|hain|ja rah|chal)"),
    ("how", r"\bkais[aei] (hai|h|hain)$"),
    ("yaad", r"\byaad|\bmiss"),
    ("ill", r"bukhar|fever|\bdard|tabiyat|khansi|sardi|\bthak"),
    ("insult", r"^ki$|pagal|gadha|bewakoof|stupid|\bbekar|chut|chod"),
    ("mana", r"nahi (di|de|diy|dila|maan|jaane)|\bmana\b|le liya|chheen|chhin"),
    ("gone", r"(office|bahar|market|gaon|bazaa?r|kaam pe|mandir|shaadi mein) (chale |chali )?ga(y|i)|ghar pe nahi"),
    ("darr", r"\bdarr?\b"),
    ("praise", r"\b(ach+h?[aei]|best|great|pyar[aei]|cute|sweet|mast)\b"),
    ("respect", r"\bpair|\bpaon|\bpao\b|charan|pranam|aashirwad|ashirwad|namaste"),
    ("scold", r"daa?nt|chilla"),
    ("angry", r"\bguss|naraz|naaraz|angry"),
    ("calling", r"bula|phone (kar|aa)|\bcall"),
    ("coming", r"\baa (gay|rah|ja)|kab (aa|tak)|aaye?ng|aayeg|\baaye?\b|lautenge"),
    ("sleep", r"\bso (gay|rah)|\bsoy|\buth(a|e|i)?\b"),
    ("cook", r"kya (bana|paka)|khane mein|khana (bana|paka|de|do|chahiye)"),
    ("gift", r"birthday|gift|anniversary"),
    ("money", r"\bpais|udhaa?r|rupa"),
    ("love", r"\bpya+r\b|love"),
    ("who", r"^kaun hai$"),
    ("said", r"\bbol(a|i|e|ti|te|ta)?\b"),
]
DOBARA = ["Phir {p}? Unko hi message kar de.", "Abhi to bataya {p} ke baare mein!",
          "{p} ki itni fikar? Kaand kiya hai kya?", "{p} ko bataun tu itna poochh raha hai?",
          "{p} ka PA hoon kya main?", "{p} pe thesis likh raha hai?", "{p}, {p}, {p}. Kuch aur bhi hai life mein?",
          "Itna {p} {p} karega to hichki aa jayegi unko.", "Do minute mein {p} ka kya badal gaya hoga?",
          "{p} ki live commentary band hai aaj.", "Pehle wala jawaab sun nahi raha tha kya?", "{p} ka fan club khol le."]

# Yahan mazaak nahi
DUKH = [
    (r"hamesha ke liye (chal|chho?d|so ga)|duniya mein nahi|chal bas|guzar ga|(?<!\bmaan )(?<!\bman )(?<!\bso )(?<!\bsun )(?<!\bkar )(?<!\bde )(?<!\ble )(?<!\bbol )(?<!\baa )(?<!\bja )(?<!\buth )(?<!\bpadh )(?<!\bkha )(?<!\bpi )(?<!\bmil )(?<!\bchhod )(?<!\bdekh )(?<!\butha )(?<!\bbata )(?<!\bsamajh )(?<!\bho )(?<!\blag )(?<!\bchal )nahi rah[aei]( hai| ab)?$|death|dehant|expire|passed away|\bdied\b|\bmar (gay|chuk)",
     "Yaar, yeh sun ke bahut bura laga. Iske liye koi shabd kaafi nahi hote. Unki yaad aaye to rona theek hai, "
     "aur kisi apne ke paas baith. Baat karni ho to Tele-MANAS 14416 par 24x7 koi sunne wala hai. 💛"),
    (r"hospital|\bicu\b|accident|b(ee|i)maa?r|tabiyat (bahut |thodi )?kharab|operation|cancer",
     "Arre yaar, mazaak side mein. Unke jaldi theek hone ki dua. Unke paas reh, aur tu bhi kuch kha le. "
     "Haalat zyada kharab lage to der mat karna, 112 ya 108 par call kar. 💛"),
    (r"^(?!.*\b(chutkula|chutkule|joke|jokes|line|gol|chhakka|sixer|entry|dialogue|taana|taane|goal|seeti|aankh)\b).*\bmaar(a|e|i|te|ti|ta|enge|engi)?\b|\bpeet|\bpit(a|ai)\b|\bhit me|beats me",
     "Zyada laga to nahi? Agar aisa baar baar hota hai to yeh teri galti nahi hai. Kisi bharose wale bade ko bata. "
     "18 se kam ho to 1098 par free baat kar sakte ho, khatra ho to 112. 💛"),
]
