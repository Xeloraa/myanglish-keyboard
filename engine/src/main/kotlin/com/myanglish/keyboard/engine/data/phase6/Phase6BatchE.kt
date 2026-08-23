package com.myanglish.keyboard.engine.data.phase6

import com.myanglish.keyboard.engine.data.Phase6Format
import com.myanglish.keyboard.engine.data.RomanMapping

/**
 * jobs / finance / social / games / sport / music / hobby / culture.
 * Hand-curated Phase 6 development rows. Not an imported dictionary.
 */
internal object Phase6BatchE {
    val rows: List<RomanMapping> = Phase6Format.parse(
        """
        chaungtha	ချောင်းသာ	culture	S	C	Chaung Tha
        chaungthathwa	ချောင်းသာသွား	culture	S	C	go to Chaung Tha
        hnitthitkupwe	နှစ်သစ်ကူးပွဲ	culture	S	C	New Year festival
        hpaan	ဘားအံ	culture	S	C	Hpa-an
        htaway	ထားဝယ်	culture	S	C	Dawei
        inle	အင်းလေး	culture	S	C	Inle
        inlee	အင်းလေး	culture	S	V	doubled e of inle	inle
        inlepwe	အင်းလေးပွဲ	culture	S	C	Inle festival
        kalaw	ကလော	culture	S	C	Kalaw
        kawthaung	ကော့သောင်း	culture	S	C	Kawthaung
        kengtung	ကျိုင်းတုံ	culture	S	C	Kengtung
        loikaw	လွိုင်ကော်	culture	S	C	Loikaw
        mahamuni	မဟာမုနိ	culture	S	C	Mahamuni
        mahamunithwa	မဟာမုနိသွား	culture	S	C	go to Mahamuni
        meiktila	မိတ္ထီလာ	culture	S	C	Meiktila
        monywa	မုံရွာ	culture	S	C	Monywa
        myitkyina	မြစ်ကြီးနား	culture	S	C	Myitkyina
        ngapali	ငပလီ	culture	S	C	Ngapali
        pakokku	ပခုက္ကူ	culture	S	C	Pakokku
        pyinmana	ပျဉ်းမနား	culture	S	C	Pyinmana
        pyinoolwin	ပြင်ဦးလွင်	culture	S	C	Pyin Oo Lwin
        pyinoolwinthwa	ပြင်ဦးလွင်သွား	culture	S	C	go to Pyin Oo Lwin
        shwebo	ရွှေဘို	culture	S	C	Shwebo
        shwedagon	ရွှေတိဂုံ	culture	S	C	Shwedagon
        shwedagonthwa	ရွှေတိဂုံသွား	culture	S	C	go to Shwedagon
        taungngu	တောင်ငူ	culture	S	C	Taungoo
        tazaungdaing	တန်ဆောင်တိုင်	culture	S	C	Tazaungdaing
        thadingyut	သီတင်းကျွတ်	culture	S	C	Thadingyut
        thadingyutnay	သီတင်းကျွတ်နေ့	culture	S	C	Thadingyut day
        thadingyutpwe	သီတင်းကျွတ်ပွဲ	culture	S	C	Thadingyut festival
        thanatkhaahte	သနပ်ခါးထိ	culture	S	C	apply thanaka
        thanatkhah	သနပ်ခါး	culture	S	C	thanaka
        thatone	သထုံ	culture	S	C	Thaton
        thingyan	သင်္ကြန်	culture	S	C	Thingyan
        thingyann	သင်္ကြန်	culture	S	V	doubled n of thingyan	thingyan
        thingyannay	သင်္ကြန်နေ့	culture	S	C	Thingyan day
        thingyanpwe	သင်္ကြန်ပွဲ	culture	S	C	Thingyan festival
        thingyanpwesar	သင်္ကြန်ပွဲစား	culture	S	C	Thingyan feast
        waso	ဝါဆို	culture	S	C	Waso
        amyatt	အမြတ်	finance	S	C	profit
        amyattshi	အမြတ်ရှိ	finance	S	C	there is profit
        ashone	အရှုံး	finance	S	C	loss
        ashoneshi	အရှုံးရှိ	finance	S	C	there is a loss
        bhan	ဘဏ်	finance	S	C	bank; bank English omitted
        bhangyi	ဘဏ်ကြီး	finance	S	C	big bank
        bhangyiwin	ဘဏ်ကြီးဝင်	finance	S	C	enter a big bank
        bhanhtae	ဘဏ်ထဲ	finance	S	C	in the bank
        bhanhtwat	ဘဏ်ထွက်	finance	S	C	leave the bank
        bhanlay	ဘဏ်လေး	finance	S	C	small bank
        bhann	ဘဏ်	finance	S	V	doubled n of bhan	bhan
        bhanthwa	ဘဏ်သွား	finance	S	C	go to the bank
        bhanthwapar	ဘဏ်သွားပါ	finance	S	C	please go to the bank
        bhanwin	ဘဏ်ဝင်	finance	S	C	enter the bank
        kywe	ချေး	finance	S	C	lend
        kywengwe	ချေးငွေ	finance	S	C	loan
        ngwechi	ငွေချေး	finance	S	C	lend money
        ngwehtote	ငွေထုတ်	finance	S	C	withdraw
        ngwehtotechin	ငွေထုတ်ချင်	finance	S	C	want to withdraw
        ngweseik	ငွေစု	finance	S	C	save money
        ngwetin	ငွေသွင်း	finance	S	C	deposit
        ngwetinchin	ငွေသွင်းချင်	finance	S	C	want to deposit
        ngwetuu	ငွေတောင်း	finance	S	C	ask for money
        pamana	ပမာဏ	finance	S	C	amount
        computergeim	ကွန်ပျူတာဂိမ်း	game	S	C	computer game
        fonegeim	ဖုန်းဂိမ်း	game	S	C	phone game
        fonegeimchin	ဖုန်းဂိမ်းချင်	game	S	C	want a phone game
        geim	ဂိမ်း	game	S	C	game; game English omitted
        geime	ဂိမ်း	game	S	V	final e of geim	geim
        geimgyi	ဂိမ်းကြီး	game	S	C	big game
        geimkasar	ဂိမ်းကစား	game	S	C	play a game
        geimkasarchin	ဂိမ်းကစားချင်	game	S	C	want to play a game
        geimkasarpar	ဂိမ်းကစားပါ	game	S	C	please play a game
        geimkaung	ဂိမ်းကောင်း	game	S	C	good game
        geimnain	ဂိမ်းနိုင်	game	S	C	win a game
        geimpyet	ဂိမ်းပျက်	game	S	C	game crashed
        geimsote	ဂိမ်းဆိုး	game	S	C	bad game
        ahlatchite	အားလပ်ချိန်	hobby	S	C	free time
        ahlatt	အားလပ်	hobby	S	C	free idle
        ahlattnay	အားလပ်နေ	hobby	S	C	be free
        datponerite	ဓာတ်ပုံရိုက်	hobby	S	C	take a photo
        pankyi	ပန်းချီ	hobby	S	C	painting
        pankyiyaye	ပန်းချီရေး	hobby	S	C	draw a painting
        seikkyite	စိတ်ကြိုက်	hobby	S	C	favorite
        tivi	တီဗီ	hobby	S	C	TV loanword
        tivii	တီဗီ	hobby	S	V	doubled i of tivi	tivi
        tivikaung	တီဗီကောင်း	hobby	S	C	good TV
        tivikyi	တီဗီကြည့်	hobby	S	C	watch TV
        tivikyinay	တီဗီကြည့်နေ	hobby	S	C	is watching TV
        yokehsin	ရုပ်ရှင်	hobby	S	C	movie
        yokehsinkaung	ရုပ်ရှင်ကောင်း	hobby	S	C	good movie
        yokehsinkyi	ရုပ်ရှင်ကြည့်	hobby	S	C	watch a movie
        yokehsinn	ရုပ်ရှင်	hobby	S	V	doubled n of yokehsin	yokehsin
        yokehsinsote	ရုပ်ရှင်ဆိုး	hobby	S	C	bad movie
        yokehsinthwa	ရုပ်ရှင်သွား	hobby	S	C	go to a movie
        yokehsinyone	ရုပ်ရှင်ရုံ	hobby	S	C	cinema
        ainkjihto	အင်္ကျီထိုး	job	S	C	tailor sew
        alotethama	အလုပ်သမား	job	S	C	worker
        alotethamakaung	အလုပ်သမားကောင်း	job	S	C	good worker
        darainba	ဒရိုင်ဘာ	job	S	C	driver loanword; driver English omitted
        datponesayar	ဓာတ်ပုံဆရာ	job	S	C	photographer
        dokta	ဒေါက်တာ	job	S	C	doctor loanword; doctor English omitted
        doktaa	ဒေါက်တာ	job	S	V	doubled a of dokta	dokta
        doktathwa	ဒေါက်တာသွား	job	S	C	go to the doctor
        gitathama	ဂီတသမား	job	S	C	musician
        hsaythi	ဆေးသည်	job	S	C	medicine seller
        hsaywun	ဆေးဝန်	job	S	C	medical staff informal
        injinia	အင်ဂျင်နီယာ	job	S	C	engineer loanword
        karrpyin	ကားပြင်	job	S	C	car repair
        karrthama	ကားသမား	job	S	C	car driver informal
        kasarthama	ကစားသမား	job	S	C	athlete
        koonthi	ကုန်သည်	job	S	C	merchant
        laythama	လယ်သမား	job	S	C	farmer
        laythamakaung	လယ်သမားကောင်း	job	S	C	good farmer
        laythamathwa	လယ်သမားသွား	job	S	C	the farmer goes
        layyinhmu	လေယာဉ်မှူး	job	S	C	pilot
        letthama	လက်သမား	job	S	C	carpenter
        manneja	မန်နေဂျာ	job	S	C	manager loanword; manager omitted
        mannejaa	မန်နေဂျာ	job	S	V	doubled a of manneja	manneja
        montthi	မုန့်သည်	job	S	C	snack seller
        ngarrthama	ငါးသမား	job	S	C	fisher
        ngwekhine	ငွေကိုင်	job	S	C	cashier
        saayayesayar	စာရေးဆရာ	job	S	C	writer
        sapyinhto	စားပွဲထိုး	job	S	C	waiter
        sarpho	စားဖို	job	S	C	kitchen
        sarphohmu	စားဖိုမှူး	job	S	C	chef
        shaing	ရှေ့နေ	job	S	C	lawyer
        sineshin	ဆိုင်ရှင်	job	S	C	shop owner
        sittha	စစ်သား	job	S	C	soldier
        sitthakaung	စစ်သားကောင်း	job	S	C	good soldier
        sitthalay	စစ်သားလေး	job	S	C	young soldier
        sitthathwa	စစ်သားသွား	job	S	C	the soldier goes
        sonpinhnat	ဆံပင်ညှပ်	job	S	C	haircut / barber
        thatin	သတင်း	job	S	C	news
        thatinhtauk	သတင်းထောက်	job	S	C	reporter
        thinbawtha	သင်္ဘောသား	job	S	C	sailor
        thunapyu	သူနာပြု	job	S	C	nurse
        thunapyuu	သူနာပြု	job	S	V	doubled u of thunapyu	thunapyu
        yee	ရဲ	job	S	C	police; ray omitted (English)
        yeegyi	ရဲကြီး	job	S	C	police officer senior
        yeekaung	ရဲကောင်း	job	S	C	good police
        yeelay	ရဲလေး	job	S	C	junior police
        yeethwa	ရဲသွား	job	S	C	go to the police
        yonehmu	ရုံးမှူး	job	S	C	office head
        zaythi	ဈေးသည်	job	S	C	market seller
        bong	ဗုံ	music	S	C	drum; bone omitted (English)
        gita	ဂီတ	music	S	C	music
        gitakaung	ဂီတကောင်း	music	S	C	good music
        hsaing	ဆိုင်း	music	S	C	hsaing
        hsaingwaing	ဆိုင်းဝိုင်း	music	S	C	hsaing waing
        narkyat	နားကြပ်	music	S	C	headphones
        narkyatwut	နားကြပ်ဝတ်	music	S	C	wear headphones
        sapika	စပီကာ	music	S	C	speaker loanword
        soh	ဆို	music	S	C	sing
        thachin	သီချင်း	music	S	V	dropped n of thachinn	thachinn
        thachinn	သီချင်း	music	S	C	song
        thachinnkaung	သီချင်းကောင်း	music	S	C	good song
        thachinnso	သီချင်းဆို	music	S	C	sing a song
        thachinnsonay	သီချင်းဆိုနေ	music	S	C	is singing
        thachinnsote	သီချင်းဆိုး	music	S	C	bad song
        yediya	ရေဒီယို	music	S	C	radio; radio English omitted
        yediyanar	ရေဒီယိုနားထောင်	music	S	C	listen to radio
        athonepyu	အသုံးပြု	social	S	C	to use
        athonepyuthu	အသုံးပြုသူ	social	S	C	user
        blawk	ဘလော့	social	S	C	block loanword; blot omitted
        folo	ဖော်လို	social	S	C	follow loanword
        grup	အုပ်စု	social	S	V	chat spelling of oupswe	oupswe
        inthataam	အင်စတာဂရမ်	social	S	C	Instagram loanword; instagram omitted
        kawman	ကော်မန့်	social	S	C	comment loanword
        laik	လိုက်ခ်	social	S	C	like loanword; like English omitted
        laikpay	လိုက်ခ်ပေး	social	S	C	give a like
        mesinja	မက်ဆင်ဂျာ	social	S	C	Messenger loanword
        oupswe	အုပ်စု	social	S	C	group; group English omitted
        oupswegyi	အုပ်စုကြီး	social	S	C	big group
        oupswewin	အုပ်စုဝင်	social	S	C	join a group
        pheitbuk	ဖေ့စ်ဘုတ်	social	S	C	Facebook loanword; facebook omitted
        pheitbukk	ဖေ့စ်ဘုတ်	social	S	V	doubled k of pheitbuk	pheitbuk
        pheitbukkyi	ဖေ့စ်ဘုတ်ကြည့်	social	S	C	look at Facebook
        sakyay	စာကြည့်	social	S	C	read a text
        sapazo	စာပို့	social	S	C	send a text
        sapyaw	စာပြော	social	S	C	chat by text
        sapyawnaw	စာပြောနော်	social	S	C	text okay
        shea	ရှယ်	social	S	C	share loanword
        sheapazo	ရှယ်ပို့	social	S	C	share send
        teligram	တေလ်လီဂရမ်	social	S	C	Telegram loanword
        tiktawk	တစ်တော့	social	S	C	TikTok loanword; tiktok omitted
        vaiba	ဗိုက်ဘာ	social	S	C	Viber loanword
        vaibaa	ဗိုက်ဘာ	social	S	V	doubled a of vaiba	vaiba
        watsap	ဝပ်ဆက်	social	S	C	WhatsApp loanword; whatsapp omitted
        watsapkhaw	ဝပ်ဆက်ခေါ်	social	S	C	WhatsApp call
        zumm	ဇုမ်း	social	S	C	Zoom loanword; zoom omitted
        baullone	ဘောလုံး	sport	S	C	football
        baullonee	ဘောလုံး	sport	S	V	doubled e of baullone	baullone
        baullonegyi	ဘောလုံးကြီး	sport	S	C	big football
        baullonekasar	ဘောလုံးကစား	sport	S	C	play football
        baullonethwa	ဘောလုံးသွား	sport	S	C	go to football
        chinlone	ခြင်းလုံး	sport	S	C	chinlone
        chinlonekasar	ခြင်းလုံးကစား	sport	S	C	play chinlone
        chinlonethwa	ခြင်းလုံးသွား	sport	S	C	go to chinlone
        gauk	ဂေါက်	sport	S	C	golf
        gaukkaung	ဂေါက်ကောင်း	sport	S	C	good at golf
        kyattaung	ကြက်တောင်	sport	S	C	badminton
        kyattaungkasar	ကြက်တောင်ကစား	sport	S	C	play badminton
        letwhay	လက်ဝှေ့	sport	S	C	boxing
        letwhaykasar	လက်ဝှေ့ကစား	sport	S	C	box
        setbeesii	စက်ဘီးစီး	sport	S	C	ride a bicycle
        tinnis	တင်းနစ်	sport	S	C	tennis; tennis English omitted
        yaykuu	ရေကူး	sport	S	C	swim
        yaykuukaung	ရေကူးကောင်း	sport	S	C	good at swimming
        yaykuuthwa	ရေကူးသွား	sport	S	C	go swimming
        """
    )
}
