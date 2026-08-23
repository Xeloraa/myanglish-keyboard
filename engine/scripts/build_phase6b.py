# Project-authored Phase 6B lexicon. Writes TSV; generate_phase6.py emits Kotlin.
from __future__ import annotations

from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent

# Correct sequences that IME input previously corrupted.
HTAMIN = "\u1011\u1019\u102d\u1014\u103a\u1038"
SEH = "\u1006\u1031\u101c\u103a"
PAR = "\u1015\u102b"
TAL = "\u1010\u1031\u101c\u103a"
MAL = "\u1019\u1032"
YIN = "\u101b\u1004\u103a"  # ရင် if; matches existing yin token (ရ + င်)
LOE = "\u101c\u102d\u102f\u1037"  # လို့
KHAY = "\u1001\u1032\u1037"  # ခဲ့
NAY = "\u1014\u1031"
SAR = "\u1005\u102c\u1038"
THWA = "\u101e\u103d\u102c\u1038"
LOTE = "\u101c\u102f\u1015\u103a"
PYAW = "\u1015\u103c\u1031\u102c"
PHAT = "\u1016\u1010\u103a"
EIK = "\u1021\u102d\u1015\u103a"
WEL = "\u101d\u1031\u101c\u103a"
PAY = "\u1015\u1031\u1038"
TWAY = "\u1010\u103d\u1031\u1037"
YAUK = "\u101b\u1031\u102c\u1000\u103a"
HOTE = "\u101f\u102f\u1010\u103a"
KYI = "\u1000\u103c\u100a\u1037"  # ကြည့်
MA = "\u1019"

ROWS: list[tuple] = []
REJECTED: list[str] = []
KNOWN: set[str] = set()


def _load_known() -> None:
    for name in ("lexicon_phase6.tsv", "lexicon_phase6_more.tsv", "lexicon_phase6_extra.tsv"):
        path = SCRIPTS / name
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8").splitlines():
            if not raw or raw.startswith("#") or "\t" not in raw:
                continue
            KNOWN.add(raw.split("\t", 1)[0].lower())
    # Phase 3 / 5B tokens that generate_phase6.py also skips.
    KNOWN.update({
        "mingalar", "nay", "kaung", "lar", "par", "kyay", "zu", "myan", "mar",
        "myanmar", "sar", "thwa", "pyaw", "nga", "khin", "byar", "khinbyar", "shin",
        "tal", "kyae", "chey", "bar", "mingala", "thwar", "lae", "tl", "hote",
        "hoteke", "mahote", "mashi", "thu", "doh", "thudoh", "ngadoh", "min", "lu",
        "kale", "aphay", "amay", "meinma", "behmar", "behlo", "belauk", "bale",
        "lote", "thi", "tway", "nain", "pyay", "win", "htwat", "chin", "pay",
        "khaw", "pyit", "aung", "sote", "gyi", "hla", "aye", "taw", "ein", "karr",
        "phone", "yay", "zay", "alote", "pwe", "saroke", "pan", "kyaung", "hsay",
        "myo", "htamin", "athar", "laphet", "noh", "athi", "kyat", "tharr",
        "yangon", "mandalay", "bamar", "ashae", "auk", "nauk", "athet", "htae",
        "lan", "pyi", "akhu", "nayi", "minit", "manay", "ka", "manayka", "manek",
        "manekphyat", "pyan", "tit", "hnit", "thone", "lay", "ngarr", "chauk",
        "kuhnit", "shite", "koe", "naw", "mal", "pi", "ke", "sarr", "ngar", "minn",
        "tamin", "kar", "atharr", "aku", "balo", "ballae", "kyoung",
    })


def add(pattern: str, myanmar: str, category: str, note: str, standalone: str = "S", kind: str = "C", canon: str = ""):
    key = pattern.lower()
    if key in KNOWN:
        REJECTED.append(f"duplicate-skip {key}")
        return
    KNOWN.add(key)
    ROWS.append((pattern, myanmar, category, standalone, kind, note, canon))


# IME on this machine often stores တယ် as တည် and မယ် as မည်.
_BAD_TAL = "\u1010\u101a\u103a"
_GOOD_TAL = TAL
_BAD_MAL = "\u1019\u101a\u103a"
_GOOD_MAL = MAL


def repair_myanmar(text: str) -> str:
    return text.replace(_BAD_TAL, _GOOD_TAL).replace(_BAD_MAL, _GOOD_MAL)


def dump(name: str, rows: list[tuple]) -> None:
    lines = ["# Project-authored Phase 6B development rows. Not an imported dictionary."]
    for pattern, myanmar, category, standalone, kind, note, canon in rows:
        cols = [pattern, myanmar, category, standalone, kind, note]
        if kind == "V":
            cols.append(canon)
        lines.append("\t".join(cols))
    (SCRIPTS / name).write_text("\n".join(lines) + "\n", encoding="utf-8")


def colors_animals_plants_body_clothing() -> None:
    add("ahni", "အနီ", "color", "red")
    add("ahwah", "အဝါ", "color", "yellow")
    add("ahsein", "အစိမ်း", "color", "green")
    add("ahpyu", "အဖြူ", "color", "white")
    add("ahnet", "အနက်", "color", "black")
    add("ahpya", "အပြာ", "color", "blue")
    add("ahleimaw", "အလိမ္မော်", "color", "orange color")
    add("ahniyaung", "အနီရောင်", "color", "red color")
    add("ahwahyaung", "အဝါရောင်", "color", "yellow color")
    add("ahseinyaung", "အစိမ်းရောင်", "color", "green color")
    add("ahpyuyaung", "အဖြူရောင်", "color", "white color")
    add("ahnetyaung", "အနက်ရောင်", "color", "black color")
    add("ahpyayaung", "အပြာရောင်", "color", "blue color")
    add("shweyaung", "ရွှေရောင်", "color", "gold color")
    add("ngweyaung", "ငွေရောင်", "color", "silver color")
    add("miikhoy", "မီးခိုး", "color", "gray")
    add("miikhoyyaung", "မီးခိုးရောင်", "color", "gray color")
    add("khayanyaung", "ခရမ်းရောင်", "color", "purple")
    add("ahnee", "အနီ", "color", "ae of ahni", kind="V", canon="ahni")
    add("ahpyuu", "အဖြူ", "color", "doubled u of ahpyu", kind="V", canon="ahpyu")

    add("kyaah", "ကျား", "animal", "tiger")
    add("sone", "ဆင်", "animal", "elephant; son omitted (English)")
    add("myauk", "မျောက်", "animal", "monkey")
    add("youn", "ယုန်", "animal", "rabbit")
    add("weatwun", "ဝက်ဝံ", "animal", "bear")
    add("thaminn", "သမင်", "animal", "deer; htamin remains rice")
    add("kyaahlay", "ကျားလေး", "animal", "tiger cub")
    add("sonelay", "ဆင်လေး", "animal", "young elephant")
    add("myauklay", "မျောက်လေး", "animal", "young monkey")
    add("younlay", "ယုန်လေး", "animal", "young rabbit")
    add("hngetgyi", "ငှက်ကြီး", "animal", "big bird")
    add("hngetmee", "ငှက်မ", "animal", "hen bird")
    add("kyatmee", "ကြက်မ", "animal", "hen")
    add("kyathtii", "ကြက်ထီး", "animal", "rooster")
    add("nwarmee", "နွားမ", "animal", "cow")
    add("nwarhtii", "နွားထီး", "animal", "bull")
    add("weathtii", "ဝက်ထီး", "animal", "boar")
    add("ngarrgyi", "ငါးကြီး", "animal", "big fish")
    add("ngarrlay", "ငါးလေး", "animal", "little fish")
    add("pazungyi", "ပုစွန်ကြီး", "animal", "big shrimp")
    add("mwayegyi", "မြွေကြီး", "animal", "big snake")
    add("sikelay", "ဆိတ်လေး", "animal", "kid goat")
    add("khwegyi", "ခွေးကြီး", "animal", "big dog")
    add("kyonggyi", "ကြောင်ကြီး", "animal", "big cat")
    add("pinlelngarr", "ပင်လယ်ငါး", "animal", "sea fish")
    add("kyaahh", "ကျား", "animal", "doubled h of kyaah", kind="V", canon="kyaah")
    add("sonee", "ဆင်", "animal", "doubled e of sone", kind="V", canon="sone")

    add("ahpin", "အပင်", "plant", "plant")
    add("panpin", "ပန်းပင်", "plant", "flower plant")
    add("myak", "မြက်", "plant", "grass")
    add("myakpin", "မြက်ပင်", "plant", "grass plant")
    add("ohnpin", "အုန်းပင်", "plant", "coconut tree")
    add("thayetpin", "သရက်ပင်", "plant", "mango tree")
    add("hngetpyawpin", "ငှက်ပျောပင်", "plant", "banana plant")
    add("wah", "ဝါး", "plant", "bamboo")
    add("wahpin", "ဝါးပင်", "plant", "bamboo plant")
    add("thitywat", "သစ်ရွက်", "plant", "leaf")
    add("panyi", "ပန်းကြီး", "plant", "big flower")
    add("thitgyi", "သစ်ကြီး", "plant", "big tree")
    add("ahpinlay", "အပင်လေး", "plant", "little plant")
    add("panpinlay", "ပန်းပင်လေး", "plant", "little flower plant")

    add("letnyo", "လက်ညှိုး", "body", "index finger")
    add("chyetaung", "ခြေထောက်", "body", "leg")
    add("leikpine", "လည်ပင်း", "body", "neck")
    add("sonpin", "ဆံပင်", "body", "hair")
    add("aayay", "အရေ", "body", "skin")
    add("ayoe", "အရိုး", "body", "bone")
    add("hnalone", "နှလုံး", "body", "heart")
    add("aathwe", "အသည်း", "body", "liver")
    add("kyaukkap", "ကျောက်ကပ်", "body", "kidney")
    add("myetkhone", "မျက်ခုံး", "body", "eyebrow")
    add("myetlone", "မျက်လုံး", "body", "eyeball")
    add("pah", "ပါး", "body", "cheek")
    add("kharr", "ခါး", "body", "waist; khana omitted (ambiguous)")
    add("chyepate", "ခြေဖဝါး", "body", "sole")
    add("lettkhone", "လက်ကောက်", "body", "wrist")
    add("khounggyi", "ခေါင်းကြီး", "body", "big head")
    add("lettgyi", "လက်ကြီး", "body", "big hand")
    add("chyegyi", "ခြေကြီး", "body", "big foot")
    add("sonpingyi", "ဆံပင်ကြီး", "body", "long hair")
    add("sonpinshay", "ဆံပင်ရှည်", "body", "long hair alt")
    add("sonpintoh", "ဆံပင်တို", "body", "short hair")

    add("wutson", "ဝတ်စုံ", "clothing", "outfit; standalone wut omitted (English slang)")
    add("baungbee", "ဘောင်းဘီ", "clothing", "pants")
    add("tishut", "တီရှပ်", "clothing", "t-shirt loanword")
    add("jakin", "ဂျာကင်", "clothing", "jacket loanword")
    add("puwah", "ပုဝါ", "clothing", "shawl")
    add("moeka", "မိုးကာ", "clothing", "raincoat")
    add("ainkjigyi", "အင်္ကျီကြီး", "clothing", "big shirt")
    add("longyigyi", "လုံချည်ကြီး", "clothing", "big longyi")
    add("phanatgyi", "ဖိနပ်ကြီး", "clothing", "big shoe")
    add("phanatlay", "ဖိနပ်လေး", "clothing", "small shoe")
    add("uhotelay", "ဦးထုပ်လေး", "clothing", "small hat")
    add("baungbeegyi", "ဘောင်းဘီကြီး", "clothing", "big pants")
    add("wutsonkaung", "ဝတ်စုံကောင်း", "clothing", "nice outfit")
    add("tishutt", "တီရှပ်", "clothing", "doubled t of tishut", kind="V", canon="tishut")
    add("jakinn", "ဂျာကင်", "clothing", "doubled n of jakin", kind="V", canon="jakin")


def jobs_finance_social_games() -> None:
    add("dokta", "ဒေါက်တာ", "job", "doctor loanword; doctor English omitted")
    add("injinia", "အင်ဂျင်နီယာ", "job", "engineer loanword")
    add("shaing", "ရှေ့နေ", "job", "lawyer")
    add("yee", "ရဲ", "job", "police; ray omitted (English)")
    add("yeegyi", "ရဲကြီး", "job", "police officer senior")
    add("sittha", "စစ်သား", "job", "soldier")
    add("laythama", "လယ်သမား", "job", "farmer")
    add("sarpho", "စားဖို", "job", "kitchen")
    add("darainba", "ဒရိုင်ဘာ", "job", "driver loanword; driver English omitted")
    add("thatin", "သတင်း", "job", "news")
    add("thatinhtauk", "သတင်းထောက်", "job", "reporter")
    add("zaythi", "ဈေးသည်", "job", "market seller")
    add("montthi", "မုန့်သည်", "job", "snack seller")
    add("karrthama", "ကားသမား", "job", "car driver informal")
    add("layyinhmu", "လေယာဉ်မှူး", "job", "pilot")
    add("thinbawtha", "သင်္ဘောသား", "job", "sailor")
    add("koonthi", "ကုန်သည်", "job", "merchant")
    add("saayayesayar", "စာရေးဆရာ", "job", "writer")
    add("gitathama", "ဂီတသမား", "job", "musician")
    add("kasarthama", "ကစားသမား", "job", "athlete")
    add("alotethama", "အလုပ်သမား", "job", "worker")
    add("yonehmu", "ရုံးမှူး", "job", "office head")
    add("hsaythi", "ဆေးသည်", "job", "medicine seller")
    add("yeelay", "ရဲလေး", "job", "junior police")
    add("sitthalay", "စစ်သားလေး", "job", "young soldier")
    add("doktaa", "ဒေါက်တာ", "job", "doubled a of dokta", kind="V", canon="dokta")

    add("bhan", "ဘဏ်", "finance", "bank; bank English omitted")
    add("bhanhtae", "ဘဏ်ထဲ", "finance", "in the bank")
    add("bhanwin", "ဘဏ်ဝင်", "finance", "enter the bank")
    add("bhanhtwat", "ဘဏ်ထွက်", "finance", "leave the bank")
    add("ngwetin", "ငွေသွင်း", "finance", "deposit")
    add("ngwehtote", "ငွေထုတ်", "finance", "withdraw")
    add("ngwechi", "ငွေချေး", "finance", "lend money")
    add("ngweseik", "ငွေစု", "finance", "save money")
    add("pamana", "ပမာဏ", "finance", "amount")
    add("ashone", "အရှုံး", "finance", "loss")
    add("amyatt", "အမြတ်", "finance", "profit")
    add("kywe", "ချေး", "finance", "lend")
    add("kywengwe", "ချေးငွေ", "finance", "loan")
    add("ngwetuu", "ငွေတောင်း", "finance", "ask for money")
    add("bhanlay", "ဘဏ်လေး", "finance", "small bank")
    add("bhangyi", "ဘဏ်ကြီး", "finance", "big bank")
    add("bhann", "ဘဏ်", "finance", "doubled n of bhan", kind="V", canon="bhan")

    add("vaiba", "ဗိုက်ဘာ", "social", "Viber loanword")
    add("teligram", "တယ်လီဂရမ်", "social", "Telegram loanword")
    add("mesinja", "မက်ဆင်ဂျာ", "social", "Messenger loanword")
    add("sapyaw", "စာပြော", "social", "chat by text")
    add("sapazo", "စာပို့", "social", "send a text")
    add("sakyay", "စာကြည့်", "social", "read a text")
    add("oupswe", "အုပ်စု", "social", "group; group English omitted")
    add("grup", "အုပ်စု", "social", "chat spelling of oupswe", kind="V", canon="oupswe")
    add("shea", "ရှယ်", "social", "share loanword")
    add("laik", "လိုက်ခ်", "social", "like loanword; like English omitted")
    add("kawman", "ကော်မန့်", "social", "comment loanword")
    add("folo", "ဖော်လို", "social", "follow loanword")
    add("blawk", "ဘလော့", "social", "block loanword; blot omitted")
    add("athonepyu", "အသုံးပြု", "social", "to use")
    add("athonepyuthu", "အသုံးပြုသူ", "social", "user")
    add("oupswegyi", "အုပ်စုကြီး", "social", "big group")
    add("sapyawnaw", "စာပြောနော်", "social", "text okay")
    add("vaibaa", "ဗိုက်ဘာ", "social", "doubled a of vaiba", kind="V", canon="vaiba")

    add("geim", "ဂိမ်း", "game", "game; game English omitted")
    add("geimkasar", "ဂိမ်းကစား", "game", "play a game")
    add("fonegeim", "ဖုန်းဂိမ်း", "game", "phone game")
    add("computergeim", "ကွန်ပျူတာဂိမ်း", "game", "computer game")
    add("geimgyi", "ဂိမ်းကြီး", "game", "big game")
    add("geimkaung", "ဂိမ်းကောင်း", "game", "good game")
    add("geimsote", "ဂိမ်းဆိုး", "game", "bad game")
    add("geime", "ဂိမ်း", "game", "final e of geim", kind="V", canon="geim")

    add("baullone", "ဘောလုံး", "sport", "football")
    add("baullonekasar", "ဘောလုံးကစား", "sport", "play football")
    add("tinnis", "တင်းနစ်", "sport", "tennis; tennis English omitted")
    add("gauk", "ဂေါက်", "sport", "golf")
    add("yaykuu", "ရေကူး", "sport", "swim")
    add("letwhay", "လက်ဝှေ့", "sport", "boxing")
    add("chinlone", "ခြင်းလုံး", "sport", "chinlone")
    add("setbeesii", "စက်ဘီးစီး", "sport", "ride a bicycle")
    add("kyattaung", "ကြက်တောင်", "sport", "badminton")
    add("kyattaungkasar", "ကြက်တောင်ကစား", "sport", "play badminton")
    add("baullonegyi", "ဘောလုံးကြီး", "sport", "big football")
    add("yaykuukaung", "ရေကူးကောင်း", "sport", "good at swimming")
    add("baullonee", "ဘောလုံး", "sport", "doubled e of baullone", kind="V", canon="baullone")

    add("gita", "ဂီတ", "music", "music")
    add("thachinn", "သီချင်း", "music", "song")
    add("thachinnso", "သီချင်းဆို", "music", "sing a song")
    add("soh", "ဆို", "music", "sing")
    add("bong", "ဗုံ", "music", "drum; bone omitted (English)")
    add("hsaing", "ဆိုင်း", "music", "hsaing")
    add("hsaingwaing", "ဆိုင်းဝိုင်း", "music", "hsaing waing")
    add("yediya", "ရေဒီယို", "music", "radio; radio English omitted")
    add("sapika", "စပီကာ", "music", "speaker loanword")
    add("narkyat", "နားကြပ်", "music", "headphones")
    add("thachinnkaung", "သီချင်းကောင်း", "music", "good song")
    add("thachinnsote", "သီချင်းဆိုး", "music", "bad song")
    add("gitakaung", "ဂီတကောင်း", "music", "good music")
    add("thachin", "သီချင်း", "music", "dropped n of thachinn", kind="V", canon="thachinn")
    add("yokehsin", "ရုပ်ရှင်", "hobby", "movie")
    add("yokehsinkyi", "ရုပ်ရှင်ကြည့်", "hobby", "watch a movie")
    add("yokehsinyone", "ရုပ်ရှင်ရုံ", "hobby", "cinema")
    add("tivi", "တီဗီ", "hobby", "TV loanword")
    add("tivikyi", "တီဗီကြည့်", "hobby", "watch TV")
    add("pankyi", "ပန်းချီ", "hobby", "painting")
    add("datponerite", "ဓာတ်ပုံရိုက်", "hobby", "take a photo")
    add("seikkyite", "စိတ်ကြိုက်", "hobby", "favorite")
    add("ahlatchite", "အားလပ်ချိန်", "hobby", "free time")
    add("ahlatt", "အားလပ်", "hobby", "free idle")
    add("tivii", "တီဗီ", "hobby", "doubled i of tivi", kind="V", canon="tivi")
    add("yokehsinn", "ရုပ်ရှင်", "hobby", "doubled n of yokehsin", kind="V", canon="yokehsin")

    add("thingyan", "သင်္ကြန်", "culture", "Thingyan")
    add("thadingyut", "သီတင်းကျွတ်", "culture", "Thadingyut")
    add("waso", "ဝါဆို", "culture", "Waso")
    add("tazaungdaing", "တန်ဆောင်တိုင်", "culture", "Tazaungdaing")
    add("thanatkhah", "သနပ်ခါး", "culture", "thanaka")
    add("inle", "အင်းလေး", "culture", "Inle")
    add("ngapali", "ငပလီ", "culture", "Ngapali")
    add("chaungtha", "ချောင်းသာ", "culture", "Chaung Tha")
    add("pyinmana", "ပျဉ်းမနား", "culture", "Pyinmana")
    add("pyinoolwin", "ပြင်ဦးလွင်", "culture", "Pyin Oo Lwin")
    add("taungngu", "တောင်ငူ", "culture", "Taungoo")
    add("kalaw", "ကလော", "culture", "Kalaw")
    add("htaway", "ထားဝယ်", "culture", "Dawei")
    add("kawthaung", "ကော့သောင်း", "culture", "Kawthaung")
    add("myitkyina", "မြစ်ကြီးနား", "culture", "Myitkyina")
    add("hpaan", "ဘားအံ", "culture", "Hpa-an")
    add("loikaw", "လွိုင်ကော်", "culture", "Loikaw")
    add("kengtung", "ကျိုင်းတုံ", "culture", "Kengtung")
    add("monywa", "မုံရွာ", "culture", "Monywa")
    add("meiktila", "မိတ္ထီလာ", "culture", "Meiktila")
    add("pakokku", "ပခုက္ကူ", "culture", "Pakokku")
    add("shwebo", "ရွှေဘို", "culture", "Shwebo")
    add("thatone", "သထုံ", "culture", "Thaton")
    add("shwedagon", "ရွှေတိဂုံ", "culture", "Shwedagon")
    add("mahamuni", "မဟာမုနိ", "culture", "Mahamuni")
    add("thingyann", "သင်္ကြန်", "culture", "doubled n of thingyan", kind="V", canon="thingyan")
    add("inlee", "အင်းလေး", "culture", "doubled e of inle", kind="V", canon="inle")


def countries_food_adverb_religion_emergency() -> None:
    add("gyapan", "ဂျပန်", "country", "Japan; japan English omitted")
    add("tayoke", "တရုတ်", "country", "China; china English omitted")
    add("eindiya", "အိန္ဒိယ", "country", "India")
    add("htaing", "ထိုင်း", "country", "Thailand; thai omitted")
    add("koreya", "ကိုရီးယား", "country", "Korea")
    add("viyetnam", "ဗီယက်နမ်", "country", "Vietnam; vietnam English omitted")
    add("laao", "လာအို", "country", "Laos")
    add("kambodia", "ကမ္ဘောဒီးယား", "country", "Cambodia")
    add("sinkapu", "စင်္ကာပူ", "country", "Singapore; singapore English omitted")
    add("malaysha", "မလေးရှား", "country", "Malaysia")
    add("ingalan", "အင်္ဂလန်", "country", "England")
    add("amerika", "အမေရိက", "country", "America")
    add("pyinthit", "ပြင်သစ်", "country", "France")
    add("jarmani", "ဂျာမနီ", "country", "Germany")
    add("rusha", "ရုရှား", "country", "Russia")
    add("ostrelia", "ဩစတြေးလျ", "country", "Australia")
    add("kanada", "ကနေဒါ", "country", "Canada; canada omitted")
    add("bingaladesh", "ဘင်္ဂလားဒေ့ရှ်", "country", "Bangladesh")
    add("thirilanka", "သီရိလင်္ကာ", "country", "Sri Lanka")
    add("nipau", "နီပေါ", "country", "Nepal")
    add("butan", "ဘူတန်", "country", "Bhutan")
    add("indonesha", "အင်ဒိုနီးရှား", "country", "Indonesia")
    add("hpilain", "ဖိလစ်ပိုင်", "country", "Philippines")
    add("gyapann", "ဂျပန်", "country", "doubled n of gyapan", kind="V", canon="gyapan")
    add("tayokee", "တရုတ်", "country", "ee of tayoke", kind="V", canon="tayoke")
    add("sinkapuu", "စင်္ကာပူ", "country", "doubled u of sinkapu", kind="V", canon="sinkapu")

    add("durin", "ဒူးရင်း", "fruit", "durian")
    add("nanat", "နာနတ်", "fruit", "pineapple")
    add("thanpara", "သံပရာ", "fruit", "lime")
    add("leimawthi", "လိမ္မော်သီး", "fruit", "orange fruit")
    add("thakhwamway", "သခွားမွှေး", "fruit", "watermelon")
    add("sapit", "စပျစ်", "fruit", "grape")
    add("satawberi", "စတော်ဘယ်ရီ", "fruit", "strawberry loanword")
    add("thinbawthi", "သင်္ဘောသီး", "fruit", "papaya")
    add("kyweko", "ကျွဲကော", "fruit", "guava")
    add("thayetthi", "သရက်သီး", "fruit", "mango fruit")
    add("hngetpyawthi", "ငှက်ပျောသီး", "fruit", "banana fruit")
    add("athigyi", "အသီးကြီး", "fruit", "big fruit")
    add("athilay", "အသီးလေး", "fruit", "little fruit")
    add("thayetgyi", "သရက်ကြီး", "fruit", "big mango")
    add("nanatt", "နာနတ်", "fruit", "doubled t of nanat", kind="V", canon="nanat")
    add("durinn", "ဒူးရင်း", "fruit", "doubled n of durin", kind="V", canon="durin")

    add("gawhpi", "ဂေါ်ဖီ", "vegetable", "cabbage")
    add("gawhpihtope", "ဂေါ်ဖီထုပ်", "vegetable", "headed cabbage")
    add("khayanchin", "ခရမ်းချဉ်", "vegetable", "tomato; tomato English omitted")
    add("ngaroke", "ငရုတ်", "vegetable", "chili")
    add("ngarokesi", "ငရုတ်သီး", "vegetable", "chili fruit")
    add("kyatthunni", "ကြက်သွန်နီ", "vegetable", "red onion")
    add("kyatthunsein", "ကြက်သွန်စိမ်း", "vegetable", "green onion")
    add("hinthi", "ဟင်းသီး", "vegetable", "vegetable fruit")
    add("hinywat", "ဟင်းရွက်", "vegetable", "leafy greens")
    add("ywat", "ရွက်", "vegetable", "leaf")
    add("monlau", "မုန်လာဥ", "vegetable", "radish")
    add("pegyi", "ပဲကြီး", "vegetable", "big beans")
    add("ahluuhin", "အာလူးဟင်း", "vegetable", "potato curry")
    add("khayanhin", "ခရမ်းဟင်း", "vegetable", "eggplant curry")
    add("gawhpii", "ဂေါ်ဖီ", "vegetable", "doubled i of gawhpi", kind="V", canon="gawhpi")

    add("ahmyan", "အမြန်", "adverb", "quickly")
    add("ahhnay", "အနှေး", "adverb", "slowly")
    add("ahnit", "အနီး", "adverb", "nearby")
    add("ahway", "အဝေး", "adverb", "afar")
    add("ahtoh", "အတို", "adverb", "briefly")
    add("ahshay", "အရှည်", "adverb", "lengthily")
    add("ahgyi", "အကြီး", "adverb", "largely")
    add("ahthay", "အသေး", "adverb", "in a small way")
    add("tawtaw", "တော်တော်", "adverb", "fairly")
    add("titkhuching", "တစ်ခုချင်း", "adverb", "one by one")
    add("ahkone", "အကုန်", "adverb", "all")
    add("lonewa", "လုံးဝ", "adverb", "completely")
    add("akhupell", "အခုပဲ", "adverb", "just now")
    add("hnayhnay", "နှေးနှေး", "adverb", "slowly redup")
    add("myarmyar", "များများ", "adverb", "a lot")
    add("nashaenashae", "နည်းနည်း", "adverb", "a little")
    add("ahkonee", "အကုန်", "adverb", "doubled e of ahkone", kind="V", canon="ahkone")

    add("phongyi", "ဘုန်းကြီး", "religion", "monk")
    add("thila", "သီလ", "religion", "sila")
    add("taya", "တရား", "religion", "dhamma / law")
    add("kuthol", "ကုသိုလ်", "religion", "merit")
    add("shikho", "ရှိခိုး", "religion", "pay respect")
    add("ahlu", "အလှူ", "religion", "donation")
    add("sadhu", "သာဓု", "religion", "sadhu")
    add("tayapwe", "တရားပွဲ", "religion", "sermon event")
    add("phongyikyaung", "ဘုန်းကြီးကျောင်း", "religion", "monastery")
    add("thilashin", "သီလရှင်", "religion", "nun")
    add("koyin", "ကိုရင်", "religion", "novice monk; ko omitted as free token")
    add("bawa", "ဘဝ", "religion", "life existence")
    add("kamm", "ကံ", "religion", "karma; kan remains lake")
    add("kammkaung", "ကံကောင်း", "religion", "lucky")
    add("kammsote", "ကံဆိုး", "religion", "unlucky")
    add("neikban", "နိဗ္ဗာန်", "religion", "nibbana")
    add("tankho", "တန်ခိုး", "religion", "power glory")
    add("phongyee", "ဘုန်းကြီး", "religion", "ee of phongyi", kind="V", canon="phongyi")
    add("ahlue", "အလှူ", "religion", "e of ahlu; ahluh remains potato", kind="V", canon="ahlu")

    add("ayaypau", "အရေးပေါ်", "emergency", "emergency")
    add("antaray", "အန္တရာယ်", "emergency", "danger")
    add("chetchin", "ချက်ချင်း", "emergency", "immediately")
    add("miilaung", "မီးလောင်", "emergency", "on fire")
    add("miithat", "မီးသတ်", "emergency", "firefighting")
    add("miithatkarr", "မီးသတ်ကား", "emergency", "fire truck")
    add("matwtasa", "မတော်တဆ", "emergency", "accident")
    add("yayluh", "ရေလွှမ်း", "emergency", "flood")
    add("aww", "အော်", "emergency", "shout")
    add("awwkhaw", "အော်ခေါ်", "emergency", "call out")
    add("yeekhaw", "ရဲခေါ်", "emergency", "call the police")
    add("hsayyonekhaw", "ဆေးရုံခေါ်", "emergency", "call the hospital")
    add("ayaypaukhaw", "အရေးပေါ်ခေါ်", "emergency", "emergency call")
    add("ayaypauu", "အရေးပေါ်", "emergency", "doubled u of ayaypau", kind="V", canon="ayaypau")


def talk_phrases_more_life() -> None:
    add("khay", KHAY, "particle", "past ခဲ့; incomplete alone", standalone="N")
    add("loe", LOE, "particle", "because/so လို့; incomplete alone", standalone="N")

    add("saryin", SAR + YIN, "phrase", "if eat")
    add("thwayin", THWA + YIN, "phrase", "if go")
    add("loteyin", LOTE + YIN, "phrase", "if do")
    add("pyawyin", PYAW + YIN, "phrase", "if say")
    add("phatyin", PHAT + YIN, "phrase", "if read")
    add("eikyin", EIK + YIN, "phrase", "if sleep")
    add("welyin", WEL + YIN, "phrase", "if buy")
    add("payyin", PAY + YIN, "phrase", "if give")
    add("twayyin", TWAY + YIN, "phrase", "if meet")
    add("yaukyin", YAUK + YIN, "phrase", "if arrive")
    add("laparyin", "လာ" + YIN, "phrase", "if come")
    add("hoteyin", HOTE + YIN, "phrase", "if yes")
    add("mahoteyin", MA + HOTE + YIN, "phrase", "if not")
    add("mashiyin", "မရှိ" + YIN, "phrase", "if not have")
    add("masaryin", MA + SAR + YIN, "phrase", "if not eat")
    add("mathwayin", MA + THWA + YIN, "phrase", "if not go")
    add("maloteyin", MA + LOTE + YIN, "phrase", "if not do")
    add("sarloe", SAR + LOE, "phrase", "because eat")
    add("thwaloe", THWA + LOE, "phrase", "because go")
    add("loteloe", LOTE + LOE, "phrase", "because do")
    add("pyawloe", PYAW + LOE, "phrase", "because say")
    add("sarloeyatal", SAR + LOE + "ရ" + TAL, "phrase", "can eat")
    add("thwaloeyatal", THWA + LOE + "ရ" + TAL, "phrase", "can go")
    add("loteloeyatal", LOTE + LOE + "ရ" + TAL, "phrase", "can do")
    add("sarkhay", SAR + KHAY, "phrase", "ate")
    add("thwakhay", THWA + KHAY, "phrase", "went")
    add("lotekhay", LOTE + KHAY, "phrase", "did")
    add("pyawkhay", PYAW + KHAY, "phrase", "said")
    add("sarnaytal", SAR + NAY + TAL, "phrase", "is eating")
    add("thwanaytal", THWA + NAY + TAL, "phrase", "is going")
    add("lotenaytal", LOTE + NAY + TAL, "phrase", "is doing")
    add("pyawnaytal", PYAW + NAY + TAL, "phrase", "is speaking")
    add("eiknaytal", EIK + NAY + TAL, "phrase", "is sleeping")
    add("phatnaytal", PHAT + NAY + TAL, "phrase", "is reading")
    add("kyinaytal", KYI + NAY + TAL, "phrase", "is watching")
    add("welnaytal", WEL + NAY + TAL, "phrase", "is buying")
    add("sarsaya", "စားစရာ", "phrase", "something to eat")
    add("thauksaya", "သောက်စရာ", "phrase", "something to drink")
    add("wutsaya", "ဝတ်စရာ", "phrase", "something to wear")
    add("htainsaya", "ထိုင်စရာ", "phrase", "somewhere to sit")
    add("eiksaya", "အိပ်စရာ", "phrase", "somewhere to sleep")
    add("chitsaya", "ချစ်စရာ", "phrase", "lovable cute")
    add("biteksar", "ဗိုက်ဆာ", "health", "hungry")
    add("yaysar", "ရေဆာ", "health", "thirsty")
    add("pinpan", "ပင်ပန်း", "health", "tired")
    add("pinpantal", "ပင်ပန်းတယ်", "phrase", "I am tired")
    add("mawtal", "မောတယ်", "phrase", "I am exhausted")
    add("wutal", "ဝတယ်", "phrase", "is plump")
    add("peinatal", "ပိန်တယ်", "phrase", "is thin")
    add("thektha", "သက်သာ", "health", "relieved")
    add("nunyan", "နူးညံ့", "adjective", "soft gentle")
    add("thantshin", "သန့်ရှင်း", "adjective", "clean")
    add("titcho", "တစ်ချို့", "number", "some")
    add("ahmyarahpya", "အများအပြား", "number", "many various")
    add("naukpine", "နောက်ပိုင်း", "place", "later part")
    add("ashaepine", "အရှေ့ပိုင်း", "place", "front part")
    add("shway", "ရွှေ့", "verb", "move")
    add("hle", "လှည့်", "verb", "turn")
    add("hlethwa", "လှည့်သွား", "verb", "turn and go")
    add("tet", "တက်", "verb", "go up")
    add("hsin", "ဆင်း", "verb", "go down")
    add("tetthwa", "တက်သွား", "verb", "went up")
    add("hsinthwa", "ဆင်းသွား", "verb", "went down")
    add("pyitt", "ပစ်", "verb", "throw; pyit remains happen")
    add("phann", "ဖမ်း", "verb", "catch")
    add("hlwat", "လွှတ်", "verb", "release")
    add("phonee", "ဖုံး", "verb", "cover; phone remains ဖုန်း")
    add("thwin", "သွင်း", "verb", "put in")
    add("htote", "ထုတ်", "verb", "take out")
    add("htothwin", "ထိုးသွင်း", "verb", "insert")
    add("thantshinyay", "သန့်ရှင်းရေး", "noun", "cleaning")
    add("sarsayagyi", "စားစရာကြီး", "food", "a big meal item")
    add("yaykwe", "ရေခွက်", "noun", "water cup")
    add("yayoh", "ရေအိုး", "noun", "water pot")
    add("wutpar", "ဝတ်ပါ", "phrase", "please wear")
    add("tetpar", "တက်ပါ", "phrase", "please go up")
    add("hsinpar", "ဆင်းပါ", "phrase", "please go down")
    add("shwaypar", "ရွှေ့ပါ", "phrase", "please move")
    add("hlepar", "လှည့်ပါ", "phrase", "please turn")
    add("phannpar", "ဖမ်းပါ", "phrase", "please catch")
    add("htotepar", "ထုတ်ပါ", "phrase", "please take out")
    add("thwinpar", "သွင်းပါ", "phrase", "please put in")
    add("geimchin", "ဂိမ်းချင်", "phrase", "want to game")
    add("yaykuuchin", "ရေကူးချင်", "phrase", "want to swim")
    add("thachinnsochin", "သီချင်းဆိုချင်", "phrase", "want to sing")
    add("yokehsinchin", "ရုပ်ရှင်ချင်", "phrase", "want a movie")
    add("tivikyichin", "တီဗီကြည့်ချင်", "phrase", "want to watch TV")
    add("baullonechin", "ဘောလုံးချင်", "phrase", "want football")
    add("thingyanchin", "သင်္ကြန်ချင်", "phrase", "want Thingyan")
    add("ahluchin", "အလှူချင်", "phrase", "want to donate")
    add("shikhopar", "ရှိခိုးပါ", "phrase", "please pay respect")
    add("ahlupar", "အလှူပါ", "phrase", "here is a donation")
    add("kammkaungtal", "ကံကောင်းတယ်", "phrase", "that is lucky")
    add("kammsotetal", "ကံဆိုးတယ်", "phrase", "that is unlucky")
    add("ayaypaupar", "အရေးပေါ်ပါ", "phrase", "this is an emergency")
    add("antarayshi", "အန္တရာယ်ရှိ", "phrase", "there is danger")
    add("chetchinlar", "ချက်ချင်းလာ", "phrase", "come immediately")
    add("chetchinthwa", "ချက်ချင်းသွား", "phrase", "go immediately")
    add("yeekhawpar", "ရဲခေါ်ပါ", "phrase", "please call the police")
    add("miithatkhaw", "မီးသတ်ခေါ်", "phrase", "call the fire service")
    add("biteksartal", "ဗိုက်ဆာတယ်", "phrase", "I am hungry")
    add("yaysartal", "ရေဆာတယ်", "phrase", "I am thirsty")
    add("thekthatal", "သက်သာတယ်", "phrase", "I feel better")
    add("gyapanpyi", "ဂျပန်ပြည်", "country", "Japan country")
    add("tayokepyi", "တရုတ်ပြည်", "country", "China country")
    add("eindiyapyi", "အိန္ဒိယပြည်", "country", "India country")
    add("htaingpyi", "ထိုင်းပြည်", "country", "Thai country")
    add("sinkapumyo", "စင်္ကာပူမြို့", "country", "Singapore city")
    add("gyapanthwa", "ဂျပန်သွား", "travel", "go to Japan")
    add("htaingthwa", "ထိုင်းသွား", "travel", "go to Thailand")
    add("eindiyathwa", "အိန္ဒိယသွား", "travel", "go to India")
    add("inlethwa", "အင်းလေးသွား", "travel", "go to Inle")
    add("ngapalithwa", "ငပလီသွား", "travel", "go to Ngapali")
    add("thingyanpwe", "သင်္ကြန်ပွဲ", "culture", "Thingyan festival")
    add("thadingyutpwe", "သီတင်းကျွတ်ပွဲ", "culture", "Thadingyut festival")
    add("yokehsinkaung", "ရုပ်ရှင်ကောင်း", "hobby", "good movie")
    add("yokehsinsote", "ရုပ်ရှင်ဆိုး", "hobby", "bad movie")
    add("tivikaung", "တီဗီကောင်း", "hobby", "good TV")
    add("thachinnso par", "skip", "music", "skip")
    add("thachinnsopar", "သီချင်းဆိုပါ", "phrase", "please sing")
    add("baullonepar", "ဘောလုံးပါ", "phrase", "football too")
    add("geimpar", "ဂိမ်းပါ", "phrase", "the game too")
    add("doktakhaw", "ဒေါက်တာခေါ်", "health", "call the doctor")
    add("yeetway", "ရဲတွေ့", "emergency", "meet the police")
    add("bhanthwa", "ဘဏ်သွား", "finance", "go to the bank")
    add("ngwetinpar", "ငွေသွင်းပါ", "phrase", "please deposit")
    add("ngwehtotepar", "ငွေထုတ်ပါ", "phrase", "please withdraw")
    add("ahnikarr", "အနီကား", "color", "red car")
    add("ahpyukarr", "အဖြူကား", "color", "white car")
    add("ahnetkarr", "အနက်ကား", "color", "black car")
    add("ahseinain", "အစိမ်းအင်္ကျီ", "color", "green shirt")
    add("ahpyuain", "အဖြူအင်္ကျီ", "color", "white shirt")
    add("kyaahkyauk", "ကျားကြောက်", "animal", "fear tigers")
    add("khwekyauk", "ခွေးကြောက်", "animal", "fear dogs")
    add("mwayekyauk", "မြွေကြောက်", "animal", "fear snakes")
    add("sonechin", "ဆင်ချင်", "animal", "want an elephant")
    add("younchin", "ယုန်ချင်", "animal", "want a rabbit")
    add("ahpinwel", "အပင်ဝယ်", "plant", "buy a plant")
    add("panpinwel", "ပန်းပင်ဝယ်", "plant", "buy a flower plant")
    add("sonpinshaytal", "ဆံပင်ရှည်တယ်", "phrase", "hair is long")
    add("sonpintoh tal", "skip", "body", "skip")
    add("sonpintohtal", "ဆံပင်တိုတယ်", "phrase", "hair is short")
    add("baungbeewut", "ဘောင်းဘီဝတ်", "clothing", "wear pants")
    add("ainkjiwut", "အင်္ကျီဝတ်", "clothing", "wear a shirt")
    add("longyiwut", "လုံချည်ဝတ်", "clothing", "wear a longyi")
    add("phanatwut", "ဖိနပ်ဝတ်", "clothing", "wear shoes")
    add("moekawut", "မိုးကာဝတ်", "clothing", "wear a raincoat")
    add("sitthakaung", "စစ်သားကောင်း", "job", "good soldier")
    add("yeekaung", "ရဲကောင်း", "job", "good police")
    add("laythamakaung", "လယ်သမားကောင်း", "job", "good farmer")
    add("alotethamakaung", "အလုပ်သမားကောင်း", "job", "good worker")
    add("bhangyiwin", "ဘဏ်ကြီးဝင်", "finance", "enter a big bank")
    add("oupswewin", "အုပ်စုဝင်", "social", "join a group")
    add("laikpay", "လိုက်ခ်ပေး", "social", "give a like")
    add("sheapazo", "ရှယ်ပို့", "social", "share send")
    add("geimnain", "ဂိမ်းနိုင်", "game", "win a game")
    add("geimpyet", "ဂိမ်းပျက်", "game", "game crashed")
    add("chinlonekasar", "ခြင်းလုံးကစား", "sport", "play chinlone")
    add("letwhaykasar", "လက်ဝှေ့ကစား", "sport", "box")
    add("gaukka sar", "skip", "sport", "skip")
    add("gaukkaung", "ဂေါက်ကောင်း", "sport", "good at golf")
    add("yediya narkaung", "skip", "music", "skip")
    add("yediyanar", "ရေဒီယိုနားထောင်", "music", "listen to radio")
    add("narkyatwut", "နားကြပ်ဝတ်", "music", "wear headphones")
    add("pankyiyaye", "ပန်းချီရေး", "hobby", "draw a painting")
    add("ahlattnay", "အားလပ်နေ", "hobby", "be free")
    add("thingyanpwesar", "သင်္ကြန်ပွဲစား", "culture", "Thingyan feast")


def cleanup_and_write() -> None:
    from collections import Counter

    kept = []
    repaired = 0
    for r in ROWS:
        if r[5].strip().lower() == "skip" or " " in r[0]:
            continue
        myanmar = repair_myanmar(r[1])
        if myanmar != r[1]:
            repaired += 1
        kept.append((r[0], myanmar, r[2], r[3], r[4], r[5], r[6]))
    print("repaired ime tal/mal", repaired)
    dump("lexicon_phase6b_core.tsv", [r for r in kept if r[2] in {
        "color", "animal", "plant", "body", "clothing", "household",
    }])
    dump("lexicon_phase6b_life.tsv", [r for r in kept if r[2] in {
        "job", "finance", "social", "game", "sport", "music", "hobby", "culture",
    }])
    dump("lexicon_phase6b_world.tsv", [r for r in kept if r[2] in {
        "country", "fruit", "vegetable", "adverb", "religion", "emergency",
    }])
    dump("lexicon_phase6b_talk.tsv", [r for r in kept if r[2] in {
        "phrase", "particle", "verb", "adjective", "health", "number", "place",
        "food", "noun", "travel", "question", "greeting", "emotion", "chat",
        "drink", "school", "work", "tech", "shopping", "weather", "time",
    }])
    leftover = [r[0] for r in kept if r[2] not in {
        "color", "animal", "plant", "body", "clothing", "household", "job", "finance",
        "social", "game", "sport", "music", "hobby", "culture", "country", "fruit",
        "vegetable", "adverb", "religion", "emergency", "phrase", "particle", "verb",
        "adjective", "health", "number", "place", "food", "noun", "travel",
        "question", "greeting", "emotion", "chat", "drink", "school", "work",
        "tech", "shopping", "weather", "time",
    }]
    print("kept", len(kept))
    print(Counter(r[2] for r in kept))
    print("rejected", len(REJECTED))
    for item in REJECTED:
        print(" ", item)
    if leftover:
        raise SystemExit(f"uncategorized: {leftover}")


if __name__ == "__main__":
    import sys

    sys.path.insert(0, str(SCRIPTS))
    from build_phase6b_extra import register

    _load_known()
    colors_animals_plants_body_clothing()
    jobs_finance_social_games()
    countries_food_adverb_religion_emergency()
    talk_phrases_more_life()
    register(add)
    cleanup_and_write()
