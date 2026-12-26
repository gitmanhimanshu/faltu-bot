"""Bot ka mood: chidha hua. "Nahi bataunga, tera naukar hoon kya?"

Sawaal ke asli joke ke aage (ya peeche) ek chidhi hui line lagti hai. Kis baat par poochha,
usi hisaab ki chidh pehle: khaane par "bawarchi hoon kya", raaste par "driver hoon kya".
Nayi line jodni ho to bas | laga ke likh do.
"""
import re


def _l(text):
    return [x.strip() for x in text.replace("\n", " ").split("|") if x.strip()]


# (sawaal mein yeh shabd, lines). Jo pehle mile.
VISHAY = [(re.compile(r"\b(" + p + r")"), _l(v)) for p, v in [
(r"khana|khaana|khaun|sabzi|roti|biryani|pizza|maggi|chai\b|coffee|recipe|paneer|samosa|momo|pakod|daal\b|banau|nashta|dinner|lunch|bhookh|bhook",
 "Main tera bawarchi hoon kya?|Dhaba khol rakha hai kya maine?|Menu card samjha hai mujhe?|Khaana tera, pet tera, sar mera kha raha hai.|Main kya kadhai le ke baitha hoon?|Waiter ko bula, mujhe kyun bula raha hai?|Halwai hoon main?|Mummy se poochh, main kyun bataun?"),
(r"kahan (hai|milega|milegi|jaun|jaye)|rasta|raasta|train|bus\b|flight|metro|delhi|mumbai|goa|ghoom|ghum|trip|auto\b|taxi",
 "Main tera driver hoon kya?|Conductor samjha hai mujhe?|Main kya chauraha pe khada hoon?|Nukkad wale paan wale se poochh, mera sar mat kha.|Gale mein board latka hai kya 'poochh taachh kendra'?|Railway inquiry nahi hoon main.|Main nahi le ja raha tujhe, pehle hi bol diya."),
(r"padh|exam|maths|school|college|result|homework|syllabus|teacher|marks|science|history|itihaas|bhugol",
 "Main tera tuition wala hoon kya?|Fees di thi tune mujhe?|Kitaab kisliye kharidi thi, chai rakhne ke liye?|School isiliye bheja tha kya papa ne?|Itna padha hota main to yahan baitha hota?|Class mein so raha tha aur ab mujhse poochh raha hai?"),
(r"mausam|barish|garmi|thand|sardi|dhoop|suraj|chand\b|chaand",
 "Main mausam vibhag hoon kya?|Khidki khol ke dekh na, haath toote hain kya?|Baadal mere rishtedaar hain kya?|Muh bahar nikaal, pata chal jayega.|Mujhse aise poochh raha hai jaise paani maine chhodna hai."),
(r"pais[ae]|udhaa?r|salary|loan|bank|emi\b|rupay|sona ka|share|crorepati|ameer|mehng",
 "Main tera bank hoon kya?|Munim rakha hai kya mujhe?|ATM ki shakal hai meri?|Paise ki baat pe mera phone kat jaata hai.|Tijori ki chaabi mere paas hai kya?|Pehle purana hisaab, phir naya sawaal."),
(r"shaa?di|rishta|dulha|dulhan|girlfriend|boyfriend|crush|propose|pyar|pyaar|\bgf\b|\bbf\b",
 "Main pandit hoon kya?|Rishte wali aunty samjha hai mujhe?|Mera khud ka theek nahi, tera kya bataun?|Meri shaadi karwa di jo teri ki chinta karun?|Dil tera, dimaag mera kyun kha raha hai?|Biodata le ke baitha hoon kya main?"),
(r"cricket|match|kohli|dhoni|football|ipl\b|khel|team\b|worldcup",
 "Main umpire hoon kya?|Commentary ke paise milte hain mujhe?|Maine kaunsa bat pakad rakha hai?|TV khol le bhai, mera sar kyun khol raha hai?|Selector hoon kya main?"),
(r"movie|film|picture|gaana|gana\b|hero|heroine|shahrukh|salman|serial|series",
 "Main cinema hall ka gatekeeper hoon kya?|Producer hoon kya main?|Ticket ke paise dega jo poochh raha hai?|Radio samjha hai kya mujhe?|Mera TV pehle hi mummy ke kabze mein hai."),
(r"phone|mobile|laptop|computer|wifi|internet|charger|whatsapp|instagram|app\b",
 "Main mobile ki dukaan hoon kya?|Mechanic bula, mujhe kyun bula raha hai?|Dukaan wale bhaiya hoon main?|Repair ka board laga hai kya mere muh pe?|Band karke chalu kar, aur mujhe bhi chhod de."),
(r"bike|car\b|gaadi|scooty|petrol|tyre|cycle",
 "Main garage wala hoon kya?|Haath mein paana dikh raha hai kya mere?|Petrol pump pe khada hoon main?|Driver rakha hai kya mujhe?"),
(r"sher\b|haathi|kutta|billi|bandar|machli|janwar|chidiya|gaay|machhar",
 "Main chidiyaghar ka chaukidaar hoon kya?|Usi se jaake poochh na, mujhe kyun beech mein laata hai?|Jungle mein rehta hoon kya main?|Mera uske saath uthna baithna nahi hai."),
(r"mummy|mammi|papa|dada|dadi|nani|bhai\b|behen|didi|chacha|mama\b|mausi|bua",
 "Ghar tera, jasoos main?|Tere ghar ka CCTV hoon kya main?|Awaaz laga ke poochh le, do kadam door honge.|Rishtedaar tere, sar dard mera?|Tere ghar mein kiraye pe rehta hoon kya main?"),
(r"boss|office|job\b|naukri|meeting",
 "Main tera HR hoon kya?|Office tera, tension meri?|Chai wala chhotu samjha hai mujhe office ka?|Overtime milega mujhe iska?|Tera manager hoon kya main?"),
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

# Sawaal ke shabd ke hisaab se
KISM = {k: _l(v) for k, v in {
"why": "Kyun ka to main bhi nahi bataunga.|'Kyun' ke alag paise lagte hain.|Kyun kyun kyun. Chaar saal ka hai kya tu?|Main kyun bataun kyun?|Har baat mein kyun ghusana zaroori hai?|Tujhe jaan ke kya karna hai?|Yeh jaan ke kaunsa medal milega tujhe?|Main jaj hoon kya jo wajah bataun?",
"how": "Haath pakad ke sikhaun kya?|Sab main hi bataun? Tu kya karega phir?|Main tera ustaad hoon kya?|Khud kar ke dekh, mujhe mat ghaseet.|Muft mein seekhna hai sab?|Pehle fees nikaal.|Itna aata to main yahan tujhse baat kar raha hota?|Kaise ka jawaab: mujhse poochhe bina.",
"when": "Calendar hoon kya main?|Ghadi pehen le bhai.|Jab hoga tab dikh jayega na, itni jaldi kya hai?|Main secretary hoon kya tera?|Muhurat nikalwana hai kya mujhse?|Mujhe bata ke thodi hoga.|Tareekh yaad rakhne ki salary deta hai mujhe?",
"where": "Dhoondh le na khud, aankhein kisliye di hain?|Main naksha hoon kya?|Meri jeb mein to nahi hai.|Mujhe kya pata, maine chhupaya hai kya?|Khoya paaya vibhag hoon kya main?|Pair hain na tere? Chal ke dekh.",
"who": "Janganana karne nikla hoon kya main?|Sabka hisaab main rakhun?|Main thaanedaar hoon kya?|Jo bhi ho, tujhe usse kya lena?|Mera chacha to nahi hai, bas itna pata hai.|Main sabko jaanta hoon kya?",
"howmany": "Gin ke dun kya ek ek?|Khud gin le, ungliyan kisliye hain?|Main munim hoon kya?|Ginti mein mera naam mat le.|Taraazu le ke baitha hoon kya main?|Jitna bhi ho, tera to nahi hai.",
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

# Joke ke peeche
PEECHE = _l("""Ab ja, dimaag mat kha.|Mil gaya jawaab? Nikal ab.|Ho gaya? Ab mujhe sone de.|Agla sawaal poochha to block.|Isse zyada nahi bataunga, naukar nahi hoon.|Bas, dukaan band.|
Ab dobara mat poochhna.|Itna bataya, yahi bahut hai.|Chal, ab pani pila.|Aur haan, yeh free tha. Agla nahi.|Khush? Ab jaa.|Bas kar, haath dukh gaye mere.|Fees counter pe jama kar dena.|
Ab padosi ka number de dun, usse poochh lena.|Mera kaam khatam, tera tu jaan.|Iske aage bola to phone switch off.|Chal hat, kaam karne de.|Aur poochhna hai to kal aana. Kal bhi chhutti hai.|
Itna to main mummy ko bhi nahi batata.|Ab muh mat bana, itna hi milega.|Tang mat kar ab.|Main ja raha hoon. Kahin nahi, bas gussa hoon.|Yeh aakhri baar tha. Kal bhi yahi bola tha.|Shukriya bhi nahi bolega, pata hai mujhe.""")

# Poochha nahi, bataya
BATAYA = _l("""To main kya karun?|Achha. To taali bajaun?|Mujhe kyun bata raha hai?|Haan to? Main kya karun ab?|Yeh sunane ke liye jagaya mujhe?|Meri galti hai kya isme?|Ab yeh bhi mujhe hi sunna tha.|
Diary khareed le bhai.|Main tera radio hoon jo sunta rahun?|Theek hai, sun liya. Ab?|Poochha maine?|Mujhe laga lottery lagi hai teri.|Phir aa gaya apni kahani le ke.|Itna bol ke mujhse kya chahiye?|
Case likhun kya thaane mein?|Mera kandha free ka hai kya?|Aur main yahan khaali baitha hoon na.|Breaking news samajh ke bola kya?""")

SAWAAL = re.compile(r"\b(ky[au]|kyun|kyu|kyon|kaise|kaisa|kaisi|kab|kahan|kaha|kaun|kaunsa|kaunsi|kitn[aei]|kis|kisne|kisko|what|why|how|when|where|who|which|can|will)\b")
HUKUM_RE = re.compile(r"\b(sunao|suna|batao|bata|bataiye|do|dedo|karo|kardo|sikhao|dikhao|bhejo|likho|banao|gao|bolo|tell|give|send|sing|hasao)$")
# In baaton par chidhna theek nahi
NARAM = re.compile(r"\b(bimaa?r|beema?r|hospital|aspatal|dard|bukhaa?r|operation|chot|accident|ro raha|ro rahi|rona|akela|akeli|dukhi|udaas|pareshan|darr?|tension|cancer|heart|dawai|doctor|"
                   r"pasand nahi|nafrat|ignore|breakup|maar(ta|te|ti)|sad|depress\w*|sick|gum ho|mar gay[aie]|guzar|sorry|maaf\w*)\b")
# Yahan sawaal nahi, dua salaam hai
CHHODO = {"greet", "bye", "thanks", "laugh", "ack", "yes", "no", "sad", "unwell", "user_name", "love", "love_me", "madad", "scene", "andaaz", "angry", "mera_birthday"}
