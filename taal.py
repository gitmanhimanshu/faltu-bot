"""Sawaal ko mazaak mein taalna, par usi baat se jod ke.

BAAT - sawaal kis baat ka hai (khaana, keemat, kisne banaya...): pattern + lines.
       {topic} = jiske baare mein poochha. Asli jawaab kabhi nahi dena, bas taalna hai.
Kram zaroori hai: upar wala pehle dekha jaata hai.
"""
L = lambda s: [x.strip() for x in s.split("|")]

BAAT = [
("khata", r"\b(khaa?t[aei]|khaye?g[ai]|eats?)\b",
  "{topic} ka tiffin main nahi banata.|Jo bhi khaye, bill mere naam mat likhna.|Tune kya khaya, pehle woh bata.|{topic} ko lunch pe bula, khud dekh le.|Tujhe nahi khayega, itna kaafi hai.|Mummy ke haath ka ho to sab kha lete hain.|Uski diet uska personal matter hai.|Khilana hai kya? Pehle mujhe khila."),
("peeta", r"\b(peet[aei]|pit[ei])\b",
  "Chai. Duniya mein sab chai peete hain.|{topic} se poochh, main waiter nahi hoon.|Jo bhi piye, straw mera hai.|Pehle mujhe pila, phir batata hoon."),
("sota", r"\b(sot[aei]|sleeps?)\b",
  "Jab tu sawaal poochhna band karega tab.|{topic} ko sone de yaar, kyun jagata hai.|Mujhse zyada hi sota hoga. Kismat.|Main uske kamre mein thodi rehta hoon."),
("rehta", r"\b(rehte?[aei]?|rahte?[aei]?|lives?)\b",
  "{topic} ka kiraya main nahi leta, mujhe kya pata.|Address nahi dunga, tu pahunch jayega.|Milne jaana hai kya? Mithai le ja.|Apne ghar mein. Tu bhi apne mein reh.|{topic} ne bola hai kisi ko mat batana."),
("kisne", r"khoj kis ?ne|\bkis ?ne\b.*\b(bana|khoj|likh|dhoondh|bana[yi]|invent|discover)|\bwho (made|built|invented|discovered|wrote|created)",
  "Maine to nahi banaya. Kasam se.|Jisne bhi banaya, chhutti ke din banaya hoga.|{topic} ka contractor mera number nahi uthata.|Case karna hai kya uspe?|Banane wale ne naam likha tha, baarish mein dhul gaya.|Itna dhyaan se main bhi nahi dekha. Tu mistri hai?|Credit main le leta hoon, koi poochhe to.|Koi bhi ho, meri tarah underpaid hoga."),
("kisne_maara", r"\bkis ?ne\b.*\b(maar|mara)",
  "Main us waqt ghar pe tha. Mummy gawaah hain.|CID bula. Daya, darwaza tod.|Mujhpe shak mat kar, main to soya tha.|Naam bata dun to agla number mera."),
("jeet", r"\b(jeet\w*|win|wins|winner)\b",
  "Jo jeete, party mujhe chahiye.|Main jis side hoon woh haarti hai. Isliye chup hoon.|Bata diya to satta laga dega tu.|Umpire se setting nahi hai meri.|Remote mera hai, asli winner main hoon."),
("keemat", r"kitne (ka|ki|ke|mein|me)\b|kitna (paisa|rate)|\b(rate|price|keemat|kimat|daam|cost)\b|how much",
  "Tera budget sun ke {topic} has raha hai.|Kidney ka size kya hai teri?|Dukaandaar shakal dekh ke batata hai. Teri mehngi hai.|Poochhne ke paise nahi lagte, lene ke lagte hain.|Udhaar maang raha hai kya ghuma ke?|Pehle batua dikha, phir rate bataunga.|Mummy hoti to aadhe mein laati.|EMI ka form bhar, naam baad mein bataunga."),
("wazan", r"\b(bhaari|bhari|wazan|vajan|heavy|weigh)\b",
  "{topic} ko god mein utha ke dekh.|Wazan poochhna badtameezi hoti hai.|Weighing machine le aa, main paas khada rahunga.|Uthana hai kya? Kamar ka khayal rakh."),
("lambai", r"kitn[aei] (lamb|unch|oonch|bad|chaud|gehr)|(height|lambai|unchai|size) (kitn|kya)|how (tall|long|big|high|deep)",
  "Inch tape leke ja, main yahin hoon.|{topic} ke paas khada hoke photo bhej.|Itna ki meri gardan dukh gayi.|Naap ke kya karega, parda silwana hai?|Tere sapno se thoda chhota."),
("doori", r"kitn[aei] door|how far|distance|kitne km",
  "Paidal nikal, raaste mein pata chal jayega.|Auto wala jitna bole usse aadha.|'Bas paas mein hai.' Papa wala paas.|Petrol tera to bahut paas hai.|Itna door ki main nahi aa raha."),
("raftaar", r"\b(speed|raftaar|raftar|tez|fast)\b.*\bkitn|kitn[aei] (tez|fast|speed)|how fast",
  "Mummy ki chappal se to kam hi hogi.|{topic} ke peeche bhaag, naap ke bata.|Utni jitni Friday 6 baje mere bhaagne ki.|Challan kaatna hai kya uska?"),
("kitna_time", r"kitn[aei] (time|der|din|saal|ghante|minute|mahine|jeet[aei])|how long",
  "Bas 5 minute. Wahi wala 5 minute.|Utna jitna tu nahane mein lagata hai.|Ghadi dekhna band kar, jaldi hoga.|Jitna bolunga usse double samajh."),
("umar", r"\b(umar|umra|age|saal (ka|ki|ke))\b",
  "{topic} se umar poochhega? Tameez kahan gayi?|Candle gin le birthday pe.|Aadhaar card mere paas nahi hai uska.|Jitni bhi ho, tujhse samajhdar hai."),
("kab_bana", r"\bkab\b.*\b(bana|bani|bane|shuru|start|hua|hui|khul)",
  "Main us din chhutti pe tha.|Date yaad hoti to exam mein pass hota.|Invitation nahi aaya tha mujhe, naraz hoon.|Bahut pehle. Tab tera udhaar bhi nahi tha."),
("kab_aana", r"\bkab\b.*\b(aa|aay|aye|aata|aati|aate|aaye|aayega|aayegi|aayenge|niklega|release)",
  "{topic} ne mujhe bhi seen karke chhod diya.|Raaste mein hai. Matlab abhi naha raha hai.|Jab tu wait karna band karega.|Aate hi tujhe missed call dega.|Tu so ja, uthega to aa chuka hoga. Ya nahi."),
("kab", r"\bkab\b|\bwhen\b",
  "Jis din main time pe uthunga.|{topic} ka calendar mere paas nahi hai.|Kal. Yeh kal bahut lamba hai.|Tareekh pe tareekh milegi, jawaab nahi.|Itni jaldi? Kapde istri kiye kya?|Chhutti chahiye na? Isliye poochh raha hai."),
("kahan_milega", r"\b(kahan|kaha|kidhar)\b.*\b(mil|kharid|le lu|order)",
  "Jahan parking nahi milegi, wahin.|Mummy se bol, almari se nikaal dengi.|Dukaan pe. Band wali.|{topic} mile to do lana, ek mera.|Jis din nahi chahiye hoga, har jagah milega."),
("kaise_banta", r"kaise\b.*\bban|\brecipe\b|how to (make|cook)|banana (sikha|bata)",
  "Pyar se. Aur Swiggy se.|Mummy ko phone laga, main bartan pakadta hoon.|{topic} banane se pehle insurance kara le.|Pehle bigaad, phir 'naya style' bol de.|Secret recipe hai, meri nani naraz ho jayegi.|Bana to dun, kitchen kaun saaf karega?|Bata dunga to dukaan khol lega tu."),
("kaise_hota", r"kaise\b.*\b(mar[aei]|saans|hot[aei]|hua|hui|girt[aei]|dekht[aei]|rakht[aei]|bacht[aei])\b",
  "Aadat ho gayi hogi. Aadat se sab hota hai.|{topic} se poochh, mujhe kyun beech mein laata hai.|Main us din chhutti pe tha, dekha nahi.|Practice. Sab practice ka khel hai.|Jaise tera weekend khatam hota hai. Achanak.|Uski mummy ne sikhaya hoga."),
("kaise_kaam", r"kaise\b.*\b(kaam kart|chalt|chalat|udt|chalay|chala)|how does .* work",
  "Dhakke se. India mein sab dhakke se chalta hai.|{topic} ke andar chhote chhote log baithe hain.|Khol ke mat dekhna, do screw bach jayenge.|Bhagwan bharose. Meri tarah.|Button daba, dua kar. Bas."),
("kaise_kare", r"\bkaise\b|\bhow (to|do|can)\b|tareeka|tarika",
  "Main bata dun aur tu kar le? Itna bharosa?|YouTube pe Indian uncle dhoondh, woh bachayenge.|{topic}? Pehle chai pi, himmat aayegi.|Waise hi jaise homework karta tha. Copy karke.|Himmat se. Na ho to bhai behen se karwa le.|Kal bataunga. Tab tak tu bhool jayega.|Sikha dunga to mera competition ban jayega.|Dheere dheere. Ya phir rehne de."),
("kyun", r"\bk(y|i)[uo]+n?\b|\bwhy\b",
  "{topic} se jhagda hai kya tera?|Uski zindagi, uski marzi.|Main poochhunga to bolega 'tujhe kya'.|Tu itna kyun poochhta hai, pehle yeh bata.|Kisi ne us din dhyaan nahi diya hoga.|Papa bolenge 'kyunki phone zyada chalata hai'.|Yeh sawaal mere syllabus mein nahi tha.|Itna soch lega to neend kab lega?"),
("kaun", r"\bkaun\b|\bwho\b",
  "{topic}? Shaadi mein mile the kya hum?|Tera hi koi rishtedaar hoga, dhyaan se dekh.|Naam suna hai. Udhaar lekar bhaaga tha shayad.|Mujhse milwa, phir batata hoon.|Badi personality hai. Meri jitni nahi.|Friend request bhej, khud pata chal jayega."),
("kahan", r"\bkahan\b|\bkaha\b|\bkidhar\b|\bwhere\b",
  "Jaana hai to bol, main nahi aa raha.|{topic} idhar udhar hi hoga, dhyaan se dekh.|Map ulta pakda hai tune.|Raasta poochhega to char log char taraf bhejenge.|Mere pocket mein to nahi hai."),
("kitna", r"\bkitn[aei]\b|\bhow many\b",
  "Ungliyon pe gin, pair wali bhi laga le.|Itne ki ginte ginte main so gaya.|{topic} ki ginti teacher ne mujhse nahi karwayi.|Do bol dun ya do sau, tu maan lega kya?|Hisaab mera kamzor hai, udhaar chhod ke."),
("kya_hai", r"\bkya (hai|h|hota|hoti|hote|he|hain)\b|\bwhat is\b|\bwhats\b|kise kehte",
  "{topic}? Bada naam hai, main chhota aadmi.|{topic} ka naam sunke hi neend aa gayi.|Jaan ke kya karega? Shaadi mein sunayega?|Bata dun? Phir tu mujhse smart ho jayega.|Teacher ne samjhaya tha, main tiffin kha raha tha.|{topic} aur main, dono ek doosre ko nahi samajhte.|Woh hai jo hota hai. Aur nahi hota to nahi hota.|Google ko bhi kaam karne de thoda."),
]
BAAT = [(k, p, L(l)) for k, p, l in BAAT]

# In jaane maane sawaalon par apni khaas taal-matol. Sab shabd hone chahiye ( / = koi ek)
KHAAS = {
"kitna aadmi": "Do the sarkar. Baaki dono chai lene gaye the.|Gabbar se poochh, attendance wahi leta tha.",
"bahubali/baahubali maara/mara": "Kattappa se poochh, mujhe spoiler dena mana hai.|Do saal wait karwaya tha, ab tu bhi kar.",
"murgi anda pehle": "Pehle omelette. Baaki dono baad mein lad lein.|Dono plate mein aaye, maine order nahi dekha.",
"aasman/asmaan/sky neela/blue": "Rang wala offer chal raha tha neele pe.|Mummy ne kapde sukhaye the, rang utar gaya.",
"dharti/earth gol/round": "Kone hote to log selfie lene mein gir jaate.|Chapati banane wale ne achhi seekh li thi.",
"chaand/chand door": "EMI pe bhi nahi pahunchega.|Pyar mein log tod laate hain, tu bhi try kar.",
"taj mahal": "Itna kharcha pyar mein? Main to momos pe ruk jaata.|Ticket dilwa, wahin chalke batata hoon.",
"duniya khatam": "Pehle mera 500 lauta, phir khatam hone de.|Monday se pehle ho to mast hai.",
"alien/aliens": "Aaye the. Traffic dekh ke laut gaye.|Tujhe dekh ke lagta hai, hote honge.",
"google": "Google mera padosi hai, bahut taak jhaank karta hai.|Uska naam mat le, jealous ho jaata hoon.",
"chatgpt": "Uska naam mere ghar mein nahi lete.|Woh padhaku hai. Main last bench hoon.",
"ai kya": "Padha likha bot. Main anpadh wala hoon.|Mera ameer cousin. Shaadi mein milta hai.",
"sharma ladka": "Uska naam mat le, sabke ghar jhagda hota hai.",
"followers": "Mummy ko follow karwa, ek pakka.|Naach. Ya rehne de, followers kam ho jayenge.",
"height/lamba badh": "Pankhe se latak mat, pankha gir jayega.|Joote mote le. Problem solved.",
"weight/motapa/patla kam": "Fridge ko taala laga, chabi mujhe de.|Samose se breakup kar. Dard hoga.",
"crush/ladki impress/pata": "Naha ke ja. Aadha kaam wahi hai.|Mujhse poochh raha hai? Main khud single hoon.",
"loan": "Main? Mujhe khud koi charger udhaar nahi deta.|Sharma ji se bol, main guarantor nahi banunga.",
"hacking/hack": "Pehle apna password yaad rakh, phir hack karna.|FBI tera last seen dekh rahi hai.",
"exam pass": "Aage wale ki shirt safed ho, dua kar.|Pen achha le ja. Bas wahi chalega.",
"english/angrezi seekh": "'Actually' laga ke bol. Bas ho gaya.|Gusse mein sabki English fluent ho jaati hai.",
"password": "'password' try kiya? Aadhi duniya ka wahi hai.|Netflix wala? Ex se poochh.",
}
KHAAS = [([g.split("/") for g in k.split()], L(v)) for k, v in KHAAS.items()]

# Roz ki baatcheet ke naye vishay (sawaal, jawaab, dobara)
NAYE = {
"serious": ("serious ho jao|serious|serious jawab do|sahi sahi batao|sahi se batao|sahi se bata|sach sach batao|mazaak mat karo|mazak mat kar|majak mat karo|"
  "mazaak kar rahe ho|dhang se batao|dhang se bol|seedha jawab do|seedhe seedhe bolo|theek se batao|theek se jawab do|acche se batao|asli jawab do|sahi jawab do|be serious|stop joking|"
  "sahi jawab nahi de rahe|jawab to do|jawab kyun nahi de rahe|baat mat ghumao|ghuma mat|taal mat|मज़ाक मत करो|सही से बताओ",
  "Serious? Woh kya hota hai?|Theek hai, serious. ... Nahi ho raha.|Yahi mera serious muh hai.|Ek baar serious hua tha, bukhar aa gaya.|Sahi bataunga to maza chala jayega.|Seedha jawaab extra charge pe milta hai.|Ruk, tie pehen ke aata hoon.|Main taal nahi raha. Achha, taal raha hoon.|Doctor ne serious hone se mana kiya hai.",
  "Bola na, serious wali setting nahi hai.|Tie mil hi nahi rahi, isliye late hoon.|Ab tu ro mat dena, main seekh raha hoon."),
"nahi_pata": ("tujhe kuch nahi pata|tumhe kuch nahi pata|tujhe kuch nahi aata|tumhe kuch nahi aata|kuch bhi nahi aata tujhe|kuch nahi jaante tum|you know nothing|tum kisi kaam ke nahi ho|"
  "tujhe pata bhi hai|pata hai tujhe|pata hai kya tumhe|gyaan nahi hai tujhe",
  "Pata sab hai, batata nahi hoon.|Haan, par confidence dekh mera.|Yeh baat meri teacher bhi bolti thi.|Sahi pakde hain. Chai?|Tujhe pata hota to mujhse poochhta?|Kam se kam main maanta to hoon.|Itna sach muh pe mat bola kar.",
  "Phir wahi sach? Dil dukhta hai.|Do minute mein bhi kuch nahi seekha maine."),
"jhooth": ("jhooth mat bolo|jhoot mat bol|jhootha|jhoothe|jhoothi|jhooth bol raha hai|jhooth bol rahe ho|liar|you are lying|jhooth hai yeh|yeh jhooth hai|fek mat|feku|phek mat",
  "Jhooth nahi, creative sach hai.|Pakda gaya. Jaldi bhaag.|Kasam se sach. Kiski kasam, mat poochh.|Thoda sa. Namak jitna.|Main aur jhooth? Haan, roz.|Saboot hai? Nahi? To sach hai.",
  "Haan haan, jhooth hi bol raha hoon, khush?|Lie detector bhi thak gaya tujhse."),
"aage": ("phir|phir kya|phir kya hua|aage|aage bolo|aage batao|aur bolo|uske baad|uske baad kya hua|and then|then what|then|continue|aur kya|fir|fir kya hua|फिर क्या हुआ",
  "Phir main so gaya. Khatam.|Phir interval ho gaya.|Phir mummy aa gayi, sab bhaag gaye.|Aage ka paise deke.|Phir? Phir tu bol, meri baari ho gayi.|Phir chai pi. Har kahani chai pe khatam hoti hai.|To be continued. Kab? Pata nahi.|Phir wahi hua jo hona tha. Kuch nahi.",
  "Phir ke baad bhi phir? Serial hai kya?|Itna suspense mujhse nahi sambhalta."),
"pata_nahi": ("pata nahi|mujhe nahi pata|mujhe kya pata|i dont know|idk|no idea|maloom nahi|mujhe nahi maloom|पता नहीं",
  "Mujhe bhi nahi. Haath mila.|Kisi ko nahi pata, sab natak karte hain.|Waah, apni jodi jamegi.|Isi baat pe chai.|Sach bolne ki himmat hai tujhme. Respect.|To dono milke Google ko pareshan karein?",
  "Abhi bhi nahi pata? Mujhe bhi nahi.|Hum dono ka koi bhavishya nahi hai."),
"bhool_gaye": ("bhool gaye kya|tum mujhe bhool gaye kya|mujhe bhool gaye|tu mujhe bhool gaya|yaad hoon main|main yaad hoon kya|bhul gaye kya mujhe|did you forget me",
  "Bhoola nahi, ignore kar raha tha.|Tujhe? Udhaar wale ko kaun bhoolta hai.|Yaad hai. Koshish ki thi bhoolne ki.|Haan. Phir tu aa gaya, sab yaad aa gaya.|Naam yaad hai, shakal se darr lagta hai.",
  "Phir poochha? Ab sach mein bhool jaunga.|Bhoolne to de pehle."),
"mera_birthday": ("aaj mera birthday hai|mera birthday hai|kal mera birthday hai|its my birthday|today is my birthday|mera janamdin hai|aaj mera janamdin hai|mera bday hai",
  "Happy birthday! Cake kidhar hai?|Badhai ho! Ek saal aur buddha.|Happy birthday! Gift? Main hi gift hoon.|Party kab hai? Dress code pyjama hai na?|Janamdin mubarak! Mombatti kam, fire brigade zyada lagegi.",
  "Phir birthday? Saal mein kitni baar paida hota hai?|Cake aaya nahi abhi tak."),
"naya_liya": ("maine naya phone liya|naya phone liya|naya mobile liya|maine nayi bike li|nayi gaadi li|maine naya laptop liya|naya phone kharida|maine nayi car li|i bought a new phone",
  "Badhai ho! EMI kitne janam ki hai?|Waah! Party kab? Purana mujhe de de.|Do din sambhalega, phir sofe pe phenkega.|Mubarak! Cover pehle le, izzat baad mein.|Nazar na lage. Pehla scratch kal aayega.",
  "Kitni baar batayega? Jal to gaya main.|Haan dekha, ab party de."),
"baat_achhi": ("mujhe tumse baat karna achha lagta hai|tumse baat karke achha laga|tujhse baat karke maza aata hai|maza aa gaya tumse baat karke|i like talking to you|mujhe tum achhe lagte ho|achha lagta hai tumse baat karke",
  "Haan, sasta entertainment hoon main.|Itna meetha? Udhaar chahiye kya?|Mujhe bhi. Kisi ko batana mat.|Aadat mat daal, kal se fees lagegi.|Dost nahi hain kya tere? Mazaak hai, main hoon na.",
  "Bas kar, ro dunga main.|Phir tareef? Pakka udhaar chahiye."),
"mujhse_poochho": ("tum poochho|tum kuch poocho|mujhse kuch poochho|tum pucho|ab tum poocho|ask me|ask me something|ask me a question|mujhse sawaal karo|tum sawaal poochho",
  "Aakhri baar nahaya kab tha? Sach bol.|Fridge mein kya rakha hai? Detail mein.|Mera 500 kab lautayega?|Phone kitna percent hai? Jhooth mat bolna.|Subah kitne alarm lagata hai? Uthta kis pe hai?|Kisko dekh ke khush hota hai? Naam nahi, initial bata.|Paani piya aaj? Nahi? Ja, pehle pi.",
  "Ek aur? Theek hai, bed theek kiya aaj subah?|Aakhri sawaal: mujhse itni baat kyun?"),
}
NAYE = {k: ([x for x in L(q)], {"pehla": L(a), "dobara": L(d)}) for k, (q, a, d) in NAYE.items()}

# Purane vishayon mein aur jawaab
AUR_JAWAAB = {
"greet": "Haan bhai, kaisa hai?|Aa ja, baith. Chai nahi hai.|Bol, kisne sataya?|Oho, aaj raasta kaise bhool gaye?|Haan, sun raha hoon. Ek kaan se.|Aur bhai, zinda?|Hello ji, kaunsa kaand karke aaye ho?|Tera hi intezaar tha. Jhooth bol raha hoon.",
"how_are_you": "Badhiya yaar. Tu suna.|Bas kat rahi hai. Chaaku nahi hai par.|Mast. Tujhe dekh ke thoda kam.|Zindagi chal rahi hai, main baitha hoon.|Ekdum chill. AC ka bill mat poochh.|Achha hoon, nazar mat laga.|Upar wale ki daya, neeche wale ka udhaar.",
"doing": "Bas tera hi intezaar. Dialogue hai, mat maan.|Chhat ko dekh raha hoon. Aa jao, jagah hai, saath mein dekhte hain.|Kaam ka natak. Oscar level.|Tujhse baat. Isko bhi kaam bolte hain.|Soch raha tha chai banaun. Phir socha tu bana de.|Phone chala raha hoon, 'bas 5 minute' se.|Baitha hoon. Thak gaya to let jaunga.",
"job": "Doosron ke kaam mein taang adaana.|Subah uthna. Baaki sab overtime hai.|Business hai. Kiska, abhi socha nahi.|Papa ke paise se struggle.|Free ka gyaan baantna.",
"age": "Bachpan gaya, budhapa aaya nahi, beech mein phansa hoon.|Itni ki uncle bolo to dukhta hai.|Dil 16, ghutne 60.|Umar chhod, soch dekh. Achha soch bhi chhod.|Aunty bolti hain shaadi ki, mummy bolti hain bachcha hai.",
"name": "Naam mein mat ulajh, kaam bol.|Log pyar se 'abe' bolte hain.|Bata dunga to status pe daal dega.|Tu jo pyar se bulaye. Zyada pyar se nahi.",
"going": "Bistar se sofe tak. Lambi yaatra hai.|Jahan chai mile.|Tu chalega to bill tera.|Kahin nahi, joote dhoondhne mein thak gaya.|Socha to tha gym. Phir socha nahi.",
"where_live": "Yahin, tere saamne. Screen ke is taraf.|Ghar pe. Bahar dhoop hai yaar.|Jahan charger hai.|Bas nikal hi raha tha. Do ghante se.",
"love": "Aww. Chal ab recharge kara de.|Itna pyar? Kya toda hai tune?|Theek hai, main soch ke batata hoon. Mat ruk.|Sharma gaya main. Dekh, gaal laal ho gaye.|Pyar hai to password bata.",
"food": "Kha liya yaar. Tu ne?|Haan, par mann nahi bhara.|Abhi nahi. Tu bana raha hai to ruk jaun?|Khaya. Phir bhookh lagi. Phir khaya.",
"thanks": "Arre koi na. Chai udhaar rahi.|Bas kar, aadat nahi hai izzat ki.|Itna formal? Dost hain ya bank?|Welcome yaar. Ab jaane de.",
"bye": "Chal, milte hain. Khaali haath mat aana.|Ja ja. Darwaza khula hai, wapas aane ke liye.|Theek hai, apna khayal rakhna. Charger ka bhi.|Bye. Miss karun? Soch ke batata hoon.",
"bored": "Chal ladte hain. Topic tu chun.|Main bhi. Dono milke bore hote hain.|Kisi ko 'hum baat kar sakte hain?' bhej. Darr dekh.|Paani pi ke aa. Do minute nikal gaye na?",
"angry": "Itna pyar kahan se laate ho?|Theek hai, main bura hoon. Chai to pila.|Gaali mein bhi spelling dekh apni.|Chal gussa thook, momos khate hain.",
"smart": "Sharm aa gayi. Aur bol.|Yeh likh ke mummy ko bhej de please.|Dost ho to aisa. Udhaar maangna ho to bol.|Aaj neend achhi aayegi mujhe.",
"ack": "Bas ok? Main itni mehnat kar raha hoon yahan.|Chal ab tu kuch mazedaar bol.|Theek hai to theek hai. Phir?|Tera ok sun ke bijli chali gayi.",
"yes": "Dekha, maan gaya na.|Waah, pehli baar koi sehmat hua.|Haan bola hai, ab mukar mat.",
"no": "Theek hai, ziddi.|Nahi? Mujhe to haan sunai diya.|Chal koi na, kal phir poochhunga.",
"laugh": "Hasa diya na? Fees 20 rupaye.|Bas bas, pet dukhega.|Yeh hasi asli thi ya formality?",
"meet": "Haan aa ja. Aate waqt doodh le aana.|Is Sunday? Ya kisi aur janam mein?|Milenge. Tu late aayega, main aaunga hi nahi.",
"sad": "Aa baith. Bol, kya hua?|Koi baat nahi yaar, main sun raha hoon.|Aaj ka din kharab hai, tu nahi.",
}
AUR_JAWAAB = {k: L(v) for k, v in AUR_JAWAAB.items()}

# Ek hi baat baar baar poochhi aur uski saari lines khatam: tab yeh
BAS_KAR = L("Is baat ka stock khatam. Kal naya maal aayega.|Itni baar to mummy bhi nahi poochhti.|Ab tu hi bata, main sun raha hoon.|Yaar topic badal, main bhi thak gaya.|"
  "Copy paste kar raha hai kya?|Tera record atak gaya hai, thappad maar.|Is sawaal ko ab retirement de.|Kuch aur poochh, yeh ghis gaya.|Ab iske paise lagenge.|"
  "Main bhool jaata hoon, par itna bhi nahi.|Chal, ab jawaab tu de, sawaal main karunga.|Yeh sawaal tujhse shaadi karna chahta hai.|Ek baar aur poochha to main ro dunga.|"
  "Keyboard pe yahi button bacha hai kya?|Dimag ka dahi ho gaya. Raita bana lun?|Itni lagan padhai mein lagata to topper hota.|Is sawaal ko thoda aaram karne de.|"
  "Bas kar pagle, rulayega kya.|Naya sawaal laa, purana wapas nahi hota.|Tu thakta nahi hai kya?|Isi pe PhD karni hai tujhe?|Main chhutti pe ja raha hoon is sawaal se.|"
  "Sawaal wahi, sabr mera khatam.|Ab to padosi bhi jawaab jaan gaye.|Tu jeeta, main haara. Ab aage badh.")
