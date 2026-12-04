"""All user-facing strings (English, Hindi, Marathi) for verdicts, reasons and advice."""
from __future__ import annotations

LANGS = ("en", "hi", "mr")
DEFAULT_LANG = "en"

LEVELS = {
    "scam": {
        "en": ("Danger: this looks like a scam", "Do not reply, click, call back or send money."),
        "hi": ("खतरा: यह धोखाधड़ी लगती है", "जवाब न दें, लिंक न खोलें, वापस कॉल न करें और पैसे न भेजें।"),
        "mr": ("धोका: ही फसवणूक वाटते", "उत्तर देऊ नका, लिंक उघडू नका, परत कॉल करू नका आणि पैसे पाठवू नका."),
    },
    "doubtful": {
        "en": ("Be careful: this looks doubtful", "Do not act in a hurry. Check with someone you trust first."),
        "hi": ("सावधान: यह संदिग्ध लगती है", "जल्दबाज़ी न करें। पहले किसी भरोसेमंद व्यक्ति से पूछें।"),
        "mr": ("सावध रहा: ही संशयास्पद वाटते", "घाई करू नका. आधी विश्वासू व्यक्तीला विचारा."),
    },
    "safe": {
        "en": ("Looks safe", "Nothing suspicious found. Still, never share your OTP or PIN with anyone."),
        "hi": ("सुरक्षित लगती है", "कुछ संदिग्ध नहीं मिला। फिर भी अपना OTP या पिन किसी को न बताएं।"),
        "mr": ("सुरक्षित वाटते", "काही संशयास्पद आढळले नाही. तरीही तुमचा OTP किंवा पिन कोणालाही सांगू नका."),
    },
}

EMPTY = {
    "en": "Paste a message first.",
    "hi": "पहले कोई संदेश चिपकाएं।",
    "mr": "आधी एखादा संदेश पेस्ट करा.",
}

# --- reasons ---------------------------------------------------------------
REASONS = {
    "asks_otp": {
        "en": "It asks you to share an OTP, PIN or password. Banks never ask for these.",
        "hi": "यह आपसे OTP, पिन या पासवर्ड मांगता है। बैंक कभी ये नहीं मांगते।",
        "mr": "हे तुमच्याकडे OTP, पिन किंवा पासवर्ड मागते. बँका कधीही हे मागत नाहीत.",
    },
    "asks_card": {
        "en": "It asks for card number, CVV, expiry or net-banking details.",
        "hi": "यह कार्ड नंबर, CVV, एक्सपायरी या नेट बैंकिंग की जानकारी मांगता है।",
        "mr": "हे कार्ड नंबर, CVV, एक्सपायरी किंवा नेट बँकिंग माहिती मागते.",
    },
    "urgency": {
        "en": "It creates urgency (\"immediately\", \"today\", \"within hours\") so you do not stop to think.",
        "hi": "यह जल्दबाज़ी कराता है (\"तुरंत\", \"आज\", \"कुछ घंटों में\") ताकि आप सोच न सकें।",
        "mr": "हे घाई करायला लावते (\"त्वरित\", \"आज\", \"काही तासांत\") म्हणजे तुम्ही विचार करू नये.",
    },
    "threat": {
        "en": "It threatens to block, suspend or cut something (account, SIM, pension, electricity).",
        "hi": "यह खाता, सिम, पेंशन या बिजली बंद करने की धमकी देता है।",
        "mr": "हे खाते, सिम, पेन्शन किंवा वीज बंद करण्याची धमकी देते.",
    },
    "kyc": {
        "en": "It asks you to update or verify KYC, PAN or Aadhaar through a message. Banks do this at the branch or in their official app.",
        "hi": "यह संदेश से KYC, पैन या आधार अपडेट करने को कहता है। बैंक यह शाखा या अपने आधिकारिक ऐप में करते हैं।",
        "mr": "हे संदेशाद्वारे KYC, पॅन किंवा आधार अपडेट करायला सांगते. बँका हे शाखेत किंवा अधिकृत अॅपमध्ये करतात.",
    },
    "authority": {
        "en": "It claims to be police, CBI, customs, TRAI or another officer. Real officers do not arrest or investigate people over phone or video calls.",
        "hi": "यह पुलिस, CBI, कस्टम, TRAI या किसी अधिकारी होने का दावा करता है। असली अधिकारी फ़ोन या वीडियो कॉल पर गिरफ़्तारी या जाँच नहीं करते।",
        "mr": "हे पोलीस, CBI, कस्टम, TRAI किंवा अधिकारी असल्याचा दावा करते. खरे अधिकारी फोन किंवा व्हिडिओ कॉलवर अटक किंवा चौकशी करत नाहीत.",
    },
    "secrecy": {
        "en": "It tells you to keep this secret or not to hang up. Scammers do this to stop your family from helping you.",
        "hi": "यह इसे गुप्त रखने या कॉल न काटने को कहता है। ठग ऐसा इसलिए करते हैं कि आपके परिवार को पता न चले।",
        "mr": "हे गुप्त ठेवायला किंवा कॉल कट न करायला सांगते. ठग असे यासाठी करतात की तुमच्या कुटुंबाला कळू नये.",
    },
    "fee": {
        "en": "It asks you to pay a fee first (processing, clearance, GST, registration) to receive money or a parcel. Real prizes and refunds never need an upfront fee.",
        "hi": "यह पैसे या पार्सल पाने के लिए पहले शुल्क (प्रोसेसिंग, क्लियरेंस, GST, रजिस्ट्रेशन) मांगता है। असली इनाम या रिफंड में पहले शुल्क नहीं लगता।",
        "mr": "हे पैसे किंवा पार्सल मिळवण्यासाठी आधी शुल्क (प्रक्रिया, क्लिअरन्स, GST, नोंदणी) मागते. खऱ्या बक्षिसासाठी किंवा परताव्यासाठी आधी शुल्क लागत नाही.",
    },
    "prize": {
        "en": "It says you won a prize or lucky draw that you never entered.",
        "hi": "यह कहता है कि आपने कोई इनाम या लकी ड्रॉ जीता है जिसमें आपने भाग ही नहीं लिया।",
        "mr": "तुम्ही भाग न घेतलेल्या बक्षीस किंवा लकी ड्रॉमध्ये जिंकल्याचे हे सांगते.",
    },
    "upi_request": {
        "en": "It uses a UPI collect request or \"sent by mistake\" trick. You never need to enter a PIN to receive money.",
        "hi": "यह UPI कलेक्ट रिक्वेस्ट या \"गलती से भेज दिया\" की चाल है। पैसे पाने के लिए पिन कभी नहीं डालना पड़ता।",
        "mr": "ही UPI कलेक्ट रिक्वेस्ट किंवा \"चुकून पाठवले\" ची युक्ती आहे. पैसे मिळवण्यासाठी पिन टाकावा लागत नाही.",
    },
    "returns": {
        "en": "It promises guaranteed or very high returns with no risk. No genuine investment can do that.",
        "hi": "यह बिना जोखिम गारंटीड या बहुत ऊँचे रिटर्न का वादा करता है। कोई असली निवेश ऐसा नहीं कर सकता।",
        "mr": "हे कोणताही धोका नसताना हमखास किंवा खूप जास्त परताव्याचे वचन देते. कोणतीही खरी गुंतवणूक असे करू शकत नाही.",
    },
    "remote_access": {
        "en": "It asks you to install a remote-control app (AnyDesk, TeamViewer, QuickSupport). This gives the caller full control of your phone and bank apps.",
        "hi": "यह रिमोट कंट्रोल ऐप (AnyDesk, TeamViewer, QuickSupport) इंस्टॉल करने को कहता है। इससे ठग आपके फ़ोन और बैंक ऐप पर पूरा नियंत्रण पा लेता है।",
        "mr": "हे रिमोट कंट्रोल अॅप (AnyDesk, TeamViewer, QuickSupport) इन्स्टॉल करायला सांगते. यामुळे ठगाला तुमच्या फोन आणि बँक अॅपवर पूर्ण ताबा मिळतो.",
    },
    "task_job": {
        "en": "It offers easy daily earnings for simple online tasks and pushes you to Telegram or WhatsApp. This is a common task-fraud pattern.",
        "hi": "यह आसान ऑनलाइन काम के बदले रोज़ की कमाई का लालच देता है और टेलीग्राम या व्हाट्सऐप पर बुलाता है। यह टास्क फ्रॉड का आम तरीका है।",
        "mr": "हे सोप्या ऑनलाइन कामासाठी रोजच्या कमाईचे आमिष दाखवते आणि टेलिग्राम किंवा व्हॉट्सअॅपवर बोलावते. ही टास्क फसवणुकीची सामान्य पद्धत आहे.",
    },
    "safe_account": {
        "en": "It asks you to move money to a \"safe\" or \"secure\" account. No bank or officer has such an account.",
        "hi": "यह पैसे \"सुरक्षित\" खाते में डालने को कहता है। किसी बैंक या अधिकारी का ऐसा कोई खाता नहीं होता।",
        "mr": "हे पैसे \"सुरक्षित\" खात्यात टाकायला सांगते. कोणत्याही बँकेचे किंवा अधिकाऱ्याचे असे खाते नसते.",
    },
    "family_emergency": {
        "en": "It pretends to be a relative in trouble and asks for money urgently. This is a common trick against grandparents.",
        "hi": "यह किसी रिश्तेदार के मुसीबत में होने का नाटक कर तुरंत पैसे मांगता है। दादा-दादी के साथ यह आम ठगी है।",
        "mr": "हे नातेवाईक अडचणीत असल्याचे नाटक करून तातडीने पैसे मागते. आजी-आजोबांना फसवण्याची ही सामान्य पद्धत आहे.",
    },
    "bad_link": {
        "en": "It contains a link that looks fake or dangerous. See the link check below.",
        "hi": "इसमें ऐसा लिंक है जो नकली या खतरनाक लगता है। नीचे लिंक जाँच देखें।",
        "mr": "यात असा लिंक आहे जो बनावट किंवा धोकादायक वाटतो. खाली लिंक तपासणी पहा.",
    },
    "reported_entity": {
        "en": "A phone number, UPI ID or link in this message has already been reported by other users.",
        "hi": "इस संदेश में दिया गया फ़ोन नंबर, UPI ID या लिंक पहले ही अन्य उपयोगकर्ताओं ने रिपोर्ट किया है।",
        "mr": "या संदेशातील फोन नंबर, UPI ID किंवा लिंक इतर वापरकर्त्यांनी आधीच रिपोर्ट केला आहे.",
    },
    "ml_pattern": {
        "en": "The wording closely matches scam messages the system has learned from.",
        "hi": "इसकी भाषा उन ठगी वाले संदेशों से मिलती है जिनसे सिस्टम ने सीखा है।",
        "mr": "याची भाषा सिस्टमने शिकलेल्या फसवणुकीच्या संदेशांशी जुळते.",
    },
}

# --- scam type names -------------------------------------------------------
CATEGORIES = {
    "remote_access": {"en": "Remote-access scam", "hi": "रिमोट-एक्सेस ठगी", "mr": "रिमोट-अॅक्सेस फसवणूक"},
    "authority": {"en": "Digital arrest / fake officer scam", "hi": "डिजिटल अरेस्ट / फ़र्ज़ी अधिकारी ठगी", "mr": "डिजिटल अरेस्ट / बनावट अधिकारी फसवणूक"},
    "family_emergency": {"en": "Family emergency scam", "hi": "पारिवारिक आपातकाल ठगी", "mr": "कौटुंबिक आणीबाणी फसवणूक"},
    "safe_account": {"en": "Safe-account transfer scam", "hi": "सुरक्षित-खाता ट्रांसफ़र ठगी", "mr": "सुरक्षित-खाते ट्रान्सफर फसवणूक"},
    "prize": {"en": "Lottery / prize scam", "hi": "लॉटरी / इनाम ठगी", "mr": "लॉटरी / बक्षीस फसवणूक"},
    "fee": {"en": "Advance-fee scam", "hi": "अग्रिम शुल्क ठगी", "mr": "आगाऊ शुल्क फसवणूक"},
    "returns": {"en": "Fake investment scam", "hi": "फ़र्ज़ी निवेश ठगी", "mr": "बनावट गुंतवणूक फसवणूक"},
    "task_job": {"en": "Task / job scam", "hi": "टास्क / नौकरी ठगी", "mr": "टास्क / नोकरी फसवणूक"},
    "upi_request": {"en": "UPI request scam", "hi": "UPI रिक्वेस्ट ठगी", "mr": "UPI रिक्वेस्ट फसवणूक"},
    "kyc": {"en": "KYC / account-block scam", "hi": "KYC / खाता-बंद ठगी", "mr": "KYC / खाते-बंद फसवणूक"},
    "threat": {"en": "Account-block threat scam", "hi": "खाता-बंद धमकी ठगी", "mr": "खाते-बंद धमकी फसवणूक"},
    "asks_otp": {"en": "OTP theft attempt", "hi": "OTP चोरी का प्रयास", "mr": "OTP चोरीचा प्रयत्न"},
    "asks_card": {"en": "Card-detail phishing", "hi": "कार्ड जानकारी फ़िशिंग", "mr": "कार्ड माहिती फिशिंग"},
    "bad_link": {"en": "Phishing link", "hi": "फ़िशिंग लिंक", "mr": "फिशिंग लिंक"},
    "generic": {"en": "Suspected scam", "hi": "संभावित ठगी", "mr": "संशयित फसवणूक"},
}

# --- advice ----------------------------------------------------------------
ADVICE_BY_REASON = {
    "authority": {
        "en": "No police, CBI or court officer arrests anyone over a video call. Hang up.",
        "hi": "कोई पुलिस, CBI या अदालत का अधिकारी वीडियो कॉल पर गिरफ़्तार नहीं करता। कॉल काट दें।",
        "mr": "कोणताही पोलीस, CBI किंवा न्यायालयीन अधिकारी व्हिडिओ कॉलवर अटक करत नाही. कॉल कट करा.",
    },
    "remote_access": {
        "en": "Never install AnyDesk, TeamViewer or similar apps for someone who contacted you. If you already did, uninstall it and call your bank.",
        "hi": "आपसे संपर्क करने वाले के कहने पर AnyDesk, TeamViewer जैसे ऐप कभी इंस्टॉल न करें। कर चुके हैं तो हटा दें और बैंक को कॉल करें।",
        "mr": "तुमच्याशी संपर्क करणाऱ्याच्या सांगण्यावरून AnyDesk, TeamViewer सारखे अॅप कधीही इन्स्टॉल करू नका. केले असल्यास काढून टाका आणि बँकेला कॉल करा.",
    },
    "family_emergency": {
        "en": "Call your family member on their old, known number before sending any money.",
        "hi": "पैसे भेजने से पहले अपने परिजन को उनके पुराने, जाने-पहचाने नंबर पर कॉल करें।",
        "mr": "पैसे पाठवण्यापूर्वी तुमच्या नातेवाईकाला त्यांच्या जुन्या, ओळखीच्या नंबरवर कॉल करा.",
    },
    "prize": {
        "en": "A real prize never asks you to pay a fee first.",
        "hi": "असली इनाम के लिए पहले पैसे नहीं देने पड़ते।",
        "mr": "खऱ्या बक्षिसासाठी आधी पैसे भरावे लागत नाहीत.",
    },
    "fee": {
        "en": "A real refund, prize or parcel never needs a fee paid through a link or to a personal number.",
        "hi": "असली रिफंड, इनाम या पार्सल के लिए लिंक या निजी नंबर पर शुल्क नहीं देना पड़ता।",
        "mr": "खऱ्या परताव्यासाठी, बक्षिसासाठी किंवा पार्सलसाठी लिंकवर किंवा वैयक्तिक नंबरवर शुल्क भरावे लागत नाही.",
    },
    "upi_request": {
        "en": "To receive money you never enter a PIN. Decline the request.",
        "hi": "पैसे पाने के लिए पिन नहीं डालना पड़ता। रिक्वेस्ट अस्वीकार करें।",
        "mr": "पैसे मिळवण्यासाठी पिन टाकावा लागत नाही. रिक्वेस्ट नाकारा.",
    },
    "safe_account": {
        "en": "No bank has a \"safe account\". Do not move your money anywhere.",
        "hi": "किसी बैंक में \"सुरक्षित खाता\" नहीं होता। अपने पैसे कहीं ट्रांसफ़र न करें।",
        "mr": "कोणत्याही बँकेत \"सुरक्षित खाते\" नसते. तुमचे पैसे कुठेही ट्रान्सफर करू नका.",
    },
    "returns": {
        "en": "Guaranteed returns do not exist. Check SEBI registration before investing.",
        "hi": "गारंटीड रिटर्न जैसा कुछ नहीं होता। निवेश से पहले SEBI पंजीकरण जाँचें।",
        "mr": "हमखास परतावा असा काही नसतो. गुंतवणुकीपूर्वी SEBI नोंदणी तपासा.",
    },
    "kyc": {
        "en": "Go to your bank branch or open the bank's official app yourself. Do not use links from messages.",
        "hi": "अपनी बैंक शाखा में जाएं या बैंक का आधिकारिक ऐप खुद खोलें। संदेश के लिंक का उपयोग न करें।",
        "mr": "तुमच्या बँकेच्या शाखेत जा किंवा बँकेचे अधिकृत अॅप स्वतः उघडा. संदेशातील लिंक वापरू नका.",
    },
}

ADVICE_BY_LEVEL = {
    "scam": {
        "en": [
            "Do not click any link, call any number in the message, or share OTP, PIN or card details.",
            "Do not send money, even a small amount.",
            "Show this to a family member before you do anything.",
            "If you already shared details or paid, call your bank and dial 1930 (cybercrime helpline) right away.",
        ],
        "hi": [
            "संदेश के किसी लिंक पर क्लिक न करें, उसमें दिए नंबर पर कॉल न करें और OTP, पिन या कार्ड की जानकारी न दें।",
            "पैसे न भेजें, थोड़े भी नहीं।",
            "कुछ भी करने से पहले यह अपने परिवार के किसी सदस्य को दिखाएं।",
            "यदि आप जानकारी दे चुके हैं या पैसे भेज चुके हैं तो तुरंत अपने बैंक को कॉल करें और 1930 (साइबर अपराध हेल्पलाइन) डायल करें।",
        ],
        "mr": [
            "संदेशातील कोणत्याही लिंकवर क्लिक करू नका, त्यातील नंबरवर कॉल करू नका आणि OTP, पिन किंवा कार्डची माहिती देऊ नका.",
            "पैसे पाठवू नका, थोडेही नाही.",
            "काहीही करण्यापूर्वी हे तुमच्या कुटुंबातील सदस्याला दाखवा.",
            "तुम्ही माहिती दिली असेल किंवा पैसे पाठवले असतील तर लगेच तुमच्या बँकेला कॉल करा आणि 1930 (सायबर गुन्हे हेल्पलाइन) डायल करा.",
        ],
    },
    "doubtful": {
        "en": [
            "Do not act in a hurry.",
            "Do not use links or numbers from the message. Call the number printed on your bank card or passbook instead.",
            "Ask a family member or a friend you trust.",
        ],
        "hi": [
            "जल्दबाज़ी में कुछ न करें।",
            "संदेश के लिंक या नंबर का उपयोग न करें। इसके बजाय अपने बैंक कार्ड या पासबुक पर छपे नंबर पर कॉल करें।",
            "अपने परिवार के सदस्य या भरोसेमंद मित्र से पूछें।",
        ],
        "mr": [
            "घाईत काहीही करू नका.",
            "संदेशातील लिंक किंवा नंबर वापरू नका. त्याऐवजी तुमच्या बँक कार्ड किंवा पासबुकवर छापलेल्या नंबरवर कॉल करा.",
            "तुमच्या कुटुंबातील सदस्याला किंवा विश्वासू मित्राला विचारा.",
        ],
    },
    "safe": {
        "en": ["Looks routine. Still, never share your OTP, PIN or CVV with anyone, even a bank employee."],
        "hi": ["सामान्य संदेश लगता है। फिर भी OTP, पिन या CVV किसी को न बताएं, बैंक कर्मचारी को भी नहीं।"],
        "mr": ["सामान्य संदेश वाटतो. तरीही OTP, पिन किंवा CVV कोणालाही सांगू नका, बँक कर्मचाऱ्यालाही नाही."],
    },
}

# --- URL flags -------------------------------------------------------------
URL_FLAGS = {
    "official": {"en": "This is an official website.", "hi": "यह एक आधिकारिक वेबसाइट है।", "mr": "ही अधिकृत वेबसाइट आहे."},
    "brand_impersonation": {
        "en": "The address copies a well-known bank or service name but is not their real website.",
        "hi": "यह पता किसी जाने-माने बैंक या सेवा का नाम नकल करता है पर उनकी असली वेबसाइट नहीं है।",
        "mr": "हा पत्ता प्रसिद्ध बँक किंवा सेवेच्या नावाची नक्कल करतो पण त्यांची खरी वेबसाइट नाही.",
    },
    "shortener": {
        "en": "It is a shortened link, so you cannot see where it really goes.",
        "hi": "यह छोटा किया गया लिंक है, इसलिए पता नहीं चलता कि यह असल में कहाँ जाता है।",
        "mr": "हा लहान केलेला लिंक आहे, त्यामुळे तो नक्की कुठे जातो ते दिसत नाही.",
    },
    "ip_host": {
        "en": "It uses numbers (an IP address) instead of a website name.",
        "hi": "इसमें वेबसाइट के नाम की जगह अंकों (IP पता) का उपयोग है।",
        "mr": "यात वेबसाइटच्या नावाऐवजी अंकांचा (IP पत्ता) वापर आहे.",
    },
    "no_https": {
        "en": "It is not a secure (https) connection.",
        "hi": "यह सुरक्षित (https) कनेक्शन नहीं है।",
        "mr": "हे सुरक्षित (https) कनेक्शन नाही.",
    },
    "suspicious_tld": {
        "en": "The ending of the address (.xyz, .top, .icu ...) is often used by fraud sites.",
        "hi": "पते का अंत (.xyz, .top, .icu ...) अक्सर ठगी वाली साइटें इस्तेमाल करती हैं।",
        "mr": "पत्त्याचा शेवट (.xyz, .top, .icu ...) फसवणूक करणाऱ्या साइट्स अनेकदा वापरतात.",
    },
    "many_hyphens": {
        "en": "The address has many hyphens, a common trick to look official.",
        "hi": "पते में कई हाइफ़न हैं, जो असली दिखने की आम चाल है।",
        "mr": "पत्त्यात अनेक हायफन आहेत, खरे दिसण्याची ही सामान्य युक्ती आहे.",
    },
    "scam_keywords": {
        "en": "The address contains words like kyc, verify, update, claim or reward.",
        "hi": "पते में kyc, verify, update, claim या reward जैसे शब्द हैं।",
        "mr": "पत्त्यात kyc, verify, update, claim किंवा reward सारखे शब्द आहेत.",
    },
    "punycode": {
        "en": "The address uses look-alike foreign characters to imitate a real site.",
        "hi": "पते में असली साइट की नकल के लिए मिलते-जुलते विदेशी अक्षर हैं।",
        "mr": "पत्त्यात खऱ्या साइटची नक्कल करण्यासाठी सारखी दिसणारी परकी अक्षरे आहेत.",
    },
    "at_sign": {
        "en": "The address contains an @ sign, which hides the real destination.",
        "hi": "पते में @ चिह्न है, जो असली गंतव्य छिपाता है।",
        "mr": "पत्त्यात @ चिन्ह आहे, जे खरे गंतव्य लपवते.",
    },
    "deep_subdomain": {
        "en": "The address has too many parts before the real site name.",
        "hi": "असली साइट के नाम से पहले पते में बहुत अधिक हिस्से हैं।",
        "mr": "खऱ्या साइटच्या नावाआधी पत्त्यात खूप भाग आहेत.",
    },
    "reported": {
        "en": "Other users have reported this link.",
        "hi": "अन्य उपयोगकर्ताओं ने इस लिंक की रिपोर्ट की है।",
        "mr": "इतर वापरकर्त्यांनी या लिंकची तक्रार केली आहे.",
    },
}

URL_VERDICT = {
    "safe": {"en": "Looks fine", "hi": "ठीक लगता है", "mr": "ठीक वाटते"},
    "doubtful": {"en": "Be careful", "hi": "सावधान", "mr": "सावध रहा"},
    "scam": {"en": "Dangerous - do not open", "hi": "खतरनाक - न खोलें", "mr": "धोकादायक - उघडू नका"},
}

ENTITY = {
    "reported": {
        "en": "Reported {n} time(s) by other users.",
        "hi": "अन्य उपयोगकर्ताओं द्वारा {n} बार रिपोर्ट किया गया।",
        "mr": "इतर वापरकर्त्यांनी {n} वेळा रिपोर्ट केले.",
    },
    "not_reported": {
        "en": "No reports yet. That does not prove it is safe.",
        "hi": "अभी कोई रिपोर्ट नहीं। इसका मतलब यह नहीं कि यह सुरक्षित है।",
        "mr": "अजून कोणतीही तक्रार नाही. याचा अर्थ ते सुरक्षित आहे असा नाही.",
    },
    "bad_input": {
        "en": "Enter a 10-digit mobile number, a UPI ID (name@bank) or a web link.",
        "hi": "10 अंकों का मोबाइल नंबर, UPI ID (name@bank) या वेब लिंक डालें।",
        "mr": "10 अंकी मोबाइल नंबर, UPI ID (name@bank) किंवा वेब लिंक टाका.",
    },
}


def pick(table: dict, key: str, lang: str):
    lang = lang if lang in LANGS else DEFAULT_LANG
    return table[key].get(lang) or table[key][DEFAULT_LANG]
