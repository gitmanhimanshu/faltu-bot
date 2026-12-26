"""Bot ka mood: chidha hua. "Nahi bataunga, tera naukar hoon kya?"

Ek sawaal, ek hi punch: ya to chidhi hui line, ya usi baat ka joke. Dono jodna mana hai
("Jo bhi kar raha tha, tune kharab kar diya." ke baad aur kuch nahi). Isliye har line akeli poori honi chahiye.
Nayi line jodni ho to bas | laga ke likh do.
"""
import re


def _l(text):
    return [x.strip() for x in text.replace("\n", " ").split("|") if x.strip()]


# (sawaal mein yeh shabd, lines). Jo pehle mile.
VISHAY = [(re.compile(r"\b(" + p + r")"), _l(v)) for p, v in [
(r"khana|khaana|khaun|sabzi|roti|biryani|pizza|maggi|chai\b|coffee|recipe|paneer|samosa|momo|pakod|daal\b|banau|nashta|dinner|lunch|bhookh|bhook",
 "Main tera bawarchi hoon kya?|Bata dun? Phir jal jayega to gaali mujhe degi teri mummy.|Tu bas khaane wala hissa sambhal, banane wale se tera kya lena dena.|Khaana poochhne se pet nahi bharta. Uth ja sofe se.|Dhaba khol rakha hai kya maine?|Menu card samjha hai mujhe?|Khaana tera, pet tera, sar mera kha raha hai.|Main kya kadhai le ke baitha hoon?|Waiter ko bula, mujhe kyun bula raha hai?|Halwai hoon main?|Mummy se poochh, main kyun bataun?"),
(r"kahan (hai|milega|milegi|jaun|jaye)|rasta|raasta|train|bus\b|flight|metro|delhi|mumbai|goa|ghoom|ghum|trip|auto\b|taxi",
 "Main tera driver hoon kya?|Pehle bistar se toh nikal, phir raasta poochhna.|Bata dunga to bhi tu galat gali mein mudega. Jaane de.|Conductor samjha hai mujhe?|Main kya chauraha pe khada hoon?|Nukkad wale paan wale se poochh, mera sar mat kha.|Gale mein board latka hai kya 'poochh taachh kendra'?|Railway inquiry nahi hoon main.|Main nahi le ja raha tujhe, pehle hi bol diya."),
(r"padh|exam|maths|school|college|result|homework|syllabus|teacher|marks|science|history|itihaas|bhugol",
 "Main tera tuition wala hoon kya?|Yeh sawaal exam mein aaye to likh dena 'bot ne bataya nahi'. Do number milenge.|Teacher ne chhod diya tujhe, ab meri baari hai?|Kitaab mein likha hai. Haan wahi, jo abhi tak plastic mein hai.|Fees di thi tune mujhe?|Kitaab kisliye kharidi thi, chai rakhne ke liye?|School isiliye bheja tha kya papa ne?|Itna padha hota main to yahan baitha hota?|Class mein so raha tha aur ab mujhse poochh raha hai?"),
(r"mausam|barish|garmi|thand|sardi|dhoop",
 "Main mausam vibhag hoon kya?|Khidki khol ke dekh na, haath toote hain kya?|Baadal mere rishtedaar hain kya?|Muh bahar nikaal, pata chal jayega.|Mujhse aise poochh raha hai jaise paani maine chhodna hai."),
(r"pais[ae]|udhaa?r|salary|loan|bank|emi\b|rupay|sona ka\b|share|crorepati|ameer|mehng",
 "Main tera bank hoon kya?|Paise ke sawaal pe main bhi tera dost ban jaata hoon: phone switch off.|Mujhe pata hota to main Lambo mein hota, is chat mein nahi.|Munim rakha hai kya mujhe?|ATM ki shakal hai meri?|Paise ki baat pe mera phone kat jaata hai.|Tijori ki chaabi mere paas hai kya?|Itna hi pata hota to main yahan tujhse baat kar raha hota? Yacht pe hota."),
(r"shaa?di|rishta|dulha|dulhan|girlfriend|boyfriend|crush|propose|pyar|pyaar|\bgf\b|\bbf\b",
 "Main pandit hoon kya?|Pehle apna kamra saaf kar, phir dil ki baat karenge.|Teri love story ka writer main hoon kya? Hota to kab ka khatam kar deta.|Rishte wali aunty samjha hai mujhe?|Mera khud ka theek nahi, tera kya bataun?|Meri shaadi karwa di jo teri ki chinta karun?|Dil tera, dimaag mera kyun kha raha hai?|Biodata le ke baitha hoon kya main?"),
(r"cricket|match|kohli|dhoni|football|ipl\b|khel|team\b|worldcup",
 "Main umpire hoon kya?|Sofe pe baith ke tu bhi to Dhoni ko sikhata hai, khud hi bata de.|Commentary ke paise milte hain mujhe?|Maine kaunsa bat pakad rakha hai?|TV khol le bhai, mera sar kyun khol raha hai?|Selector hoon kya main?"),
(r"movie|film|picture|gaana|gana\b|hero|heroine|shahrukh|salman|serial|series",
 "Main cinema hall ka gatekeeper hoon kya?|Producer hoon kya main?|Ticket ke paise dega jo poochh raha hai?|Radio samjha hai kya mujhe?|Mera TV pehle hi mummy ke kabze mein hai."),
(r"phone|mobile|laptop|computer|wifi|internet|charger|whatsapp|instagram|app\b",
 "Main mobile ki dukaan hoon kya?|Phone smart hai, problem istemaal karne wale mein hai.|Mechanic bula, mujhe kyun bula raha hai?|Dukaan wale bhaiya hoon main?|Mere muh pe 'mobile repair' likha hai kya?"),
(r"bike|car\b|gaadi|scooty|petrol|tyre|cycle",
 "Main garage wala hoon kya?|Haath mein paana dikh raha hai kya mere?|Petrol pump pe khada hoon main?|Driver rakha hai kya mujhe?"),
(r"sher\b|haathi|kutta|billi|bandar|machli|janwar|chidiya|gaay|machhar",
 "Main chidiyaghar ka chaukidaar hoon kya?|Usi se jaake poochh na, mujhe kyun beech mein laata hai?|Jungle mein rehta hoon kya main?|Mera uske saath uthna baithna nahi hai."),
(r"mummy|mammi|papa|dada|dadi|nani|bhai\b|behen|didi|chacha|mama\b|mausi|bua",
 "Ghar tera, jasoos main?|Tere ghar ka CCTV hoon kya main?|Awaaz laga ke poochh le, do kadam door honge.|Rishtedaar tere, sar dard mera?|Tere ghar mein kiraye pe rehta hoon kya main?"),
(r"boss|office|job\b|naukri|meeting",
 "Main tera HR hoon kya?|Office mein kaam kar leta to yeh sawaal hi na aata.|Resign ka mail likh, bhejna mat. Roz ki tarah.|Office tera, tension meri?|Chai wala chhotu samjha hai mujhe office ka?|Overtime milega mujhe iska?|Tera manager hoon kya main?"),
(r"kapde|pehn|shirt|joote|saree|jeans",
 "Main darzi hoon kya?|Teri almaari ka chaukidaar hoon main?|Sheesha kisliye lagaya hai ghar mein?|Dhobi samjha hai mujhe?"),
]]

# Seedha bot se poochha: us baat ki khaas chidh
KHAAS = {k: _l(v) for k, v in {
"how_are_you": "Tujhe kya? Doctor hai kya?|Kyun, dawai laaya hai mere liye?|Poochh to aise raha hai jaise phal le ke aaya hai.|Theek tha, tere aane tak.",
"doing": "Nahi bataunga. Tujhe kya karna hai?|CID se hai kya tu?|Jo bhi kar raha tha, tune kharab kar diya.|Kyun, haath batane aayega?|Tere baap ka naukar hoon jo hisaab dun?".replace("Tere baap ka naukar", "Tera naukar"),
"going": "Nahi bataunga. Peeche peeche aa jayega.|Kyun, chhodne aayega?|Mummy hai kya meri jo bata ke jaun?|Tujhse door, bas itna jaan le.",
"where_live": "Nahi bataunga. Khaane ke time pe tapak padega.|Kyun, kiraya dega?|Police hai kya tu?|Pata chahiye? Courier bhejega kya?",
"age": "Tujhe kya karna hai? Rishta laaya hai?|Nahi bataunga. Cake to laane se raha tu.|Janam patri banayega kya?|Umar pe mat ja, thappad abhi bhi jawaan hai.",
"name": "Aadhaar card banwa raha hai kya mera?|Upar likha hai, chashma laga.|Naam jaan ke kya zameen naam karega?",
"food": "Khaaya ya nahi, tujhe kya? Tu khilane wala tha?|Bill tu dega jo poochh raha hai?|Mera tiffin check karega ab?",
"gender": "Rishta pakka karna hai kya?|Form bhar raha hai kya mera?",
"marry": "Khaana khaane ki itni jaldi hai?|Rishtedaar hai kya tu jo yeh poochh raha hai?",
"salary": "Income tax se aaya hai kya?|Udhaar maangne wala hai na? Pakda.",
"secret": "Pet hai ya dhol? Tujhe to bilkul nahi bataunga.",
"joke": "Joker hoon kya main?|Circus samjha hai? Achha le.|Tu paise deta hai mujhe hasaane ke? Khair.|Mooh dikhai mein bhi joke chahiye tujhe. Le.|Din bhar yahi kaam hai mera? Sun.",
"story": "Main teri nani hoon kya?|So jaayega na uske baad? Pakka? Sun.|Bachcha hai kya tu? Achha chal.",
"song": "Orchestra wala hoon kya main?|Shaadi mein bulaya hai kya mujhe gaane?|Radio laga le na bhai. Achha ruk.",
"math": "Calculator kho gaya kya tera?|Munshi hoon kya main?|Ungliyan khatam ho gayi teri?|Itna bhi nahi aata?|Phone mein calculator hota hai, pata hai na?|Dukaan pe baitha hai kya jo hisaab karwa raha hai?|Phir hisaab? Meri salary kaun dega?|Teacher ko pata chala to dono pitenge.",
}.items()}

# Seedhe sawaalon par aur khatarnaak, har line akeli poori
for _k, _v in {
"how_are_you": "Theek hoon. Itni fikar thi to udhaar lauta deta.|Bahut badhiya tha. Phir phone baja, aur tu nikla.|Zinda hoon. Tere liye buri khabar hai, pata hai mujhe.|Haal? Tere message aane se pehle ka bataun ya baad ka?|Ekdum mast. Tu bol, kitne paise chahiye?|Theek hoon. Ab asli baat pe aa, 'kaise ho' sirf kaam wale poochhte hain.|Waisa hi, jaisa tune chhoda tha. Akela aur khush.|Haal achha hai, tujhse milke bigad jayega.|Tabiyat first class. Bas aankhon ke saamne tera naam aa gaya.|Mera chhod, tera kya haal hai jo subah se mujhse baat kar raha hai?",
"doing": "Tujhe block karne ka button dhoondh raha hoon.|Tere jaane ka intezaar.|Aaram kar raha tha. 'Tha' pe dhyaan de.|Wahi jo tu office mein karta hai. Kuch nahi.|Tere sawaal ka jawaab na dene ki taiyaari.|Sochne ka natak. Tu bhi kar ke dekh, log izzat dete hain.|Teri life se to better hi kuch kar raha hoon.|Chain se baitha tha. Tujhse dekha nahi gaya.|Main jo bhi karun, promotion to tujhe bhi nahi mil raha.|Bhagwan se poochh raha tha ki aur kitna sehna hai. Itne mein tu aa gaya.",
"going": "Jahan tera network na aaye.|Tere sawaalon se door. Ticket ek hi li hai.|Kahin bhi. Shart bas itni hai ki tu wahan na ho.|Rasta bata dunga to tu bhi aa jayega. Phir jaane ka fayda?",
"where_live": "Wahan, jahan bina bataye koi nahi aata. Ab samajh gaya?|Udhaar wale bhi yahi poochh rahe the.|Teri soch se bahut door.|Pata bata dun? Phir tu Sunday ko lunch pe aa jayega.",
"age": "Itni ki teri bakwas jhel sakun.|Itni hai ki shaadi ka sawaal chubhne laga hai.|Aadhaar mein kuch aur, biodata mein kuch aur.|Mere umar ke log tujhse baat nahi karte. Main hi phas gaya.",
"name": "Naam Faltu, kaam faltu, aur ab tu bhi mil gaya. Set poora.|Naam se kya hoga? Bulane pe to main waise bhi nahi aata.",
"food": "Khaya. Tujhse poochha isliye nahi ki tu maang leta.|Haan. Ab yeh mat bolna 'akele akele'. Haan, akele akele.|Khaya kya, dost ki shaadi mein plate teen baar badli.|Bhookha hota to tujhse itni tameez se baat karta kya?|Kha liya. Tere liye sirf bartan bache hain, aa ja.",
"marry": "Shaadi? Khushi se dushmani hai kya teri meri?|Jab ladki wale mera kaam poochhna band kar denge.|Main azaad hoon. Shaadi-shuda dost abhi bhi mujhe jal ke dekhte hain.",
"salary": "Itni ki mahine ki 3 tareekh ko main phir se gareeb.|Batayi to tu udhaar maangega, chhupayi to rishtedaar daya karenge.",
"gender": "Itna jaan le ki bill dono soorat mein tu dega.|Rakhi bhi mat laana, gulab bhi mat laana. Khaana le aa.",
"secret": "Tujhe bataun? Kal tak poore mohalle ki aunty jaan jayengi.|Mera raaz yeh hai ki main teri baat sun hi nahi raha tha.",
"money": "Paise? Tune number galat lagaya hai, yeh gareebon ki line hai.|De dun? Haan. Tere sapne mein. Aankh band kar.|Mere khaate mein itne kam hain ki bank ne sympathy card bheja.|Pichhle wale kab dega? Ab chup kyun ho gaya?",
"bored": "To mere paas kyun aaya? Main joker hoon kya? Achha, haan hoon.|Bore? Apni purani photo dekh. Hasi bhi aayegi, rona bhi.|Mummy ko bol 'main khaali hoon'. Agle do ghante bore nahi hoga.|Teri shakal dekh ke sheesha bhi bore ho gaya hoga.",
"my_marriage": "Hogi. Dulha dulhan maan jaayein bas.|Kundli mein likha hai: 'pehle kamra saaf kar'.|Jis din tu bina poochhe bartan dhoyega.|Pandit ji ne teri photo dekhi aur dakshina wapas kar di.",
}.items():
    KHAAS[_k] = KHAAS.get(_k, []) + _l(_v)

# Ghar walon par: (kaun, kya) -> akeli poori lines
GHAR = {k: _l(v) for k, v in {
("mummy", "doing"): "Tera phone chheenne aa rahi hain. Teen, do, ek.|Teri almaari khol di hai. Bhaag ja yahan se.|Sharma aunty se tere marks chhupa rahi hain.|Chappal pehen nahi rahi, utaar rahi hain. Samajh ja.|Tere liye rishta dekh rahi hain. Ladki wale has rahe hain.|Dhoondh rahi hain woh cheez jo tune todi thi.",
("mummy", "where"): "Jahan tu sabse kam chahta hai: theek tere peeche.|Rasoi mein. Khaali haath mat jaana, bartan milenge.",
("mummy", "how"): "Theek hain, jab tak tera kamra nahi dekha.|Tujhe jhel rahi hain na, isse bada bravery award kya hoga.",
("papa", "doing"): "Tera result dhoondh rahe hain. Tune fridge ke upar rakha hai na?|Bijli ka bill aur teri shakal, baari baari dekh rahe hain.|Mechanic ko sikha rahe hain ki uska kaam kaise karna hai.|Soch rahe hain ki galti kahan hui. Tujhe hi dekh rahe hain.",
("papa", "where"): "Drawing room mein. Chehre pe 'aaj baat karni hai' wala look hai. Mat ja.|Gate pe. Tu jis time aaya tha, woh note kar rahe hain.",
("papa", "how"): "Khush the. Phir tera kharcha dekh liya.",
("dost", "doing"): "Tere screenshot group mein daal raha hai.|'Bas nikal gaya' bol ke abhi bistar mein hai.|Wahi jo tu soch raha hai. Tere bina party.",
("partner", "doing"): "Tera last seen dekh rahi nazrein. Sambhal ke reply karna.|Tumhara reply na aane ka hisaab bana rahe hain. Saal bhar ka.",
("boss", "doing"): "Tera appraisal mitaa raha hai. Rubber bhi office ka hai.|Meeting bula raha hai, is baat pe ki itni meeting kyun hoti hain.",
("bhai", "doing"): "Teri cheez use kar raha hai aur tujhse hi chhupa raha hai.|Mummy ko teri shikayat type kar raha hai.",
("behen", "doing"): "Tere saare raaz ki PDF bana rahi hai.|Tera charger leke gayab hai. Case close.",
("padosi", "doing"): "Khidki se tujhe dekh raha hai. Haath hila de.|Tera wifi chala raha hai. Speed kam lagi na aaj?",
}.items()}

# Sawaal ke shabd ke hisaab se
KISM = {k: _l(v) for k, v in {
"why": "Kyun ka to main bhi nahi bataunga.|'Kyun' ke alag paise lagte hain.|Kyun kyun kyun. Chaar saal ka hai kya tu?|Main kyun bataun kyun?|Har baat mein kyun ghusana zaroori hai?|Tujhe jaan ke kya karna hai?|Yeh jaan ke kaunsa medal milega tujhe?|Main jaj hoon kya jo wajah bataun?",
"how": "Haath pakad ke sikhaun kya?|Sab main hi bataun? Tu kya karega phir?|Main tera ustaad hoon kya?|Khud kar ke dekh, mujhe mat ghaseet.|Muft mein seekhna hai sab?|Pehle fees nikaal.|Itna aata to main yahan tujhse baat kar raha hota?|Kaise ka jawaab: mujhse poochhe bina.",
"when": "Calendar hoon kya main?|Ghadi pehen le bhai.|Jab hoga tab dikh jayega na, itni jaldi kya hai?|Main secretary hoon kya tera?|Muhurat nikalwana hai kya mujhse?|Mujhe bata ke thodi hoga.|Tareekh yaad rakhne ki salary deta hai mujhe?",
"where": "Dhoondh le na khud, aankhein kisliye di hain?|Main naksha hoon kya?|Meri jeb mein to nahi hai.|Mujhe kya pata, maine chhupaya hai kya?|Khoya paaya vibhag hoon kya main?|Pair hain na tere? Chal ke dekh.",
"who": "Janganana karne nikla hoon kya main?|Sabka hisaab main rakhun?|Main thaanedaar hoon kya?|Jo bhi ho, tujhe usse kya lena?|Mera chacha to nahi hai, bas itna pata hai.|Main sabko jaanta hoon kya?",
"howmany": "Gin ke dun kya ek ek?|Khud gin le, ungliyan kisliye hain?|Main munim hoon kya?|Taraazu le ke baitha hoon kya main?|Jitna bhi ho, tera to nahi hai.",
}.items()}

# "sunao / batao / kar do": hukum
HUKUM = _l("""Hukum chala raha hai?|Naukar rakha hai kya mujhe?|'Please' bolna school mein nahi sikhaya?|Aur kuch, maharaj?|Pehle ek chai pila, phir hukum chala.|
Tu khud kyun nahi karta?|Main baitha hoon, mujhse nahi uthaya jayega.|Remote hoon kya main jo button dabaya?|Raja hai kya tu kahin ka?|Pair bhi daba dun saath mein?|
Aaj chhutti hai meri.|Mera mood tere baap ka naukar nahi hai.|Itna order to hotel mein bhi nahi dete log.|Haan haan, aur kaam hi kya hai mujhe.|Salary bhej pehle.""".replace("tere baap ka naukar", "kisi ka naukar"))

AAM = _l("""Nahi bataunga.|Tera naukar hoon kya?|Main kyun bataun?|Nahi bataunga, ja.|Mere paas aur koi kaam nahi hai kya?|Tujhe kya karna hai?|Phir aa gaya sawaal le ke.|
Dimaag mat kha yaar.|Mujhse poochh ke paida hua tha kya?|Subah se yahi sab chal raha hai.|Main hi mila tha tujhe?|Google mar gaya kya?|Pata hai, par bataunga nahi.|
Haan, bas yahi sunna baaki tha.|Uff. Phir ek sawaal.|Pehle 10 rupaye nikaal.|Kaam dhandha nahi hai kya tujhe?|Meri lunch break chal rahi hai.|Tu na, padosi ko pakad.|
Bol diya na, nahi bataunga.|Ab main yeh bhi bataun?|Sar dard kar diya tune.|Itne sawaal? Sasural mein aaya hoon kya main?|Kaun banega crorepati chal raha hai kya?|
Ek kaam kar, mat poochh.|Mujhe chhod, khud soch.|Yeh sawaal soch ke poocha ya nikal gaya?|Aaj kisi aur ka dimaag kha le.|Tune kal mujhe kya diya tha jo aaj bataun?|
Kaan pak gaye mere.|Main inquiry counter hoon kya?|Token le, line mein lag.|Bataunga. Agle janam mein.|Nahi. Bas nahi.|Itni mehnat padhai mein karta na.|
Mera sar hai, tarbooj nahi.|Tu interview lene aaya hai kya?|Chain se baithne nahi dega tu.|Haath jodta hoon, bas kar.|Phone rakh de, dono khush rahenge.|
Main bhi thak jaata hoon yaar.|Tujhe bataun? Tujhe? Haha.|Ab isme bhi main hi phasun?|Bada aaya poochhne wala.|Ruk, pehle gussa kar lun.|Mujhe sone de yaar.|
Yeh poochhne ke liye itna type kiya?|Pichhla sawaal bhool gaya kya tu?|Main thekedaar hoon kya iska?|Wah, ab yeh bhi meri zimmedaari.|Teri mummy ne bola tha mujhe tang karne ko?|
Hey bhagwan, isko bhi abhi aana tha.|Kis janam ka badla le raha hai?|Bolne ke bhi paise lagne chahiye.|Mujhe laga koi zaroori baat hogi.|Aur koi nahi mila subah se?""")

# Poochha nahi, bataya
BATAYA = _l("""To main kya karun?|Achha. To taali bajaun?|Mujhe kyun bata raha hai?|Haan to? Main kya karun ab?|Yeh sunane ke liye jagaya mujhe?|Meri galti hai kya isme?|Ab yeh bhi mujhe hi sunna tha.|
Diary khareed le bhai.|Main tera radio hoon jo sunta rahun?|Theek hai, sun liya. Ab?|Poochha maine?|Mujhe laga lottery lagi hai teri.|Phir aa gaya apni kahani le ke.|Itna bol ke mujhse kya chahiye?|
Case likhun kya thaane mein?|Mera kandha free ka hai kya?|Aur main yahan khaali baitha hoon na.|Breaking news samajh ke bola kya?""")

SAWAAL = re.compile(r"\b(ky[au]|kyun|kyu|kyon|kaise|kaisa|kaisi|kab|kahan|kaha|kaun|kaunsa|kaunsi|kitn[aei]|kis|kisne|kisko|what|why|how|when|where|who|which|can|will)\b")
HUKUM_RE = re.compile(r"\b(sunao|suna|batao|bata|bataiye|do|dedo|karo|kardo|sikhao|dikhao|bhejo|likho|banao|gao|bolo|tell|give|send|sing|hasao)$")
# In baaton par chidhna theek nahi
NARAM = re.compile(r"\b(bimaa?r|beema?r|hospital|aspatal|dard|bukhaa?r|operation|chot|accident|ro raha|ro rahi|rona|akela|akeli|dukhi|udaas|pareshan|darr?|tension|cancer|heart|dawai|doctor|"
                   r"karz\w*|qarz|karja|divorce|talaq|talaak|fraud|scam|thag\w*|leak|blackmail|ragging|bully\w*|chidha(te|ti|ta)|gaali|gali det[aei]|neend nahi|mot[aiu] ho\w*|kaal[aiu] ho\w*|badsurat|kisi kaam k[aei] nahi|bekaar hoon|haar ga[iy]\w*|fail ho\w*|naukri (chali|chhoot|gayi)|(job|naukri|kaam) nahi (mil|lag)\w*|nikaal diya|chhod (diya|di|gaya|gayi|ke)|doob ga\w*|"
                   r"pasand nahi|nafrat|ignore|breakup|maar(ta|te|ti)|sad|depress\w*|sick|gum ho|mar gay[aie]|guzar|sorry|maaf\w*)\b")
# Yahan sawaal nahi, dua salaam hai
CHHODO = {"greet", "bye", "thanks", "laugh", "ack", "yes", "no", "sad", "unwell", "user_name", "love", "love_me", "madad", "scene", "andaaz", "angry", "mera_birthday"}
