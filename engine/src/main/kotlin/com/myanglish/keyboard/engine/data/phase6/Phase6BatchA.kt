package com.myanglish.keyboard.engine.data.phase6

import com.myanglish.keyboard.engine.data.Phase6Format
import com.myanglish.keyboard.engine.data.RomanMapping

/**
 * conversation / family / questions / core verbs.
 * Hand-curated Phase 6 development rows. Not an imported dictionary.
 */
internal object Phase6BatchA {
    val rows: List<RomanMapping> = Phase6Format.parse(
        """
        ahaung	အဟောင်း	adjective	S	C	old thing
        alunn	အလွန်	adjective	S	C	very
        athit	အသစ်	adjective	S	C	new
        ayaygyi	အရေးကြီး	adjective	S	C	important
        ayetal	အေးတယ်	adjective	S	C	is cool
        chan	ချမ်း	adjective	S	C	cold
        chaw	ချော	adjective	S	C	smooth pretty
        hlapa	လှပ	adjective	S	C	beautiful
        hman	မှန်	adjective	S	C	correct
        hmarr	မှား	adjective	S	C	wrong
        hmatsa	မှန်ကန်	adjective	S	C	correct
        hnay	နှေး	adjective	S	C	slow
        kaungkaung	ကောင်းကောင်း	adjective	S	C	well
        khet	ခက်	adjective	S	C	difficult
        khine	ခိုင်	adjective	S	C	firm
        kyal	ကျယ်	adjective	S	C	wide
        kyan	ကြမ်း	adjective	S	C	rough
        kyin	ကျဉ်း	adjective	S	C	narrow
        lalone	လုံလောက်	adjective	S	C	sufficient
        latset	လတ်ဆတ်	adjective	S	C	fresh
        lwe	လွယ်	adjective	S	C	easy
        mashin	မရှင်း	adjective	S	C	unclear
        myanmyan	မြန်မြန်	adjective	S	C	quickly
        myar	များ	adjective	S	C	many
        nashae	နည်း	adjective	S	C	few
        nital	နီးတယ်	adjective	S	C	is near
        nunyan	နူးညံ့	adjective	S	C	soft gentle
        nway	နွေး	adjective	S	C	warm
        nyan	ညံ့	adjective	S	C	poor quality
        nyit	ညစ်	adjective	S	C	dirty
        putal	ပူတယ်	adjective	S	C	is hot
        pyo	ပျော့	adjective	S	C	soft; pyaw remains speak
        shay	ရှည်	adjective	S	C	long
        shitepya	ရှင်း	adjective	S	C	clear
        shout	ရှုပ်	adjective	S	C	messy
        sotesote	ဆိုးဆိုး	adjective	S	C	badly
        thant	သန့်	adjective	S	C	clean
        thantshin	သန့်ရှင်း	adjective	S	C	clean
        thay	သေး	adjective	S	C	small
        theik	သိပ်	adjective	S	C	very
        toh	တို	adjective	S	C	short
        waye	ဝေး	adjective	S	C	far; way omitted (English)
        adaw	အဒေါ်	family	S	C	aunt
        ako	အကို	family	S	C	elder brother
        akogyi	အကိုကြီး	family	S	C	eldest brother
        akolay	အကိုလေး	family	S	C	young brother-address
        akonaw	အကိုနော်	family	S	C	brother okay
        akoo	အကို	family	S	V	doubled o of ako	ako
        ama	အမ	family	S	C	elder sister
        amagyi	အမကြီး	family	S	C	eldest sister
        amalay	အမလေး	family	S	C	young sister-address
        amanaw	အမနော်	family	S	C	sister okay
        amaygyi	အမေကြီး	family	S	C	mother honorific
        amaykhaw	အမေခေါ်	family	S	C	mother calls
        amaynaw	အမေနော်	family	S	C	mom okay
        aphaygyi	အဖေကြီး	family	S	C	father honorific
        aphaykhaw	အဖေခေါ်	family	S	C	father calls
        aphaynaw	အဖေနော်	family	S	C	dad okay
        aphoh	အဖိုး	family	S	C	grandfather
        aphohgyi	အဖိုးကြီး	family	S	C	grandfather honorific
        aphwa	အဖွား	family	S	C	grandmother
        aphwagyi	အဖွားကြီး	family	S	C	grandmother honorific
        chitthushi	ချစ်သူရှိ	family	S	C	has a partner
        chwayma	ချွေးမ	family	S	C	daughter-in-law
        daw	ဒေါ်	family	S	C	aunt prefix
        dawgyi	ဒေါ်ကြီး	family	S	C	elder aunt
        einhtaung	အိမ်ထောင်	family	S	C	household
        einhtaungmashi	အိမ်ထောင်မရှိ	family	S	C	is not married
        einhtaungshi	အိမ်ထောင်ရှိ	family	S	C	is married
        kalelay	ကလေးလေး	family	S	C	tiny child
        kalemyar	ကလေးများ	family	S	C	children
        kalepyaw	ကလေးပြော	family	S	C	child speaks
        lin	လင်	family	S	C	husband
        lugyipyaw	လူကြီးပြော	family	S	C	elder speaks
        maya	မယား	family	S	C	wife
        maymae	မေမေ	family	S	V	ae of maymay	maymay
        maymay	မေမေ	family	S	C	mom chat
        mway	မွေး	family	S	C	be born
        mwaynay	မွေးနေ့	family	S	C	birthday
        mwaynaykaung	မွေးနေ့ကောင်း	family	S	C	happy birthday stem
        mwaynaypwe	မွေးနေ့ပွဲ	family	S	C	birthday party
        myaye	မြေး	family	S	C	grandchild; myay remains earth
        nyi	ညီ	family	S	C	younger brother
        nyigyi	ညီကြီး	family	S	C	older of younger brothers
        nyilay	ညီလေး	family	S	C	little younger brother
        nyima	ညီမ	family	S	C	younger sister
        nyimalay	ညီမလေး	family	S	C	little younger sister
        nyimanaw	ညီမနော်	family	S	C	younger sister okay
        nyinaw	ညီနော်	family	S	C	younger brother okay
        phayphae	ဖေဖေ	family	S	V	ae of phayphay	phayphay
        phayphay	ဖေဖေ	family	S	C	dad chat
        thame	သမီး	family	S	V	dropped e of thamee	thamee
        thamee	သမီး	family	S	C	daughter
        thameegyi	သမီးကြီး	family	S	C	eldest daughter
        thameelay	သမီးလေး	family	S	C	little daughter
        thameemyar	သမီးများ	family	S	C	daughters
        thameenaw	သမီးနော်	family	S	C	daughter okay
        tharrgyi	သားကြီး	family	S	C	eldest son
        tharrlay	သားလေး	family	S	C	little son
        tharrmet	သားမက်	family	S	C	son-in-law
        tharrmyar	သားများ	family	S	C	sons
        tharrnaw	သားနော်	family	S	C	son okay
        thway	သွေး	family	S	C	blood kin
        tuu	တူ	family	S	C	nephew
        tuuma	တူမ	family	S	C	niece
        ulay	ဦးလေး	family	S	C	uncle
        wunkwe	ဝမ်းကွဲ	family	S	C	cousin
        hotekenaw	ဟုတ်ကဲ့နော်	greeting	S	C	yes polite okay
        mahoteparnaw	မဟုတ်ပါနော်	greeting	S	C	no polite okay
        mingalarnaw	မင်္ဂလာနော်	greeting	S	C	auspicious okay
        naykaungnaw	နေကောင်းနော်	greeting	S	C	be well okay
        khay	ခဲ့	particle	N	C	past ခဲ့; incomplete alone
        loe	လို့	particle	N	C	because/so လို့; incomplete alone
        lyee	လည်း	particle	S	C	also
        pell	ပဲ	particle	S	C	just only
        soee	စေ	particle	N	C	causative; incomplete alone
        toae	တော့	particle	S	C	then so; tone omitted (English)
        athu	အသူ	pronoun	S	C	that person
        chitthu	ချစ်သူ	pronoun	S	C	sweetheart
        chitthunaw	ချစ်သူနော်	pronoun	S	C	dear okay
        kalegyi	ကလေးကြီး	pronoun	S	C	older child
        kalenaw	ကလေးနော်	pronoun	S	C	the child okay
        khinbyardoh	ခင်ဗျားတို့	pronoun	S	C	you plural polite
        khinbyarlay	ခင်ဗျားလေး	pronoun	S	C	dear sir
        koy	ကိုယ်	pronoun	S	C	oneself; ko omitted as unsafe
        koypar	ကိုယ်ပါ	pronoun	S	C	myself too
        kyundaw	ကျွန်တော်	pronoun	S	C	I polite masculine
        kyundawpar	ကျွန်တော်ပါ	pronoun	S	C	it is I masculine
        kyundor	ကျွန်တော်	pronoun	S	V	aw/or of kyundaw	kyundaw
        kyundornaw	ကျွန်တော်နော်	pronoun	S	V	or-spelling plus naw	kyundaw
        kyunma	ကျွန်မ	pronoun	S	C	I polite feminine
        kyunmapar	ကျွန်မပါ	pronoun	S	C	it is I feminine
        lugyi	လူကြီး	pronoun	S	C	adult
        lugyinaw	လူကြီးနော်	pronoun	S	C	the elder okay
        lulay	လူလေး	pronoun	S	C	young person
        lumyar	လူများ	pronoun	S	C	people
        lumyargyi	လူများကြီး	pronoun	S	C	many adults
        meinmagyi	မိန်းမကြီး	pronoun	S	C	older woman
        meinmalay	မိန်းမလေး	pronoun	S	C	young woman
        minnmyar	မင်းတို့	pronoun	S	C	you plural informal
        minpar	မင်းပါ	pronoun	S	C	you too informal
        ngadaw	ငါ့	pronoun	S	C	my informal possessive
        ngapar	ငါပါ	pronoun	S	C	me too informal
        shindoh	ရှင်တို့	pronoun	S	C	you plural
        shinlay	ရှင်လေး	pronoun	S	C	dear you
        thumyar	သူများ	pronoun	S	C	other people
        thupar	သူပါ	pronoun	S	C	him too polite
        yaukya	ယောက်ျား	pronoun	S	C	man
        yaukyalay	ယောက်ျားလေး	pronoun	S	C	boy
        baachin	ဘယ်အချိန်	question	S	C	what time
        badwin	ဘယ်တုန်း	question	S	C	when spoken
        banay	ဘယ်နေ့	question	S	C	which day
        baphyitleh	ဘာဖြစ်လဲ	question	S	C	what is wrong
        barloe	ဘာလို	question	S	C	what is needed
        barlote	ဘာလုပ်	question	S	C	what doing
        barlotenayleh	ဘာလုပ်နေလဲ	question	S	C	what are you doing
        barphyit	ဘာဖြစ်	question	S	C	what happened
        barphyitnayleh	ဘာဖြစ်နေလဲ	question	S	C	what is going on
        bathu	ဘယ်သူ	question	S	C	who whole phrase
        bathuleh	ဘယ်သူလဲ	question	S	C	who is it
        bathulote	ဘာလုပ်	question	S	C	what are you doing
        bathupyaw	ဘာပြော	question	S	C	what to say
        bathusay	ဘာစား	question	S	C	what to eat
        bathuthauk	ဘာသောက်	question	S	C	what to drink
        behaachin	ဘယ်အချိန်	question	S	C	what time; when English omitted
        behaachine	ဘယ်အချိန်	question	S	V	e of behaachin	behaachin
        behkyaung	ဘယ်ကျောင်း	question	S	C	which school
        behmarleh	ဘယ်မှာလဲ	question	S	C	where is it
        behmyo	ဘယ်မြို့	question	S	C	which city
        behnek	ဘယ်နေ့	question	S	C	which day
        behsine	ဘယ်ဆိုင်	question	S	C	which shop
        behyone	ဘယ်ရုံး	question	S	C	which office
        belaukle	ဘယ်လောက်လဲ	question	S	C	how much then
        belaukleh	ဘယ်လောက်လဲ	question	S	C	how much is it
        belaukpay	ဘယ်လောက်ပေး	question	S	C	how much to pay
        chinlar	ချင်လား	question	S	C	do you want
        chinlarr	ချင်လား	question	S	C	do you want to
        chitlar	ချစ်လား	question	S	C	do you love
        eikchinlar	အိပ်ချင်လား	question	S	C	want to sleep
        eiklar	အိပ်လား	question	S	C	are you sleeping
        eiklarr	အိပ်လား	question	S	C	are you sleeping
        einlar	အိမ်လား	question	S	C	home question
        hmanlar	မှန်လား	question	S	C	is it true
        hmarrlar	မှားလား	question	S	C	is it wrong
        hotelar	ဟုတ်လား	question	S	C	is that so
        kaunglar	ကောင်းလား	question	S	C	is it good
        kyauklar	ကြောက်လား	question	S	C	are you scared
        lalar	လာလား	question	S	C	are you coming
        lotechinlar	လုပ်ချင်လား	question	S	C	want to do
        lotelar	လုပ်လား	question	S	C	did you do it
        mashilarr	မရှိလား	question	S	C	is it not there
        mhatminlar	မှတ်မိလား	question	S	C	do you remember
        nainlar	နိုင်လား	question	S	C	can you
        nainlarr	နိုင်လား	question	S	C	can you
        nalelarr	နားလည်လား	question	S	C	do you understand
        nalele	နားလည်လား	question	S	C	do you understand
        nalelel	နားလည်လား	question	S	C	understand alt
        naylar	နေလား	question	S	C	are you well/staying
        phonelarr	ဖုန်းလား	question	S	C	is it a phone call
        pyawchinlar	ပြောချင်လား	question	S	C	want to say
        sarchinlar	စားချင်လား	question	S	C	want to eat
        sarlar	စားလား	question	S	C	have you eaten
        sarlarr	စားလား	question	S	C	will you eat
        sotelar	ဆိုးလား	question	S	C	is it bad
        tawlar	တော်လား	question	S	C	is it enough
        thilar	သိလား	question	S	C	do you know
        thwachinlar	သွားချင်လား	question	S	C	want to go
        thwalar	သွားလား	question	S	C	did you go
        thwalarr	သွားလား	question	S	C	are you going
        twelarr	တွေ့လား	question	S	C	did you see
        welchinlar	ဝယ်ချင်လား	question	S	C	want to buy
        yauklar	ရောက်လား	question	S	C	have you arrived
        chet	ချက်	verb	S	C	to cook
        chetpyote	ချက်ပြုတ်	verb	S	C	cook
        eik	အိပ်	verb	S	C	sleep
        grusitelote	ဂရုစိုက်လုပ်	verb	S	C	do with care
        hle	လှည့်	verb	S	C	turn
        hlethwa	လှည့်သွား	verb	S	C	turn and go
        hlwat	လွှတ်	verb	S	C	release
        hnyit	ညှစ်	verb	S	C	squeeze; hnit remains two
        hsin	ဆင်း	verb	S	C	go down
        hsinthwa	ဆင်းသွား	verb	S	C	went down
        hsote	ဆုတ်	verb	S	C	retreat
        htain	ထိုင်	verb	S	C	sit
        htar	ထား	verb	S	C	put keep
        htein	ထိန်း	verb	S	C	control
        hti	ထိ	verb	S	C	touch
        hto	ထိုး	verb	S	C	poke
        htote	ထုတ်	verb	S	C	take out
        htothwin	ထိုးသွင်း	verb	S	C	insert
        htwatthwa	ထွက်သွား	verb	S	C	go out
        kasar	ကစား	verb	S	C	play
        khanza	ခံစား	verb	S	C	feel
        khate	ခတ်	verb	S	C	hit
        khote	ခုတ်	verb	S	C	chop
        koon	ကုန်	verb	S	C	run out
        koonthwa	ကုန်သွား	verb	S	C	sold out
        kuunyi	ကူညီ	verb	S	C	assist
        kuunyipay	ကူညီပေး	verb	S	C	help out
        kyanpay	ကြံပေး	verb	S	C	suggest a plan
        kyaw	ကြော်	verb	S	C	fry
        kyi	ကြည့်	verb	S	C	look; gyi remains big
        lain	လည်	verb	S	C	go around
        laite	လိုက်	verb	S	C	follow along; lite omitted (English)
        loat	လိုအပ်	verb	S	C	need
        lotepay	လုပ်ပေး	verb	S	C	please do
        mhat	မှတ်	verb	S	C	note
        mhatmin	မှတ်မိ	verb	S	C	remember
        mwayt	မေ့	verb	S	C	forget; may omitted
        nale	နားလည်	verb	S	C	understand
        narkaung	နားထောင်	verb	S	C	listen
        ngo	ငို	verb	S	C	cry
        noe	နိုး	verb	S	C	wake
        pate	ပိတ်	verb	S	C	close
        pazo	ပို့	verb	S	C	send
        phann	ဖမ်း	verb	S	C	catch
        phat	ဖတ်	verb	S	C	read
        phonee	ဖုံး	verb	S	C	cover; phone remains ဖုန်း
        phwint	ဖွင့်	verb	S	C	open
        phwintpite	ဖွင့်ပိတ်	verb	S	C	open and close
        phyet	ဖျက်	verb	S	C	destroy
        phyuay	ပြုလုပ်	verb	S	C	perform
        pite	ပိတ်	verb	S	C	close; pyit remains happen
        pout	ပေါက်	verb	S	C	burst
        pya	ပြ	verb	S	C	show
        pyanlar	ပြန်လာ	verb	S	C	come back
        pyanthwa	ပြန်သွား	verb	S	C	go back
        pyauk	ပျောက်	verb	S	C	lost / disappear
        pyaukthwa	ပျောက်သွား	verb	S	C	has disappeared
        pyaung	ပြောင်း	verb	S	C	change
        pyaungthwa	ပြောင်းသွား	verb	S	C	changed away
        pyawlone	ပြောပြ	verb	S	C	tell explain
        pyet	ပျက်	verb	S	C	break
        pyetthwa	ပျက်သွား	verb	S	C	broke
        pyin	ပြင်	verb	S	C	fix prepare
        pyitt	ပစ်	verb	S	C	throw; pyit remains happen
        pyote	ပြုတ်	verb	S	C	boil
        sain	သိမ်း	verb	S	C	put away
        sann	စမ်း	verb	S	C	try
        saten	စတင်	verb	S	C	start
        sauk	ဆောက်	verb	S	C	build
        saung	စောင့်	verb	S	C	wait
        saykyaw	ဆေးကြော	verb	S	C	wash
        seikwintsa	စိတ်ဝင်စား	verb	S	C	be interested
        sha	ရှာ	verb	S	C	search
        shinpya	ရှင်းပြ	verb	S	C	explain
        shu	ရှူ	verb	S	C	breathe
        shway	ရွှေ့	verb	S	C	move
        sinsar	စဉ်းစား	verb	S	C	think
        sokesaung	စုဆောင်း	verb	S	C	save up
        tain	တည်	verb	S	C	build exist
        tainsauk	တည်ဆောက်	verb	S	C	construct
        tat	တတ်	verb	S	C	know how
        taung	တောင်း	verb	S	C	request
        taungyuu	တောင်းယူ	verb	S	C	ask and take
        tet	တက်	verb	S	C	go up
        tetthwa	တက်သွား	verb	S	C	went up
        thabomatuu	သဘောမတူ	verb	S	C	disagree
        thabotuu	သဘောတူ	verb	S	C	agree
        thatititalote	သတိထားလုပ်	verb	S	C	do carefully
        thauk	သောက်	verb	S	C	drink
        thwin	သွင်း	verb	S	C	put in
        twet	တွက်	verb	S	C	calculate
        wel	ဝယ်	verb	S	C	buy
        wele	ဝယ်	verb	S	V	e spelling of wel	wel
        welet	ဝယ်	verb	S	V	et spelling of wel	wel
        winlar	ဝင်လာ	verb	S	C	come in
        yat	ရပ်	verb	S	C	stop stand
        yauk	ရောက်	verb	S	C	arrive
        yaung	ရောင်း	verb	S	C	sell
        yaye	ရေး	verb	S	C	write; yay remains water
        yel	ရယ်	verb	S	C	laugh
        yonekyi	ယုံကြည်	verb	S	C	believe; yone remains office
        yuu	ယူ	verb	S	C	take
        yuuthwa	ယူသွား	verb	S	C	take away
        ywe	ရွေး	verb	S	C	choose
        yweche	ရွေးချယ်	verb	S	C	select
        """
    )
}
