"""Awareness feed: short, plain-language cards about current scam patterns (en / hi / mr)."""
from __future__ import annotations

HELPLINE = {"number": "1930", "site": "cybercrime.gov.in"}

CARDS = [
    {
        "id": "digital-arrest",
        "title": {"en": "\"Digital arrest\" calls", "hi": "\"डिजिटल अरेस्ट\" कॉल", "mr": "\"डिजिटल अरेस्ट\" कॉल"},
        "spot": {
            "en": "A caller says they are from CBI, police or customs and that you are under arrest on a video call. They tell you not to hang up or tell anyone.",
            "hi": "कॉल करने वाला खुद को CBI, पुलिस या कस्टम का अधिकारी बताता है और कहता है कि आप वीडियो कॉल पर गिरफ़्तार हैं। वह कॉल न काटने और किसी को न बताने को कहता है।",
            "mr": "फोन करणारा स्वतःला CBI, पोलीस किंवा कस्टमचा अधिकारी सांगतो आणि तुम्ही व्हिडिओ कॉलवर अटकेत आहात असे म्हणतो. तो कॉल कट न करण्यास आणि कोणालाही न सांगण्यास सांगतो.",
        },
        "do": {
            "en": "Hang up. No agency arrests anyone on a video call or takes money to \"clear\" a case. Tell your family.",
            "hi": "कॉल काट दें। कोई एजेंसी वीडियो कॉल पर गिरफ़्तार नहीं करती और न मामला \"निपटाने\" के लिए पैसे लेती है। परिवार को बताएं।",
            "mr": "कॉल कट करा. कोणतीही एजन्सी व्हिडिओ कॉलवर अटक करत नाही आणि प्रकरण \"मिटवण्यासाठी\" पैसे घेत नाही. कुटुंबाला सांगा.",
        },
    },
    {
        "id": "otp-kyc",
        "title": {"en": "Fake KYC and OTP requests", "hi": "फ़र्ज़ी KYC और OTP मांग", "mr": "बनावट KYC आणि OTP मागणी"},
        "spot": {
            "en": "A message or call says your account will be blocked unless you update KYC now, and asks for a link click or an OTP.",
            "hi": "संदेश या कॉल कहता है कि KYC अभी अपडेट नहीं किया तो खाता बंद हो जाएगा, और लिंक पर क्लिक या OTP मांगता है।",
            "mr": "संदेश किंवा कॉल सांगतो की आत्ता KYC अपडेट केले नाही तर खाते बंद होईल, आणि लिंकवर क्लिक किंवा OTP मागतो.",
        },
        "do": {
            "en": "Never share an OTP with anyone, even a \"bank employee\". Visit your branch or open the bank's own app.",
            "hi": "OTP किसी को न बताएं, \"बैंक कर्मचारी\" को भी नहीं। अपनी शाखा में जाएं या बैंक का अपना ऐप खोलें।",
            "mr": "OTP कोणालाही सांगू नका, \"बँक कर्मचाऱ्यालाही\" नाही. तुमच्या शाखेत जा किंवा बँकेचे स्वतःचे अॅप उघडा.",
        },
    },
    {
        "id": "upi-collect",
        "title": {"en": "UPI \"collect\" and \"sent by mistake\"", "hi": "UPI \"कलेक्ट\" और \"गलती से भेजा\"", "mr": "UPI \"कलेक्ट\" आणि \"चुकून पाठवले\""},
        "spot": {
            "en": "Someone sends a request and says it will give you money, or says they sent you money by mistake and asks you to return it.",
            "hi": "कोई रिक्वेस्ट भेजकर कहता है कि इससे आपको पैसे मिलेंगे, या कहता है कि गलती से पैसे भेज दिए और लौटाने को कहता है।",
            "mr": "कोणीतरी रिक्वेस्ट पाठवून म्हणतो की यामुळे तुम्हाला पैसे मिळतील, किंवा चुकून पैसे पाठवले असे सांगून परत करायला सांगतो.",
        },
        "do": {
            "en": "You never enter a PIN to receive money. Decline unknown requests and check your bank statement before returning anything.",
            "hi": "पैसे पाने के लिए पिन नहीं डालना पड़ता। अनजान रिक्वेस्ट अस्वीकार करें और कुछ लौटाने से पहले अपना बैंक स्टेटमेंट जाँचें।",
            "mr": "पैसे मिळवण्यासाठी पिन टाकावा लागत नाही. अनोळखी रिक्वेस्ट नाकारा आणि काही परत करण्यापूर्वी बँक स्टेटमेंट तपासा.",
        },
    },
    {
        "id": "grandchild",
        "title": {"en": "\"Grandchild in trouble\" calls", "hi": "\"पोता/पोती मुसीबत में\" कॉल", "mr": "\"नातवंड अडचणीत\" कॉल"},
        "spot": {
            "en": "A voice or message says it is your grandchild with a new number, in an accident or in police custody, and needs money right now. They ask you not to tell the parents.",
            "hi": "कोई आवाज़ या संदेश खुद को आपका पोता/पोती बताता है, नया नंबर बताता है, कहता है कि एक्सीडेंट या पुलिस हिरासत में है और अभी पैसे चाहिए। वह माता-पिता को न बताने को कहता है।",
            "mr": "एखादा आवाज किंवा संदेश स्वतःला तुमचा नातू/नात म्हणवतो, नवीन नंबर सांगतो, अपघात किंवा पोलीस कोठडीत असल्याचे सांगतो आणि लगेच पैसे मागतो. तो पालकांना न सांगण्यास सांगतो.",
        },
        "do": {
            "en": "Hang up and call your grandchild or their parents on the number you already have. Agree on a family code word.",
            "hi": "कॉल काटें और अपने पोते/पोती या उनके माता-पिता को उनके पुराने नंबर पर कॉल करें। परिवार में एक गुप्त शब्द तय करें।",
            "mr": "कॉल कट करा आणि तुमच्या नातवंडाला किंवा त्यांच्या पालकांना आधीच्या नंबरवर कॉल करा. कुटुंबात एक गुप्त शब्द ठरवा.",
        },
    },
    {
        "id": "remote-apps",
        "title": {"en": "Remote-control apps", "hi": "रिमोट-कंट्रोल ऐप", "mr": "रिमोट-कंट्रोल अॅप"},
        "spot": {
            "en": "A \"support agent\" asks you to install AnyDesk, TeamViewer or QuickSupport and read out a code.",
            "hi": "कोई \"सपोर्ट एजेंट\" AnyDesk, TeamViewer या QuickSupport इंस्टॉल करने और कोड बताने को कहता है।",
            "mr": "एखादा \"सपोर्ट एजंट\" AnyDesk, TeamViewer किंवा QuickSupport इन्स्टॉल करायला आणि कोड सांगायला सांगतो.",
        },
        "do": {
            "en": "Never install these for a caller. If you did, uninstall the app, switch off the internet and call your bank.",
            "hi": "कॉल करने वाले के कहने पर ये ऐप कभी इंस्टॉल न करें। कर चुके हैं तो ऐप हटाएं, इंटरनेट बंद करें और बैंक को कॉल करें।",
            "mr": "कॉल करणाऱ्याच्या सांगण्यावरून हे अॅप कधीही इन्स्टॉल करू नका. केले असल्यास अॅप काढा, इंटरनेट बंद करा आणि बँकेला कॉल करा.",
        },
    },
    {
        "id": "pension-electricity",
        "title": {"en": "Pension and electricity cut-off threats", "hi": "पेंशन और बिजली कटने की धमकी", "mr": "पेन्शन आणि वीज तोडण्याच्या धमक्या"},
        "spot": {
            "en": "A message says your pension will stop or power will be cut tonight unless you call a mobile number or pay through a link.",
            "hi": "संदेश कहता है कि पेंशन बंद हो जाएगी या आज रात बिजली कट जाएगी, जब तक आप मोबाइल नंबर पर कॉल न करें या लिंक से भुगतान न करें।",
            "mr": "संदेश सांगतो की मोबाईल नंबरवर कॉल केला नाही किंवा लिंकवरून पैसे भरले नाहीत तर पेन्शन थांबेल किंवा आज रात्री वीज तुटेल.",
        },
        "do": {
            "en": "Pay bills only on the official app or at the office. Pension offices do not ask for details by SMS.",
            "hi": "बिल केवल आधिकारिक ऐप या कार्यालय में भरें। पेंशन कार्यालय SMS से जानकारी नहीं मांगते।",
            "mr": "बिले फक्त अधिकृत अॅपवर किंवा कार्यालयात भरा. पेन्शन कार्यालये SMS द्वारे माहिती मागत नाहीत.",
        },
    },
    {
        "id": "investment",
        "title": {"en": "Guaranteed-return investments", "hi": "गारंटीड रिटर्न निवेश", "mr": "हमखास परताव्याची गुंतवणूक"},
        "spot": {
            "en": "A stranger adds you to a \"VIP stock tips\" group and promises doubled money with no risk.",
            "hi": "कोई अजनबी आपको \"VIP स्टॉक टिप्स\" ग्रुप में जोड़ता है और बिना जोखिम पैसे दोगुने करने का वादा करता है।",
            "mr": "एखादा अनोळखी माणूस तुम्हाला \"VIP स्टॉक टिप्स\" ग्रुपमध्ये जोडतो आणि कोणताही धोका नसताना पैसे दुप्पट करण्याचे वचन देतो.",
        },
        "do": {
            "en": "No investment is guaranteed. Invest only through SEBI-registered advisers and brokers.",
            "hi": "कोई निवेश गारंटीड नहीं होता। केवल SEBI-पंजीकृत सलाहकारों और ब्रोकरों के माध्यम से निवेश करें।",
            "mr": "कोणतीही गुंतवणूक हमखास नसते. फक्त SEBI-नोंदणीकृत सल्लागार आणि ब्रोकर्समार्फत गुंतवणूक करा.",
        },
    },
    {
        "id": "if-scammed",
        "title": {"en": "If you already lost money", "hi": "यदि आप पैसे गँवा चुके हैं", "mr": "जर तुमचे पैसे गेले असतील"},
        "spot": {
            "en": "Speed matters. Money reported within the first hours has the best chance of being frozen.",
            "hi": "गति महत्वपूर्ण है। पहले कुछ घंटों में रिपोर्ट किए गए पैसे फ्रीज़ होने की सबसे अधिक संभावना रहती है।",
            "mr": "वेग महत्त्वाचा आहे. पहिल्या काही तासांत तक्रार केलेले पैसे गोठवले जाण्याची शक्यता सर्वात जास्त असते.",
        },
        "do": {
            "en": "Call 1930 right away, report on cybercrime.gov.in, call your bank to block cards and UPI, and tell your family.",
            "hi": "तुरंत 1930 पर कॉल करें, cybercrime.gov.in पर रिपोर्ट करें, कार्ड और UPI बंद कराने के लिए बैंक को कॉल करें और परिवार को बताएं।",
            "mr": "लगेच 1930 वर कॉल करा, cybercrime.gov.in वर तक्रार करा, कार्ड आणि UPI बंद करण्यासाठी बँकेला कॉल करा आणि कुटुंबाला सांगा.",
        },
    },
]


def feed(lang: str = "en") -> dict:
    lang = lang if lang in ("en", "hi", "mr") else "en"
    return {
        "helpline": HELPLINE,
        "cards": [{"id": c["id"], "title": c["title"][lang], "spot": c["spot"][lang], "do": c["do"][lang]} for c in CARDS],
    }
