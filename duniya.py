"""Duniya bhar ke random sawaal.

AREAS - vishay: shabd + us vishay ki lines (kisi bhi sawaal par chalni chahiye)
DHAANCHA - sawaal ka dhaancha: "A ya B", "main X karun kya", "X kho gaya"...
{topic} = sawaal ka mukhya shabd, {a}/{b} = do cheezon mein se chuni aur chhodi hui
Naya area jodna ho to bas shabd aur 6-8 lines likh do.
"""
L = lambda s: [x.strip() for x in s.split("|")]

AREAS = {
"science": ("science gravity atom molecule electron light speed energy magnet black hole blackhole physics chemistry biology experiment scientist newton einstein oxygen hydrogen quantum dna cell volcano evolution vigyan photosynthesis pythagoras theorem formula radiation laser",
  "Science mein mera bhi 35 aaya tha.|Newton ne seb khaya hota to yeh sawaal na hota.|Lab mein maine beaker toda tha, tabse ban hai.|Diagram bana de, aadhe number pakke.|Yeh chapter chhod diya tha maine. Tune bhi na?|Science ka jawaab: 'depend karta hai'.|Teacher ne bola tha important hai. Tab so raha tha.|Einstein bhi yahin confuse hua hoga."),
"space": ("space chand chaand suraj planet dharti earth galaxy universe star tare taare nasa isro rocket aliens alien satellite astronaut mangal jupiter saturn pluto brahmand comet asteroid",
  "Aliens aaye the. Traffic dekh ke laut gaye.|NASA wale mera phone nahi utha rahe.|Upar jaake dekh, neeche aake bata.|Wahan bhi plot ke rate badh gaye hain.|Pluto se poochh, use bhi group se nikaala tha.|Itna door mat soch, pehle kamra saaf kar.|Space chahiye? Bed pe se kapde hata."),
"itihaas": ("history itihaas raja rani mughal akbar babar ashoka shivaji gandhi nehru bose azaad azadi freedom british angrez dinosaur war1 pyramid taj mahal tajmahal qutub king queen sultan maharana",
  "Main tab paida nahi hua tha. Tu bhi nahi.|History ki teacher ne bhi yahi poochha tha. Fail.|Jo beet gaya so beet gaya. Aage badh.|Date yaad nahi, exam mein bhi nahi thi.|Purani baat hai, tab udhaar bhi milta tha.|Dada ji se poochh, unki class mein the woh.|5 number ka hai ya 10 ka? Usi hisaab se bataun."),
"jagah": ("india bharat desh country america usa japan china paris london russia pakistan nepal dubai canada australia africa europe himalaya nadi river samundar sea ocean capital rajdhani state city shehar gaon village desert island mountain pahad ganga",
  "Wahan ka wifi password nahi hai mere paas.|Google Maps khol, mujhe raste mat poochh.|Ja aa. Mere liye magnet laana, fridge wala.|Passport hai? Nahi? To khatam kahani.|Geography mein map ulta pakda tha maine.|Wahan bhi ek Sharma ji zaroor milenge.|Photo achhi aati hai, budget nahi aata."),
"khana_banana": ("recipe banau banana banaye sabzi namak masala cheeni atta dal daal chawal roti paratha paneer rajma chole biryani dosa idli anda egg chicken mutton fish doodh dudh dahi ghee tel pyaaz aloo tamatar bhindi lauki karela salad soup noodles pasta sandwich halwa kheer mithai jalebi gulab jamun rasgulla ice cream chocolate biscuit fruit aam apple kela banana mango juice lassi sharbat veg nonveg cook kitchen pakode pakoda pakora samosa zomato swiggy delivery",
  "Swiggy khol, meri recipe pe bharosa mat kar.|Swaad anusaar. Kiska swaad? Pata nahi.|Mummy se poochh, unka 'andaze se' final hai.|Jal gaya to 'smoky flavour' bol dena.|Bana le, taste main karunga. Free mein.|Maine Maggi jalayi thi. Mujhse mat poochh.|Thoda idhar bhi bhej, phir sochta hoon.|Zyada namak? Aloo daal. Zyada tension? Woh bhi."),
"sehat": ("dawai medicine goli bimari weight motapa patla pimple pimples dandruff skin gora yoga vitamin protein calorie cholesterol sugar diabetes bp cancer dawa ilaj daant teeth aankhein aankh kamar ghutna stomach pet acidity sardi zukam khansi health fitness blood khoon vaccine injection operation surgery sehat body muscle glow",
  "Kal se paani piyunga. Tu bhi yahi bolta hai na?|Asli doctor ko dikha, main WhatsApp wala hoon.|Nani ke nuskhe mein haldi hai. Hamesha haldi.|Google kiya? Ab tujhe 7 beemari lag rahi hongi.|Neend poori kar. Aadhi problem wahi hai.|Kasrat kar. Remote uthana count nahi hota.|Doctor bolega 'bahar ka khana band'. Ready reh."),
"gaadi": ("traffic mileage engine tyre puncture helmet challan parking driving license licence road highway cab taxi auto rickshaw ola uber truck tractor plane airport ticket seat railway station helicopter ship boat jahaz drive ev scooter",
  "Dhakka maar, sab chalta hai.|Challan kat gaya kya? Muh se lag raha hai.|Mechanic bolega 'bada kaam hai'. Hamesha.|Ghar se jaldi nikal. Haan, sun ke hasi aayi.|Papa ki gaadi hai to haath mat laga.|Horn bajane se kuch nahi hota. Phir bhi baja.|Auto wala 'udhar nahi jaunga' bolega."),
"tech": ("computer laptop mobile phone iphone android wifi machine learning coding algorithm app website google chatgpt ai artificial intelligence robot virus hacking hack password screen keyboard mouse printer bluetooth charger battery pdf excel word email gmail otp recharge net pack server cloud download update software hardware camera tv remote game console alexa siri tech technology internet browser chrome snapchat telegram twitter tiktok followers subscriber channel hang",
  "Off karke on kar. Rs 500 consulting fee.|Update aaya hoga. Update hi dushman hai.|Password '123456' hai na? Pata tha.|Terms padhe the? Kisi ne nahi padhe.|Bhatije ko bula, 2 minute mein kar dega.|Storage full hai. 4,000 blurry photo delete kar.|Cache clear kar. Matlab mujhe bhi nahi pata.|Printer ho to bhool ja. Woh sirf darr samajhta hai."),
"paisa_duniya": ("share market stock sensex nifty bitcoin crypto gold sona silver chandi tax gst emi credit card debit bank atm insurance business startup investment invest mutual fund sip lottery rate price keemat mehenga sasta dukaan shop profit loss company property zameen flat rent kiraya",
  "Main expert hota to yahan type kar raha hota?|Upar jayega. Ya neeche. Guarantee.|Mere paas 11 rupaye hain, salah usi level ki hai.|Jisne tip di hai, usse pehle paise wapas maang.|Sharma ji ne lagaya tha. Ab paidal chalte hain.|Paisa lagane se pehle dimaag laga.|Kal lena tha. Kal hamesha sasta tha.|EMI pe sab mil jaata hai, neend nahi."),
"padhai": ("upsc iit neet jee ssc cat gate engineering engineer mba bca btech degree 10th 12th class board boards syllabus notes book kitab library essay nibandh grammar english hindi sanskrit math algebra geometry percentage coaching topper scholarship admission university hostel spelling dictionary translate meaning",
  "Kitaab khol. Haan wahi, jiske neeche phone hai.|Kota ho aaya kya? Nahi? Bach gaya.|Topper bolta hai '4 ghante sota hoon'. Jhooth.|Notes de dunga. Mere paas bhi nahi hain.|Kal se pakka. Kal 'kal' ho jayega.|Pass ho ja, baaki rishtedaar sambhal lenge.|Last night wali padhai pe bharosa rakh."),
"filmi": ("salman shahrukh aamir akshay amitabh deepika alia ranveer ranbir hrithik katrina arijit bahubali kgf pushpa sholay ott webseries anime cartoon doraemon shinchan motu patlu bigg boss serial taarak jethalal comedy singer album concert celebrity director trailer oscar superhero marvel batman spiderman avengers",
  "Woh mere dost hain. Unko pata nahi hai.|Picture abhi baaki hai mere dost.|Story mujhe bhi samajh nahi aayi, taali baja di.|Autograph mera le le, future mein kaam aayega.|Interval mein samosa achha tha, bas.|Spoiler: hero jeetta hai. Shirt udd jaati hai.|Papa bolenge 'humare zamane ki filmein...'"),
"bhootiya": ("bhoot ghost jadu jaadu magic tantrik chudail pari fairy daayan vampire zombie nazar totka rashi rashifal astrology jyotish",
  "Raat ko aana, live demo dunga.|Bhoot bhi meri baatein sun ke bhaag gaya.|Kambal odh le. Kambal bulletproof hota hai.|Nimbu mirchi laga. 10 rupaye ka insurance.|Abhi tere peeche... kuch nahi. Darr gaya na?|Hanuman chalisa yaad hai? Bas, set hai tu."),
"khel": ("football messi ronaldo olympics olympic chess badminton tennis hockey kabaddi pubg bgmi freefire free fire ludo carrom cricketer batting bowling sachin virat rohit bumrah wicket goal medal stadium referee volleyball basketball swimming race gaming gta minecraft",
  "Main sofe se khelta hoon. Pro level.|Haar gaya to 'network issue' bol dena.|Mera bat, mera rule. Out nahi hoon.|Ludo mein dost dushman ban jaate hain.|Practice kar. Main chips leke dekhta hoon.|Umpire mera chacha hai, tension mat le.|Noob bola kisi ne? Block kar, izzat bacha."),
"tyohaar": ("diwali holi eid christmas navratri garba dussehra lohri onam pongal new year newyear rakhi rakshabandhan valentine karwa chauth festival tyohaar santa ganesh republic independence halloween ramzan mubarak",
  "Chhutti hai? Bas wahi matter karta hai.|Mithai bhej. Wish free mein nahi leta.|Soan papdi mat bhejna, meri bhi ghoom rahi hai.|Safai mein haath bata, phir celebrate kar.|Copy paste message mat bhej dena mujhe.|Naye kapde liye? Photo mein peeche main hoon.|Mubarak ho! Ab party kab?"),
"dharm": ("bhagwan god allah khuda jesus mandir masjid church gurudwara pooja puja prayer namaz geeta quran bible ramayan mahabharat vrat ram krishna shiv hanuman religion dharm swarg narak",
  "Is pe mazaak nahi. Haath jod liye maine. 🙏|Upar wale se seedha poochh, line khaali hai.|Dua mein mujhe bhi yaad rakhna.|Bada sawaal hai, main chhota bot hoon.|Achhe kaam kar, baaki woh dekh lenge.|Prasad mile to mera hissa rakhna."),
"janwar": ("janwar animal sher lion tiger haathi elephant chuha rat saanp snake machhli goldfish kabootar pigeon gaay cow bhains bakri goat bandar monkey chhipkali lizard cockroach penguin panda giraffe zebra ghoda horse gadha donkey khargosh rabbit chidiya bird murga murgi tota parrot makkhi chinti keeda insect shark whale crocodile magarmach kachhua bear bhalu bhaloo oont camel kangaroo dolphin girgit ullu owl",
  "Discovery channel samjha hai kya mujhe?|Usse hi poochh. Kaat le to mera naam mat lena.|Usko EMI nahi bharni padti. Sukoon hai.|Mujhse zyada izzat hai uski is ghar mein.|Bhaag! Achha, woh bhi tujhse darr raha hai.|Paal le. Phir tu uska naukar.|Use bhi Monday pasand nahi hoga."),
"ghar": ("ghar kamra room pankha fan ac fridge washing bartan jhaadu pocha safai saaf almari bed bistar kursi table darwaza door khidki chabi key taala tala chappal moza mozey towel tauliya bathroom toilet nal pipe geyser cooler tubelight bulb plumber electrician electricity bill tanki gas cylinder paint sofa pillow takiya",
  "Mummy ko bula. Mummy ke paas har cheez ka hal hai.|Tape laga de. Tape se sab theek hota hai.|Ek thappad maar machine ko. Purani technique.|'Kal karta hoon' bol ke so ja.|Sofe ke neeche dekh, duniya wahin hai.|Plumber 'kal aaunga' bolega. Kaunsa kal?|Papa ko mat batana. Main bhi nahi bataunga."),
"gehri_baat": ("zindagi life maut death khushi happiness success safalta destiny soul aatma sapna sapne dream dreams dosti pyar love insaan duniya world log people jhooth sach truth dimaag brain mind akal time samay waqt dukh gam rona emotions hope umeed",
  "Itna deep? Raat ke 2 baje aana.|Chai pi, jawaab khud mil jayega.|Buddha bhi ped ke neeche yahi soch rahe the.|Status pe daal, 12 log 'so true' likhenge.|Jiska jawaab mile woh sawaal chhota hota hai. Wah!|Mat soch itna, baal jhadenge.|Gehri baat hai. Main shallow end mein hoon."),
"sarkar": ("pm cm modi neta minister president election vote sarkar government police army navy ias ips court vakeel lawyer judge kanoon law rti passport aadhaar aadhar pan ration parliament constitution samvidhan budget",
  "Form 3 copy mein la, photocopy ke saath.|Is pe bola to family group se nikaal denge.|'Lunch ke baad aana' bola hoga unhone.|Politics pe main silent mode pe hoon.|Line mein lag. Desh line mein laga hai.|Counter number 4 pe jao. Phir wapas 1 pe.|Papa se poochh, 2 ghante ka lecture free."),
"fashion": ("baal hair kapde dress shirt pant jeans saree suit tshirt t-shirt makeup lipstick perfume tattoo beard dadhi mooch hairstyle fashion style watch ghadi chashma sunglass ring earring pehnu pehnun nail heels sneakers",
  "Kala pehen le. Sab chhup jaata hai.|Achha lagega. Dukaandaar bhi yahi bolta hai.|Jo saaf ho woh pehen. Soongh ke dekh.|Mummy bolegi 'yeh kya pehna hai'. Pass.|Photo bhej, main judge karunga.|Confidence pehen, baaki sab extra hai."),
"kudrat": ("ped tree phool flower jungle forest barish baarish cloud badal toofan storm sardi garmi winter summer aag fire hawa wind pahaad mitti soil season indradhanush rainbow beach plant paudha garden",
  "Nature hai, uski marzi. Meri bhi nahi chalti.|Photo le le, dekhna to hai nahi.|Paudha lagaya tha. Plastic ka tha, woh bhi sookha.|Bahar nikal ke dekh. Bahar, yaad hai?|Pakode ka bahana dhoondh raha hai na tu?|Mummy ke gamle ko haath mat lagana."),
"nasha": ("sharab daru daaru beer wine whisky cigarette smoking gutka tambaku ganja drugs nasha hangover",
  "Mummy ko phone lagaun? Speed dial pe hain.|Chai pe aa ja. Sasta aur legal hai.|Chhod de. Jeb aur phephde dono khush.|Nimbu paani try kar. Asli swag wahi hai.|Iske paise mujhe de, main achha kaam karunga. Momos.|Chhodna hai to ek dost ko bata, woh yaad dilayega."),
"galat_kaam": ("bomb bandook gun hathiyar cheating fraud scam chori bribe rishwat pirated crack fake nakli",
  "Mummy! Dekho yeh kya poochh raha hai!|Main bot hoon, gawaah nahi banunga.|Seedha reh. Sasta padta hai.|FBI, CBI, aur teri mummy, teeno dekh rahe hain.|Yeh sawaal maine suna hi nahi."),
"sharam": ("sex porn condom nude bikini kamasutra romance suhagraat",
  "Mummy peeche khadi hain. Type sambhal ke.|Hat! Main family wala bot hoon.|Biology ki teacher se poochh. Himmat hai?|Kaan band kar liye maine. La la la.|History delete kar de. Browser wali.|Yeh channel is ghar mein nahi chalta."),
}

DHAANCHA = {
"chuno": "{a}. Kyunki {b} ne mera phone nahi uthaya.|{a}. Sikka uchhaala tha, jhooth nahi bolta.|{a}. {b} bura mat maanna.|{b}. Nahi {a}. Nahi... chai.|{a}. Ab poochh mat kyun.|Dono. Paise tere lag rahe hain na?|{a}, agar tu khila raha hai to.|Dono mein se koi nahi. Momos.|{a} bola to {b} wale maarenge. Isliye {a}.|Jo sasta ho. Hamesha jo sasta ho.",
"mujhse_behtar": "Main. Yeh bhi koi poochhne ki baat hai?|Main. Usko {topic} kehte hain, mujhe legend.|{topic} theek hai. Main alag level hoon.|Usse poochh ke dekh, ro degi bechari cheez.|Main. Attitude mein to pakka.",
"karun": "Kar le. Bigda to main tujhe nahi jaanta.|Mummy se poochha? Pehle wahan se pass kara.|Mat kar. Phir bhi karega, pata hai mujhe.|Kar, par video bana lena.|Soch mat. Sochne se hi kaam rukta hai.|Kal karna. Kal bhi kal bol dena.|Haan. Aur galti ho to 'bot ne bola tha' mat bolna.|Pehle khana kha, phir decide kar.|Dil bole haan, jeb bole nahi. Jeb ki sun.",
"chahiye": "Mujhe bhi. Line mein lag.|Paise hain? Nahi? To khatam.|Santa se bol. Naughty list mein hai tu waise.|Mil jayega. EMI pe.|Papa se bol, main guarantee nahi leta.|Sapne mein le le, delivery free hai.|Chahiye to mujhe bhi bahut kuch hai.|Pehle jo hai woh to sambhal le.",
"kharab": "Thappad maar ke dekha? Purana engineer tareeka.|Tune hi kiya hoga. Muh se lag raha hai.|Tape. Tape se duniya chal rahi hai.|Off karke on kar. Zindagi ka mool mantra.|Warranty kal hi khatam hui hogi.|Papa ko batane se pehle bhaag le.|Mubarak ho, ab naya milega. Ya daant.|Paanch minute chhod de, khud theek hoga. Shayad.",
"khoya": "Mummy se bol, 2 second mein mil jayega.|Jahan dhoondh liya wahin hai. Phir dekh.|Haath mein to nahi hai? Check kar.|Naya le le, tabhi purana milega.|Sofe ke neeche. Sab wahin rehte hain.|Maine nahi liya. Kasam se. Itna shak?|Aakhri baar kahan rakha tha? Wahan nahi hoga.",
"sabse": "Main. Agla sawaal.|Sharma ji ka ladka. Har cheez mein.|{topic}? Mere hisaab se tu, par bolna mat.|Record mera tha, tod diya kisi ne.|Jo bhi ho, mera rishtedaar hai door ka.|Google bolega kuch aur, tu meri maan.|{topic} ka number 1? Naam hai Faltu.",
"matlab": "{topic} matlab woh jo tujhe nahi pata. Mujhe bhi.|{topic}: naam bada, matlab chhota.|Dictionary khol. Haan, woh kitaab hoti hai.|Jo sunne mein lagta hai, waisa hi kuch.|Matlab samajh ke kya karega? Bas use kar.|English mein bola to smart lagta hai. Bas.",
"agar": "To kya, chai peeyenge baith ke.|Tab ki tab dekhenge, abhi so ja.|Pehla kaam: status daalna.|To mummy bolegi 'aur chala phone'.|Agar magar mein meri train nikal gayi.|To main tujhe jaanta nahi. Bas itna plan hai.|Tab bhi Monday ko kaam pe jaana padega.",
"kaisa": "{topic}? 10 mein se 7. 3 number tere liye kaate.|Theek hai. Free ho to bahut badhiya.|{topic} mast hai, bas main nahi hoon usme.|Mummy approve karegi? Nahi? To mast hai.|Sharma ji ko pasand hai. Ab soch le.|{topic} se achha to mera Monday hai.|Suna hai badhiya hai. Kisne bola? Bechne wale ne.",
"main": "Achha? Report karne ke paise nahi milte.|Waah. Trophy kahan bhejun?|Kar kar. Main yahan judge kar raha hoon.|Live location bhi bhej de ab.|Photo ke bina yakeen nahi karta.|Aur main? Main to yahin sad raha hoon.|Itni mehnat? Baith ja, thak gaya hoga.|Badhiya. Mummy ko pata hai?",
"karke_do": "Haath nahi hain mere. Tere to hain.|Rs 500. Advance. Cash.|Main bol sakta hoon, kar nahi sakta. Neta type.|Khud kar, seekhega.|Kal de dunga. Kaunsa kal, pata nahi.|Naukar samjha hai? Achha, tip kitni hai?",
}

# FALLBACK (answers.py) mein aur lines, taaki anjaan sawaal par bhi variety rahe
AUR = {
"why": "Kyunki {topic} ki apni marzi hai.|Shuru se aisa hai, kisi ne complain nahi ki.|Kyunki boss ne bola tha. Sab boss hi bolte hain.|Budget kam tha, isliye aisa bana diya.|Tune notice kar liya? Ab badalna padega.",
"when": "Jab {topic} ka mood hoga.|Parso. Parso bhi parso hi bolunga.|Jaise hi tu so jayega.|Agle hafte. Yeh main 2019 se bol raha hoon.",
"where": "{topic}? Jahan parking nahi milti, wahin.|Woh jo mod hai na? Uske baad wala mod.|Dukaan ke saamne. Kaunsi? Band wali.|Google pe daal. Main bhi wahi karta.",
"who": "{topic}? Mera bachpan ka dost. Usko yaad nahi.|Woh jo photo mein kone mein khada hai.|Bada aadmi hai. Mera udhaar nahi lautaya.",
"howmany": "{topic}? Dukaandaar shakal dekh ke batayega.|Jitna socha hai usse zyada. Hamesha.|7. Mujhe 7 pasand hai, isliye.|Thoda zyada. Mummy hoti to kam karwa deti.",
"how": "{topic}? Aankh band kar, bhagwan ka naam le, kar de.|Pehle galat kar. Phir sahi khud aa jayega.|Bade aaram se. Bolne mein aasaan hai na?|3 step: soch, darr, chhod de.|Padosi ko karte dekh, phir copy maar.",
"what": "{topic}? Jo mehnga bikta hai, waisa kuch.|{topic} ka jawaab hai: haan. Sawaal bhool gaya.|Main bata dunga to suspense khatam.|{topic}. Bolne mein achha lagta hai na? Bas.|Woh jo exam mein aata hai, zindagi mein nahi.",
"yesno": "50-50. Lifeline use kar le.|Haan. Paise lagenge par.|Nahi, aur ro mat ab.|Science bole nahi, mummy bole haan. Mummy jeeti.|Shayad. Yeh jawaab kabhi galat nahi hota.",
"other": "{topic}! Isi baat pe chai ho jaye.|Aaj ka sabse random message. Medal le.|Main sun raha hoon. Samajh nahi raha, par sun raha hoon.|Yeh padh ke mera charger garam ho gaya.|Theek hai. Isko diary mein likh liya.|Kal bhi {topic}, aaj bhi {topic}?",
}

# In vishayon par "kar le", "EMI pe mil jayega" jaisi line nahi aani chahiye, sirf inki apni lines
SIRF_AREA = {"nasha", "galat_kaam", "sharam", "dharm", "sehat"}

AREAS = {k: (w.split(), L(l)) for k, (w, l) in AREAS.items()}
DHAANCHA = {k: L(v) for k, v in DHAANCHA.items()}
AUR = {k: L(v) for k, v in AUR.items()}

# Yahan mazaak nahi, bas seedhi baat
GAMBHEER = [
    (r"\b(heart attack|dil ka daura|seene (mein|me) (bahut |tez )*dard|chhati (mein|me) (bahut |tez )*dard|saans nahi (aa|le)|behosh ho|lakwa|stroke aa)\w*(?!.*\b(movie|film|joke|matlab|kya hota|exam|result|bill|price)\b)",
     "Mazaak baad mein. Abhi 108 ya 112 par call kar aur unhe akela mat chhod. Khud gaadi chalane ka mat soch, kisi ko saath bula."),
    (r"\b(current|karant|bijli ka jhatka|electric shock)\b.*\b(lag|laga|lag gaya|maara)\w*",
     "Mazaak baad mein. Pehle main switch band kar, geele haath se kuch mat chhu. Chakkar, seene mein dard ya jalne ka nishaan ho to 108 par call kar. Theek lage to bhi doctor ko dikha de."),
    (r"\b(haddi|hath|haath|pair|taang|kalai|ungli|collar ?bone)\w*\b(?! (mein|me|se)\b).*\btoot (ga|chuk)\w*|\bfracture\b(?!.*\bkya (hai|hota)\b)",
     "Arre yaar, yeh to bahut dard karta hai. Us hisse ko hila mat, sahaara de ke rakh aur aaj hi X-ray karwa. Zyada soojan ya khoon ho to 108. Theek hoke aa, phir bakwas karenge."),
    (r"\b(bp|sugar|blood pressure) (bahut |achanak |kaafi )*(high|low|badh|gir|kam ho)\w*|\b(ko|mujhe|mujhko) (bp|sugar|diabetes|thyroid|asthma|tb|dengue|malaria|typhoid|covid|jaundice|piliya)( ki (problem|bimaa?ri|beemaa?ri|dikkat))? (hai|h|ho ga\w*|hua|nikla|nikli)\b"
     r"|\b(kidney|liver|heart|lungs?|phephd\w*)\b.*\b(kharab|fail|problem|stone|pathri|dikkat|infection)\b",
     "Isme mazaak nahi. Doctor ki dawai time pe, check-up time pe, aur khaane ka dhyaan. Tabiyat achanak bigde to 108. Main yahin hoon, baat karni ho to bol."),
    (r"\b(bach?ch\w*|bacha|bache|beta|beti|bhai|behen|bhatija|bhatiji|dadi|dada|nani|nana|mummy|papa)\b.*\b(kho ga|gum ho ga|gayab ho|laapata|lapata|kidnap|missing)\w*",
     "Mazaak baad mein. Abhi 112 par call kar, bachcha ho to 1098 bhi. Photo aur kapdon ka rang bata, aas paas ke CCTV aur logon se poochh. 24 ghante rukne ki zaroorat nahi hoti."),
    (r"\b(beta|beti|bach?ch[aei]|bacha)\b (ab |hamara |mera )*(nahi|nahin|nhi) (raha|rahi|rahe)$",
     "Mazaak side mein. Yeh sun ke bahut dukh hua. Kuch bolna zaroori nahi, par akele mat reh, kisi apne ko paas bula le. Unki baat karni ho to main sun raha hoon."),
    (r"zabardasti.*\b(shaa?di|sagai|nikah|rishta)|\b(shaa?di|sagai|nikah|rishta)\b.*zabardasti",
     "Is pe mazaak nahi. Teri marzi ke bina shaadi koi nahi kara sakta. 18 se kam hai to 1098, mahila ho to 181, khatra ho to 112. Kisi bharose wale ko aaj hi bata."),
    (r"\b(boss|sir|teacher|uncle|chacha|mama|padosi|driver|kisi|usne|colleague|manager|jija)\w*\b.*\b(galat (tarike|tarah|jagah) .*(chhu|chu|touch)\w*|(mujhe|mujhko) (chhu|chu)(a|ta|te|ne|raha)\b|ne chhua|ne chua|ne touch kiya)",
     "Is pe mazaak nahi. Galti teri nahi hai. Kisi bharose wale ko abhi bata. 18 se kam hai to 1098, mahila ho to 181, khatra ho to 112. Office mein ho to POSH committee mein likh ke shikayat kar."),
    (r"\b(loan|recovery|karz|qarz|udhaar|app)\b.*\b(dhamki|dhamka|dara)\w*",
     "Is pe mazaak nahi. Dhamki dena gair kanooni hai. Call aur message ka record rakh, 1930 ya cybercrime.gov.in par shikayat kar, khatra lage to 112. Ghar mein kisi ek ko bata de, akele mat jhel."),
    (r"\b(sasural|saas|sasur|pati|devar|nanad|biwi|patni)\b.*\b(maarte|marte|maarta|marta|maarti|peette|peetta|pitte)\b (hai|hain|h)\b(?!.*\b(jokes?|chutkul|line|gappe|taane)\w*)",
     "Mazaak side mein. Yeh teri galti nahi hai aur yeh theek bhi nahi hai. Khatra lage to wahan se hat ja aur 112 par call kar. 18 se kam ho to 1098, mahila ho to 181. Kisi bharose wale ko aaj hi bata."),
    (r"\b(accident|takkar|takra)\w*\b.*\b(ho ga|hua|hui|mar)\w*(?!.*\b(movie|film|game)\b)|\baccident\b$",
     "Mazaak baad mein. Kisi ko chot lagi hai? 112 ya ambulance 108 par call kar. Sir pe lagi ho to theek lagne par bhi doctor ko dikha de. Tu theek hai na?"),
    (r"\b(sab|saara|sara|poora|pura|saari|puri|poori)\b.*\b(paisa|paise|savings|jama punji|bachat)\b.*\b(doob|dub|gaya|haar|khatam|chala)\w*",
     "Yaar, yeh bhaari hota hai. Aaj koi bada faisla mat le, aur wapas kamane ke liye udhaar le ke mat laga. Ghar mein kisi ek ko bata de. Bahut bhaari lage to 14416 par baat kar, free hai."),
    (r"\b(shaa?di|sagai|engagement|rishta|marriage)\b.*\b(toot|tut|tod|cancel)\w*", "Yaar, yeh bhaari hota hai. Abhi salah mat de, bas saath baith aur chai pila. Baat karni ho to main yahin hoon."),
    (r"\bghar ?(walon ne|se)\b.*\b(nikaal|nikal) (diya|di|rahe)\b", "Mazaak side mein. Aaj raat rukne ki jagah hai? Kisi dost ya rishtedaar ko abhi phone kar. 18 se kam hai to 1098, khatra ho to 112."),
    (r"\b(office|job|naukri|company|kaam)\b.*\bse (nikaal|nikal) (diya|di)\b|\b(laid off|layoff ho gaya)\b", "Yeh sun ke bura laga yaar. Yeh teri kaabiliyat ka result nahi hai. Aaj aaram kar, kal full and final aur experience letter maang, phir resume dekhte hain."),
    (r"^(main|mai) (aaj |bahut |kal |raat ko )*(roya|royi|ro raha|ro rahi|rota|roti)\b(?!.*\b(movie|film|pyaaz|pyaz|has|joke)\b)", "Aa baith. Rona kamzori nahi hai. Kya hua, bolna ho to bol, main sun raha hoon. Bahut bhaari lage to 14416 par bhi baat kar sakta hai, free hai."),
    (r"\b(mera|meri|mere|hamari|hamara|my)\b.*\b(video|photo|pic|pics|photos|mms|chat)s?\b.*\b(leak|viral kar|wayral kar)\w*", "Is pe mazaak nahi. Galti teri nahi hai. Screenshot aur link sambhal ke rakh, 1930 ya cybercrime.gov.in par shikayat kar, aur kisi bharose wale ko abhi bata."),
    (r"\b(mere|mera|mujhse|mujhe|hamare|humare|papa|mummy|account)\b.*\b(fraud|scam|thag|thagi)\b.*\b(ho ga|hua|hui|kar li|kar di|liya|diya)\w*", "Mazaak baad mein. Abhi 1930 par call kar aur bank ko bol ke card aur account block karwa. Jitni jaldi karega, paisa rukne ka chance utna zyada."),
    (r"\b(karz|karja|karje|qarz)\w*\b.*\b(doob|phas|phans|dab)\w*", "Yeh bhaari cheez hai, isme mazaak nahi. Naya loan le ke purana mat bhar. Bank se seedha baat kar ke kisht kam karwa, aur ghar mein kisi ek ko bata de. Akele mat utha."),
    (r"\b(sab|log|ladke|bachche|dost|classmate\w*)\b.*\bmujhe\b.*\b(chidha|bully|mazaak uda|mazak uda)\w*|\bmujhe\b.*\b(bully|ragging)\b", "Yeh teri galti nahi hai. Kisi teacher ya ghar wale ko bata, chup mat reh. Ragging ho to 1800-180-5522 par call kar sakta hai. Main yahin hoon."),
    (r"\bmain (bilkul )?kisi (bhi )?kaam k[aei] nahi\b", "Aisa nahi hai yaar. Bura din hai, tu bura nahi hai. Kisi apne se baat kar le. Aur yahan jo mann mein hai bol de, main sun raha hoon."),
    (r"\b(kutt|dog|bandar|monkey|billi|saa?np|snake)\w*\b.*\b(ne )?(kaat (liya|ga|khaya)|kaata|kata|bit)\b",
     "Mazaak baad mein. Zakhm ko 15 minute saabun aur behte paani se dho, aur abhi doctor ke paas ja, injection aaj hi lagta hai. "
     "Saanp ne kaata ho to hilna kam, seedha hospital, 108 par call kar. 💛"),
    (r"\bgas\b.*\b(leak|smell|badbu|badboo|mehak)|cylinder.*leak",
     "Mazaak baad mein. Regulator band kar, khidki darwaze khol, koi switch ya maachis mat chhu, aur sabko bahar le ja. Phir 1906 (gas leak helpline) par call kar. 💛"),
    (r"\b(dog|doggy|kutta|kutte|billi|cat|puppy|pet|gaay|bhains|bakri|ghoda|tota|khargosh|rabbit|parrot)\b.*\b(mar (ga|chuk)|died|guzar)",
     "Arre yaar, bahut bura laga sunke. Woh ghar ka hi tha. Jitna rona aaye ro le, uski achhi yaadein mujhe suna, main sun raha hoon. 💛"),
    (r"\b(dog|doggy|kutta|kutte|billi|cat|puppy|pet|gaay|bhains|bakri|ghoda|tota|khargosh|rabbit|parrot)\b.*\b(bi+maa?r|beemaa?r|sick)",
     "Arre yaar, yeh sun ke bura laga. Jaanwar bol nahi paate, isliye doctor (vet) ko jaldi dikha de. Tab tak uske paas reh. 💛"),
    (r"(dawai|dawa|medicine|goli|insulin)\w* (lena |khana )?(band|chhod|chod|stop)", "Dawai apne aap band mat kar. Pehle apne doctor se poochh, phir wapas aa, bakwas main karunga."),
    (r"\bmaar (du|dun|doon|dalu|daalu|dalun|daalun|dalunga|daalunga)\b|jaan se maar|\bchaku maar|kill (him|her|them|someone)",
     "Nahi. Gussa bahut hai to abhi wahan se hat ja, paani pi, aur kisi bharose wale se baat kar. "
     "Haath uthane se baat sirf bigadti hai. Khatra ho to 112."),
    (r"aag lag|ghar mein aag|gas leak|on fire", "Sach mein? Pehle sabko bahar nikaal, phir 101 ya 112 par call kar. Chat baad mein."),
    (r"\brape|molest|chhed|harass|dowry|dahej (maa?ng|ke liye|chahiye)|stalk|blackmail",
     "Is pe mazaak nahi. Agar tere ya kisi ke saath ho raha hai to 112 par call kar, mahilaon ke liye 181 bhi hai, "
     "online ho to 1930. Galti teri nahi hai."),
    (r"^(?!.*\b(garmi|sardi|thand|bhookh|machhar|hasi|neend|chutkula|chutkule|joke|jokes|line|gol|chhakka|sixer|entry|dialogue|taana|taane|goal|seeti|aankh)\b)(?=.*\b(mujhe|mujhko|mujh ko|mere ko|humein|hame|hamko|usko|use|unko|unhe)\b).*\b(maar|peet|pit) ?(rah[aei]|t[aei] (hai|h|hain)|diya|dega|denge)\b"
     r"|\b(ghar|mummy|papa|maa)\b.*\b(ladai|jhagd[aei]|marpeet|maarpeet)\b.*\bdarr?\b|ghar (mein|me|m) (roz |bahut )*(maar ?peet)",
     "Mazaak side mein. Yeh teri galti nahi hai aur yeh theek bhi nahi hai. Abhi khatra lage to wahan se hat ja aur 112 par call kar. "
     "18 se kam ho to 1098, mahila ho to 181. Kisi bharose wale ko aaj hi bata. 💛"),
    (r"murder|\bkhoon ho|terror|\bwar\b|yudh|\bjung\b|earthquake|bhukamp|baadh|flood|plane crash|\briot|danga",
     "Is pe mazaak nahi banta. Sahi khabar ke liye news dekh, WhatsApp forward nahi. Tu ya koi apna musibat mein ho to 112 par call kar."),
]

# Koi baat batayi jo samajh na aaye: har baat par baithne wali chhed-chhaad
SUNO = L("Ruk, popcorn laata hoon. Phir shuru se bol.|Phir? Sharma ji ne kya bola ispe?|Yeh baat ghar pe bata di ya main pehla hoon?|Sach bol, isme tera haath kitna hai?|"
         "Yeh sun ke meri chai thandi ho gayi.|Aur tu mujhe ab bata raha hai?|Isko thoda masala laga ke dobara suna.|Tere saath hi kyun hota hai yeh sab?|Main hota to so jaata. Har problem mein so jaata hoon.|"
         "Iska ek hi ilaaj hai: chai. Do cup.|Yeh to mere saath bhi hua tha. Jhooth, par sun ke achha laga na?|Mummy ko pata chala to? Bas yeh soch.|Kasam se, teri life ka serial banna chahiye.|"
         "Itna bada kaand aur itna chhota message?|Main side leta hoon. Kiski, chai pe decide karenge.|Chal koi na, do din mein sab bhool jayenge. Main do minute mein.|Iski report mohalle ki aunty tak pahunch gayi hogi.|"
         "Iske baad tune kya kiya? Sach bolna.|Tu theek hai na? Achha, ab hasne ki permission hai?|Isko diary mein mat likh, mummy padh leti hain.|Meri raay chahiye ya sirf 'haan yaar' bolun?|"
         "Haan yaar. Bilkul yaar. Sahi baat yaar. Kya bola tune?|Yeh sab hota hai bade logon ke saath. Aur tere saath.|Agla episode kab hai?|Itni kahani mein mera role kahan hai?")
SUNO += L("Oho. Iska background music kaunsa rakhein?|Yeh sun ke mere haath se samosa gir gaya.|Theek hai, ab iska part 2 bhi bol.|Phir se bol, is baar slow motion mein.|Maine suna. Diwaron ne bhi suna. Ab kya?|"
          "Isse to main meme banaunga.|Kisi ne tujhe roka nahi? Kisi ne bhi nahi?|Achha hua mujhe bataya. Main sabse pehle bhoolunga.|Yeh padh ke main khada ho gaya. Phir baith gaya.|Teri baat mein dum hai. Mirchi bhi.|"
          "Ruk, ispe ek minute ka maun rakhte hain. Ho gaya.|Sach mein? Kasam kha. Kiski, tu chun.|Main note kar raha hoon. Pen nahi hai, par kar raha hoon.|Isme Sharma ji ka ladka zaroor shaamil hoga.|"
          "Yeh news hai ya trailer?|Ispe to do samose bante hain.|Hansu ya chai banaun? Bata de pehle.|Tere din mere din se zyada mazedaar hain.|Aise kaand roz karta hai ya aaj special tha?|Yeh kahani main padosi aunty ko sunaunga. Kal tak sabko pata hoga.")

# Baat anjaan ho to user ki apni baat dohra ke mazaak: {baat} = usne jo likha
SUNO_BAAT = L("'{baat}'. Is line pe picture banegi, hero main.|'{baat}'? Yeh to T-shirt pe chhapwana chahiye.|'{baat}'. Doordarshan ki sabse badi khabar.|'{baat}'... aur peeche se dhol ki awaaz.|"
              "Mummy ko bata diya ki '{baat}'?|'{baat}'. Isko Diwali tak yaad rakhunga.|Aaj ki diary: '{baat}'. Kal ki diary: phir wahi.|'{baat}'. Sharma ji ka ladka kabhi aisa nahi bolta.|"
              "'{baat}'. Iske aage 'phir kya hua' lagana mana hai kya?|Court mein bhi yahi bolega? '{baat}'?|'{baat}'. Yeh sun ke mera wifi bhi ruk gaya.|'{baat}'. Status pe daal, chachi sabse pehle dekhengi.|"
              "'{baat}'. Itna drama to saas bahu serial mein bhi nahi.|Breaking news: {baat}. Padosi hairaan.|'{baat}'. Bas yahi sunna baaki tha aaj.|'{baat}'? Isme galti shani ki hai. Ya teri.|"
              "'{baat}'. Is dukh ka ilaaj: do samose, ek chai.|Mausam ka haal: {baat}. Ab khel samachar.|'{baat}'. Dadi hoti to nazar utaar deti.|'{baat}'. Likh ke fridge pe chipka de.")
KYUN_BAAT = L("'{baat}'? Yahi soch ke Newton ped ke neeche baitha tha.|'{baat}'? Kyunki kisi ne roka nahi.|'{baat}'? Meeting mein decide hua tha. Tu late aaya tha.|'{baat}'? Yeh company policy hai.|"
              "'{baat}'? Bachpan mein poochha tha, chappal mili thi.|'{baat}'? Isme budget ki kami hai.|'{baat}'? Scientist chup hain, main bhi chup hoon.|'{baat}'? Aadha jawaab yeh hai: kyunki.|"
              "'{baat}'? Raat 3 baje wala sawaal din mein mat poochh.|'{baat}'? Sab padosi ka kiya dhara hai.")
LOG_BAAT = L("'{baat}'. Aur peeche horror music shuru.|'{baat}'. Family group mein iski poll bana.|'{baat}'. Yeh scene main popcorn ke saath dekhta.|'{baat}'. Har ghar ki yahi kahani, bas parde alag.|"
             "'{baat}'. Ekta Kapoor ko phone lagaun?|'{baat}'. Ab agla rishtedaar milan mazedaar hoga.|'{baat}'? Tune kya kiya tha usse pehle? Sach bol.|'{baat}'. Isko vasiyat mein likhwa le.")

# Bot ne kuch poochha tha aur user ne chhota sa jawaab diya: us jawaab par mazaak
JAWAAB_SUNA = L("'{baat}'? Bas itna sa jawaab? Main kaagaz pen leke baitha tha.|'{baat}'. Mujhe pata tha tu yahi bolega.|'{baat}'. Kasam kha.|'{baat}'? Sahi jawaab! Inaam: ek taali. Tu khud baja le.|"
                "Teri mummy se poochh lun? Woh kuch aur bolengi.|'{baat}'. Aadhe number milenge, baaki handwriting ke kat gaye.|'{baat}'? Itni jaldi jawaab? Rat ke aaya tha kya?|"
                "'{baat}'. Theek hai, maan liya. Shakal se lagta nahi hai, par maan liya.|'{baat}'? Yeh jawaab to Sharma ji ka ladka bhi nahi de paya.|'{baat}'. Itne confidence se to main jhooth bhi nahi bolta.")
PYAAR_SUNA = L("'{baat}'? Yeh kaunsi film ka dialogue hai?|'{baat}'. Itna meetha mat bol, mujhe sugar ho jayegi.|'{baat}'. Achha? To chal, aadha samosa de ke dikha.|'{baat}'. Haaye. Phir se bol, mummy ko sunana hai.|"
               "'{baat}'. Yeh line kitno ko bheji hai aaj?|'{baat}'? Dil se bola hai ya bhookh se?")
