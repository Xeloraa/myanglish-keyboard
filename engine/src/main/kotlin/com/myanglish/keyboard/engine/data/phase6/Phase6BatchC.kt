package com.myanglish.keyboard.engine.data.phase6

import com.myanglish.keyboard.engine.data.Phase6Format
import com.myanglish.keyboard.engine.data.RomanMapping

/**
 * travel / place / time / number / weather / health / emotion / chat / phrase.
 * Hand-curated Phase 6 development rows. Not an imported dictionary.
 */
internal object Phase6BatchC {
    val rows: List<RomanMapping> = Phase6Format.parse(
        """
        akhunawlote	အခုနော်လုပ်	chat	S	C	do it now okay
        chawtal	ချောတေလ်	chat	S	C	is handsome/smooth
        eikmal	အိပ်မဲ	chat	S	C	will sleep
        eikpi	အိပ်ပြီ	chat	S	C	already asleep
        eiktone	အိပ်တော့	chat	S	C	sleep then
        grusite	ဂရုစိုက်	chat	S	C	take care
        grusitee	ဂရုစိုက်	chat	S	V	ee of grusite	grusite
        harrharr	ဟားဟား	chat	S	C	laughter; haha English omitted
        hlatal	လှတေလ်	chat	S	C	is pretty
        hotechin	ဟုတ်ချင်	chat	S	C	probably yes
        hotehote	ဟုတ်ဟုတ်	chat	S	C	yes yes
        hotenaw	ဟုတ်နော်	chat	S	C	yes right
        hotenawlote	ဟုတ်နော်လုပ်	chat	S	C	yes do it
        htarlite	ထားလိုက်	chat	S	C	just leave it
        khawmal	ခေါ်မယ်	chat	S	C	will call
        khawpar	ခေါ်ပါ	chat	S	C	please call
        khinbyarpar	ခင်ဗျားပါ	chat	S	C	yes sir
        kyilite	ကြည့်လိုက်	chat	S	C	just look
        kyipar	ကြည့်ပါ	chat	S	C	please look
        lamalnaw	လာမဲနော်	chat	S	C	will come okay
        latone	လာတော့	chat	S	C	come then
        lotelite	လုပ်လိုက်	chat	S	C	just do
        lotepi	လုပ်ပြီ	chat	S	C	already did
        lotetone	လုပ်တော့	chat	S	C	do then
        mahotebu	မဟုတ်ဘူး	chat	S	C	no it is not
        mahotechin	မဟုတ်ချင်	chat	S	C	probably not
        mahotenaw	မဟုတ်နော်	chat	S	C	not so right
        maiktal	မိုက်တေလ်	chat	S	C	cool / awesome informal
        mashibula	မရှိဘူးလား	chat	S	C	really not there
        mashithay	မရှိသေး	chat	S	C	not yet
        mawmaw	မောမော	chat	S	C	exhausted redup
        minnaw	မင်းနော်	chat	S	C	you okay informal
        narkaungpar	နားထောင်ပါ	chat	S	C	please listen
        nawpar	နော်ပါ	chat	S	C	softener polite
        nawtaw	နော်တော်	chat	S	C	soft enough
        naytone	နေတော့	chat	S	C	stay then
        ngalee	ငါလည်း	chat	S	C	me too
        nganaw	ငါနော်	chat	S	C	I okay
        ngonay	ငိုနေ	chat	S	C	is crying
        okay	အိုကေ	chat	S	C	intentional chat loanword အိုကေ
        okaynaw	အိုကေနော်	chat	S	V	okay plus naw	okay
        okchin	အိုကေချင်	chat	S	C	want it to be okay
        oklote	အိုကေလုပ်	chat	S	C	make it ok
        oknaw	အိုကေနော်	chat	S	C	ok right
        okpar	အိုကေပါ	chat	S	C	ok polite
        okpyaw	အိုကေပြော	chat	S	C	say ok
        oktal	အိုကေတယ်	chat	S	C	it is ok
        paylite	ပေးလိုက်	chat	S	C	just give
        pazopar	ပို့ပါ	chat	S	C	please send
        phatpar	ဖတ်ပါ	chat	S	C	please read
        pyanlapi	ပြန်လာပြီ	chat	S	C	back already
        pyanmal	ပြန်မဲ	chat	S	C	will return
        pyawmyar	ပြောများ	chat	S	C	talk a lot
        pyawnashae	ပြောနည်း	chat	S	C	talk little
        pyawpi	ပြောပြီ	chat	S	C	already said
        pyawtone	ပြောတော့	chat	S	C	say then
        sarlite	စားလိုက်	chat	S	C	just eat
        sarmal	စားမဲ	chat	S	C	will eat
        sarmyarmyar	စားများများ	chat	S	C	eat a lot
        sartone	စားတော့	chat	S	C	eat then
        saungmal	စောင့်မယ်	chat	S	C	will wait
        saungnay	စောင့်နေ	chat	S	C	waiting
        saungpar	စောင့်ပါ	chat	S	C	please wait
        shinpar	ရှင်ပါ	chat	S	C	yes ma am
        sontal	စုံတေလ်	chat	S	C	is complete / attractive
        thatitita	သတိထား	chat	S	C	be careful
        thatititaa	သတိထား	chat	S	V	doubled a of thatitita	thatitita
        theikeik	သိပ်အိပ်	chat	S	C	sleep too much
        theiklote	သိပ်လုပ်	chat	S	C	do too much
        theikpyaw	သိပ်ပြော	chat	S	C	talk too much
        theiksar	သိပ်စား	chat	S	C	eat too much
        theiksarnaw	သေချာစားနော်	chat	S	C	eat properly okay
        theikthwa	သိပ်သွား	chat	S	C	go too much
        theikthwanaw	သေချာသွားနော်	chat	S	C	go carefully okay
        thulee	သူလည်း	chat	S	C	him too
        thunaw	သူနော်	chat	S	C	he okay
        thwalite	သွားလိုက်	chat	S	C	just go
        thwamal	သွားမဲ	chat	S	C	will go
        thwatone	သွားတော့	chat	S	C	go then
        twemal	တွေ့မဲ	chat	S	C	will meet
        twenaw	တွေ့နော်	chat	S	C	see you okay
        welpar	ဝယ်ပါ	chat	S	C	please buy
        yauknaw	ရောက်နော်	chat	S	C	arrive okay
        yaukpi	ရောက်ပြီ	chat	S	C	already arrived
        yelay	ရယ်နေ	chat	S	C	is laughing
        yuulite	ယူလိုက်	chat	S	C	just take
        chit	ချစ်	emotion	S	C	love
        kyauk	ကြောက်	emotion	S	C	fear
        kyosar	ကြိုးစား	emotion	S	C	hardworking
        kyosartal	ကြိုးစားတေလ်	emotion	S	C	works hard
        lansann	လန်းဆန်း	emotion	S	C	fresh lively
        leimma	လိမ္မာ	emotion	S	C	well-mannered
        leimmaa	လိမ္မာ	emotion	S	V	doubled a of leimma	leimma
        manalo	မနာလို	emotion	S	C	jealous
        maung	မုန်း	emotion	S	C	hate
        pyinn	ပျင်း	emotion	S	C	lazy
        pyinntal	ပျင်းတေလ်	emotion	S	C	I am lazy
        seikkaung	စိတ်ကောင်း	emotion	S	C	kind
        seikkaungtal	စိတ်ကောင်းတေလ်	emotion	S	C	kind-hearted
        seikpyet	စိတ်ပျက်	emotion	S	C	disappointed
        seikpyettal	စိတ်ပျက်တေလ်	emotion	S	C	I am disappointed
        seikshay	စိတ်ရှည်	emotion	S	C	patient
        seikshin	စိတ်ရှည်	emotion	S	C	patient
        seikso	စိတ်ဆိုး	emotion	S	C	angry
        seikta	စိတ်တို	emotion	S	C	short-tempered
        seiktaung	စိတ်တို	emotion	S	C	short-tempered
        seikwin	စိတ်ဝင်	emotion	S	C	interested
        thansaya	သံသယ	emotion	S	C	doubt
        thatti	သတ္တိ	emotion	S	C	courage
        wunnae	ဝမ်းနည်း	emotion	S	C	sad
        wunnaegyi	ဝမ်းနည်းကြီး	emotion	S	C	very sad
        wunthaa	ဝမ်းသာ	emotion	S	C	glad
        wunthaagyi	ဝမ်းသာကြီး	emotion	S	C	very glad
        wuntoh	ဝန်တို	emotion	S	C	stingy
        yeeyint	ရဲရင့်	emotion	S	C	brave
        yonkye	ယုံကြည်	emotion	S	C	believe / trust
        yonkyetal	ယုံကြည်တေလ်	emotion	S	C	I trust
        yotha	ရိုးသား	emotion	S	C	honest
        yothatal	ရိုးသားတေလ်	emotion	S	C	is honest
        ana	အနာ	health	S	C	wound
        anhtwat	အန်ထွက်	health	S	C	vomit
        aphya	အဖျား	health	S	C	fever
        aphyashi	အဖျားရှိ	health	S	C	have fever
        aphyatal	ဖျားတေလ်	health	S	C	I have a fever
        argyi	အားကြီး	health	S	C	strong
        arnhe	အားနည်း	health	S	C	weak
        arnhekaung	အားနည်းကောင်း	health	S	C	weakness easing informal
        arnhetal	အားနည်းတယ်	health	S	C	is weak
        ayeemital	အအေးမိတေလ်	health	S	C	I caught a cold
        bitek	ဗိုက်	health	S	C	belly
        bitekna	ဗိုက်နာ	health	S	C	stomachache
        biteknakaung	ဗိုက်နာကောင်း	health	S	C	stomachache easing informal
        biteknatal	ဗိုက်နာတယ်	health	S	C	stomach hurts
        biteksar	ဗိုက်ဆာ	health	S	C	hungry
        chaungsote	ချောင်းဆိုး	health	S	C	cough
        chaungsotetal	ချောင်းဆိုးတယ်	health	S	C	have a cough
        danraa	ဒဏ်ရာ	health	S	C	wound
        danraaee	ဒဏ်ရာ	health	S	V	ee of danraa	danraa
        danraaya	ဒဏ်ရာရ	health	S	C	get injured
        doktakhaw	ဒေါက်တာခေါ်	health	S	C	call the doctor
        hnachay	နှာချေ	health	S	C	sneeze
        hnachaytal	နှာချေတေလ်	health	S	C	I am sneezing
        hnakhoungsi	နှာခေါင်းစည်း	health	S	C	face mask
        hsaychin	ဆေးချင်	health	S	C	want medicine
        hsaykhana	ဆေးခန်း	health	S	C	clinic
        hsaypya	ဆေးပြား	health	S	C	pill
        hsaysine	ဆေးဆိုင်	health	S	C	pharmacy
        hsaythauk	ဆေးသောက်	health	S	C	take medicine
        hsaythaukpar	ဆေးသောက်ပါ	health	S	C	please take medicine
        hsaywel	ဆေးဝယ်	health	S	C	buy medicine
        hsayyone	ဆေးရုံ	health	S	C	hospital
        hsayyonekarr	ဆေးရုံကား	health	S	C	ambulance
        hsayyonethwa	ဆေးရုံသွား	health	S	C	go to hospital
        hsayyonethwapar	ဆေးရုံသွားပါ	health	S	C	please go to hospital
        kakwehsay	ကာကွယ်ဆေး	health	S	C	vaccine
        khaungna	ခေါင်းနာ	health	S	C	headache
        khaungnatal	ခေါင်းနာတယ်	health	S	C	head hurts
        khoungmu	ခေါင်းမူး	health	S	C	dizzy
        khoungmutal	ခေါင်းမူးတေလ်	health	S	C	I am dizzy
        khoungnakaung	ခေါင်းနာကောင်း	health	S	C	headache easing informal
        kyanma	ကျန်းမာ	health	S	C	healthy
        kyanmashi	ကျန်းမာရေးမရှိ	health	S	C	unhealthy
        kyanmatal	ကျန်းမာတယ်	health	S	C	is healthy
        kyanmayay	ကျန်းမာရေး	health	S	C	health
        naattal	နာတယ်	health	S	C	it hurts
        naykaung	နေကောင်း	health	S	C	feel well
        naymashikaung	နေမကောင်း	health	S	C	feel unwell
        naymashikaungtal	နေမကောင်းဘူး	health	S	C	I am unwell
        pinpan	ပင်ပန်း	health	S	C	tired
        sayawun	ဆရာဝန်	health	S	C	doctor
        sayawunkhaw	ဆရာဝန်ခေါ်	health	S	C	call a doctor
        sayawuntway	ဆရာဝန်တွေ့	health	S	C	see a doctor
        thektha	သက်သာ	health	S	C	relieved
        thekthapi	သက်သာပြီ	health	S	C	already better
        thwayhtwat	သွေးထွက်	health	S	C	bleed; thway remains blood kin
        wunpyet	ဝမ်းပျက်	health	S	C	diarrhea
        wunpyettal	ဝမ်းပျက်တေလ်	health	S	C	I have diarrhea
        yaysar	ရေဆာ	health	S	C	thirsty
        ahmyarahpya	အများအပြား	number	S	C	many various
        chaukkhu	ခြောက်ခု	number	S	C	six items
        chaukseh	ခြောက်ဆေလ်	number	S	C	sixty
        chaukyak	ခြောက်ရက်	number	S	C	six days
        hnitein	နှစ်အိမ်	number	S	C	two houses
        hnitkarr	နှစ်စီး	number	S	C	two vehicles
        hnitkhu	နှစ်ခု	number	S	C	two items
        hnitkyaung	နှစ်ကျောင်း	number	S	C	two schools
        hnitlu	နှစ်ယောက်	number	S	C	two people
        hnitse	နှစ်ဆေလ်	number	S	C	twenty
        koekhu	ကိုးခု	number	S	C	nine items
        koeseh	ကိုးဆေလ်	number	S	C	ninety
        kuhnitkhu	ခုနှစ်ခု	number	S	C	seven items
        kuhnitseh	ခုနှစ်ဆေလ်	number	S	C	seventy
        laykhu	လေးခု	number	S	C	four items
        laylu	လေးယောက်	number	S	C	four people
        layseh	လေးဆေလ်	number	S	C	forty
        layyak	လေးရက်	number	S	C	four days
        ngarrkhu	ငါးခု	number	S	C	five items
        ngarrlu	ငါးယောက်	number	S	C	five people
        ngarrseh	ငါးဆေလ်	number	S	C	fifty
        ngarryak	ငါးရက်	number	S	C	five days
        seh	ဆေလ်	number	S	C	ten
        sehkhu	ဆေလ်ခု	number	S	C	ten items
        sehyak	ဆေလ်ရက်	number	S	C	ten days
        shitekhu	ရှစ်ခု	number	S	C	eight items
        shiteseh	ရှစ်ဆေလ်	number	S	C	eighty
        thaung	သောင်း	number	S	C	ten thousand
        thein	သိန်း	number	S	C	hundred thousand
        thonekhu	သုံးခု	number	S	C	three items
        thonelu	သုံးယောက်	number	S	C	three people
        thonese	သုံးဆေလ်	number	S	C	thirty
        thunja	သုည	number	S	C	zero
        titcho	တစ်ချို့	number	S	C	some
        titein	တစ်အိမ်	number	S	C	one house
        tithaung	တစ်ထောင်	number	S	C	one thousand
        titkarr	တစ်စီး	number	S	C	one vehicle
        titkhu	တစ်ခု	number	S	C	one item
        titkyaung	တစ်ကျောင်း	number	S	C	one school
        titlu	တစ်ယောက်	number	S	C	one person
        titra	တစ်ရာ	number	S	C	one hundred
        titseh	တစ်ဆေလ်	number	S	C	ten as one-ten
        ahathakaungtal	အရသာကောင်းတေလ်	phrase	S	C	it tastes good
        ahluchin	အလှူချင်	phrase	S	C	want to donate
        ahlupar	အလှူပါ	phrase	S	C	here is a donation
        akuanyipay	အကူအညီပေး	phrase	S	C	give help
        antarayshi	အန္တရာယ်ရှိ	phrase	S	C	there is danger
        ayaypaupar	အရေးပေါ်ပါ	phrase	S	C	this is an emergency
        ayeemipar	အအေးမိပါ	phrase	S	C	I caught a cold polite
        bathulotelarr	ဘာလုပ်လဲ	phrase	S	C	what are you doing then
        baullonechin	ဘောလုံးချင်	phrase	S	C	want football
        baullonepar	ဘောလုံးပါ	phrase	S	C	football too
        behaachinlarr	ဘယ်အချိန်လဲ	phrase	S	C	what time is it
        biteksartal	ဗိုက်ဆာတေလ်	phrase	S	C	I am hungry
        chawpyittal	ချိုတေလ်	phrase	S	C	it is sweet
        chetchinlar	ချက်ချင်းလာ	phrase	S	C	come immediately
        chetchinthwa	ချက်ချင်းသွား	phrase	S	C	go immediately
        chetnaytal	ချက်နေတေလ်	phrase	S	C	is cooking
        chetpar	ချက်ပါ	phrase	S	C	please cook
        chitpar	ချစ်တယ်	phrase	S	C	love you spoken
        chitparnaw	ချစ်တယ်နော်	phrase	S	C	love you okay
        chitsaya	ချစ်စရာ	phrase	S	C	lovable cute
        eakonphwintpar	အဲယားကွန်းဖွင့်ပါ	phrase	S	C	please turn on the air-con
        eikchin	အိပ်ချင်	phrase	S	C	want to sleep
        eikmashichin	အိပ်မချင်	phrase	S	C	do not want to sleep
        eiknaytal	အိပ်နေတေလ်	phrase	S	C	is sleeping
        eikpar	အိပ်ပါ	phrase	S	C	please sleep
        eikparnaw	အိပ်ပါနော်	phrase	S	C	please sleep okay
        eiksaya	အိပ်စရာ	phrase	S	C	somewhere to sleep
        eikyin	အိပ်ရင်	phrase	S	C	if sleep
        einthwa	အိမ်သွား	phrase	S	C	go home
        einyauk	အိမ်ရောက်	phrase	S	C	got home
        geimchin	ဂိမ်းချင်	phrase	S	C	want to game
        geimpar	ဂိမ်းပါ	phrase	S	C	the game too
        grusitepar	ဂရုစိုက်ပါ	phrase	S	C	please take care
        hlepar	လှည့်ပါ	phrase	S	C	please turn
        hnakhoungsiwut	နှာခေါင်းစည်းဝတ်	phrase	S	C	wear a mask
        hnitthitkumangalar	နှစ်သစ်ကူးမင်္ဂလာ	phrase	S	C	happy new year
        hotehotepar	ဟုတ်ဟုတ်ပါ	phrase	S	C	yes yes polite
        hotepar	ဟုတ်ပါ	phrase	S	C	yes polite
        hoteparnaw	ဟုတ်ပါနော်	phrase	S	C	yes polite okay
        hoteyin	ဟုတ်ရင်	phrase	S	C	if yes
        hoteyinlote	ဟုတ်ရင်လုပ်	phrase	S	C	if yes then do it
        hsinpar	ဆင်းပါ	phrase	S	C	please go down
        htainchin	ထိုင်ချင်	phrase	S	C	want to sit
        htainpar	ထိုင်ပါ	phrase	S	C	please sit
        htainparnaw	ထိုင်ပါနော်	phrase	S	C	please sit okay
        htainsaya	ထိုင်စရာ	phrase	S	C	somewhere to sit
        htaminkaungtal	ထမိန်းကောင်းတယ်	phrase	S	C	the meal is good
        htaminsar	ထမိန်းစား	phrase	S	C	eat a meal
        htotepar	ထုတ်ပါ	phrase	S	C	please take out
        ingaleikpyaw	အင်္ဂလိပ်ပြော	phrase	S	C	speak English
        kakwehsaythauk	ကာကွယ်ဆေးသောက်	phrase	S	C	take a vaccine
        kammkaungtal	ကံကောင်းတေလ်	phrase	S	C	that is lucky
        kammsotetal	ကံဆိုးတေလ်	phrase	S	C	that is unlucky
        kasarchin	ကစားချင်	phrase	S	C	want to play
        kasarpar	ကစားပါ	phrase	S	C	please play
        kaungtal	ကောင်းတယ်	phrase	S	C	it is good
        kaungtalnaw	ကောင်းတယ်နော်	phrase	S	C	it is good okay
        khawchin	ခေါ်ချင်	phrase	S	C	want to call
        khawparnaw	ခေါ်ပါနော်	phrase	S	C	please call okay
        khoungmupar	ခေါင်းမူးပါ	phrase	S	C	I am dizzy polite
        kuunyipar	ကူညီပါ	phrase	S	C	please help
        kuunyiparnaw	ကူညီပါနော်	phrase	S	C	please help okay
        kyauktal	ကြောက်တယ်	phrase	S	C	I am scared
        kyaungkhannwin	ကျောင်းခန်းဝင်	phrase	S	C	enter the classroom
        kyaungthwa	ကျောင်းသွား	phrase	S	C	go to school
        kyaungyauk	ကျောင်းရောက်	phrase	S	C	got to school
        kyayzupar	ကျေးဇူးပါ	phrase	S	C	thanks polite
        kyayzuparnaw	ကျေးဇူးပါနော်	phrase	S	C	thanks okay
        kyayzutin	ကျေးဇူးတင်	phrase	S	C	give thanks
        kyayzutinpar	ကျေးဇူးတင်ပါ	phrase	S	C	thank you polite
        kyichin	ကြည့်ချင်	phrase	S	C	want to watch
        kyikaungtal	ကြည့်ကောင်းတယ်	phrase	S	C	looks good
        kyinaytal	ကြည့နေတေလ်	phrase	S	C	is watching
        kyiparnaw	ကြည့်ပါနော်	phrase	S	C	please look okay
        kyosarnaytal	ကြိုးစားနေတေလ်	phrase	S	C	is working hard
        lachin	လာချင်	phrase	S	C	want to come
        lamal	လာမယ်	phrase	S	C	will come
        lanlyauknaytal	လမ်းလျှောက်နေတေလ်	phrase	S	C	is walking
        lanlyaukpar	လမ်းလျှောက်ပါ	phrase	S	C	please walk
        lapar	လာပါ	phrase	S	C	please come
        laparnaw	လာပါနော်	phrase	S	C	please come okay
        laparyin	လာရင်	phrase	S	C	if come
        lapi	လာပြီ	phrase	S	C	has come
        latal	လာတယ်	phrase	S	C	is coming
        layhseikthwapar	လေဆိပ်သွားပါ	phrase	S	C	please go to the airport
        lotechin	လုပ်ချင်	phrase	S	C	want to do
        lotekaungtal	လုပ်ကောင်းတယ်	phrase	S	C	does it well
        lotekhay	လုပ်ခဲ့	phrase	S	C	did
        lotekhaypi	လုပ်ခဲ့ပြီ	phrase	S	C	already did
        loteloe	လုပ်လို့	phrase	S	C	because do
        loteloeyatal	လုပ်လို့ရတေလ်	phrase	S	C	can do
        lotemashichin	လုပ်မချင်	phrase	S	C	do not want to do
        lotenaytal	လုပ်နေတေလ်	phrase	S	C	is doing
        loteparnaw	လုပ်ပါနော်	phrase	S	C	please do okay
        loteyin	လုပ်ရင်	phrase	S	C	if do
        loteyinlote	လုပ်ရင်လုပ်	phrase	S	C	if you do then do it
        machin	မချင်	phrase	S	C	do not want
        mahotepar	မဟုတ်ပါ	phrase	S	C	no polite
        mahoteyin	မဟုတ်ရင်	phrase	S	C	if not
        malabu	မလာဘူး	phrase	S	C	is not coming
        malote	မလုပ်	phrase	S	C	do not do
        malotebu	မလုပ်ဘူး	phrase	S	C	will not do
        maloteyin	မလုပ်ရင်	phrase	S	C	if not do
        mapyaw	မပြော	phrase	S	C	do not say
        mapyawbu	မပြောဘူး	phrase	S	C	will not say
        marabu	မရဘူး	phrase	S	C	cannot get
        masar	မစား	phrase	S	C	do not eat
        masarbu	မစားဘူး	phrase	S	C	will not eat
        masaryin	မစားရင်	phrase	S	C	if not eat
        mashibu	မရှိဘူး	phrase	S	C	do not have
        mashibunaw	မရှိဘူးနော်	phrase	S	C	really do not have
        mashipar	မရှိပါ	phrase	S	C	do not have polite
        mashiyin	မရှိရင်	phrase	S	C	if not have
        mashiyinthwa	မရှိရင်သွား	phrase	S	C	if not there then go
        matat	မတတ်	phrase	S	C	cannot do the skill
        matatbu	မတတ်ဘူး	phrase	S	C	do not know how
        mathi	မသိ	phrase	S	C	do not know
        mathinaw	မသိနော်	phrase	S	C	I do not know okay
        mathwa	မသွား	phrase	S	C	do not go
        mathwabu	မသွားဘူး	phrase	S	C	will not go
        mathwayin	မသွားရင်	phrase	S	C	if not go
        mawtal	မောတေလ်	phrase	S	C	I am exhausted
        mhatminpar	မှတ်မိပါ	phrase	S	C	please remember
        miithatkhaw	မီးသတ်ခေါ်	phrase	S	C	call the fire service
        nainmal	နိုင်မယ်	phrase	S	C	will be able
        naintal	နိုင်တယ်	phrase	S	C	can
        nalelehote	နားလည်လားဟုတ်	phrase	S	C	you understand right
        nalepar	နားလည်ပါ	phrase	S	C	I understand
        narkaungparnaw	နားထောင်ပါနော်	phrase	S	C	please listen okay
        naykaungtal	နေကောင်းတယ်	phrase	S	C	I feel well
        ngwehtotepar	ငွေထုတ်ပါ	phrase	S	C	please withdraw
        ngweshinpar	ငွေရှင်းပါ	phrase	S	C	please settle the bill
        ngwetinpar	ငွေသွင်းပါ	phrase	S	C	please deposit
        noepar	နိုးပါ	phrase	S	C	please wake
        patepar	ပိတ်ပါ	phrase	S	C	please close
        payyin	ပေးရင်	phrase	S	C	if give
        pazochin	ပို့ချင်	phrase	S	C	want to send
        pazoparnaw	ပို့ပါနော်	phrase	S	C	please send okay
        peinatal	ပိန်တေလ်	phrase	S	C	is thin
        phannpar	ဖမ်းပါ	phrase	S	C	please catch
        phatchin	ဖတ်ချင်	phrase	S	C	want to read
        phatnaytal	ဖတ်နေတေလ်	phrase	S	C	is reading
        phatparnaw	ဖတ်ပါနော်	phrase	S	C	please read okay
        phatyin	ဖတ်ရင်	phrase	S	C	if read
        phonephwintpar	ဖုန်းဖွင့်ပါ	phrase	S	C	please turn on the phone
        phonepitepar	ဖုန်းပိတ်ပါ	phrase	S	C	please turn off the phone
        phwintpar	ဖွင့်ပါ	phrase	S	C	please open
        phwintparnaw	ဖွင့်ပါနော်	phrase	S	C	please open okay
        pinpantal	ပင်ပန်းတေလ်	phrase	S	C	I am tired
        pitepar	ပိတ်ပါ	phrase	S	C	please close
        pyauknaytal	ပျောက်နေတေလ်	phrase	S	C	is missing
        pyaukthwapi	ပျောက်သွားပြီ	phrase	S	C	it is already lost
        pyawchin	ပြောချင်	phrase	S	C	want to say
        pyawkaungtal	ပြောကောင်းတယ်	phrase	S	C	speaks well
        pyawkhay	ပြောခဲ့	phrase	S	C	said
        pyawkhaypi	ပြောခဲ့ပြီ	phrase	S	C	already said
        pyawloe	ပြောလို့	phrase	S	C	because say
        pyawmashichin	ပြောမချင်	phrase	S	C	do not want to say
        pyawnaytal	ပြောနေတေလ်	phrase	S	C	is speaking
        pyawpar	ပြောပါ	phrase	S	C	please speak
        pyawparnaw	ပြောပါနော်	phrase	S	C	please speak okay
        pyawyin	ပြောရင်	phrase	S	C	if say
        saamayphyaepar	စာမေးပွဲဖြေပါ	phrase	S	C	please sit the exam
        sakyaytitethwa	စာကြည့်တိုက်သွား	phrase	S	C	go to the library
        sannpar	စမ်းပါ	phrase	S	C	please try
        sannparnaw	စမ်းပါနော်	phrase	S	C	please try okay
        sarkaungtal	စားကောင်းတယ်	phrase	S	C	it tastes good
        sarkhay	စားခဲ့	phrase	S	C	ate
        sarkhaypi	စားခဲ့ပြီ	phrase	S	C	already ate
        sarloe	စားလို့	phrase	S	C	because eat
        sarloeyatal	စားလို့ရတေလ်	phrase	S	C	can eat
        sarloeyatalnaw	စားလို့ရတေလ်နော်	phrase	S	C	can eat okay
        sarmashichin	စားမချင်	phrase	S	C	do not want to eat
        sarnaw	စားနော်	phrase	S	C	eat okay
        sarnaytal	စားနေတေလ်	phrase	S	C	is eating
        sarparnaw	စားပါနော်	phrase	S	C	please eat
        sarsaya	စားစရာ	phrase	S	C	something to eat
        sarthaukchin	စားသောက်ချင်	phrase	S	C	want to dine
        sarthaukpar	စားသောက်ပါ	phrase	S	C	please eat and drink
        saryin	စားရင်	phrase	S	C	if eat
        satenpar	စတင်ပါ	phrase	S	C	please start
        satpyittal	စပ်တေလ်	phrase	S	C	it is spicy
        saungchin	စောင့်ချင်	phrase	S	C	want to wait
        saungnaytal	စောင့်နေတေလ်	phrase	S	C	is waiting
        saungparnaw	စောင့်ပါနော်	phrase	S	C	please wait okay
        seikpyetnaytal	စိတ်ပျက်နေတေလ်	phrase	S	C	is disappointed
        shikhopar	ရှိခိုးပါ	phrase	S	C	please pay respect
        shwaypar	ရွှေ့ပါ	phrase	S	C	please move
        sinsarpar	စဉ်းစားပါ	phrase	S	C	please think
        sinsarparnaw	စဉ်းစားပါနော်	phrase	S	C	please think okay
        sonpinshaytal	ဆံပင်ရှည်တေလ်	phrase	S	C	hair is long
        sonpintohtal	ဆံပင်တိုတေလ်	phrase	S	C	hair is short
        sotetal	ဆိုးတယ်	phrase	S	C	it is bad
        sotetalnaw	ဆိုးတယ်နော်	phrase	S	C	it is bad okay
        tadarrphwintpar	တံခါးဖွင့်ပါ	phrase	S	C	please open the door
        tadarrpitepar	တံခါးပိတ်ပါ	phrase	S	C	please close the door
        tantal	တန်တယ်	phrase	S	C	worth it
        tattal	တတ်တယ်	phrase	S	C	knows how
        taungpan	တောင်းပန်	phrase	S	C	apologize
        taungpanpar	တောင်းပန်ပါ	phrase	S	C	sorry polite
        taungpanparnaw	တောင်းပန်ပါနော်	phrase	S	C	sorry okay
        taungpar	တောင်းပါ	phrase	S	C	please request
        tawpar	တော်ပါ	phrase	S	C	that is enough
        tawtal	တော်တယ်	phrase	S	C	good enough
        tetpar	တက်ပါ	phrase	S	C	please go up
        thachinnsochin	သီချင်းဆိုချင်	phrase	S	C	want to sing
        thachinnsopar	သီချင်းဆိုပါ	phrase	S	C	please sing
        thatititapar	သတိထားပါ	phrase	S	C	please be careful
        thaukchin	သောက်ချင်	phrase	S	C	want to drink
        thaukpar	သောက်ပါ	phrase	S	C	please drink
        thaukparnaw	သောက်ပါနော်	phrase	S	C	please drink okay
        thauksaya	သောက်စရာ	phrase	S	C	something to drink
        theikgyi	သိပ်ကြီး	phrase	S	C	very big
        theikhla	သိပ်လှ	phrase	S	C	very beautiful
        theikkaung	သိပ်ကောင်း	phrase	S	C	very good
        theiksote	သိပ်ဆိုး	phrase	S	C	very bad
        thekthatal	သက်သာတေလ်	phrase	S	C	I feel better
        thinchaphat	သင်္ချာဖတ်	phrase	S	C	read math
        thingyanchin	သင်္ကြန်ချင်	phrase	S	C	want Thingyan
        thital	သိတယ်	phrase	S	C	I know
        thwakhay	သွားခဲ့	phrase	S	C	went
        thwakhaypi	သွားခဲ့ပြီ	phrase	S	C	already went
        thwaloe	သွားလို့	phrase	S	C	because go
        thwaloeyatal	သွားလို့ရတေလ်	phrase	S	C	can go
        thwaloeyatalnaw	သွားလို့ရတေလ်နော်	phrase	S	C	can go okay
        thwamashichin	သွားမချင်	phrase	S	C	do not want to go
        thwanaw	သွားနော်	phrase	S	C	go okay
        thwanaytal	သွားနေတေလ်	phrase	S	C	is going
        thwapar	သွားပါ	phrase	S	C	please go
        thwaparnaw	သွားပါနော်	phrase	S	C	please go okay
        thwapi	သွားပြီ	phrase	S	C	already left
        thwayin	သွားရင်	phrase	S	C	if go
        thwayinmalote	သွားရင်မလုပ်	phrase	S	C	if you go don't do it
        thwinpar	သွင်းပါ	phrase	S	C	please put in
        tivikyichin	တီဗီကြည့်ချင်	phrase	S	C	want to watch TV
        twamal	တွေ့မယ်	phrase	S	C	will meet
        twapar	တွေ့ပါ	phrase	S	C	see you polite
        twayyin	တွေ့ရင်	phrase	S	C	if meet
        welmashichin	ဝယ်မချင်	phrase	S	C	do not want to buy
        welnaytal	ဝေလ်နေတေလ်	phrase	S	C	is buying
        welparnaw	ဝယ်ပါနော်	phrase	S	C	please buy okay
        welyin	ဝေလ်ရင်	phrase	S	C	if buy
        wifiphwintpar	ဝိုင်ဖိုင်ဖွင့်ပါ	phrase	S	C	please turn on wifi
        wunnaepar	ဝမ်းနည်းပါ	phrase	S	C	I am sorry
        wunnaeparnaw	ဝမ်းနည်းပါနော်	phrase	S	C	sorry okay
        wunpyetpar	ဝမ်းပျက်ပါ	phrase	S	C	have diarrhea polite
        wunthaatal	ဝမ်းသာတယ်	phrase	S	C	I am glad
        wunthaatalnaw	ဝမ်းသာတယ်နော်	phrase	S	C	glad okay
        wutal	ဝတေလ်	phrase	S	C	is plump
        wutpar	ဝတ်ပါ	phrase	S	C	please wear
        wutsaya	ဝတ်စရာ	phrase	S	C	something to wear
        yamal	ရမယ်	phrase	S	C	will get
        yapi	ရပြီ	phrase	S	C	already got
        yatal	ရတယ်	phrase	S	C	got it
        yatalnaw	ရတယ်နော်	phrase	S	C	got it okay
        yatchin	ရချင်	phrase	S	C	want to get
        yatpar	ရပ်ပါ	phrase	S	C	please stop
        yatparnaw	ရပ်ပါနော်	phrase	S	C	please stop okay
        yaukchin	ရောက်ချင်	phrase	S	C	want to arrive
        yaukyin	ရောက်ရင်	phrase	S	C	if arrive
        yaykuuchin	ရေကူးချင်	phrase	S	C	want to swim
        yaysartal	ရေဆာတေလ်	phrase	S	C	I am thirsty
        yaythauk	ရေသောက်	phrase	S	C	drink water
        yeekhawpar	ရဲခေါ်ပါ	phrase	S	C	please call the police
        yelpar	ရယ်ပါ	phrase	S	C	please laugh
        yokehsinchin	ရုပ်ရှင်ချင်	phrase	S	C	want a movie
        yonehtwatpar	ရုံးထွက်ပါ	phrase	S	C	please leave the office
        yonewinpar	ရုံးဝင်ပါ	phrase	S	C	please enter the office
        yonkyenaytal	ယုံကြည်နေတေလ်	phrase	S	C	is trusting
        zaythwa	ဈေးသွား	phrase	S	C	go to market
        amyotha	အမျိုးသား	place	S	C	men / national
        amyothamee	အမျိုးသမီး	place	S	C	women
        ashaeashae	အရှေ့အရှေ့	place	S	C	further front
        ashaehma	အရှေ့မှာ	place	S	C	in front
        ashaepine	အရှေ့ပိုင်း	place	S	C	front part
        athetathet	အထက်အထက်	place	S	C	further up
        athethma	အထက်မှာ	place	S	C	above at
        aukauk	အောက်အောက်	place	S	C	further down
        aukma	အောက်မှာ	place	S	C	below at
        bagan	ပုဂံ	place	S	V	b/p of pagan	pagan
        bago	ပဲခူး	place	S	C	Bago
        banmaw	ဗန်းမော်	place	S	C	Bhamo
        chaung	ချောင်း	place	S	C	stream
        chinn	ချင်း	place	S	C	Chin; chin remains want
        daweimyo	ထားဝယ်မြို့	place	S	C	Dawei city
        haka	ဟားခါး	place	S	C	Hakha
        homalin	ဟုမ္မလင်း	place	S	C	Homalin
        hpaanmyo	ဘားအံမြို့	place	S	C	Hpa-an city
        hsaylipmathauk	ဆေးလိပ်မသောက်	place	S	C	no smoking
        htaehma	ထဲမှာ	place	S	C	inside at
        htaehtae	ထဲထဲ	place	S	C	right inside
        htwetpauk	ထွက်ပေါက်	place	S	C	exit
        kachin	ကချင်	place	S	C	Kachin
        kalaymyo	ကလေးမြို့	place	S	C	Kalay
        kan	ကန်	place	S	C	lake
        kanche	ကမ်းခြေ	place	S	C	beach
        kanchyelay	ကမ်းခြေလေး	place	S	C	little beach
        katha	ကသာ	place	S	C	Katha
        kayah	ကယား	place	S	C	Kayah
        kayin	ကရင်	place	S	C	Kayin
        kyunn	ကျွန်း	place	S	C	island
        langyi	လမ်းကြီး	place	S	C	main road
        langyithwa	လမ်းကြီးသွား	place	S	C	go on the main road
        lanlay	လမ်းလေး	place	S	C	small road
        lashio	လားရှိုး	place	S	C	Lashio
        magway	မကွေး	place	S	C	Magway
        mandalaymyo	မန္တလေးမြို့	place	S	C	Mandalay city
        mandalaynaw	မန္တလေးနော်	place	S	C	Mandalay okay
        mandale	မန္တလေး	place	S	V	dropped y	mandalay
        mawlamyaing	မော်လမြိုင်	place	S	C	Mawlamyine
        meiktilamyo	မိတ္ထီလာမြို့	place	S	C	Meiktila city
        mindat	မင်းတပ်	place	S	C	Mindat
        monywamyo	မုံရွာမြို့	place	S	C	Monywa city
        mun	မွန်	place	S	C	Mon
        myanmarnaw	မြန်မာနော်	place	S	C	Myanmar okay
        myaukmyay	မြောက်	place	S	C	north; myauk remains monkey as myauk
        myawaddi	မြဝတီ	place	S	C	Myawaddy
        myeik	မြိတ်	place	S	C	Myeik
        myit	မြစ်	place	S	C	river
        myitgyi	မြစ်ကြီး	place	S	C	big river
        myogyi	မြို့ကြီး	place	S	C	big city
        myolay	မြို့လေး	place	S	C	small town
        naukhma	နောက်မှာ	place	S	C	behind at
        nauknauk	နောက်နောက်	place	S	C	further back
        naukpine	နောက်ပိုင်း	place	S	C	later part
        naypyidaw	နေပြည်တော်	place	S	V	i/y of naypyitaw	naypyitaw
        naypyitaw	နေပြည်တော်	place	S	C	Naypyidaw
        naypyitawmyo	နေပြည်တော်မြို့	place	S	C	Naypyidaw city
        pagan	ပုဂံ	place	S	C	Bagan
        pathein	ပုသိမ်	place	S	C	Pathein
        phaya	ဘုရား	place	S	C	pagoda
        phayagyi	ဘုရားကြီး	place	S	C	big pagoda
        phayakyaung	ဘုရားကျောင်း	place	S	C	monastery
        pinlel	ပင်လယ်	place	S	C	sea
        pyaymyo	ပြည်မြို့	place	S	C	Pyay
        pyigyi	ပြည်ကြီး	place	S	C	great country
        sagaing	စစ်ကိုင်း	place	S	C	Sagaing
        shan	ရှမ်း	place	S	C	Shan
        sittwe	စစ်တွေ	place	S	C	Sittwe
        tamu	တမူး	place	S	C	Tamu
        tandar	တံတား	place	S	C	bridge
        taun	တောင်	place	S	C	mountain; taung remains request
        taunggyi	တောင်ကြီး	place	S	C	Taunggyi
        taungngumyo	တောင်ငူမြို့	place	S	C	Taungoo city
        taunmyay	တောင်အရပ်	place	S	C	south side; taun remains mountain
        taww	တော	place	S	C	forest; taw remains capable
        thandwe	သံတွဲ	place	S	C	Thandwe
        uyin	ဥယျာဉ်	place	S	C	garden
        uyingyi	ဥယျာဉ်ကြီး	place	S	C	big garden
        winpauk	ဝင်ပေါက်	place	S	C	entrance
        yakhine	ရခိုင်	place	S	C	Rakhine
        yangone	ရန်ကုန်	place	S	V	final e	yangon
        yangonmyo	ရန်ကုန်မြို့	place	S	C	Yangon city
        yangonnaw	ရန်ကုန်နော်	place	S	C	Yangon okay
        yinyatyann	ယာဉ်ရပ်ရန်	place	S	C	parking
        achin	အချိန်	time	S	C	time clock
        akhular	အခုလာ	time	S	C	come now
        akhulote	အခုလုပ်	time	S	C	do it now
        akhunae	အခုပဲ	time	S	C	just now alt of akhupell
        akhunaw	အခုနော်	time	S	C	now okay
        akhuthwa	အခုသွား	time	S	C	go now
        augote	ဩဂုတ်	time	S	C	August
        aukttoba	အောက်တိုဘာ	time	S	C	October
        botdahhu	ဗုဒ္ဓဟူး	time	S	C	Wednesday
        dizinba	ဒီဇင်ဘာ	time	S	C	December
        eipri	ဧပြီ	time	S	C	April
        hnitgyi	နှစ်ကြီး	time	S	C	many years informal
        hnithnit	နှစ်နှစ်	time	S	C	two years
        hnitlah	နှစ်လ	time	S	C	two months
        hnitnayi	နှစ်နာရီ	time	S	C	two hours
        hnitthitku	နှစ်သစ်ကူး	time	S	C	New Year
        hnityak	နှစ်ရက်	time	S	C	two days
        ingar	အင်္ဂါ	time	S	C	Tuesday
        khanakhana	ခဏခဏ	time	S	C	often / again and again
        khananay	ခဏနေ	time	S	C	in a moment
        kyathabaday	ကြာသပတေး	time	S	C	Thursday
        lah	လ	time	S	C	month
        lahthit	လသစ်	time	S	C	new month
        maat	မတ်	time	S	C	March; mat omitted
        manaykanaw	မနေ့ကနော်	time	S	C	yesterday okay
        maneknaw	မနက်နော်	time	S	C	morning okay
        manekphyatnaw	မနက်ဖြန်နော်	time	S	C	tomorrow okay
        manekphyattway	မနက်ဖြန်တွေ့	time	S	C	see you tomorrow
        maneksar	မနက်စား	time	S	C	eat in the morning
        maneksarlote	မနက်စား	time	S	C	eat in the morning
        manekthwa	မနက်သွား	time	S	C	go in the morning
        maye	မေ	time	S	C	May month; may omitted
        naukhmalote	နောက်မှလုပ်	time	S	C	do it later
        naylel	နေ့လယ်	time	S	C	noon
        naylelsar	နေ့လယ်စား	time	S	C	eat at noon
        naylelsarlote	နေ့လယ်စာလုပ်	time	S	C	have lunch
        nowinba	နိုဝင်ဘာ	time	S	C	November
        nya	ည	time	S	C	night
        nyanaw	ညနော်	time	S	C	night okay
        nyanay	ညနေ	time	S	C	evening
        nyanaysar	ညနေစား	time	S	C	eat in the evening
        nyasarlay	ညစာလေး	time	S	C	a little dinner
        nyathwa	ညသွား	time	S	C	go at night
        phayphawwari	ဖေဖော်ဝါရီ	time	S	C	February
        sanay	စနေ	time	S	C	Saturday
        setinba	စက်တင်ဘာ	time	S	C	September
        tananla	တနင်္လာ	time	S	C	Monday
        taningganwe	တနင်္ဂနွေ	time	S	C	Sunday
        thaukkya	သောကြာ	time	S	C	Friday
        thonenayi	သုံးနာရီ	time	S	C	three hours
        thoneyak	သုံးရက်	time	S	C	three days
        tithnit	တစ်နှစ်	time	S	C	one year
        titlah	တစ်လ	time	S	C	one month
        titminit	တစ်မိနစ်	time	S	C	one minute
        titnayi	တစ်နာရီ	time	S	C	one hour
        titpat	တစ်ပတ်	time	S	C	one week
        titpatlay	တစ်ပတ်လေး	time	S	C	just a week
        tityak	တစ်ရက်	time	S	C	one day
        yak	ရက်	time	S	C	day of month
        yakthit	ရက်သစ်	time	S	C	new day informal
        zannawari	ဇန်နဝါရီ	time	S	C	January
        zulain	ဇူလိုင်	time	S	C	July
        zun	ဇွန်	time	S	C	June
        afrikathwa	အာဖရိကသွား	travel	S	C	go to Africa
        ahshathwa	အာရှသွား	travel	S	C	go to Asia
        batskarr	ဘတ်စ်ကား	travel	S	C	bus; English bus omitted
        butar	ဘူတာ	travel	S	C	station
        byitainthwa	ဗြိတိန်သွား	travel	S	C	go to Britain
        eayeitya	ဧည့်ရိပ်သာ	travel	S	C	guesthouse
        eindiyathwa	အိန္ဒိယသွား	travel	S	C	go to India
        gyapanthwa	ဂျပန်သွား	travel	S	C	go to Japan
        hotay	ဟိုတယ်	travel	S	V	ay spelling of hotel	hotel
        hoteel	ဟိုတယ်	travel	S	V	doubled e of hotel	hotel
        hotel	ဟိုတယ်	travel	S	C	intentional loanword hotel
        hotelakhan	ဟိုတယ်အခန်း	travel	S	C	hotel room
        hotelsine	ဟိုတယ်ဆိုင်	travel	S	C	hotel shop
        htaingthwa	ထိုင်းသွား	travel	S	C	go to Thailand
        inlethwa	အင်းလေးသွား	travel	S	C	go to Inle
        italipyithwa	အီတလီပြည်သွား	travel	S	C	go to Italy
        kanchye	ကမ်းခြေ	travel	S	C	beach
        karrhtwat	ကားထွက်	travel	S	C	leave by car
        karrkaung	ကားကောင်း	travel	S	C	good car
        karrnaw	ကားနော်	travel	S	C	car okay
        karrsaung	ကားစောင့်	travel	S	C	wait for a car
        karrwel	ကားဝယ်	travel	S	C	buy a car
        karrwin	ကားဝင်	travel	S	C	get in a car
        khayi	ခရီး	travel	S	C	journey
        khayikaung	ခရီးကောင်း	travel	S	C	good trip
        khayikaungtal	ခရီးကောင်းတေလ်	travel	S	C	the trip is good
        khayisote	ခရီးဆိုး	travel	S	C	bad trip
        khayisouneit	ခရီးဆောင်အိတ်	travel	S	C	suitcase
        khayithwa	ခရီးသွား	travel	S	C	travel
        lankauung	လမ်းကောင်း	travel	S	C	good road
        lanlyauk	လမ်းလျှောက်	travel	S	C	walk
        lanlyaukthwa	လမ်းလျှောက်သွား	travel	S	C	walk away
        lanpyan	လမ်းပြန်	travel	S	C	return by road
        lansote	လမ်းဆိုး	travel	S	C	bad road
        lanthwa	လမ်းသွား	travel	S	C	go by road
        layhsate	လေဆိပ်	travel	S	C	airport
        layhseik	လေဆိပ်	travel	S	C	airport
        layhseikk	လေဆိပ်	travel	S	V	doubled k of layhseik	layhseik
        layhseikthwa	လေဆိပ်သွား	travel	S	C	go to the airport
        layhseikwin	လေဆိပ်ဝင်	travel	S	C	enter the airport
        layyin	လေယာဉ်	travel	S	C	airplane
        layyinthwa	လေယာဉ်သွား	travel	S	C	go by plane
        layyinwin	လေယာဉ်ဝင်	travel	S	C	board a plane
        letmat	လက်မှတ်	travel	S	C	ticket
        letmatshi	လက်မှတ်ရှိ	travel	S	C	have a ticket
        letmatwel	လက်မှတ်ဝယ်	travel	S	C	buy a ticket
        myaypone	မြေပုံ	travel	S	C	map
        naingngankuu	နိုင်ငံကူးလက်မှတ်	travel	S	C	passport
        ngapalithwa	ငပလီသွား	travel	S	C	go to Ngapali
        pyanlarpi	ပြန်လာပြီ	travel	S	C	has come back
        saingkel	ဆိုင်ကယ်	travel	S	C	motorcycle
        sapainthwa	စပိန်သွား	travel	S	C	go to Spain
        sarthaukthwa	စားသောက်သွား	travel	S	C	go to eat
        setbee	စက်ဘီး	travel	S	C	bicycle
        setbeethwa	စက်ဘီးသွား	travel	S	C	go by bicycle
        teksi	တက္စီ	travel	S	C	taxi loanword
        teksii	တက္စီ	travel	S	V	doubled i of teksi	teksi
        teksikaung	တက္စီကောင်း	travel	S	C	good taxi
        teksithwa	တက္စီသွား	travel	S	C	go by taxi
        teksy	တက္စီ	travel	S	V	y spelling of teksi	teksi
        thinbaw	သင်္ဘော	travel	S	C	ship
        thinbawwin	သင်္ဘောဝင်	travel	S	C	board a ship
        uropathwa	ဥရောပသွား	travel	S	C	go to Europe
        viza	ဗီဇာ	travel	S	C	visa loanword; visa English omitted
        vizaa	ဗီဇာ	travel	S	V	doubled a of viza	viza
        yahta	ရထား	travel	S	C	train
        yahtakaung	ရထားကောင်း	travel	S	C	good train
        yahtathwa	ရထားသွား	travel	S	C	go by train
        yahtawin	ရထားဝင်	travel	S	C	board a train
        apoo	အပူ	weather	S	C	heat
        apootal	အပူတေလ်	weather	S	C	it is hot
        ayeaye	အေးအေး	weather	S	C	coolly
        ayee	အအေး	weather	S	C	coldness; aye remains easy
        ayeemi	အအေးမိ	weather	S	C	catch a cold
        ayeetal	အအေးတေလ်	weather	S	C	it is cold
        chanchan	ချမ်းချမ်း	weather	S	C	chilly
        chanchannay	ချမ်းချမ်းနေ	weather	S	C	feeling chilly
        hnint	နှင်း	weather	S	C	mist dew
        hnintgyi	နှင်းကြီး	weather	S	C	heavy dew/frost
        kaungkin	ကောင်းကင်	weather	S	C	sky
        laypyinn	လေပြင်း	weather	S	C	strong wind
        leik	လေ	weather	S	C	wind
        leikgyi	လေကြီး	weather	S	C	strong wind
        leikgyital	လေကြီးတယ်	weather	S	C	it is windy
        moe	မိုး	weather	S	C	rain
        moeleik	မိုးလေ	weather	S	C	rain and wind
        moeone	မိုးအုံ့	weather	S	C	cloudy
        moeonegyi	မိုးအုံ့ကြီး	weather	S	C	very overcast
        moeywa	မိုးရွာ	weather	S	C	to rain
        moeywachin	မိုးရွာချင်	weather	S	C	looks like rain
        moeywagyi	မိုးရွာကြီး	weather	S	C	heavy rain
        moeywatal	မိုးရွာတယ်	weather	S	C	it is raining
        montine	မုန်တိုင်း	weather	S	C	storm
        montinegyi	မုန်တိုင်းကြီး	weather	S	C	big storm
        myangelin	မြေငလျင်	weather	S	C	earthquake
        myangelingyi	မြေငလျင်ကြီး	weather	S	C	big earthquake
        naytha	နေသာ	weather	S	C	sunny
        naythagyi	နေသာကြီး	weather	S	C	very sunny
        naythatal	နေသာတယ်	weather	S	C	it is sunny
        nwaynway	နွေးနွေး	weather	S	C	warmish
        nwaynwaynay	နွေးနွေးနေ	weather	S	C	feeling warm
        putput	ပူပူ	weather	S	C	hotly
        """
    )
}
