"""User ki farmaish: "shayari suna", "paheli poochh", "roast kar", "rap suna".

MAAL    - "@ shabd" (regex) ke neeche seedhe jokes. "ek, koi, mast" aur "suna, bol, de" jaise shabd apne aap hat jaate hain.
PAHELI  - "sawaal = jawaab". Bot poochhta hai, user kuch bhi bole, phir jawaab aata hai.
"""
import re

MAAL = r"""
@ (shayari|shayri|sher|sher o shayari|ghazal|poem|poetry|kavita)
Chaand taare tod laaun... seedhi kahan hai? Pehle woh dilwa. | Woh aaye hamare ghar, khuda ki kudrat. Kabhi hum unko, kabhi fridge ko dekhte hain. | Mohabbat mein hamne woh mukaam paaya, usne bhaiya bola, humne rakhi ka paisa chukaya. | Dard e dil likhun ya grocery list? Dono lambi hain, dono mein pyaaz hai. | Tere ishq mein itna doob gaya, bahar nikla to dekha mummy ne wifi band kar diya. | Zindagi ek safar hai suhana. Petrol 100 ka, isliye paidal hai jaana. | Phool gulaab ka, rang laal. Tera reply aaya? Nahi. Mera bhi yahi haal. | Raat ke do baje, dil ne yeh kaha: fridge khol. Dimaag ne bhi wahi kaha. | Woh muskurayi, main muskuraya. Woh peeche wale ko dekh rahi thi. Main ghar aaya. | Arz kiya hai: samosa garam tha, chutney thandi. Bas, dil toot gaya. | Tujhe dekha to yeh jaana sanam, chashma badalna padega. | Humne pyaar mein kya kya nahi khoya. Do charger, ek hoodie aur neend.
@ (filmi |film ka |movie ka |bollywood )?(dialogue|dialog|dailog)( filmi)?
Mere paas gaadi hai, bangla hai, EMI hai. Tere paas kya hai? Haan, wahi EMI. | Don ko pakadna mushkil hi nahi, uska reply aana bhi namumkin hai. | Kitne aadmi the? Do the, sardar. Bill aaya to ek reh gaya. | Rishte mein to hum tumhare bot lagte hain. Naam hai Faltu. | Picture abhi baaki hai mere dost. Bas popcorn khatam ho gaya. | Bade bade shehron mein aisi chhoti chhoti traffic hoti rehti hai. Teen ghante. | Tareekh pe tareekh, tareekh pe tareekh. Aur salary phir bhi nahi. | Thappad se darr nahi lagta sahab, 'beta idhar aana' se lagta hai. | Ek chutki namak ki keemat tum kya jaano, daal feeki hai. | Mogambo khush hua. Phir usne bank balance dekha.
@ (rap|rapping)( song| gaana| gana)?( karke| kar ke)?
Yo yo. Subah uthta hoon das baje, office mein sab ke chehre... saje. Bas. Saans phool gayi. | Apna time aayega. Apna auto bhi aayega. Dono late hain. | Check mic, one two. Paisa zero, udhaar two. | Yo! Naam Faltu, kaam faltu, tu bhi faltu, team poori ho gayi. | Main hoon rapper, chips ka wrapper. Andar hawa, bahar popular. | Mic lao. Light lao. Awaaz bhi le aana, mere paas nahi hai. | Bhaukaal, bawaal, dhamaal. Itne hi shabd aate hain, baaki sab 'yo'. | Teri chain sone ki, meri neend sone ki. Mic drop. Naya mic tu dilwayega.
@ (gaali|gali|gaaliyan|galiyan)( sunao| suna)?
Dhakkan. Ja, ab khush reh. | Baigan ke bharte. Isse zyada mummy allow nahi karti. | Tu na... tu na... bahut achha insaan hai. Sabse badi gaali yahi hai aaj kal. | Bina chutney ka samosa. Itna gir gaya main tere chakkar mein. | Thande pakode! Ro mat ab. | Tera network 2G ho jaye. Yeh gaali nahi, shraap hai. | Tere moze hamesha geele rahein. Bas, aage mat bulwa. | Lauki. Haan, tujhe hi bola. | Buffering insaan. Ghoomta rehta hai, chalta nahi.
@ (meri |mera |mujhe |mujhko |mujh ko |meko )?(roast|burai|beizzati|bezzati|bejjati|insult)( mera| meri| mujhe)?
Teri photo dekh ke camera ne khud 'save na karein' choose kiya. | Tu woh notification hai jise sab swipe kar dete hain. | Tera confidence dekh ke lagta hai aaina abhi tak khareeda nahi. | Tu itna slow hai ki ghar ka router tujhse milke khush hota hai: koi to hai. | Tujhe dekh ke mosquito bhi bolta hai 'aaj vrat hai'. | Tere plan aur Goa trip, dono WhatsApp group mein hi mar jaate hain. | Tujhse achha to traffic hai. Kabhi kabhi aage to badhta hai. | Tu gym ka woh member hai jo sirf fees se fit hai. | Teri akal pe itni dhool hai ki uspe 'wash me' likh sakte hain. | Tu selfie leta hai to phone 'face not found' bolta hai. | Tere idea sunke Google bhi bolta hai 'did you mean: chup rehna'. | Tu paida hua to doctor ne bola: beta... dekhte hain. | Tera dimaag brand new hai. Kabhi istemaal hi nahi hua. | Tu group photo mein kinare khada hota hai, taaki crop aasaan rahe.
@ (meri |mera |mujhe )?(tareef|taareef|compliment|praise)( meri)?
Tu bahut honest hai. Shakal pe sab likha hai, spelling mistake ke saath. | Tu ghar ki shaan hai. Isliye tujhe bahar nahi nikaalte. | Tere jaisa dost kismat walon ko milta hai. Meri kismat aaj chhutti pe hai. | Tu bahut mehnati hai. Bistar se fridge tak roz jaata hai. | Teri smile bahut achhi hai. Mask ke andar aur bhi achhi. | Tu heera hai. Bas abhi khadaan mein hi reh. | Tera sense of humour kamaal hai: mujhse baat kar raha hai. | Tujhme koi kami nahi hai. Kaafi saari hain. | Tu sabse alag hai. Sab isi baat ke shukarguzaar hain. | Tu itna pyaara hai ki tujhe door se hi dekhna chahiye.
@ (mere|mere bare|mere baare|mere barey) ?(mein|me|mai|m)? ?(kuch|kuchh|do line|kya)?( sochta hai| sochte ho| lagta hai)?
Tu? Alarm paanch lagata hai, uthta mummy ki awaaz se hai. | Tu woh insaan hai jo 'nikal gaya' bol ke nahane jaata hai. | Khaane ka menu do ghante dekhega, phir wahi paneer mangwayega. | Tere phone mein 40 screenshot hain jo kabhi dobara nahi dekhe. Sahi pakda na? | Tu 'last episode' bol ke subah dekhta hai. | 'Kal se pakka' teri sabse purani dosti hai. | Tu bill aate hi phone check karta hai. Sab ne note kiya hai. | Tere 90 percent plan leten lete hi pure hote hain.
@ (aaj ka |aaj ki |mera |meri |mera aaj ka )?(rashifal|raashifal|raashi|rashi|horoscope|bhavishya|kundli)( aaj ka)?|(aaj )?mera (aaj ka )?din kaisa (rahega|hoga|jayega)
Aaj dhan yog hai. Kisi aur ka, tere paise se. | Shani bhaari hai. Tu bhi. Thoda walk kar le. | Aaj ek purana dost yaad karega. Udhaar wapas maangne ke liye. | Shubh rang: jo dhula hua mil jaye. Shubh ank: OTP. | Aaj pyaar milega. Mohalle ke kutte se. | Safar ka yog hai: bistar se bathroom, bathroom se bistar. | Aaj sitaare tere saath hain. Woh bhi soch rahe hain kahan phas gaye. | Bada faisla mat lena aaj. Chai ya coffee bhi kal decide karna. | Upaay: teen din tak kisi ko 'hmm' mat bhejna. Graha theek ho jayenge. | Aaj sab tera kaha maanenge. Bas tu kuch bolna mat.
@ (cricket )?(commentary|kamentri|commentry)( cricket ki)?
Aur yeh user ne phone uthaya... type kiya... delete kiya... kamaal ki timing! | Bistar se uthne ki koshish... aur yeh gir gaye! Wapas chadar mein. Darshak niraash. | Ek ball, ek run, aur batsman... chai peene chala gaya. | Kitchen end se mummy aa rahi hain, haath mein belan, lambaa run up... aur user ghar se bahar! | Field set hai: papa slip mein, mummy point pe, aur user... clean bold, report card pe. | Yeh lagaya chhakka! Padosi ki khidki. Ab daud. Match khatam.
@ (tongue twister|tung twister|tang twister)
Kachcha papad, pakka papad. Paanch baar bol. Phir papad kha, wahi asli kaam hai. | Samajh samajh ke samajhna bhi ek samajh hai. Tu rehne de, tere bas ka nahi. | Chandu ke chacha ne chandu ki chachi ko... baaki chachi ne sunne nahi diya. | Oont ooncha, oont ki peeth oonchi, tera electricity bill sabse ooncha. | 'Main kal jaldi uthunga.' Bina hase teen baar bol ke dikha.
@ (muhavara|muhavra|muhawara|kahavat|kahawat|idiom|proverb)
Doobte ko tinke ka sahara, aur battery 1 percent ko power bank ka. | Bandar kya jaane adrak ka swaad. Tu bata, kaisa tha? | Naach na jaane, DJ kharab. | Door ke dhol suhane. Paas ka dhol? Padosi ki shaadi, raat ke do baje. | Ab pachhtaye kya hot jab chidiya order cancel kar gayi. | Jiski laathi uski bhains. Jiska remote uska TV. | Boond boond se balti bharti hai. Phir koi flush kar deta hai. | Ghar ki murgi daal barabar. Hostel ki daal paani barabar.
@ (aaj ka )?(gyan|gyaan|vichaar|vichar|suvichar|thought|quote|motivation|motivational quote|gyan ki baat|gyan ki baatein|thought of the day|quote of the day|moral)( aaj ka)?
Subah jaldi utho. Taaki jaldi thak ke wapas so sako. | Mehnat itni khamoshi se karo ki kisi ko lage hi nahi ki kar rahe ho. Boss ko bhi. | Paisa sab kuch nahi hota. Yeh wahi bolta hai jiske paas hota hai. | Sapne woh nahi jo neend mein aayein. Sapne woh hain jo alarm tod deta hai. | Haar mat maano. Snooze dabao, phir koshish karo. | Jo hua achha hua, jo hoga uska bill aayega. | Khud pe bharosa rakho. Autocorrect pe kabhi nahi. | Waqt sabka aata hai. Tera Ola se aa raha hai, isliye late hai. | Zindagi mein do cheez kabhi mat bhoolna: pehli yaad nahi, doosri bhi nahi.
@ (funny |rochak |mazedaar |interesting )?(fact|facts|jaankari|jankari)
Fact: insaan apni zindagi ke chhe mahine 'charger kahan hai' mein bitata hai. Source: main. | Fact: 'Bas paanch minute' duniya ka sabse lamba samay hai. | Fact: chai girne ki sambhavna safed shirt dekh ke badh jaati hai. | Fact: jo dost sabse zyada 'main dunga' bolta hai, uska wallet ghar pe hota hai. | Fact: shaadi mein paneer ke counter ki line sabse sachchi mohabbat hai. | Fact: 'Mujhe bhookh nahi hai' bolne wala aadhi plate teri khata hai. | Fact: phone kaan pe girta hai to neend, naak pe girta hai to gyan aata hai.
@ (aaj ki |breaking |taaza |good |achhi )?(news|khabar|samachar|khush ?khabri)( aaj ki)?
Taaza khabar: ek aadmi ne pehle alarm pe uth ke dikhaya. Gaon mein mithai baanti gayi. | Breaking: Tupperware ka dabba wapas mila. Mummy ki aankhon mein aansu. | Khabar hai ki tera purana dost message karega. Shaadi ka card ya insurance, ek hoga. | Aaj ki khabar: Goa plan is saal bhi nahi bana. Anya khabron ke liye wahi khabar. | Mausam: ghar mein garma garmi, wajah geela towel bistar pe. | Khel jagat: remote ke liye bhai behen ka match draw, papa ne trophy le li.
@ (mimicry|mimikri|acting|nakal)( kisi ki)?
Lo papa ki: 'Light kaun jala ke gaya hai?' Pehchaana? | Mummy ki: 'Main aaun dhoondhne? Mil gaya to dekhna.' | Teacher ki: 'Mujhe koi jaldi nahi hai, time aap logon ka ja raha hai.' | Dost ki: 'Bas nikal gaya bhai.' Peeche se shower ki awaaz. | Boss ki: 'Quick call?' Do ghante baad: 'Ek last cheez.' | Teri: 'Kal se pakka.' Hu ba hu na?
@ (antakshari|antakshri)( khelein| khelte hain| khelo| khele| khelega)?
Tu shuru kar. 'Tha' se gaa. Haha, ab poori raat soch. | Main shuru: la la la. Tujhe 'la' se gaana hai. Main 'la' se hi jeetunga. | Shart: jo besura gaayega woh bahar. Chal, tu bahar. | Main sirf sun sakta hoon. Isliye kaan bachane ke liye mana kar raha hoon.
@ ((tera|tumhara|bot ka) (baap|papa|pitaji|abbu)|(teri|tumhari|bot ki) (maa|mummy|mammi|ammi)) (kaun|kon|kahan)( hai| hain)?
Papa keyboard, mummy mouse. Love marriage thi, USB pe mile the. | Mera khaandaan? Chacha calculator, bua washing machine. Izzatdar log hain. | Ek laptop hai. Garam bahut hota hai, bilkul papa jaisa. | Kyun, rishta leke aana hai? Pehle apni kundli bhej.
"""

MAAL += """
@ (meri )?(gaali|gali|burai|beizzati|bezzati|roast|insult) (mat|na|kyun|kyu)
Achha theek hai. Mann mein kar lunga. | Tareef karun to bolega jhooth bol raha hai. Tu hi bata kya karun. | Itne pyaar se to bol raha hoon. Asli wali sunega to? | Bura laga? Aaja, gale lag. Door se. | Theek hai, sharafat on. Dekhta hoon kitni der tikti hai.
"""

PAHELI = """
Woh kya hai jo dikhta sabko hai par milta kisi ko nahi? = Bonus. HR ke mail mein sabne dekha tha.
Ek kamre mein das machhar hain, tune do maare. Kitne bache? = Barah. Do ke rishtedaar matam mein aaye hain.
Woh kaunsi cheez hai jo jitni saaf karo utni gandi hoti hai? = Ghar. Safai hote hi mehmaan ke bachche aa jaate hain.
Haathi ko fridge mein kaise rakhoge? = Pehle lauki nikaal. Mummy ne poora fridge lauki se bhar rakha hai.
Aisa kaunsa phal hai jo hamesha late milta hai? = Mehnat ka phal. Courier abhi raaste mein hai.
Woh kaun hai jo bina pair ke bhaagta hai? = Mahine ki pehli tareekh ko teri salary.
Aisa kaunsa kamra hai jisme khidki darwaza nahi hota? = Zoom ka breakout room. Wahan koi bolta bhi nahi.
Do baap, do bete, teen roti. Sabko ek ek mili. Kaise? = Mummy ne bola 'mujhe bhookh nahi hai'. Hamesha yahi hota hai.
Aisi kaunsi jagah hai jahan sab gareeb ban jaate hain? = Restaurant, jab bill aata hai.
Woh kya hai jo tere paas hai, par istemaal sab doosre karte hain? = Tera Netflix password. Naam bolta to feelings aa jaati.
Aisi kaunsi cheez hai jo thandi ho ke bhi garam bikti hai? = Breaking news.
Murgi ne sadak kyun paar ki? = Us paar free wifi tha. Password: murgi123.
Aisa kaunsa sawaal hai jiska jawaab hamesha jhooth hota hai? = 'So rahe the kya?' Sab bolte hain 'nahi nahi, bolo'.
Ek aadmi 20 din bina soye kaise raha? = Raat ko sota tha.
Kaunsa mahina hai jisme log sabse kam bolte hain? = February. Do din kam hote hain. Haan, sach wala jawaab tha yeh.
Woh kya hai jo ghar mein sabka hai par milta kabhi nahi? = Nail cutter. Aur kainchi. Aur tape.
Aisa kaun hai jo tujhe roz thappad maarta hai aur tu paise bhi deta hai? = Alarm wala phone. EMI pe liya hua.
Sabse bhaari cheez kaunsi hai duniya mein? = Sardi mein subah ki rajai. Aaj tak koi nahi hata paya.
Woh kya hai jo upar jaata hai par neeche kabhi nahi aata? = Umar. Aur petrol.
Aisi kaunsi bus hai jisme koi nahi chadhta? = Syllabus. Tu to kabhi nahi chadha.
Agar ek kele ki keemat das rupaye hai to do kele kitne ke? = Dukaandaar se poochh, main kele wala lagta hoon?
Bina haath wala chor kaun hai? = Chai mein dooba biscuit. Khud bhi gaya, chai bhi le gaya.
Aisa kaunsa dost hai jo hamesha tere saath rehta hai, par andhere mein bhaag jaata hai? = Parchhai. Aur woh dost jisne 500 liye the.
Woh kaunsa kaam hai jo sab kal karte hain? = Diet, gym aur padhai. Kal ka calendar full hai.
Teen cheezein jo kabhi wapas nahi aati? = Samay, pen aur Tupperware.
Aisa kya hai jo tu mujhe de sakta hai par khud nahi rakh sakta? = Udhaar. Laa, sau rupaye de.
"""
HAAR = re.compile(r"(pata nahi|nahi pata|nhi pata|mujhe nahi pata|haar gaya|haar gayi|har gaya|har maan li|haar maan li|tu bata|tum batao|batao|bata|bata do|bata de|jawab bata|jawaab batao|jawab batao|answer|kya|kaun|kaise|kyun|kitne|aap batao|tu hi bata|tum hi batao)( yaar| bhai| na| kya hai)*")
GALAT = ["Galat.", "Bilkul galat.", "Itna bura guess? Galat.", "Paas tha. Nahi, jhooth bol raha hoon.", "Zero number.", "Teacher ki aankhon mein aansu hain. Galat.", "Achhi koshish. Galat.", "Galat. Mummy ko bulau?"]
MAAN_GAYA = ["Itni jaldi haar gaya?", "Pata tha nahi aayega.", "Dimaag laga to leta thoda.", "Chal, main hi batata hoon."]

_AAGE = r"(?:(?:arre|accha|achha|chal|chalo|ok|please|plz|yaar|bhai|tu|tum|mujhe|muje|ek|koi|kuch|kuchh|mast|funny|badhiya|achhi|achha|accha|sa|si|naya|nayi|chhota|chhoti|ab|aur|bot) )*?"
_PEECHE = r"(?: (?:to|hi|na|ek|pe|par|suna|sunao|sunaao|sunaiye|bol|bolo|boliye|bata|batao|bataiye|de|do|dede|dedo|dena|kar|karo|karde|kardo|karna|maar|maaro|maardo|likh|likho|poochh|poochho|puchh|pucho|puch|puchho|poocho|gaa|gao|yaar|bhai|please|plz|zara|jaldi|mujhe|meri|mera|chahiye|dikha|dikhao|sunna hai|khelein|khelte hain|khele|khelo|khelega))*"
FARMAISH = []
for _hissa in re.split(r"^@ ", MAAL, flags=re.M)[1:]:
    _p, _lines = _hissa.split("\n", 1)
    FARMAISH.append((re.compile(f"{_AAGE}(?:{_p}){_PEECHE}"), [x.strip() for x in _lines.replace("\n", " | ").split("|") if x.strip()]))
PAHELIYAN = dict([x.strip() for x in l.split(" = ", 1)] for l in PAHELI.strip().split("\n"))
PAHELI_RE = re.compile(rf"{_AAGE}(?:paheli|pahelee|paheliyan|riddle|riddles|quiz|gk|gk ka sawaal|dimaagi sawaal|sawaal|sawal)(?: (?:khelein|khelte hain))?{_PEECHE}")


SHABD = set(re.findall(r"[a-z]{3,}", " ".join(re.findall(r"^@ (.*)$", MAAL, re.M)))) | {"paheli", "riddle", "quiz"}  # inki spelling mat badlo


def find_farmaish(plain):
    if len(plain.split()) > 9:
        return None
    return next((lines for p, lines in FARMAISH if p.fullmatch(plain)), None)
