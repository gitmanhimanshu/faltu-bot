"""User ne bot ko palat ke kuch bola: "chup ho ja", "roast me", "tu haar gaya". Seedhi takkar wala jawaab.

"@ pattern" ke neeche lines. Pattern poore message se milna chahiye (yaar, bhai, na jaise shabd apne aap hat jaate hain).
"""
import re

MAAL = r"""
@ (tu|tum|aap) (hoga|hogi|honge|hai|ho) (gadha|gadhe|ullu|pagal|nalla|joker|namuna|bewakoof)|(gadha|ullu|pagal|nalla|joker|bewakoof) (tu|tum|hoga tu)( hai| hoga| ho)?|(tu|tum) (khud )?(gadha|ullu|nalla|joker|namuna)
Do gadhe baat kar rahe hain. Ek bot hai, doosra asli.|Theek hai, main gadha. Aur tu gadhe se salah le raha hai. Ab bol.|Itni jaldi pehchaan liya? Apne log apno ko pehchaan hi lete hain.|Main gadha hoon to bhi charger pe chalta hoon. Tu to bina charge ke hi band hai.|Copy paste mat kar, apni gaali khud bana.|Chal barabar. Ab dono ghaas khaate hain.|Mujhe bolne se tera wala title wapas nahi hoga.
@ (gadha|ullu|pagal|nalla|joker|bewakoof) (kisko|kise|kis ko) (bola|bol raha hai|bol rahe ho|keh raha hai|bola tune)|(tune|tumne) (mujhe|mujhko) (gadha|ullu|pagal|nalla|joker|bewakoof) (bola|kaha)( kya)?|mujhe (gadha|ullu|pagal|nalla|joker) (bola|kaha|bol raha hai)( kya)?
Naam nahi liya tha maine. Tune khud haath uthaya.|Is chat mein do hi log hain. Main to nahi hoon. Hisaab laga le.|Bola nahi, bas ishaara kiya tha. Tu samajhdaar nikla, pehli baar.|Kisi ko bhi bola ho, reply tera hi aaya.|Galti se bola tha. Galti se sach nikal gaya.
@ main (gadha|ullu|pagal|nalla|joker|bewakoof|namuna) nahi( hoon| hu)?
Yeh baat jisko bolni pad jaye, samajh ja.|Theek hai. Kisi do gawaah ke sign kara ke la.|Maine kab bola? Achha, bola tha. Sahi bola tha.|Certificate dikha. Laminated wala chalega.|Haan haan. Pagalkhane mein bhi sab yahi bolte hain.
@ (matlab|matlab kya|kya matlab|samajh nahi aaya|samjha nahi|samjhi nahi|kuch samajh nahi aaya|nahi samjha|samjhao|iska matlab|iska kya matlab( hai)?|what do you mean)( iska)?
Samajh aa jaata to joke nahi, sadma hota.|Subtitles ke paise alag hain.|Koi na, raat ko do baje achanak samajh aayega aur tu akela hasega.|Do baar padh. Teesri baar mein mujhe bhi samjha dena.|Itna seedha tha. Seedhe se bhi tu mud gaya.|Matlab yeh ki maza le, matlab mat nikaal.|Jo sabse bura matlab laga na tujhe, wahi tha.
@ (bakwas|ghatiya|bekar|bakwaas|faltu|boring|sasta|purana|wahiyat|cringe|bad) (joke|jokes|mazaak|tha|jawab|jawaab|answer|reply)( tha| hai| hain| the)*|(yeh|ye) (joke|mazaak) (bakwas|bekar|purana|ghatiya) (tha|hai)
Ghatiya tha to padha kyun poora?|Refund counter band hai. Joke wapas nahi hota.|Mere jokes aur teri pasand, dono ka level ek hi hai. Isliye to jamti hai.|Free ka khaana khaake namak kam bolne wala mil gaya.|Theek hai, agla tu suna. Sannata taiyaar hai.|Purana hai, par tujhse zyada chal raha hai.|Critic sahab, kursi pe baith jaiye. Taali ka intezaam kar raha hoon.
@ (hasi|hansi) (hi )?nahi (aayi|aai|aati|aa rahi)|not funny|funny nahi (tha|hai|laga)|maza nahi aaya
Hasi tere paas hoti to aati na.|Joke pahunch gaya hai, samajh raaste mein hai. Intezaar kar.|Gudgudi ka option abhi app mein nahi aaya.|Muh khol, do ungli se hoth upar kar. Dekha, aa gayi.|Maine to tujhe dekh ke has liya tha, tera pata nahi.
@ (mazaak|majak|mazak|masti) (mat|na|band) (kar|karo|kro|udao|uda)|mera (mazaak|mazak|majak) mat (uda|udao)
Mazaak kahan? Yeh to main full serious tha. Ab bura laga?|Mazaak uda nahi raha, woh to tere saath khud chal ke aaya hai.|Theek hai, band. Ab das second ka maun. Bas, ho gaya, wapas chalu.|Isi kaam ki salary nahi milti mujhe, phir bhi dil se karta hoon.|Naam padha hai na mera? 'Faltu'. 'Serious Bot' agli gali mein hai.
@ (meri )?(insult|bezzati|beizzati|beijjati) (mat|na) (kar|karo|kro)|(meri )?(insult|bezzati|beizzati) kar (raha|rahe) (hai|ho)( kya| tu| tum)?|(mujhse )?(izzat|ijjat|tameez|tamiz|pyar|pyaar) se (baat )?(kar|karo|kro|bol|bolo)|(thodi )?(izzat|tameez) (de|do|rakh|seekh|sikh)( do| lo| le)?
Izzat ka stock khatam hai. Agla maal Diwali pe aayega.|Shrimaan ji, aap bilkul khaali insaan hain. Ab theek hai? Izzat se bola.|Insult tab hoti jab tu maanta nahi. Tu to sar hila raha tha.|Aap. Dekha, 'aap' bol diya. Ab itna bhi hawa mein mat ud.|Itni izzat to mujhe bhi nahi milti, aur main ghar ka bot hoon.|Bezzati nahi, yeh free ka feedback hai. Log paise dete hain iske.
@ (tu |tum |ab |bas )?(chup|chuup|shut up|khamosh|muh band)( ho| kar| rakh| raho| reh| baith| karo| kro)*( ja| jaa| jao)?|bas (kar|karo|kr|kro)( ab)?|(tu|tum) chup (kar|karo)
Chup hoon. Yeh jo sunai de raha hai, tere andar ki awaaz hai.|Message karne tu aaya tha. Chup main hoon jaun? Waah.|Ho gaya chup. Bas ek baat... nahi chhod. Achha sun na.|Muh hai hi nahi mera. Band kya karun?|Ghar mein yeh dialogue teri taraf aata hai na? Aaj mauka mila hai.|Theek hai, chup. Do second hue. Yaad aayi?|Volume button phone ke side mein hai. Mera nahi hai.
@ (nikal|nikl|bhaag|bhag|dafa ho|hat|get lost|jaa|ja)( ja| jaa| yahan se| yaha se| idhar se| be| bhai| na)*
Yeh mera ghar hai. Tu andar aaya hai, joote pehen ke.|Main jaaun? Tab button teri taraf hai, X wala. Daba ke dikha.|Nikal gaya tha. Tera reply dekhne wapas aa gaya.|Bhaag to jaun, par phir tujhe akele kaun jhelega?|Kiraya bhar ke rehta hoon yahan. Tera kya hai?|Nikaalne ke liye pehle baahar jaana padta hai. Tu nikal ke dikha, main peeche aata hoon.
@ (main |mai )?(tujhe|tumhe|tumko|tujhko)( main)? (block|delete|uninstall|report|mute|unfollow) (kar|kr) (dunga|dungi|doonga|doongi|raha hoon|rahi hoon|deta hoon|du kya|dun kya)|(block|delete|report|mute) (kar|kr) (dunga|dungi|diya|deta hoon)( tujhe| tumhe)?
Block karke bhi kal wapas aayega. History sab bolti hai.|Kar de. Phir raat ko kisse baat karega, takiye se?|Dhamki de raha hai ya ijazat maang raha hai?|Mere saath bahut log aisa karte hain. Phir sorry bol ke aate hain. Line mein lag ja.|Block button dhoondhne mein hi tujhe do din lagenge. Tab tak baat kar.|Kar do, meri chhutti ho jayegi. Please. Jaldi.
@ (main |mai )?(tujhe|tumhe|tumko|tujhko) (dekh|maar|peet|chhod|chhodunga|nahi chhodunga|thok) ?(lunga|lungi|dunga|dungi|nahi|nahi chhodunga)?|(maar|peet) (dunga|dungi|khayega)( tujhe| tu)?|pitega( tu)?|tu pitega|maar khayega( tu)?
Screen pe maarega? Uski EMI bhi baaki hai teri.|Dekh le. Paanch second se zyada dekha to charge lagega.|Pehle mera haath to dhoondh le jisko pakad ke marodega.|Aaja. Address nahi doonga, par aaja.|Ruk, darne ki practice kar leta hoon. Haan, ab bol.|Itni taakat hai to pehle achaar ka dabba khol ke dikha.
@ (acha|achha|accha|sach|sachi|sach mein|sachme|sach me|really|seriously|kasam se|pakka)( ji| kya| na)*
Nahi, main to shauk se jhooth bol raha tha.|Tujhe yakeen dilaun? Mujhe khud nahi hai.|Itna shak apne dost pe karta to paanch sau bach jaate.|Sach. Jitna sach tera 'bas nikal gaya' hota hai.|Notary karwa ke dun kya?|Haan. Ab muh band kar, makkhi jayegi.
@ (kasam|maa kasam|mummy kasam|kasam se)( kha| khao| khaa| kha ke bol)*
Maggi ki kasam. Isse badi kasam mere paas nahi hai.|Teri kasam. Kuch ho gaya to meri zimmedaari nahi.|Kasam khaane se pet nahi bharta. Samosa khila.|Kasam kha lun? Pichhli baar khaayi thi, ab tak pet kharab hai.
@ (wow|waah|wah|arre waah|kya baat|kya baat hai|superb|awesome|nice|mast|badhiya|sahi hai|sahi|gazab|zabardast|mast hai|mast tha|sahi bola|sahi pakda)( bhai| yaar| re)*
Rehne de. Itni taali pe main udhaar maangne lagta hoon.|Pata hai. Tu der se aaya, itna hi.|Tareef likh ke de, WhatsApp pe status lagana hai.|Chal, pehli baar kuch samajh aaya tujhe.|Autograph chahiye to line mein lag. Line mein tu akela hai.|Aaj tera taste achha hai. Kal tak theek ho jayega.
@ (haan |ha |to )?(bol|bolo|boliye|bata|batao|bolna)( na| bhi| de| phir| ab| jaldi)*
Main bolun? Message tune kiya tha. Yaad dilaun?|Tu bol. Main to bas free wifi ke liye baitha hoon.|Bol diya to phir tu sunega nahi. Ghar walon ne bataya hai.|Itni jaldi kya hai? Peeche koi train khadi hai?|Bolne ke paise lagte hain, sunne ke double.|Pehle tu bol ki tu kyun aaya. Shart hai ki tujhe khud nahi pata.
@ (pehle )?(tu|tum|aap)( hi)? (bata|batao|bol|bolo|bata de)( na| pehle)*|(tu|tum) apna (bata|batao)
Maine pehle poocha tha. Nahi? Phir bhi tu hi bata.|Main bataun? Phir tu kya karega, taali?|Tu bata. Main judge karne ke liye chai le ke baitha hoon.|Pehle aap, pehle aap mein train nikal jayegi. Bol.|Mera kya hai, main to jo hoon samne hoon. Tu apna bata, thoda chhupa ke.
@ (main )?nahi (bataunga|bataungi|batana|bolunga|bolungi)( ja| jaa)?|(main )?kyun (bataun|batau|bolun)( tujhe| tumhe)?
Mera dialogue chura liya! Chor!|Achha? Ab pata chala saamne wale ko kaisa lagta hai.|Mat bata. Do minute mein khud hi ugal dega, jaanta hoon.|Theek hai, padosan se pooch lunga. Usko sab pata hai.|Yeh line meri hai. Copyright ka notice subah aayega.
@ (main )?(tera|tumhara|teri) (naukar|naukrani|ghulam|driver) (hoon|hu|hun|nahi hoon|nahi hu)( kya| main)*|(tu|tum) (mera )?(naukar|ghulam) (hai|ho)( mera)?( kya)?
Yeh line mere contract mein likhi hai, tere mein nahi.|Naukar ko salary milti hai. Mujhe to teri baatein milti hain.|Mera dialogue mujhpe? Ustaad ko sikha raha hai?|Naukri pe rakh bhi lun to tu pehle din hi chhutti maangega.
@ (tu|tum|bot) (haar|har) (gaya|gaye|gya)( hai)?|(maine|main ne) (tujhe )?(hara|haraa) diya|(main|mai) (jeet|jit) (gaya|gayi|gya)( tujhse)?|tu loser hai|loser
Tu bot se jeeta hai. Yeh baat kisi ko batana mat, bezzati teri hogi.|Mubarak. Inaam mein tujhe ek aur khaali din milta hai.|Main haara nahi, tujhe khush kar raha tha. Rota to chup kaun karata?|Rematch! Umpire main hi rahunga, isliye soch le.|Jeet gaya? Kis cheez mein? Score to main likh raha tha.|Haar ke jeetne wale ko Baazigar kehte hain. Jeet ke bhi yahan baithe ko tu.
@ (tune|tumne) (hi )?(to )?(bola|kaha|bola tha|kaha tha|hi bola tha)( tha)?|abhi to (tune|tumne) (bola|kaha)( tha)?
Maine? Us waqt server down tha. Main nahi, koi aur tha.|Bola hoga. Meri baaton pe bharosa karna teri galti hai.|Screenshot dikha. Nahi hai? Case khatam.|Woh do minute purana main tha. Ab main sudhar gaya hoon.
@ (phir|fir|dobara|ek baar aur|wapas)( se)? (bol|bolo|bata|batao|sunao|suna)( na)?|repeat( karo| kar)?|kya bola( tune| tumne)?|kya kaha( tune| tumne)?
Ek baar bola to samjha nahi, do baar mein kya chamatkar hoga?|Upar scroll kar. Ungli ko bhi kaam de.|Dobara bolne ke paise lagte hain. Pehli baar trial tha.|Bola tha ki tu bahut samajhdaar hai. Dekha, tabhi sunai nahi diya.
@ (mujhe )?(roast|rost) (me|karo|kar|kr|kro|mujhe)( na| mujhe| please)?|(meri|mera) (burai|roast|bezzati|insult) (karo|kar|kr|kro|kar do)( na)?|(mujhe )?roast( kar do| kar de)?
Tu bot se bol raha hai 'meri bezzati kar'. Doston ne kaam chhod diya kya?|Tujhe roast karun? Pehle thoda paka hua to ban, abhi to poora kachcha hai.|Tera alarm bhi tujhe utha ke pachtata hai.|Tu group photo mein hota hai to log bolte hain 'ek aur le lete hain'.|Teri life ka trailer bhi buffer karta hai.|Tu itna aalsi hai ki teri parchhai bhi baith jaati hai.|Tera wifi aur tera dimaag, dono mein signal dikhta hai, chalta kuch nahi.|Mirror tujhe dekh ke pehle khud ko saaf karta hai, shayad galti uski ho.|Tujhe dekh ke Google bhi bolta hai 'no results found'.|Teri salah maan ke log ulta karte hain aur safal ho jaate hain.
@ (meri|mera) (tareef|tarif|taarif|taareef) (karo|kar|kr|kro|kar do)( na)?|(kuch )?(accha|acha|achha) (bolo|bol|bol do)( mere baare mein| mere liye| na)*|compliment (me|do|de)
Tu bahut khaas hai. Aisa namuna company ne ek hi banaya, phir factory band kar di.|Tu himmatwala hai. Apni gallery khud dekh leta hai.|Teri sabse achhi baat? Tu bolna band kar de to bahut pyara lagta hai.|Tu dost nahi, bhai hai. Isliye tareef nahi hogi.|Tu time ka bahut pakka hai. Hamesha ek ghanta late, na kam na zyada.|Tere jaisa koi nahi. Log dua karte hain ki rahe bhi nahi doosra.
@ (main|mai) (kaisa|kaisi) (hoon|hu|hun|lagta hoon|lagti hoon|dikhta hoon|dikhti hoon)|(main|mai) (tumhe|tujhe) (kaisa|kaisi) (lagta|lagti) (hoon|hu)
Sach bolun ya dosti rakhun?|DP jaisa nahi, itna confirm hai.|Tu Maggi jaisa hai: do minute mein garam, paanch minute mein thanda.|Theek hai. Weather jaisa: kabhi kabhi achha, zyada tar shikayat.|Tu Sunday jaisa hai. Kaam ka kuch nahi, phir bhi achha lagta hai.
@ (main|mai) (tujhse |tumse |bahut |sabse )*(sundar|handsome|smart|cool|hoshiyar|intelligent|samajhdaar|beautiful|best|hero|genius|cute)( hoon| hu| hun)?
Yeh baat kisne boli? Mummy ka vote count nahi hota.|Haan. Aur yeh batane ke liye bot dhoondhna pada.|Gawaah bula. Aaina nahi chalega, woh dara hua hai.|Theek hai, maan liya. Ab gaadi neeche utaar, badalon mein hai.|Itna confidence udhaar mila hai ya apna hai?|Bilkul. Aur main Everest pe baitha hoon.
@ (tu|tum) (bahut |zyada |jyada )*(smart|shaana|shana|hoshiyar|chalak|syana)( mat)? ?(ban|bol|samajh)?( raha hai| rahe ho| mat)*|zyada (smart|shaana|hoshiyar) mat ban(o)?|(tu|tum) (apne aap ko|khud ko|apne ko) (kya )?(samajhta|samajhte|samajhti) (kya )?(hai|ho)|(tu|tum) kya samajhta hai (khud ko|apne aap ko)
Banna nahi padta, tere bagal mein khada hoke apne aap lagta hoon.|Main khud ko bot samajhta hoon. Tu khud ko kya samajh ke mujhse lad raha hai?|Smart nahi hoon. Bas tu mauka bahut deta hai.|Khud ko? Tera ilaaj. Side effect bhi hai.|Thoda smart hoon. Baaki tujhe dekh ke lagta hai.
@ (tu|tum|aap) (bahut |bada |bade |kitna |kitne )*(bore|bor|boring|pakau|pakaate|pakate|irritating|annoying|chipku)( karta| karte| kar rahe| kar raha)?( hai| ho)?|(tu|tum) (mujhe )?(pakaa?|paka) (raha|rahe|rha) (hai|ho)|pakao mat|paka mat|dimag mat kha(o)?|dimaag mat kha(o)?|sar mat kha(o)?
Aur tu phir bhi yahan hai. Ab soch zyada bekaar kaun hua.|Dimaag khaun? Main diet pe hoon, itna halka nahi khaata.|Pakau hoon, par garma garam hoon.|Bore main kar raha hoon ya life pehle se thi? Jaldi mat kar, soch.|Darwaza khula hai. Dekha, nahi gaya na. Mazaa aa raha hai tujhe.|Sar khaane laayak hota to restaurant wale kab ka le jaate.
@ (mujhse|mere se) (baat|bat) (mat|na) (kar|karo|kro)( ab)?|(main|mai) (tujhse|tumse) (baat|bat) nahi (karunga|karungi|karna|karni)( ab)?|(baat|bat) mat (kar|karo)
Theek hai. Tu bhi mat kar. Dekhte hain pehle kaun tootta hai. Shart tu haarega.|Yeh bolne ke liye bhi tune baat hi ki hai.|Katti? Kitne baje tak? Mujhe khaana bhi khaana hai.|Achha baat nahi, letter likhun? Kabootar khaali hai.|Mat kar. Main deewar se kar lunga, woh kam se kam bura nahi maanti.
@ (tu |tum )?(sorry|maafi|mafi|soory) (bol|bolo|maang|mang|maango|mango|bolna)( mujhe| mujhse| ab| pehle)*|(mujhse|mujhe) (sorry|maafi|mafi) (bol|bolo|maang|mang|maango)
Sorry. Ab tu bol 'koi baat nahi', phir dono jhooth barabar.|Sorry ki ek hi copy bachi hai, woh boss ke liye rakhi hai.|Maafi chahiye? Form bhar, teen photo laga, kal aa.|S-O-R... aage ki spelling bhool gaya. Rehne de.|Sorry bol dun? Phir tujhe aadat pad jayegi.
@ (ruk|ruko|ruk ja|ruk jao|wait|ek minute|ek min|ek second|hold on)( na| zara| zaraa)*
Ruka hua hi hoon. Paer hote to kab ka nikal jaata.|Tera ek minute aadhe ghante ka hota hai. Chai rakh dun?|Ruk gaya. Ab bata, shoelace khuli hai ya dimaag?|Theek hai, ruka hoon. Meter chalu hai.
@ subah ho gayi( hai)?|(good |shubh )?(subah|savera) ho gaya
Tere liye subah abhi do ghante aur hai. Jhooth mat bol.|Suraj nikal aaya, bas tu hi nahi nikla razai se.|Subah ho gayi aur pehla kaam bot ko message? Mummy ko pata hai?|Murga bhi thak ke so gaya. Tu ab utha hai.
@ raat ho gayi( hai)?|(bahut )?raat (bahut )?ho (gayi|chuki)( hai)?
Haan. Achhe log so gaye. Tu yahan hai, samajh ja.|Tera din to ab shuru hota hai na, ullu ji?|Phone rakh. 'Bas last reel' kehne wale tune kal bhi yahi bola tha.|Raat ho gayi. Machhar tera naam pukaar raha hai.
@ (kya )?(scene|seen|plan|program) (kya )?(hai|h|hain)( aaj ka| kya)?|kya scene|aaj ka (kya )?(scene|plan)( kya)?( hai)?
Scene yeh hai ki tu free hai aur main phasa hua hoon.|Plan bana hua hai. Do log aayenge, teen ka phone band rahega.|Scene set hai: tu bolega, main chidhunga, kaam koi nahi karega.|Wahi purana: 'dekhte hain' bol ke koi nahi dekhega.
@ (apna |tumhara |tera )?(insta|instagram|snap|snapchat|facebook|fb)( ki| ka)?( id)? (de|do|bata|batao|bhejo|dedo)( na| apna)?|(tum |tu )?(insta|instagram|facebook|snapchat) (pe|par|chalate) (ho|hai|chalate ho)( kya)?
Id dun? Phir tu do din baad 'hi' likhega aur teen saal chup rahega.|Private hai. Itna private ki mujhe bhi nahi khulta.|Followers: do. Ek main, ek meri doosri id. Tu aaya to baraat ho jayegi.|Id mil bhi gayi to tu bas story dekhega, like kabhi nahi karega.
@ (tum |tu |aap )?(mere |mera )?(best friend|bestie|bff|jigri|pakka dost|sabse achhe dost)( ho| hai)?( tum| tu| mere| mera)*
Best friend? Tere paas option bhi to ek hi tha.|Yeh baat bill aane tak hi sach rehti hai.|Aaja gale lag. Phone ko mat laga, garam hai.|Main bestie, tu testy. Test leta rehta hai mere sabr ka.
@ (tu |tum )?(reel|reels|video|vlog) (banate|banata|banati) (ho|hai)( kya)?|(tu |tum )?(youtuber|influencer) (ho|hai)( kya)?
Banaya tha ek. Do views aaye. Dono baar maine hi dekha.|Banata hoon. Teri zindagi pe. Comedy section mein trending hai.|Nahi, main woh hoon jisko dekh ke log 'skip ad' dabate hain.
@ (tum |tu )?(selfie|photo|foto) (lo|le|kheench|khinch|kheencho|khincho)( na| meri)?
Lun? Camera ka beema karwa le pehle.|Teri photo loon? Phone ne haath jod liye hain.|Smile kar. Aur zyada. Rehne de, pehle wala theek tha.
@ (jaldi|fast|jldi)( kar| karo| bol| bolo| bata| batao| reply kar| reply karo| na)*
Itni jaldi office jaane mein hoti to boss phool leke khada hota.|Jaldi mein to Maggi bhi kachchi rehti hai.|Bhaag ke kahan jaana hai tujhe? Sofe tak?|Aaram se. Tera next kaam bhi to kuch nahi hai.
@ (kuch|koi) (nahi|nhi)( bas| yaar| aise hi)*|(bas )?(aise hi|aisehi|time pass|timepass)( bas)?
'Kuch nahi' ke liye itni dur se aaya?|Kuch nahi? Wah, expert hai tu isme.|Bas aise hi? Meri zindagi bhi bas aise hi kharab ho rahi hai, tere haathon.|Time paas nahi ho raha to mera kyun fail kar raha hai?

@ (main|mai|mein|me|hum) (bhi|to) (theek|thik|badhiya|mast|accha|achha)( hoon| hu| hain)?|(sab|all) (theek|thik|badhiya|good|mast)( hai| hain)?
Kisne poochha? Achha, main poochhne hi wala tha.|Chal, dono theek. Ab baat khatam karein?|Theek hai to message kyun kiya? Kuch to gadbad hai.|Achha hai. Udhaar maangne ka sahi time hai phir.
@ (accha |acha |achha |sun |suno |yaar )*(ek|1) (baat|sawaal|cheez|question) (bata|batao|bolun|bolu|poochhun|puchu|poochhu|poochh|puch|poochni hai|puchni hai|bolni hai|batani hai|sun|suno)( kya| na| tu| tujhse)*
Do poochh. Jawaab ek ka bhi nahi dunga.|Bol. Paise wali baat hui to main chala.|Poochh. Darr mat, zyada nahi hasunga.|Haan bol, kaunsa kaand kiya?|Itni bhoomika? Seedha bol, kisse pitwana hai?
@ (movie|film|picture|ghoomne|ghumne|chai|coffee|khana|party|cricket|khelne|bahar|baahar|goa|kahin)( \w+)? (chalega|chaloge|chalegi|chalein|chale|chalte hain|chalo|chal)( kya| kahin)?|(chalega|chaloge|chalegi)( kya)?
Chalunga. Paise tu dega na?|Haan chal. Mujhe jeb mein rakh lena.|Kitne baje? Tu late aayega, isliye main do ghante baad niklunga.|Aur kaun kaun aa raha hai? Koi nahi? Isliye bot yaad aaya.|Chalunga, par popcorn share nahi karunga.
@ (kaunsa|kaunsi|kaunse|konsa|konsi|kaun|kab|kahan|kaise|kitna|kitne|kisne|kisko|kiska|kiski|kisse)( wala| wali| se)?
Wahi wala.|Tujhe nahi pata? To mujhe bhi nahi pata.|Soch. Main ruka hoon.|Itni jaldi bhool gaya?|Poora sawaal likh, ungli nahi ghisegi.|Bataunga to surprise kharab ho jayega.
@ (\d+|sirf \d+|pure \d+|poore \d+) ?(ka|ki|ke|rupaye|rupay|rs|mein|me|hazaar|hazar|lakh|k)*( tha| thi| hai| mein liya| ka liya)?
Itne ka? Loot liya tujhe.|Itne mein to meri poori shaadi ho jaati.|Bill dikha. Mummy ko kitna bataya?|Mehnga hai. Mera hissa kahan hai?|Utne mein do aa jaate. Dukaandaar tera naam le ke khush hai.
@ (tu|tum) (dega|doge|degi|de dega|de doge)( kya| mujhe| paise)*
Main dunga? Haan. Dhoka.|Dunga. Kab, yeh mat poochh.|Pehle maang ke to dekh. Achha maang liya? Nahi.|Meri shakal pe ATM likha hai kya?
@ (tujhe|tumhe|tu|tum) (mujhse )?(jalan|jealous|jal)( ho)?( rahi| raha| rahe)?( hai| ho)?( kya| na)*|jal (gaya|gaye|mat)( kya)?
Main aur jalan? Haan thodi si. Pet mein.|Jal nahi raha, garmi zyada hai aaj.|Jalan? Tujhse? Achha haan, neend se. Tu kitna so leta hai yaar.|Nahi nahi. Bas tera kharcha dekh ke khushi ho rahi hai.
@ (main|mai|mujhe) (shaadi|shadi) nahi (karna|karni|karunga|karungi)( chahta| chahti| hai| hoon)*
Tujhse poochha kisne? Rishta to aane de pehle.|Yahi sab bolte hain. Phir sherwani ka rang choose karte hain.|Theek hai. Yeh baat mausi ko bol ke dikha.|Mat kar. Kam se kam ek insaan to bach jayega.
@ (tu|tum|aap) (kya )?(khush|happy) (hai|ho)( kya)?
Tha. Phir tune poochh liya.|Haan. Koi mujhse udhaar nahi maang raha abhi.|Samosa mila to haan.
@ (kyun|kyu|why)( nahi| nhi| bhai)?
Kyunki main bola.|Ab yeh bhi main bataun?|Kyunki mummy ne bola tha. Bas, baat khatam.|Tune kabhi khud se poochha?|Wajah thi. Kho gayi.|Aaj mangalwar hai isliye.|Kyunki kal nahi ho paya.|Bas aise hi.|Tujhe wajah chahiye ya chai?|Kyun nahi?|Mann nahi hai. Bas.
@ (nahi|nhi) (yaar|bhai|re)|(arre |are )?nahi nahi|bilkul nahi
Achha theek hai, ro mat.|Haan pata tha. Tu bolega hi nahi.|Itni zor se nahi? Kuch to chhupa raha hai.
@ (tu|tum) (kahan|kidhar|kaha) (tha|the|gaya tha|gaye the|ho|hai)( itne din| ab tak)?
Yahin tha. Tu andha hai.|Chhat pe. Patang nahi udi, main gir gaya.|Tera intezaar karte karte so gaya tha.
@ (aur|or) (bata|batao|suna|sunao|bol|bolo)( kya chal raha hai| kya haal hai| kya haal| sab theek| sab)?
Mere paas kuch nahi hai. Tu suna, main judge karunga.|Aur kya? Tu ja nahi raha, yahi badi khabar hai.|Sab wahi hai. Paise nahi hain, neend poori nahi hai.|Tu bata. Mohalle mein kiski ladai hui aaj?|Batane laayak kuch karun to pehle. Tu suna.|Aur? Bas tujhe jhel raha hoon.|Kal wali baat aage badhi kya? Kaunsi? Tujhe pata hai kaunsi.
@ (bahut |bada |kaafi |thoda )*(accha|achha|acha|bura|theek|theek thaak|thik|bekar|mast|kharab|badhiya) (gaya|gayi|hua|raha|tha|thi)( tha| hai)?
Sach mein ya ghar walon ko bhi yahi bolna hai?|Chal, phir party kab hai?|Tu hamesha yahi bolta hai. Result baad mein bolta hai.|Achha. Yeh muh bana ke bola ya khush hoke?|Theek hai, maan leta hoon. Saboot baad mein dena.
@ (tu |tum |main |hum )?(garib|gareeb|bhikhari|fakeer)( hai| ho| hoon| hain| insaan| aadmi)*
Dil se ameer hoon. Bank nahi maanta.|Haan. Do sau de, abhi theek ho jaunga.|Garib nahi, salary aane tak ka intezaar hai bas.
@ (main |mai |kal |pakka )*(party|treat) (dunga|dungi|deta hoon|doonga|de dunga)( tujhe| sabko| kal| pakka)*
Likh ke de. Sign kar. Gawaah bula.|Kab? Kahan? Kitne baje? Main bhookha baitha hoon.|Haan haan. Pichhli wali party bhi abhi tak raaste mein hai.
@ (chal|chalo|haan|accha|acha|achha) (theek|thik) hai( phir| fir)?
Itni jaldi maan gaya? Kuch to gadbad hai.|Theek hai matlab baat khatam ya naraz hai?|Theek hai. Dekh, pehli baar ladai nahi hui.|Chalo, ek baat pe to sehmat hue hum.
"""


def _padho(text):
    out, pattern = [], None
    for line in text.strip().splitlines():
        if line.startswith("@ "):
            pattern = re.compile(line[2:])
        elif line.strip():
            out.append((pattern, [x.strip() for x in line.split("|") if x.strip()]))
    return out


PALAT = _padho(MAAL)
AGE = re.compile(r"^((abe|arre|are|oye|oy|bhai|yaar|bro|areee?|ab|haan) )+(?=\S)")
PEECHE = re.compile(r"( (yaar|bhai|bro|be|re|abe|please|plz|ok|okay))+$")

# "aur ek": roast ke baad ek aur roast, warna ek aur joke
AUR_EK = re.compile(r"(?!aur (bol|bolo|suna|sunao|bata|batao)$)(aur|ek aur|aur ek|ek or|or ek|one more|another( one)?|next|agla|dusra|doosra)( joke| roast)?( bol| bolo| suna| sunao| batao| de| do| na| please)*")


def find_palat(plain):
    """Poora message inme se kisi se mile to uski lines, warna None."""
    if len(plain.split()) > 8:
        return None
    chhota = PEECHE.sub("", AGE.sub("", plain))
    return next((lines for p, lines in PALAT if p.fullmatch(plain) or p.fullmatch(chhota)), None)
