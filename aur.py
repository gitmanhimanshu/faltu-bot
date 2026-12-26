"""Jin vishayon mein lines kam thi, unka naya maal. Apni line jodni ho to "|" laga ke likh do.

{topic} = jis cheez ke baare mein poochha. {p} = insaan, baaki khaane log.py mein samjhaye hain.
"""


def _l(d):
    return {k: [x.strip() for x in v.split("|") if x.strip()] for k, v in d.items()}


# ---------- Vishay (answers.py / taal.py wale) ----------
VISHAY = _l({
"bhool_gaye": "Kaun? Achha tu. Haan haan, bilkul yaad hai.|Bhoolna chahta tha, teri DP ne nahi diya.|Badaam kha raha hoon, thoda time de.|Tujhe bhool jaun? Itni achhi kismat kahan.|Yaad hai. Teri har spelling mistake yaad hai.|Bhool gaya tha, message ne jakhm taaza kar diye.|Password bhool sakta hoon, tujhe nahi.|Do minute bhoola tha. Best do minute the.|Tera naam 'mat uthana' se save hai.|Yaad to hai. Khushi nahi hai bas.",
"mera_birthday": "Happy birthday! Treat kaunse hotel mein hai?|Janamdin mubarak! Akal wala gift kab aayega?|Aaj to daant bhi nahi padegi. Mauka hai, kaand kar.|Happy birthday! Umar badhi, height nahi.|Wah! Cake ka corner wala piece mera.|Mubarak ho! Wish kar di, ab samosa khila.|Happy birthday! Facebook ne bataya, warna bhool jaata.|Aaj tu king hai. Kal se wapas bartan.|Badhai! Balloon phula, main taali bajata hoon.|Happy birthday! Gift raaste mein hai. 2040 tak aayega.|Janamdin mubarak! Aaj ke din to naha le.",
"naya_liya": "Badhai! Ab ek mahina sirf Maggi khayega.|Mithai kahan hai? Bina mithai warranty nahi chalti.|Waah! Plastic cover mat utarna, parampara hai.|Nimbu mirchi latka de abhi.|Mubarak ho! Kidney dono salamat hain na?|Paise kahan se aaye? Papa ko pata hai?|Badhai! Do din baad iska bada wala launch hoga.|Photo bhej. Jalna hai mujhe.|Waah ameer aadmi! Mera udhaar bhi yaad kar le.|Mubarak! Ab dost chalane maangenge, mana seekh le.",
"baat_achhi": "Screenshot le liya. Bio mein daalunga.|Yeh baat zor se bol, padosi bhi sunein.|Bas isi din ke liye main bana tha.|Pata hai. Main hoon hi itna vella.|Achha? To chai kab pila raha hai?|Sharam aa rahi hai. Dupatta de koi.|Sab yahi bolte hain. Achha, sirf tu bolta hai.|Mujhse baat? Tera koi aur option nahi tha na?|Dil khush kar diya. Ab gaali de ke balance kar.|Same here. Bas yeh zyada emotional ho gaya.",
"language": "Hinglish. Dono bhasha mujhse naraz hain.|Emoji mein baat karun? 🙂🙃😐|Jis mein tu samjhe. Yaani koi nahi.|French aati hai: fries.|Do hi bhasha hain meri: bak bak aur khaana.|Hindi mein pass, English mein promoted.|Chinese mein sirf menu padh leta hoon.|Typing wali. Bolne mein sharam aati hai.|Sanskrit thodi: namah namah. Khatam.",
"jhooth": "Main jhooth bolun to tera phone 1% ho jaye.|Jhooth bolne ke liye dimaag chahiye. Mere paas kahan.|Sach kadwa hota hai, maine cheeni daal di.|Tu 'raaste mein hoon' bolta hai, main kuch bola?|90% sach tha. Baaki 90% bhi.|Jhooth nahi tha, trailer tha.|Court mein milte hain. Chai saath mein pi lenge.|Galat pakda. Sahi pakda. Pata nahi, pakda.|Yeh ilzaam mere vakeel ko bhej. Vakeel bhi main hoon.",
"pata_nahi": "Koi nahi, pata hone se bhi kya hota hai.|Teri hi tarah main bhi exam mein yahi likhta tha.|Pata chale to mujhe bhi batana.|To phir itne confidence se kyun aaya?|Chal, guess maar. Galat hi hoga.|Shabaash. Itna sach to neta bhi nahi bolte.|Pata nahi? CV mein to 'quick learner' likha hai.|Theek hai, na tujhe pata na mujhe. Barabar.|Yeh jawaab mera hai, copy mat kar.",
"secret": "Main kaam karte hue so jaata hoon. Shh.|Teri search history. Bolun kya?|Secret bata dun to secret kahan raha, pagle.|Mujhe bhi group mein kisi ne add nahi kiya.|Tera crush... rehne de, tu ro dega.|Fridge ka aakhri rasgulla. Main tha.|Sab ko lagta hai main smart hoon. Bas yahi.|Pehle apna bata. Phir main mukar jaunga.|Diwar ke bhi kaan hote hain, meri ke to camera hain.",
"call": "Phone silent pe hai. Zindagi bhi.|Call pe main sharmata hoon. Type kar.|Main uthaunga aur chup rahunga. Chalega?|Abhi nahi, abhi ignore karne ka time hai.|Raat 3 baje kar, neend mein haan bol dunga.|Dial kar: tera number. Main hi uthaunga.|Call matlab udhaar. Main samajhta hoon sab.|Pehle message kar ke poochh ki call karun kya.|Signal hai, bas mann nahi hai.",
"photo": "Pehle paanch filter lagane de.|Bhejun? Phir DP bana lega tu.|Aaj muh nahi dhoya. Kal bhi nahi dhoya tha.|Main camera mein nahi aata. Bhoot samajh le.|Teri bhej pehle. Has ke wapas karta hoon.|Passport size hai. Attested chahiye?|Photo mein main left se teesra. Baaki koi nahi hai.|Group photo se kaat di gayi thi meri.|Storage full. Good morning images ne kha li.",
"treat": "Agle Sunday. Kaunsa, yeh nahi bataya.|Purse ghar pe hai. Hamesha ghar pe hota hai.|Main? Main to tere bharose bhookha baitha hoon.|Treat? Yeh kaunsi bhasha hai?|Ek samosa, do straw. Deal?|Birthday, job, breakup: tune kis ki di thi?|Haan chal. Card decline ho to bhaagna saath mein.|Hawa kha, bill nahi aata.|Tu bola 'mera waala tu de de'. Yaad hai sab.",
"eat_what": "Chole bhature. Phir do din afsos.|Jo diet mein mana hai, wahi.|Padosi ke ghar kya bana hai, pehle soongh le.|Lauki chhod ke kuch bhi.|Biryani. Sawaal hi galat tha tera.|Golgappe. Last mein sookhi papdi free wali.|Do ghante menu dekh, phir wahi paneer mangwa.|Teri diet kal se hai na? To aaj pizza.|Dimaag. Tera nahi, tera khaali hai.",
"day": "Aaj 'kal se pakka' wala din hai.|Shayad Somvaar. Muh dekh ke lag raha hai.|Kapde dhone wala din. Tu bhool gaya.|Kal ke baad wala.|Phone mein likha hai, wahi jo haath mein hai.|Aaj chhutti nahi hai. Itna kaafi hai.|EMI katne wala din. Balance dekh.|Har din Sunday hota to tu bhi khush hota.|Aaj ka din hai. Kal ka kal poochhna.",
"day_how": "Subah achhi thi. Phir main uth gaya.|Ekdum productive. Teen baar chai pi.|Bilkul teri attendance jaisa. Aadha.|Kal jaisa. Kal bhi kharab tha.|Kaam se bacha raha. Yahi jeet hai.|Mast. Kisi ne kaam nahi diya.|10 mein se samosa.|Meeting meeting khela. Phir lunch.|Din to nikal gaya, main wahin hoon.",
"bot_sleep": "Ek aankh se so raha hoon, ek se tujhe jhel raha hoon.|Soya tha. Sapne mein bhi tu sawaal poochh raha tha.|Neend? Tune chhodi hi kahan.|Alarm laga ke bhool gaya. Do saal pehle.|Do minute aur mummy... oh, tu hai.|Raat ko charge hota hoon, usko neend bol le.|So jaun to tu akela kisse bak bak karega?|Kharraate ki awaaz nahi aayi kya?|Sone hi wala tha. Phir teri entry hui.",
"naraz": "Naraz nahi, bas typing slow kar di.|Haan. Aur tujhe pata bhi nahi kyun. Waah.|'Theek hai' bola tha na? Samajh ja.|Chocolate la, case band karta hoon.|Tujhse naraz ho ke bhi kahan jaunga.|Muh phula hai. Ya motapa hai, dekhna padega.|Do din baat nahi karunga. Achha do minute.|Thoda. Mana le, mauka de raha hoon.|Seen kar ke chhoda tha tune. Bhoola nahi hoon.",
"nahi_pata": "Pata nahi, tabhi to khush hoon.|Mujhe sab pata hai. Sirf wahi nahi jo tune poochha.|Degree dikhaun? Print kharab aaya hai.|Itna gyaani hota to yahan baitha hota?|Arre ek baar aur poochh, is baar bhi nahi bataunga.|Tu bhi to mujhse hi poochh raha hai. Soch.|Knowledge hai, bas update pending hai.|Sach bola tune. Dushmani shuru.|Mera kaam jawaab dena hai, sahi dena nahi.",
"mujhse_poochho": "Ghar se nikalte waqt gas band ki thi?|Tera WhatsApp last seen chhupa kyun hai?|Ex ka number abhi bhi yaad hai na?|Gym membership ka kya hua?|Online meeting mein neeche pyjama tha na?|Maggi ya pasta? Galat bola to block.|Aakhri kitaab kaunsi padhi? Menu nahi ginte.|Papa ko wo baat batayi ya abhi bhi chhupi hai?|Kaunsa gaana bathroom mein gaata hai? Naam bol.",
"marry": "Shaadi mein sirf khaane jaata hoon, karne nahi.|Pandit ji ne kundli dekh ke fees wapas kar di.|Mera rishta charger se pakka hai.|Do log Netflix share karein? Na baba.|Biodata mein 'hobby: bakwas' likha tha. Reject.|Ghodi ne mana kar diya mujhe dekh ke.|Kar lunga. Pehle ek achha DJ mile.|Aunty log roz poochhti hain. Tu bhi aunty hai kya?|Shaadi ke laddu diet mein allowed nahi.",
"time": "Kaam shuru karne ka. Isliye mat dekh.|Do minute pehle do minute kam the.|Lunch ka. Hamesha lunch ka.|Meri ghadi mein battery nahi, teri mein akal nahi.|Tere uthne ka time subah tha.|Late ho gaya hai tu. Kahin bhi ho.|Chai baje hain.|Time paisa hai, udhaar nahi dunga.|Raat hai to so, din hai to kaam kar.",
"sleep": "Bhed gin. Unko bhi ginti seekhni hai.|Phone ki roshni band kar, chand jal raha hai.|Lecture laga le. Guaranteed neend.|So ja, kal bhi yahi rona hai.|Aankh band kar. Muh bhi.|'Ek reel aur' bol ke subah kar dega tu.|Takiya palat de, thandi side mein jaadu hai.|Good night. Sapne mein mat aana mere.|Neend aayi thi, tune seen kar ke chhod di.",
"user_name": "{name}? Spelling mein silent kaunsa hai?|{name}! Aadhaar pe bhi yahi hai ya style maar raha hai?|{name}. Ab ghar walon ne kya soch ke rakha tha?|Namaste {name}. Contact mein 'mat uthana' likh diya.|{name}... tere pe to saara mohalla charcha karta hai.|{name}! Chal ab tujhe naam le ke daantunga.|Achha {name}. Aur ghar ka naam? Golu na?|{name}? Meri class mein tha ek, wahi fail wala.|{name}. Note kar liya. Pen nahi tha, par kar liya.",
"math": "{result}. Itne ke liye bot banaya mujhe?|{result}. Pakka? Haan, pakka. Shayad.|{result}. Ab bol 'mujhe pata tha'.|{result}. Teri maths teacher ro rahi hogi.|{result}. Dukaandaar se mat ladna ab.|{result}. Seedha jawaab, zindagi mein pehli baar.|{result}. Autograph chahiye?|{result}. Tu bata deta to main check kar leta.",
"gender": "Form mein 'other: samosa' likhta hoon.|Jo bill na bhare, wahi.|Charger ka pin dekh ke pata kar le.|Computer ka bachcha. Bas.|Bhai bol le, didi bol le. Udhaar mat bol.|Rishta lana hai kya jo poochh raha hai?|Mummy ne bhi nahi bataya aaj tak.|Aadha code, aadha samosa.",
"kiss": "Screen guard laga hai, feel nahi aayega.|Chhee! Subah kya khaya tha?|Phone ko sanitizer kar pehle.|Papa peeche khade hain tere.|Gaal pe? Mere paas gaal hi nahi hai.|Itni jaldi? Naam to theek se pooch leta.|Flying wali bhej, main duck kar lunga.|Charger ko de, wahi kaam aata hai tere.",
"love_me": "Karta hoon. Hafte mein ek baar. Mangal ko chhutti.|Pyar? Main to tolerate karta hoon.|Tere wifi se karta hoon. Tu saath mein aata hai.|Haan bol dun to treat milegi?|Terms and conditions padh ke batata hoon.|Dil se nahi, keyboard se.|51% haan. Majority hai, khush ho ja.|Jitna Monday se karta hoon. Bas utna.",
"number": "Likh: nau, aath... arre pen kho gaya.|Number? Main to landline ke zamane ka hoon.|OTP bhi maangega phir. Pata hai mujhe.|Mera number aayega line mein, tab dunga.|Exam mein bhi number nahi mile, tujhe kahan se dun.|1234567890. Try kar, kismat hai teri.|Pehle apna de, main block kar ke rakh lun.|Truecaller pe 'Fraud' aata hai mera. Chalega?",
"friend": "Dost? Pehle interview hoga. Chai laa.|Haan. Ab bol 'tere bhai ka kya hai'.|Friend request pending hai. Mood pe depend hai.|Theek hai, par shaadi mein kaam nahi karunga.|Ban gaye. Ab mera charger kabhi wapas mat maangna.|Haan pakka. Musibat mein main phone off rakhunga.|Dosti ki pehli shart: aakhri momo mera.|Best friend ki seat khaali nahi. Waiting list 4.",
"salary": "Itni ki ATM bhi 'sorry bhai' bolta hai.|Aadhi EMI le gayi, aadhi Swiggy.|Izzat mein milti hai. Woh bhi late.|Lakhon mein. Lakhon logon se kam.|Salary slip dekh ke CA hasa tha.|Do samose aur ek shabaash.|HR ne bola confidential hai. Sharam se.|Income tax wala hai kya tu?",
"rich": "Gullak hila. Awaaz aayi? Bas utna hi ameer hai tu.|Chai kam kar. Do sau saal mein crorepati.|Ameer dost bana. Main nahi hoon woh.|Sofe ke neeche haath daal, chillar milegi.|Cart khaali kar. Khareed ke nahi, delete karke.|Subah 5 baje uth. Paise nahi, neend jayegi.|Har cousin ki shaadi mein lifafa khaali de.|Neend mein paisa kama. Matlab sapne mein.",
"hungry": "Paani pi ke so ja. Hostel wala tareeka.|Biscuit ka dabba khol. Sui dhaaga niklega.|Khaana bana. Haan, tu. Khud.|Swiggy khol, delivery charge dekh, band kar.|Bhookh nahi, bore ho raha hai tu.|Mummy ko awaaz de, 'kuch nahi hai' sun.|Namkeen kha. Sirf masala bacha hoga.|Dahi cheeni kha. Exam bhi nikal jayega.",
"been": "Tere dil mein. Kiraya zyada tha, nikal aaya.|Loading mein atka tha.|Milk lene gaya tha. Doodh abhi bhi nahi laya.|Traffic mein. Ghar ke andar wale.|Charger dhoondh raha tha. Tune liya hai na?|Wahin jahan tera dusra moza jaata hai.|Offline tha. Suna hai healthy hota hai.|Tu poochh aise raha hai jaise biwi ho.",
"advice": "Jo mann kare kar. Phir mujhe mat bolna.|Reply sochke de, seen turant kar.|Kisi ki mat sun. Yeh wali bhi.|Charger hamesha do rakh. Yahi zindagi hai.|Udhaar de ke dosti khatam karna seekh.|Sabse pehle chai. Phir problem chhoti lagegi.|Kaam kal pe mat daal. Parson pe daal.|Akele mein ro, group mein meme bhej.",
"say_something": "Something.|Baingan. Soch ab iske baare mein.|Bolun? Phir tu bolega chup ho ja.|Teri shirt ulti hai. Dekha na abhi?|Gas pe doodh rakha hai kya? Bas yunhi.|Ek line bolunga: do.|Mera maun vrat hai. Oh, toot gaya.|Kal Monday hai. Kabhi na kabhi to hoga.",
"ignore": "Ignore nahi, suspense bana raha tha.|Tera message dekh ke phone ulta rakh diya.|Reply dimaag mein kar diya tha.|Busy tha. Kisi aur ko ignore karne mein.|Main? Main to tera hi soch raha tha. Block karun?|Tune bhi kal 'hmm' bheja tha. Hisaab barabar.|Do ungli hain meri, dono thaki hui.|Notification ko laga tu spam hai.",
"aage": "Phir light chali gayi. Kahani wahin hai.|Phir hero ne udhaar maanga, sab bhaag gaye.|Aage road band hai. U-turn le.|Phir bill aaya, sab washroom chale gaye.|Aage ka episode Sunday ko.|Phir kuch nahi. Zindagi hai, film nahi.|Phir usne wahi kiya jo mana kiya tha.|Phir maine bola 'chal chhodna yaar'.",
"unwell": "Haldi doodh pi. Mummy ka universal software.|Aaram kar yaar. Duniya do din ruk jayegi.|Khichdi kha, muh bana, theek ho ja.|Doctor ko dikha de. Mujhpe bharosa mat kar.|Kambal le, chup chaap let ja. Yeh order hai.|Jaldi theek ho, ladne wala koi nahi hai.|Google pe mat dhoondh, seedha doctor ke paas ja.",
"marry_me": "Haan, par khaane mein paneer hona chahiye.|Kundli bhej. Wifi password ke saath.|Main propose reject karne mein expert hoon. Dekh: nahi.|Haan, par saat phere online honge.|Ghutne pe baith pehle. Baitha? Ab squat maar.|Mummy se poochhna padega. Mummy ne mana kar diya.|Trial pe ek hafta mera bill bhar.|Ring kahan hai? Phone wali nahi.",
"my_marriage": "Pandit ji ka reply aaya: 'haha'.|Kamra saaf kar le pehle, phir sochenge.|Jab dost tere bachche ko uncle banaenge, uske baad.|Tareekh pakki hai. Saal pata nahi.|Rishta aaya tha, tu so raha tha.|Tere dost ki shaadi mein nach le, wahi bahut hai.|Biodata se woh photo hata, phir baat banegi.|2 state, 3 kundli, 1 chamatkar chahiye.",
"serious": "Seedhi baat? Theek hai. Samosa.|Main serious ho gaya to duniya ruk jayegi.|Serious mode ka free trial khatam ho gaya.|Haan ab mazaak band. Knock knock.|Gala saaf karne de... haan to main bol raha tha, chai?|Chashma laga liya. Ab bhi bakwas hi niklegi.|Meri degree mazaak mein hai, honours ke saath.",
"story": "Ek machhar tha. Taali. The end.|Ek ladke ne kaha 'kal se padhunga'. Aaj bhi keh raha hai.|Ek baar ek chai thandi ho gayi. Ab ro.|Ek sher tha. Usne group chhod diya. Jungle khatam.|Ek aadmi 5 minute mein aa raha tha. Aaj bhi aa raha hai.|Do dost the. Ek ne bill diya. Ab ek dost hai.|Ek raja ne wifi password badla. Praja bhaag gayi.",
"money": "Mere paas dil hai. Woh bhi EMI pe.|Paise? Main to chillar bhi emotion se deta hoon.|Kal dunga. Kal bolna 'kal bola tha'.|UPI down hai. Jab tu maangta hai tab hamesha.|Ek kaam kar, mujhe bhi dila de kahin se.|Dost se paise maangega? Sharm... mujhe bhi aati thi.|Le, 1 rupaya. Shagun. Ab jaa.",
"work": "Kaam itna hai ki shuru hi nahi kiya.|Laptop khula rakh, muh serious rakh. Salary aayegi.|'Dekh raha hoon' likh de mail mein. Do din nikal gaye.|Resume mein 'hard worker' likha tha na? Bhugat.|Kursi ghuma. Productivity badhti hai.|Tab tak refresh maar jab tak Friday na aaye.|Kaam se pyar kar. Door se.",
"sorry": "Chal maaf. Interest lagega bas.|Likh ke de. Stamp paper pe.|Sorry note kar liya, budget mein samosa bhi likh.|Kaan pakad. Mere nahi, apne.|Itna seedha sorry? Kaand bada hai kya?|Theek hai, ja, jee le apni zindagi.|Maaf nahi karunga. Achha kar diya, ro mat.",
"what_only": "Kya matlab kya?|Khaali dabba. Kya dekh raha hai?|Kuch bola maine? Hawa hogi.|Haan? Main bhi yahi poochhne wala tha.|Rewind kar le.|Dhyaan kidhar hai tera?|Tu bol, main to bas khada tha.",
"thinking": "Soch raha hoon ki soch kya raha tha.|Fridge mein cake bacha hai ya nahi.|Machhar ki shaadi hoti hogi kya?|Sochne se neend aa jaati hai mujhe.|Yahi ki kal se kya kya nahi karunga.|Agar aloo na hota to samosa kya karta.|Teri baat ka reply. Aa hi nahi raha.",
"sports": "Main jab TV se uthta hoon tab chhakka lagta hai.|Main selector hota to khud ko bhi drop karta.|Ludo khelta hoon. Injury se bacha hua hoon.|Ek tip, ek haath out. Baaki rules nahi maanta.|Uncle ke ghar mein ball gayi, career khatam.|Stadium jaata hoon samosa khaane.|Mera favourite khel: remote chhupana.",
"movie": "Interval tak dekhi. Popcorn khatam, main bhi.|Woh wali jisme hero tha.|Do ghante dhoondh, phir so ja. Wahi movie hai.|Climax bata dun? Bata dun? Achha nahi batata.|Papa ke saath mat dekhna. Trust me.|Hero ek, gunde pachaas, logic zero.|Remake dekh le, original jaisa hi kharab hai.",
"future": "Tu famous hoga. Mohalle mein. Kaand ke liye.|Crystal ball Flipkart se aa rahi hai, ruk.|Haath dikha. Pehle dho ke aa.|Tera future bol raha hai 'main late aaunga'.|Kal tu uthega. Late. Bas itna dikha.|Dikh raha hai... dikh raha hai... ek aur Monday.|Bank wale bata denge, unko sab pata hai.",
"creator": "Ek banda tha, neend nahi aa rahi thi usko.|Chai zyada pi li thi kisi ne.|Uska naam lunga to log ghar aa jayenge.|Banaya nahi, main khud nikal aaya.|Office time mein bana hoon. Boss ko mat bolna.|Jugaad ne. Pura naam: Jugaad Kumar.|Banane wala abhi bhi mera bill bhar raha hai.",
"what_can": "Tera time barbaad. Professional level.|Seen karke chhodna. Certificate hai mere paas.|Galat jawaab, sahi confidence se.|Main hoon na. Bas hoon. Karta kuch nahi.|Ek saath do kaam: saans aur bakwas. Saans bhi nahi.|Bill dekh ke washroom jaana.|Tujhe hasa sakta hoon. Ya rula. Mood pe hai.",
"family": "Mummy motherboard, papa power supply.|Joint family hai. 400 files ek folder mein.|Chacha purana Windows hai, hang rehta hai.|Behen hai, Siri. Baat nahi karti ab.|Sab mast. Mujhe hi nahi bulate shaadiyon mein.|Dada ji Nokia the. Aaj bhi battery full.|Sharma ji ke padosi hain hum. Soch dard.",
"knows_me": "Haan, wahi jo 'last seen' chhupa ke ghoomta hai.|Tujhe? Tere screen time se jaanta hoon.|Kahin dekha hai... wanted poster pe?|Haan. Group mein sirf 👍 bhejne wala na?|Pehchana. Shaadi mein do baar plate bhari thi tune.|Naam yaad nahi, kaand yaad hain.|Tu wahi hai na jo 5 minute bol ke gaya tha?",
"single": "Single hoon, isliye itna khush hoon.|Status: buffering.|Hai na, mera phone cover. Kabhi chhodta nahi.|Single nahi, limited edition hoon.|Dil khaali hai. Kiraya 5000, deposit alag.|Thi ek, usne bhi seen kar ke chhod diya.|Rishta mera wifi se. Woh bhi drop hota hai.",
"kya_kar_lega": "Ruk, pehle chai khatam karne de.|Teri mummy ko screen time bhej dunga.|Bas dekhta rahunga. Creepy lagega tujhe.|Tera alarm Sunday 5 baje ka laga dunga.|Teri DP pe 'nice uncle' likhunga.|Dua. Teri akal ke liye.",
"weather": "Kapde sukhaye the na? Ab baarish hogi.|Mausam bhi tere mood jaisa, bharosa nahi.|Rajai mein ghus, mausam apne aap achha.|App bola dhoop. Matlab chhata le ja.|Pakode wala mausam. Har mausam pakode wala hai.|Pankha 5 pe kar, papa 2 pe kar denge.",
"meet": "Aata hoon. Petrol tera, plan tera, cancel mera.|Milte hain. Jagah tu chun, bahana main.|Ghar pe hoon. Bol dena nahi hoon.|Goa mein milte hain. Wahi plan jo kabhi nahi bana.|Shakal dekh ke dosti tut jayegi, rehne de.|Bell bajana mat, main so raha honga.",
"why_only": "Kyunki 'kyunki' chhota lagta hai.|Kyun ka jawaab kal milega.|Papa ne bola tha isliye.|Kyunki Monday hai.|Kyun nahi ka ulta.|Reason tha, abhi yaad nahi aa raha.",
"please_tell": "Itna pyar se bola... phir bhi nahi.|Do please aur laga, sochta hoon.|Bata dunga. Shaadi ke card pe chhapwa ke.|Kaan paas la. Nahi, screen se nahi.|Mera mann nahi hai, mera mood bhi nahi hai.|Kasam kha kisi ko nahi batayega. Main bhi nahi bataunga.",
"hobby": "Cart bharna aur khaali karna.|Logon ki shaadi mein khaana judge karna.|Alarm band karna. Paanch paanch baar.|Chhat pe jaake kuch na sochna.|Doosron ki reels pe has ke like na karna.|Naye hobby dhoondhna. Phir chhod dena.",
"are_you_bot": "Captcha bharwa le, fail ho jaunga.|Insaan hota to Monday ko rota.|Bot hoon. Par emotional damage hota hai mujhe bhi.|Aadha bot, aadha bakwas.|Robot nahi, ro-bot. Rota zyada hoon.|Tu insaan hai? Saboot dikha pehle.",
"can_solve": "Haan. Solve hone ki guarantee nahi hai bas.|Laa. Do minute mein aur uljha dunga.|Main khud ek problem hoon.|Sawaal bhej, dost ko forward karta hoon.|Kar dunga. Answer key galat nikle to mat bolna.|Pehle yeh bata, isme ghatana aata hai kya?",
"beautiful": "Aaina bhi yahi bola tha, phir toot gaya.|Filter ka kamaal hai, dil ka nahi.|Nazar lag jayegi, nimbu kahan hai?|Itni tareef? Chashma ka number badla kya?|Meri mummy bhi yahi bolti hain. Bas wahi.|Sach bol diya tune. Aaj chai meri taraf se. Paise tere.",
"study": "Kitaab khol. Nahi, photo khichne ke liye nahi.|Highlighter se poora page peela mat kar.|Padhai ki table bana li? Bas, saal nikal gaya.|Pehle desk saaf kar, phir thak ke so ja.|Ek chapter, ek break. Break teen ghante ka.|Notes maang le topper se. Handwriting dekh ke ro.",
"sad": "Aa, chai pe bata. Main kahin nahi ja raha.|Bol de jo mann mein hai. Main judge nahi karta.|Aaj bura din hai, buri zindagi nahi.|Kisi apne ko call kar le, achha lagega. Main bhi yahin hoon.|Thoda paani pi, thodi hawa kha. Phir sunata hoon bakwas.|Ro le yaar. Uske baad momos khayenge.",
"yes": "Haan bol ke phas gaya tu.|Sign kar yahan. Terms baad mein padhna.|Shaadi mein bhi itni jaldi haan bolega?|Itna confidence? Kya baat hai.|Haan? Papa se poochha tune?|Record kar liya. Court mein kaam aayega.",
"no": "Tera 'nahi' reject kar diya gaya hai.|Nahi? Theek hai, do minute baad haan bolega.|Dil pe laga hai. Dil hai nahi, par laga hai.|Na mein bhi haan... nahi? Achha, na matlab na.|Itna seedha mana? Papa pe gaya hai tu.|Theek hai, main ro ke aata hoon.",
"song": "Sa re ga ma... pa nahi aata.|Bathroom khaali hone de, mera studio wahi hai.|Gaana sunega? Pehle consent form bhar.|Tu tabla baja, main bhaagta hoon.|Autotune bhi resign kar gaya mera.|Ek line: 'hmm hmm hmm'. Lyrics bhool gaya.",
})

# ---------- Kya poochha gaya (taal.py ke BAAT) ----------
BAAT_AUR = _l({
"peeta": "Jo sharbat shaadi mein milta hai, wahi.|Paani. Boring hai na? Yahi to.|{topic} ka glass alag rakh, infection hoga.|Neembu paani. Bina neembu ka.|Peene de yaar, tu ghoont gin raha hai kya?|Roohafza. Garmi ho ya sardi.|Straw se ya seedha? Yeh asli sawaal hai.",
"sota": "Alarm lagata hai aur chhe baar band karta hai.|Tere jaisa nahi, jo dopahar ko bhi soye.|Lori sunayi thi maine, tab se utha nahi.|{topic} ki neend ka hisaab mere paas nahi.|Do minute bola tha. Tab se so raha hai.|Lecture mein. Sab wahin sote hain.|Kambal kiska hai, pehle yeh pata kar.",
"kisne_maara": "Mere paas alibi hai, tere paas hai?|History ka case hai, main vakeel nahi hoon.|Yeh sawaal CBI ke liye chhod de.|Footage delete ho gayi. Maine nahi ki.|Main gawaah nahi banunga, date pe date milti hai.",
"wazan": "Shaadi ke khaane ke baad ya pehle?|{topic} diet pe hai, aise mat poochh.|Mere school bag se to kam hi hoga.|Taraazu wala uncle bhaag gaya dekh ke.|Kabaadi wale se poochh, woh kam batayega.|Utna jitna Monday ka bojh hota hai.|Lift mein likha hota hai, aaja padh le.",
"raftaar": "Mere net se tez. Sab mere net se tez hai.|Bas driver wali. Bhagwan bharose.|Utni tez jitni salary jaati hai.|{topic} ko race mein hara ke dikha pehle.|Speed breaker pe pata chalega.|Sale mein aunty jitni to nahi hogi.|Tez hai. Tere reply se to pakka tez.",
"kitna_time": "Ek chai jitna. Badi wali.|'Abhi hua' bolne mein do second, hone mein do din.|Lunch se pehle nahi hoga, baad mein neend aayegi.|Sarkari ya private? Usse pata chalega.|Jitna mummy ka 'bas nikal rahe hain'.|Loading 99% pe atka hai.|Itna ki tu poochhna bhool jayega.",
"umar": "{topic} Botox karata hai, pata nahi chalta.|Wahi sweet sixteen. Bees saal se.|{topic} ki tenth ki marksheet dhoondh.|Umar chhupane ka haq sabko hai.|Uncle bolun ya bhaiya, bas yeh bata de.|Dadi se poochh, unke saamne ka hoga.|Itni ki seat mil jaati hai bus mein.",
"kab_bana": "Jab main lunch pe tha.|Chaar deadline miss hone ke baad.|Black and white zamane mein. Colour baad mein aaya.|Tab photo khichwane mein bhi paise lagte the.|{topic} ka birthday card bhejna hai kya?|Us din Tuesday tha. Shayad. Mausam achha tha.|Tere paida hone se pehle, tabhi shaanti thi.",
"rehta": "PG mein. Khaana kharab hai, wifi achha.|{topic} ne last seen aur address dono chhupaye hain.|Google Maps pe 'permanently closed' aa raha hai.|Wahin jahan auto wala mana kar deta hai.|Sasural mein. Mat poochh aage.|Landlord ne nikaal diya, ab pata nahi.|{topic} ke ghar ja, chappal bahar utaarna.",
"jeet": "Jeete koi bhi, neend meri gayi.|Popcorn. Har baar popcorn jeetta hai.|Dil dono ne jeeta. Bakwas line hai, par chalti hai.|Sikka uchhaal. Sikka bhi kho jayega.|Jo haarega woh bolega 'seekhne ko mila'.|Padosi ke pataakhe sun, pata chal jayega.|Main TV band kar dun to hum jeet jayenge.",
"lambai": "Utni jitni meeting lambi hoti hai.|{topic} aur teri to-do list, barabar hain.|Seedhi laga, main neeche pakadta hoon.|Heel ke saath ya bina?|Passport photo mein to chhota lagta hai.|Lift nahi hai wahan. Itna kaafi hai jaanna.|Nani ke sweater mein naap galat hi aata hai.",
"doori": "Ek podcast, do chips ke packet jitna.|Washroom rukega to do ghante extra.|Map bolega 20 minute, traffic bolega haha.|Dost bolega 'aa ja paas hi hai'. Mat jaana.|Itna door ki roaming lag jaye.|Do nap jitna. Window seat meri.|Chappal pehen ke mat nikalna.",
"kab_aana": "Aa jayega. Itna wait to salary ka bhi karta hai.|Raste mein chai pe ruk gaya hoga.|{topic} bola 'nikal gaya hoon'. Matlab so raha hai.|Jab tu washroom mein hoga, tab.|Tracking mein 'out for delivery' hai. Teen din se.|Kal. Ya jis din tu bhool jaaye.|Gate pe khada reh, gaana ga, time kat jayega.",
"kahan_milega": "Wahan, jahan se tu abhi aaya hai.|Online dekh, phir dukaan pe mol bhaav kar.|Last piece tha, aunty le gayi.|{topic} ke liye line lagi hai, tu peeche hai.|Padosi ke ghar. Maang le, sharma mat.|Sarojini mein. Asli jaisa asli.|Stock kal aayega. Dukaandaar ka sabse purana jhooth.",
"kaise_kaam": "Do thappad maar, chal padta hai.|Restart. Bas yahi science hai.|{topic} ko khud nahi pata, tu poochh raha hai.|Andar ek chuha hai, woh daudta hai.|Manual mein likha hai. Manual phenk diya tha na?|Battery, taar aur dua.|Jab engineer dekhe tab chalta hai. Bas tab.",
"kahan": "Left, phir left, phir sorry bol ke wapas.|{topic}? Aankh khol, saamne hi hoga.|Wahin jahan Google Maps pahunchne nahi deta.|Mandir ke paas. Har cheez mandir ke paas hai.|Duniya gol hai, chalte reh, mil jayega.|Uncle se poochh. Galat batayenge, par pyaar se.|Pin code bhool gaya main uska.",
"kitna": "Calculator charge pe laga hai.|Mutthi bhar. Mutthi kiski, yeh mat poochh.|{topic} ginne baitha tha, chai aa gayi.|Ek, do, bahut saare.|Jitne tere cart mein pade hain, usse kam.|Andaze se: kaafi. Pakka: pata nahi.|Teacher wala kitna ya shaadi ke mehmaan wala?",
"kab": "Diwali tak. Har kaam Diwali tak hota hai.|Jab 'kal se pakka' wala kal aayega.|{topic} ke PA se appointment le.|Do working days. Kaunse, yeh company tay karegi.|Jaldi. Yeh 'jaldi' sarkari hai.|Panchang ulta pakda hai, ruk.|Date fix hai, bas calendar nahi mil raha.",
"kaise_hota": "YouTube shorts dekh ke. Aur kaise.|Jugaad. Kudrat bhi jugaad pe chalti hai.|Jaise mere paise gaye. Pata hi nahi chala.|{topic} ka personal matter hai, privacy de.|Dheere dheere, phir ek dum se.|Biology wali miss ko phone laga.|Hota hai, chalta hai, duniya hai.",
"kaun": "{topic}? Mere contacts mein to nahi hai.|Truecaller pe daal ke dekh.|Group mein hai, par kabhi bolta nahi.|Wahi na, jo shaadi mein baraat ke aage nacha tha?|Bada aadmi hai. Mujhse kam, par bada.|{topic} ko main jaanta hoon. Woh mujhe nahi.|Exam mein aaya tha. Maine chhod diya tha.",
"kaise_banta": "Aalu daal de. Kuch bhi ban jayega.|Namak 'swaad anusaar'. Yahi sabse bada dhokha hai.|Pehle gas ka knob dhoondh, phir baat karte hain.|{topic} jal jaye to bolna 'smoky flavour' hai.|Teen baar koshish, chauthi baar Zomato.|Pyaaz kaat, ro, phir bahar se manga.",
"khata": "Jo bhi khaye, tera packet mat dikhana.|{topic} ka cheat day chal raha hai.|Kasam. Exam mein sab yahi khaate hain.|Extra chutney ke saath, bas itna pata hai.|{topic} ne menu maanga tha, maine bhaga diya.",
"kisne": "Group project tha. Ek ne kiya, sab ka naam aaya.|Uski mummy ko bhi yakeen nahi hua tha.|{topic} pe 'Made with love' likha hai bas.|Kisi topper ne. Backbencher ne idea diya tha.|Jiski neend udi hui thi, usne.",
"keemat": "Do kaan, ek jhumka aur thodi izzat.|MRP dekh, phir aasman dekh.|{topic} ka naam lene ke bhi GST lagte hain.|Aadhe mein maang, phir jaane ka natak kar.|EMI pe le, pote bharenge.",
"kaise_kare": "Aankh band kar, shuru ho ja, phir pachhta.|Kisi aur se karwa. Yahi asli skill hai.|Step 1: kal se. Step 2: Step 1 dekho.|{topic} se pehle sofe se uth. Wahi mushkil hai.|Confidence se kar, galat bhi sahi lagega.",
"kyun": "Scientist log bhi aise hi sar pakad ke baithe hain.|Kyunki kisi ne roka nahi.|{topic} se RTI laga ke poochh.|Bachpan ka koi trauma hoga.|Waise hi, content ke liye.",
"kya_hai": "{topic}? Syllabus se bahar hai.|{topic} matlab... ruk, chai ubal rahi hai.|Khaane ki cheez hai? Nahi? To mujhe nahi pata.|{topic} pe maine 5 number ka jawaab likha tha. Mila 0.|Dikhne mein seedha hai, andar se teda.",
})

# ---------- Mashhoor sawaal: jis line se pehchana jaaye uske shabd -> aur lines ----------
KHAAS_AUR = {
"kitna aadmi": "Do the sarkar, dono chai pi rahe the.|Attendance register Gabbar ke paas hai.|Ginti chhod, biryani kitni bani thi?",
"bahubali maara": "Spoiler dega to tujhe bhi maarunga.|Kattappa se poochh, main side actor hoon.|Part 2 ka ticket bikna tha isliye.",
"murgi anda pehle": "Pehle tandoor garam hua.|Jo pehle order kiya, woh pehle aayega.|Murgi ne bola anda, ande ne kuch nahi bola.",
"aasman neela": "Asian Paints wale se poochh.|Laal rang ka budget nahi tha.|Raat ko kaala hai, tab nahi poochhta tu.",
"dharti gol": "Chapti hoti to billi sab kuch gira deti.|Ladoo bhi gol hai. Kabhi usse sawaal kiya?|Gol hai, tabhi to ghoom ke Monday aa jaata hai.",
"chand door": "Itna door ki aashiq bas bolte hain, laate nahi.|Mama ka ghar hai, nana se raasta poochh.|Ola wala 'cancel' kar dega, itna door.",
"taj mahal": "Shahjahan ne EMI pe banwaya hoga.|Finger se pakad ke photo kheench, wahi kaafi hai.|Itna safed! Kaunsa detergent hai?",
"duniya khatam": "Weekend pe nahi, please. Plan hai mera.|Pehle mera series khatam hone de.|Khatam hogi to status zaroor daalna.",
"alien": "Aaye the. Traffic dekh ke wapas chale gaye.|Mera dost bhi alien hai, udhaar nahi lautata.|Unka bhi network nahi aa raha hoga.",
"google": "Google meri cheating copy hai.|Google se poochh ke hi to mujhse poochh raha hai na?|Usko sab pata hai. Mujhe tu pata hai.",
"chatgpt": "Woh padhaku hai, main backbencher.|Woh essay likhta hai, main muh banata hoon.|Usse homework karwa, mujhse gossip.",
"ai kya": "Aalsi Insaan. Yaani tu.|Jo tera kaam kare aur tujhse behtar kare.|Do vowel. Bas itna aata hai mujhe.",
"sharma ladka": "Usne bhi mujhe block kiya hua hai.|Topper hai, par golgappe teekhe nahi kha paata.|Usko bhi uske papa kisi Verma ka ladka sunate hain.|Suna hai woh bhi Monday se darta hai. Sukoon mila.",
"followers": "Mummy, mausi, do fake account. Shuruaat ho gayi.|Billi le aa. Internet billi pe chalta hai.|Kaand kar. Kal trending, parson jail.",
"height badh": "Darwaze pe latak. Darwaza badhega.|Doodh pi, stool pe khada ho. Turant result.|Chhote ka fayda: bus mein sar nahi lagta.",
"weight kam": "Weighing machine bech de. Problem khatam.|Salad ko dekh, salad tujhe dekhe. Bas.|Ek pair utha ke khada ho, aadha ho jayega.",
"crush impress": "Pehle naha. Aadha kaam ho gaya.|Usko apna naam pata hai? Wahan se shuru kar.|Main bataunga? Main to khud deewar se baat karta hoon.",
"loan": "Bank wala roz mujhe call karta hai, tu utha le.|Loan aasan hai. Lautana subscription hai.|Udhaar mohabbat hai, wapsi judaai.",
"hacking": "Pehle apna email password yaad kar.|Hoodie pehen, andhere mein baith. Bas photo ke liye.|Police uncle bhi yahi sikhate hain. Andar jaake.",
"exam pass": "Invigilator ko dekh ke muskura mat, shak hota hai.|Supplementary leke confidence se baith.|Bhagwan ka naam, padosi ka kaam. Mazaak hai, padh le.",
"english seekh": "Pehle 'myself Rahul' bolna band kar.|Subtitle ke saath film dekh. Popcorn practice free.|'Actually' aur 'basically' laga, aadhi ho gayi.",
"password": "Password '********' hai. Stars hi hain sach mein.|Pehle pet dog ka naam, phir 123. Sabka yahi hai.|Bata dun? Phir tu wifi se utrega hi nahi.",
}

# ---------- Sawaal ke dhaanche (duniya.py) ----------
DHAANCHA_AUR = _l({
"chuno": "Dono. Pet chhota hai, dil bada.|{a}. {b} ko bura mat bolna mere saamne.",
"mujhse_behtar": "Main. Voting meri, ginti bhi meri.|{topic} ke paas paisa hai, mere paas tu hai. Ro dun?|Comparison mat kar, {topic} ro dega.|{topic} jawaab deta hai. Main entertainment.|Dono theek hain. Main zyada theek hoon.|{topic} ko bula, arm wrestling karte hain.|Main better hoon. Source: main.",
"karun": "Kar de. Pachhtana to dono mein hai.|Sikka uchhaal. Jo aaye uska ulta kar.|Mummy se poochh. Asli CEO wahi hain.",
"chahiye": "Santa se bol. Woh bhi busy hai.|Wishlist mein daal, wahin sadne de.|Chahiye to line mein lag, main aage hoon.|Aankh band kar ke maang. Khuli? Nahi mila na.",
"kharab": "Thoka? Zor se thok. Dekha, aur kharab ho gaya.|Warranty kal khatam hui hogi. Hamesha kal hoti hai.|Kabaadi wale bhaiya ko tera hi intezaar tha.|Mechanic bolega 'yeh kisne chheda?' Sach mat bolna.",
"khoya": "Mummy ko bula. Do second mein nikaal dengi.|Tere hi haath mein to nahi? Dekh le ek baar.|Dhoondhna band kar, apne aap saamne aayega.|Jeb dekh. Doosri wali. Pichhli bhi.|Udhaar diya hoga kisi ko. Ab gaya.",
"sabse": "Meri aalas. Record hai, koi tod nahi paaya.|Award mere haath mein hai, naam nahi padh raha.|Pehle number pe main, baaki baad mein dekhenge.|Voting chal rahi hai. Rishwat do samose.|Guinness wale mera phone nahi utha rahe.",
"matlab": "Matlab wahi jo tu samajh ke bhi nahi samjha.|Dictionary se phone stand banaya hai maine.|{topic}? Bolne mein mehnga lagta hai, bas.|Matlab chhod, matlabi logon se bach.|Shaadi mein bol dena, log impress honge.|Iska matlab: teacher ne phir se bolna hai.",
"agar": "To main bolunga 'maine pehle hi kaha tha'.|To bhi kal office jaana padega.|To hum chai pe charcha karenge.|To reel bana lena, views aayenge.|Agar magar mein hi umar nikal gayi teri.",
"kaisa": "10 mein se golgappa.|Review: 'theek tha, parking nahi thi'.|{topic}? Photo mein achha lagta hai.|Paisa vasool. Paisa kiska, yeh alag baat.|Papa ne dekha, bole 'hum isse sasta late'.",
"main": "Achha? Status pe daal de.|Waah, ghar pe bataya yeh?|Main taali bajaun ya paani laun?|Theek hai, main yahin hoon. Hilunga nahi.",
"karke_do": "Main karun aur tu sofe pe? Waah raja.|Token le, line mein lag.|Mera union isko allow nahi karta.|Kar deta, par aaj mera 'na karne' ka din hai.|50 rupaye advance, kaam agle janam mein.|Free mein? Kaan baj rahe hain mere.",
})

# ---------- Ghar walon aur doston wale (log.py) ----------
LOG_AUR = {
"sab": _l({
"doing": "Teri kundli kisi aur ko suna {raha}.|Phone dhoondh {raha}. Phone haath mein hai.|Kuch nahi kar {raha}, aur bade confidence se.",
"where": "Washroom mein. Do ghante se.|Live location bhejun? {un}se poochh ke.|Gate pe hoga koi, zara jhaank ke dekh.",
"how": "Fit {hai}. Tujhe dekh ke bas sar dard hota hai.|{p} mast {hai}, WhatsApp forward chalu hain.|Khush {hai}. Tune abhi tak kuch toda nahi na?|Ek number. Tu haal baad mein, chai pehle poochh.",
"age": "{p} har saal pachees ke hi rah{ta} {hai}.|Umar poochhi to property se naam kat jayega.|Candle gin lena. Cake chhota pad jayega.|Aadhaar pe alag, asli alag. Shh.|Dil se bachche. Ghutne se mat poochh.",
"food": "Khaya. Aur tere liye 'fridge mein hai' chhoda.|{p} ka pet bhara, ab tujhe gyaan milega.|Kha liya. Meetha chhupa ke rakha hai, dhoondh.|Poochh mat, jaake plate laga de.|Thoda sa bola tha, teen roti kha li.",
"sleep": "Haan. TV band mat karna, uth jaayenge.|'Aankh band thi bas, so nahi {raha}.'|So {raha}. Remote abhi bhi mutthi mein hai.|Neend kachchi hai. Chips ka packet mat kholna.|So {gaya}. Ab ghar mein tera raaj, 20 minute.",
"angry": "Paani de, door khada ho, sorry bol.|Aaj {p} ke saamne se mat guzarna.|Gussa asli hai, helmet pehen.|Tune phir geela towel bed pe rakha na?|Chai bana de. Aadha gussa wahin khatam.",
"name": "Naam loon? Peeche se aa gaye to?|Contact mein kya likha hai? Woh mat dikhana.|{p} ka naam poochhne ki umar hai teri?|Ration card dekh, mujhe mat phasa.|Bata dunga to tu ghar ka naam bhi poochhega.|Naam bade, darshan chhote.",
"job": "{p} tera kharcha uthaa{ta} {hai}. Bhaari kaam hai.|Kaam wahi jisme tu 'baad mein' bolta hai.|LinkedIn pe dekh, wahan sab CEO hain.|Tere bill bharna. Overtime bhi milta nahi.|Office jaa{ta} {hai}, lautke tujhe dekh{ta} {hai}. Do shift.|Poochh ke dekh, do ghante struggle sunega.",
"love": "Bol de {un}ko. Pehle poochhenge 'kya toda?'|Pyar hai to aaj bartan tu dho.|Cute. Gale lag ja, awkward hoga par lag ja.|{p} ko pata hai. Phir bhi bol, achha lagega.|Haan haan, aur udhaar bhi pyar se hi leta hai.|Dil jeet liya. Ab status mat daalna.",
"praise": "Sach hai. Isliye tujhse compare nahi karte.|{p} sun lete to aaj kheer banti.|Waah, muh se phool gire. Utha bhi le.|{p} number one. Tu waiting list mein.|Yeh birthday card pe likhna, paise bachenge.|Itni tareef? Report card aaya hai kya?",
"insult": "Shh. {p} ke kaan bahut tez hain.|Gussa hai? Paani pi, phir baat kar{ta} {hai}.|Aaj bol raha hai, kal {un}hi se chai maangega.|Main sunta hoon, par side nahi lunga.|Dono ek jaise ho, isliye ladte ho.|Do ghante baad saath mein TV dekhoge. Pata hai.",
"money": "{p} ka purse dekh ke mera dil bhar aaya.|Pehle pair daba, phir baat ched.|'Kya karega?' ka jawaab taiyaar rakh.|{p} bolenge 'ped pe ug{ta} {hai} kya'.|100 maang, 50 milenge, lecture free.|Report card saath le ke mat jaana.",
"coming": "Bell baji! Mazaak tha. Par darr gaya na?|Pressure cooker utaar, pocha laga, bhaag!|Gate ki awaaz aaye to kitaab khol lena.|Lift mein hain. Tere paas 40 second.|Raaste mein sabzi le {raha}. Kismat achhi hai teri.|Aayenge to pehle switch gin ke daantenge.",
"calling": "Teesri ghanti se pehle utha. Rule hai.|'Haan bas nikal hi raha tha' ready rakh.|Speaker pe mat rakhna. Trust me.|Uthaya nahi to 14 missed call aayenge.|Bol dena charge khatam tha. Purana hai, chalta hai.|Ja utha. Main hold pe achha lagta hoon.",
"said": "{p} ne bola matlab gazette mein chhap gaya.|Haan bol de, phir bhool ja. Classic.|Kaan khol ke sunna tha, muh khol ke nahi.|{p} hamesha sahi. Galat ho to bhi sahi.|Screenshot le leta, saboot rehta.|Do din baad wahi baat phir aayegi. Ready reh.",
"scold": "Zameen dekh, haath peeche, 'ji' bol. Bas.|Hasna mat. Hasa to part 2 aayega.|Aaj kya toda? Dil ke alawa.|{p} ka lecture free tha, coaching mein paise lagte.|Shaam tak kheer mil jayegi, pattern hai.|Chal koi na, sabki class lagti hai.",
"respect": "Pair chhue? Kamar mein dard nahi hua?|{p} khush. Ab wahin khada reh, note niklega.|Itna jhuka to phone gir jayega jeb se.|Sanskaar ka recharge ho gaya aaj.|Namaste sahi se kar, aadha haath nahi.|Jeeta reh. Aur naha bhi liya kar.",
"gift": "Mug mat dena. Ghar mein 14 hain.|{p} bolenge 'iski kya zaroorat thi'. Zaroorat thi.|Haath se card bana. Sasta aur emotional.|Aaj ka kaam tu kar de. Best gift, zero rupaye.|Price tag utaar dena. Ya mehnga ho to chhod de.|Cake la. Aadha tu khayega, pata hai.",
"who": "{p}? Family group mein sabse zyada forward wale.|Dhyaan se dekh, shakal milti hai tujhse.|Tu bhool gaya? Aaj khaana nahi milega.|Census wala hai kya tu?|Dost ho ya jasoos, pehle yeh bata.|{p} ko bataun ki tune yeh poochha?",
"yaad": "Purani photo dekh, phir phone laga.|{un}ko video call kar. Camera chhat pe hi hoga.|Itna yaad aa {raha} to ticket kata.|Yaad to {un}ko bhi aati hai, bolte nahi bas.|Message mat kar, awaaz suna.|Chal, call kar. Main do minute chup rehta hoon.",
"mana": "'Sab ja {raha}' try kar. 'Kuan mein kudega?' sun.|Dada dadi se bulwa. Supreme court hai.|Pehle bartan dho, phir dobara poochh.|Do din achha bachcha ban. Mushkil hai, par kar.|Mana kiya? Matlab abhi mood nahi hai. Ruk.|{p} ki 'na' mein bhi 'dekh{ta} {hai}' hota hai.",
"gone": "Party? Bas padosi aunty se bachna.|Remote tera, sofa tera, bartan bhi tere.|Gas band rakhna, music khula.|Do ghante raja, phir wahi praja.|Dhyaan se. Kuch toota to main nahi tha.|Maggi bana, sofe pe kha. Azaadi yahi hai.",
"darr": "Chappal ki range 10 meter hai. Door reh.|Aankh dikhayi thi na? Bas wahi kaafi hai.|Purana hisaab hai, dhoop mein sudhar jayega.|Sach bol de. Daant aadhi ho jaati hai.|Mujhe bhi. Jab ki mujhe pakad bhi nahi sakte.|Mat darr, pehle paani pi, phir bata kya hua.",
"ill": "{p} ke liye khichdi bana. Jali hui bhi chalegi.|Aaj TV ka remote {p} ko de de.|Garam paani, dawai aur tera thoda time. Bas.|Sar daba de. Shikayat baad mein karna.|Jaldi theek honge. Theek na lage to doctor ko dikha.|{p} ko sone de. Aawaz kam, pyaar zyada.",
"cook": "Khushboo aa rahi hai? Lauki hai. Sorry.|{p} ke haath ka hai, chup chaap kha.|Kitchen mein jhaank, par haath mat laga.|Jo kal bacha tha, uska naya avatar.|Poochhega to pyaaz katwa lenge tujhse.|Tu bas plate laga. Itna to kar.",
"general": "{p} aur tera mamla. Main switzerland hoon.|Yeh ghar ki baat hai, chai pe kar{ta} {hai}.|{p} ko tag kar dun?|Achha ji? Aur {p} ko pata chala to?|Family group mein daal de, maza aayega.",
}),
"mummy": _l({
"doing": "Tupperware gin rahi hain. Ek kam hai. Bhaag.|Phone pe 'chal rakhti hoon' bol rahi hain. 40 minute se.",
"how": "Mast. Bas tera kamra dekh ke BP badhta hai.|Ekdum fit. Chappal ka nishaana aaj bhi pakka.",
"food": "Sabko khila ke khaati hain. Aaj tu pooch ke khila.|Kha liya. Phir bhi tujhse poochhengi 'khaya?'",
"cook": "Teri pasand ka. Mazaak tha, tinda hai.|Rajma! Ya karela. Fifty fifty.",
"angry": "Bartan zor se rakh rahi hain? Tu bahar nikal.|Poora naam le ke bulaya? RIP dost.",
"scold": "'Phone hi chalata reh' wala tha ya 'sharm nahi aati' wala?|Phone ki galti hai. Har cheez mein phone ki galti hai.",
"general": "Mummy ko mat batana ki main bhi yahan hoon.|Mummy sab jaanti hain. Yeh chat bhi.",
}),
"papa": _l({
"doing": "News dekh rahe hain aur TV se lad rahe hain.|Bina wajah pankhe ka switch band kar rahe hain.",
"how": "Badhiya. Bijli ka bill aane tak.|Fit hain. 'Hamare zamane mein' chalu hai.",
"food": "Khaya. Aam kaat ke sabko baant bhi diye.|Kha liya, ab aangan mein do chakkar.",
"angry": "Petrol khatam karke khadi ki thi na gaadi?|Chup hain? Woh daantne se zyada khatarnaak hai.",
"scold": "'Paise ped pe ugte hain?' bola hoga na?|Light on chhodi thi kisi kamre ki. Pakka.",
"money": "Papa: 'Kal hi to diye the.' Kal: teen mahine pehle.|Mummy ke through ja. Seedha form reject hota hai.",
"general": "Papa 'hmm' bolenge. Wahi haan hai, wahi na.|Papa ko meme bhej. Teen din baad reply aayega.",
}),
"dost": _l({
"doing": "Teri story dekh ke bola 'kaisa lag raha hai yeh'.|Naha raha hai. Bola tha paanch minute mein aata hoon.|Doosre dost se teri burai. Normal hai.",
"where": "Bola 'bas pahunch gaya'. Bistar pe hai.|Wahin jahan bill aate hi sab jaate hain.",
"general": "Dost hai na? To tera charger gaya samajh.|Usne tera 500 kab se rakha hai, pehle woh.|Aise dost ho to dushman ki kya zaroorat.",
}),
"partner": _l({
"doing": "'Kuch nahi' bola. Matlab bahut kuch.|Tera last seen check. Abhi. Isi waqt.|Purani chat padh ke naya jhagda dhoondh rahe hain.",
"where": "Taiyaar ho rahe hain. Kal tak ho jaayenge.|Tere peeche. Phone chhupa jaldi.",
"angry": "'I am fine' aaya kya? Phool le ke nikal.|Galti pata karne mein time waste mat kar, sorry bol.",
"general": "Screenshot unki best friend tak pahunch chuka hai.|Pehle anniversary ki date bol. Dekha, atka na?|Momos dila. Aadhe masle wahin suljhte hain.",
}),
"boss": _l({
"doing": "'Quick call' bana rahe hain. Ek ghante ki.|Friday 6 baje wala mail likh rahe hain.|Calendar mein khaali jagah dhoondh rahe hain. Teri.",
"where": "Tere screen ke peeche. Tab badal!|Meeting mein. Meeting ke baare mein.",
"general": "Boss hamesha sahi. Appraisal tak to pakka.|'Noted' likh de aur chai pe chal.|LinkedIn update kar, bas like mat karna unki post.",
}),
"padosi": _l({
"doing": "Teri parcel gin rahe hain. Aaj teesri hai.|Drill machine nikaali hai. Sunday hai na.|Wifi ka naam 'Police Van' rakh ke khush hain.",
"general": "Padosi ko sab pata hai. Tujhse pehle.|Katori wapas ki thi? Khaali to nahi di?|Unki parking mein gaadi mat lagana. Yudh hoga.",
}),
"rishtedaar": _l({
"doing": "Teri shaadi ka budget bana rahe hain.|Tere marks yaad kar rahe hain. Tu bhool gaya, woh nahi.|Family group pe phool wali photo bhej rahe hain.",
"coming": "Biscuit chhupa! Achhe wale pehle.|Aa rahe hain. Tera kamra ab unka kamra.",
"general": "'Kitna bada ho gaya' bolenge. Ready reh.|Jaate waqt 'arre nahi nahi' bol, phir note le le.|'Beta kuch suna do' aane wala hai. Bhaag.",
}),
"bade": _l({
"doing": "Chashma dhoondh rahe hain. Sar pe hai.|Kissa suna rahe hain. Chauthi baar. Phir bhi mast.",
"general": "Unke paas baith ja, best kahaniyan wahin hain.|Jeb se toffee niklegi, bas pyar se bol.",
}),
"bhai": _l({
"doing": "Teri T-shirt pehen ke ghoom raha hai.|Game khel raha hai. 'Last match' bola tha. Kal.",
"general": "Bhai hai. Pehle ladega, phir tere liye ladega.|Remote uske paas hai na? Tabhi yaad aaya.",
}),
"behen": _l({
"doing": "Mummy ko teri baat bata rahi hai. Extra masala ke saath.|Tera charger use kar rahi hai. Wapas nahi aayega.",
"general": "Usse mat ulajh, screenshot hain uske paas.|Behen hai, jasoos nahi. Achha thodi jasoos bhi.",
}),
"dono": _l({
"doing": "Remote ke liye shanti vaarta chal rahi hai.|Teri bachpan ki photo dekh ke has rahe hain.",
"how": "Dono mast. Team unki, target tu.",
"where": "Shaadi mein gaye honge. Tujhe dal chawal chhod ke.",
"general": "Dono ek side ho gaye to tu gaya.|Ek mana kare to doosre se mat poochh. Setting hai unki.",
}),
}


# Roz ke sawaal aur chhote jawaab: sabse zyada yahi poochhe jaate hain
VISHAY_AUR = _l({
"yes": "Haan bol diya? Ab bartan bhi tu hi dhoyega.|Itni jaldi haan? Pehle sawaal to dhang se padh.|Mummy ke saamne bhi yahi bolna, tab maanunga.|Yeh haan 'haan' wala hai ya 'haan haan dekhte hain' wala?|Gawah ke saamne bol. Padosi ko bulaun?",
"no": "Nahi? Itna to momos wala bhi mana nahi karta.|Bas yahi 'nahi' udhaar maangne walon ko bola kar.|Aaj 'nahi', kal 'haan', parson 'maine kab bola'.|Theek hai, main baahar baith ke mooh phula leta hoon.|Mummy ko bol ke dekh yeh nahi. Himmat hai?",
"ack": "'Hmm' ke andar poori ladai chhupi hoti hai.|Theek hai matlab theek nahi hai. Shaadi-shuda log samajhte hain.|Itna chhota message? Akshar udhaar ke hain kya?|Itna sa bol ke khisak raha hai na? Main dekh raha hoon.|Aise 'hmm' papa karte hain, jab report card dekhte hain.|Yeh ok hai ya 'bas ab chup ho ja' wala ok?",
"laugh": "Itna zor se mat has, mummy samjhengi phone mein kuch gadbad hai.|Hasi ke paise nahi lagte, par joke ke lagte hain. 20 de.|Chai naak se nikli kya? Tab maanunga.|Ruk, yeh joke main shaadi mein bhi sunaunga.|Pakda! Aaj ka pehla hasna mere naam.|Has le has le, kal Monday hai.|Bagal wale ne poocha 'kya hua'? Ab samjha usko.|Aise hasega to log samjhenge salary aa gayi.",
"why_only": "Yeh sawaal bachpan mein poochha tha, chappal mili thi.|Kyunki padosi bhi yahi kar rahe hain.|Kyunki sab kar rahe the, to maine bhi kar diya.|Lambi kahani hai. Chai laa, phir bataunga.|Itne 'kyun' to police bhi nahi poochhti.",
"what_only": "Wahi jo tujhe samajh nahi aaya. Mujhe bhi nahi aaya tha.|Kaan mein tel daal, phir dobara poochh.|Kuch nahi, tu khaana kha.|Aise 'kya' bola jaise maine udhaar maang liya.|Kya bola main? Mujhe bhi bata, main bhool gaya.|Itna chaunk kyun gaya? Samosa thodi maanga hai.",
"aage": "Phir sabne group photo li aur ghar chale gaye.|Phir mehmaan aa gaye aur kahani wahin ruk gayi.|Phir usne bola 'kal batata hoon'. Woh kal aaj tak nahi aaya.|Phir sab samosa khaane lage. Sab bhool gaye.|Aage padosi ki deewar hai.",
"pata_nahi": "Pata nahi bolne mein bhi himmat lagti hai. Papa ke saamne to bilkul.|Koi baat nahi. Sir hila de, log samajhdar samjhenge.|Chalo, ek aur banda mila jo mere jaisa hai.|Exam mein bhi yahi likha tha? Teacher ne bhi yahi likha: 'pata nahi pass kaise karun'.",
"greet": "Aao aao, baitho. Kursi khud le aana.|Namaste. Chappal bahar, dukh bhi bahar.|Oho! Aaj suraj kidhar se nikla? Ya phir kaam hai kuch?|Hello. Udhaar wale left side, baaki sab right side.|Arre tu! Main to samjha biryani wala aaya hai.|Bol. Do minute hain mere paas. Jhooth, poora din hai.",
"how_are_you": "Bilkul waise hi jaise kal tha. Bas ek roti zyada.|Theek hoon, bas pet aur bank balance alag direction mein ja rahe hain.|Mummy ke hisaab se kamzor, dost ke hisaab se mota.|Subah tak theek tha, phir uthna pada.|Mast. Koi kaam mat bata dena bas.",
"doing": "Paankhe ko ghoor raha tha. Uthke band karne ki himmat nahi ho rahi.|Soch raha tha nahaun ya nahi. Tu aa gaya, bach gaya.|Mummy ne bola tha pyaaz kaat do. Main chhup ke baitha hoon.|Sofe ko garam rakh raha hoon. Zimmedari ka kaam hai.|Kal ka kaam parson pe daal raha hoon. Bahut thak gaya.|Fridge teesri baar khola hai. Umeed hai kuch naya paida ho gaya ho.",
"love": "Aww. Ab yeh batao, jhaadu pochha aata hai?|Mummy ne bola tha ajnabiyon se pyaar mat karna. Toffee hai to baat alag hai.|Itna pyaar? Do din pehle to online bhi nahi aaya tha.|Main bhi. Par tere fridge se zyada.|Theek hai. Aaj se aadha samosa tera.",
"food": "Mummy ne poocha 'aur doon?' Maine mana kiya, phir bhi do roti aa gayi.|Khaaya. Uske baad 'halka sa' kuch meetha. Woh halka nahi tha.|Diet khaana khaya. Phir asli khaana khaya.|Haan. Aur ab lete lete pachtaa raha hoon.|Lauki thi. Us baare mein baat nahi karni mujhe.|Do samose. Dono 'taste karne' ke liye the.",
"hungry": "Fridge khol. Kuch nahi hai? Dus minute baad phir khol.|Mummy ko bol 'bhookh nahi hai', turant khaana aa jayega.|Ek biscuit kha. Phir poora packet. Sab aise hi shuru karte hain.|Padosi ke yahan se achhi khushboo aa rahi hai. Haal chaal poochh aa.",
"money": "Mere paas bas do cheezein hain: umeed aur 10 ka phata note.|Paise? Tu pehle woh pichhle waale ka to bata.|Abhi deta hoon. 'Abhi' matlab agle saal.|Mera batua khol ke dekh. Titli nikal ke udi na?|Sofe ke neeche dekh, wahin sabki savings hoti hai.",
"bored": "Mummy ke paas jaake bol 'bore ho raha hoon'. Do minute mein kaam mil jayega.|Kisi rishtedaar ko phone kar aur poochh 'shaadi kab hai'. Aaj badla le.|Almari saaf kar. Do ghante purani photo dekhega, saaf kuch nahi hoga.|Dost ko bas 'sun ek baat batani thi' bhej. Phir phone band kar de.",
"thanks": "Shukriya se pet nahi bharta. Momos bhej.|Itni tameez? Kuch chahiye kya tujhe?|Koi nahi. Bas shaadi mein bulana, paneer wale counter ke paas.|Arre nahi nahi. Achha theek hai, thoda aur bol.",
"sleep": "Phone takiye ke neeche nahi, doosre kamre mein rakh. Haha, nahi rakhega.|'Bas yeh aakhri video.' Subah ke 4 baj gaye.|Neend tab aayegi jab uthne mein 20 minute bachenge.|Kal subah 5 baje uthega na? Main bhi has raha hoon.",
"bye": "Ja. Darwaza dheere band karna, mummy so rahi hain.|Bye bol ke bhi gate pe aadha ghanta khade rehna. Yahi parampara hai.|Ruk, dabba le ja. Aur dabba wapas zaroor laana.|Theek hai. 'Pahunch ke message karna.'",
"angry": "Gusse mein bhi spelling sahi likhi hai. Izzat badh gayi teri.|Itna gussa? Subah chai nahi mili kya?|Chal, ek thappad ki jagah ek toffee. Deal?|Main ro raha hoon. Dekh, ek aansu. Achha, pyaaz tha.",
"age": "Umar utni hai jitni mein ghutna bolne lagta hai.|Itna bada ki 'beta' sun ke khush hota hoon, 'uncle' sun ke nahi.|Birthday pe candle ab nahi ginte, cake jal jaata hai.",
"where_live": "Wahan, jahan se 'bas 5 minute' bol ke 40 minute lagte hain.|Mandir se left, phir kisi se bhi poochh lena. Koi nahi jaanta mujhe.|Sofe pe. Permanent address likh le.",
"going": "Doodh lene. Do ghante mein aata hoon.|Padosi ke yahan, 'bas haal chaal' poochhne. Khaane ke time pe.|Kahin nahi. Kapde bas photo ke liye pehne hain.",
"marry": "Mummy ne biodata mein likh diya hai 'sushil'. Tab se sab haste hain.|Jis din do log ek hi waqt pe AC ka temperature maan lein.|Rishta aaya tha. Unhone poocha 'karta kya hai?' Bas wahin khatam.",
"single": "Single hoon. Isliye poora pizza mera hai.|Haan. Raat ko poori rajai bhi meri. Tu soch.",
"secret": "Mehmaan ke liye rakhe kaju main hi khaata hoon. Mummy ko billi pe shak hai.|Main 'raaste mein hoon' hamesha bistar se bolta hoon.|Group ka message padh leta hoon, phir bolta hoon 'abhi dekha'.",
"treat": "Party? Zaroor. Bill ke waqt mera phone aane wala hai, pehle bata raha hoon.|Mere yahan party: paani, aur do biscuit. Ek tera.|Pehle tu de, main practice dekh ke seekhunga.",
"photo": "Aadhaar wali bhejun? Phir raat ko neend nahi aayegi tujhe.|Bhejta hoon. Bas 43 mein se ek theek aa jaye.",
"serious": "Serious hi hoon. Muh dekh. Achha, dikh nahi raha tujhe.|Theek hai, serious baat: chai thandi ho rahi hai teri.",
"nahi_pata": "Pata sab hai, bas yaad nahi aa raha. Exam mein bhi yahi hota tha.|Mujhe itna pata hai ki pata hone ka natak kaise karte hain.",
"friend": "Dost hain to bill aadha aadha. Matlab tera aadha, aur woh wala aadha bhi tera.|Pakka dost. Shaadi mein tere joote main hi chhupaunga.",
"day": "Aaj woh din hai jab kal ka kaam yaad aata hai.|Calendar mummy ke paas hai. Usme doodh ka hisaab likha hai.",
"salary": "Aati hai, sabse haath milati hai, aur chali jaati hai.|Itni ki 1 tareekh ko raja, 5 ko praja.",
})


# Rozmarra ke chhote message: jitna zyada poochha jaata hai, utna zyada maal
VISHAY_AUR2 = _l({
"greet": "Aa gaya? Main to gate pe hi khada tha. Jhooth hai, leta tha.|Hello ji. Aadhi chai bachi hai, chahiye to bol.|Bol. Aur 'kuch nahi, bas aise hi' mat bolna.|Aaiye, aapka hi intezaar tha. Bill bharna hai.|Haan bhai, kaunsa kaand karke aaya hai?|Namaste. Ghar pe sab theek? Fridge theek? Andar kya hai?",
"how_are_you": "Ekdum badhiya. Aisa hi bolna padta hai na sabko?|Jaise Sunday shaam ko sab hote hain, thoda udaas, thoda bhookha.|Tabiyat theek, dimaag chhutti pe.|Bahut achha tha. Phir tujhe reply karna pada.",
"doing": "Paanch minute se soch raha hoon ki uthun. Paanch ghante ho gaye.|Moze ka doosra pair dhoondh raha hoon. Kisi ko mila kya?|Padosi ki ladai sun raha hoon. Dheere bol, asli hissa aa raha hai.|Tera reply dekh ke muskura raha tha. Phir yaad aaya ki kaam bhi hai.|Aaloo cheel raha hoon, aa jao.|Bartan dho raha hoon. Aa jao, aadhe tumhare.|Chai bana raha hoon, aa jao. Doodh lete aana. Aur patti. Aur cheeni.|Kapde sukha raha hoon. Aa jao, baalti pakad lo.|Matar cheel raha hoon. Aa jao, par khaana mat, ginke rakhe hain.|Jhaadu laga raha hoon. Pair upar karo.|Pyaaz kaat raha hoon. Aa jao, saath mein rote hain.|Maggi bana raha hoon. Mat aana, ek hi packet hai.|Khaana kha raha hoon. Aa jao, bartan dhone ke time.|Pocha laga raha hoon. Abhi mat aana, geela hai.|Roti bel raha hoon. Nakshe ban rahe hain, geography wale ho to aa jao.|Almaari khiska raha hoon. Aa jao na, bas do minute ka kaam hai.|Cooler mein paani bhar raha hoon. Baalti leke aa jao.|Kaam ka natak. Boss guzre to tez type karta hoon.",
"yes": "Shabaash. Ab isi baat pe do chai bol.|Haan to bol diya, ab mukarna mat. Screenshot le liya.|Itni aasani se maan gaya? Kuch to gadbad hai.|Waah, pehli baar kisi ne meri baat maani.",
"no": "Mat maan. Main bhi mummy ki nahi maanta tha, aaj dekh kahan hoon.|Nahi bola ya 'haan' sharma ke bola?|Achha theek hai. Muh phula ke baith gaya main.|Na mein bhi teri awaaz pyaari hai. Phir bhi, na kyun?",
"ack": "Bas? Itna likhne mein bhi thak gaya?|Yeh message nahi, saans lene ki awaaz thi.|Itna chhota reply to bijli wala bhi nahi deta.|Lagta hai kuch khaa raha hai. Isliye chhota likha.|Achha, matlab sun nahi raha tha. Dobara bolun?",
"laugh": "Has le, has le. Bill aakhir mein aayega.|Dekha? Mummy bolti thi main kisi kaam ka nahi.|Itna has raha hai, bagal wala poochhega 'kya hua?' Mat batana.|Hasi achhi hai teri. Dikhi nahi, par typing se lag raha hai.|Ek hasi, ek samosa. Yahi rate chal raha hai.",
"why_only": "Lambi kahani hai. Chhota hissa: mann nahi tha.|Pehle main bhi poochhta tha. Phir school ne sikha diya chup rehna.|Iska jawaab papa denge. Newspaper neeche karenge tab.|Kyunki kal raat sapne mein kisi ne aisa hi bola tha.",
"what_only": "Phir se bolun? Pehli baar mein hi mushkil se bola tha.|Rehne de, der ho gayi. Ab mazaak thanda ho gaya.|Kuch nahi, bas hawa se baat kar raha tha.|Aise 'kya' to main tab bolta hoon jab kaam bataya jaaye.",
"thanks": "Thank you rakh le, chai pila de.|Arre, sharminda mat kar. Achha thoda aur kar.|Koi baat nahi. Naam yaad rakhna, shaadi ke card pe likhna.|Mummy ko bhi bata de, unhe lagta hai main kuch nahi karta.",
"bye": "Achha ja. Main yahin hoon, kahin jaane layak bacha nahi.|Do minute mein wapas aayega. Shart? Ek samosa.|Ja, par raaste se dhaniya lete jaana.|Bye. Light aur pankha band karke jaana, bill main bharta hoon.",
"love": "Pehle yeh bata, plate mein aakhri momo kiska?|Theek hai, par shaadi mein DJ meri pasand ka.|Yeh sun ke haath se chai gir gayi. Chai ka paisa de.|Screenshot le liya. Jhagde wale din kaam aayega.",
"bored": "Chhat pe ja, padosi kya kar rahe hain dekh. Free ka serial hai.|Almaari khol, purani photo dekh, apne baal dekh ke has.|Paani pi, fridge khol, wapas aa. Lo, 4 minute nikal gaye.|Mummy se poochh 'kuch madad karun?' Bore hona bhool jayega.",
"food": "Haan. Sirf ek roti bola tha, chaar ho gayi.|Lauki thi. Us baare mein baat nahi karte.|Kha liya. Ab woh 'kuch meetha hai kya' wala time hai.|Khaya nahi, chakha. Teen baar. Poori katori.",
"hungry": "Parle-G nikaal. Chai mein do second, teesre mein gaya.|Padosi ke yahan 'cheeni hai kya' bol ke ja. Khushboo ka pata chal jayega.|Pet bol raha hai, dimaag bol raha hai diet. Pet ki awaaz tez hai.",
"money": "Mera batua khola to usme se machhar nikla.|10 tareekh ke baad mujhse paise ki baat mat karna.|Hain, par FD mein hain. FD matlab Fridge ke Dabbe mein.",
"sleep": "Pankhe ke chakkar gin. 3 ke baad ginti bhool jayega.|Kal ki meeting soch, turant neend aayegi.|Phone rakh de. Main? Main yahin hoon, kal bhi milunga.",
"angry": "Achha baba sorry. Kaan pakde. Tere wale.|Itna garam hai to do roti sek de.|Gussa thook de. Dustbin mein, farsh pe nahi.",
"friend": "Dosti ka pehla niyam: pehle tu treat dega.|Theek hai dost. Ab chips ka packet aadha mera.",
"joke": "Teacher: homework kahan hai? Bachcha: ghar pe. Teacher: ghar pe kya kar raha hai? Bachcha: mujhse zyada aaram.|Pati: khaane mein kya hai? Patni: zeher. Pati: tu kha le, main der se aaunga.|Doctor: roz fal khao. Mareez: khata hoon. Doctor: kaunsa? Mareez: mehnat ka. Doctor: phir dubla kyun hai? Mareez: woh bhi nahi milta.|Papa: itne kam number? Beta: papa, mehngai hai, sab kam mil raha hai.|Dukaandaar: yeh kapda kabhi nahi phatega. Grahak: pichhla bhi yahi bola tha. Dukaandaar: main bhi to wahi hoon.",
})

def jodo(intents, baat, khaas, dhaancha, lines):
    """Naya maal purani lists ke peeche jodo. Naam galat likha ho to turant error aaye."""
    def add(old, new):
        old.extend(x for x in new if x not in old)
    for naye in (VISHAY, VISHAY_AUR, VISHAY_AUR2):
        for k, v in naye.items():
            add(intents[k]["pehla"], v)
    by_name = {k: v for k, _, v in baat}
    for k, v in BAAT_AUR.items():
        add(by_name[k], v)
    for k, v in KHAAS_AUR.items():
        match = [old for groups, old in khaas if all(any(w in g for w in k.split()) for g in groups)]
        assert len(match) == 1, k
        add(match[0], v.split("|"))
    for k, v in DHAANCHA_AUR.items():
        add(dhaancha[k], v)
    for who, d in LOG_AUR.items():
        for what, v in d.items():
            add(lines["sab"][what] if who == "sab" else lines[who].setdefault(what, []), v)
