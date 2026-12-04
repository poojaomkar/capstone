"""Generate the SurakshaSathi training dataset (synthetic, template-based).

IMPORTANT
---------
No internet access was available when this project was built, so the dataset is
*synthetic*: hand-written message templates in English, Hinglish (romanised
Hindi), Hindi and Marathi, filled with random slot values (bank names, amounts,
phone numbers, fake links ...) and lightly noised (typos, casing, emojis).

To keep evaluation honest, the train/test split is done **by template**, so the
test set contains message wordings the model has never seen. Even so, results on
synthetic data are optimistic. For the final submission, add real labelled data
(see docs/DATASET_GUIDE.md) and re-run `python ml/train.py`.

Usage:  python ml/generate_dataset.py
Output: ml/dataset/scam_dataset.csv
"""
from __future__ import annotations

import csv
import random
from pathlib import Path

SEED = 42
SAMPLES_PER_TEMPLATE = 14
OUT = Path(__file__).parent / "dataset" / "scam_dataset.csv"

# --------------------------------------------------------------------------
# Slot values
# --------------------------------------------------------------------------
BANKS = ["SBI", "HDFC Bank", "ICICI Bank", "Punjab National Bank", "Axis Bank",
         "Bank of Baroda", "Canara Bank", "Kotak Bank"]
BANK_SLUGS = ["sbi", "hdfc", "icici", "pnb", "axis", "bob", "canara", "kotak", "paytm", "phonepe"]
BAD_KW = ["kyc", "update", "verify", "secure", "login", "refund", "claim", "reward"]
BAD_TLD = ["in", "co", "top", "xyz", "online", "info", "icu", "site", "club", "live"]
GOOD_LINKS = ["https://www.sbi.co.in", "https://www.hdfcbank.com", "https://www.icicibank.com",
              "https://www.irctc.co.in", "https://www.amazon.in", "https://www.incometax.gov.in",
              "https://www.indiapost.gov.in"]
SERVICES = ["Amazon", "Flipkart", "Paytm", "IRCTC", "Swiggy", "Zomato", "PhonePe", "Jio", "Airtel"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
NAMES = ["Sharma", "Patil", "Deshmukh", "Iyer", "Mehta", "Khan", "Joshi", "Kulkarni", "Reddy", "Singh"]
UPI_HANDLES = ["okaxis", "oksbi", "okhdfcbank", "ybl", "paytm", "ibl"]
STORES = ["Reliance Fresh", "D-Mart", "Big Bazaar", "Apollo Pharmacy", "MedPlus"]


def rand_phone(r: random.Random) -> str:
    return f"{r.choice('6789')}{''.join(r.choice('0123456789') for _ in range(9))}"


def rand_badlink(r: random.Random) -> str:
    style = r.randint(0, 4)
    slug = r.choice(BANK_SLUGS)
    if style == 0:
        return f"http://{slug}-{r.choice(BAD_KW)}-{r.choice(BAD_KW)}.{r.choice(BAD_TLD)}/{r.choice(BAD_KW)}"
    if style == 1:
        chars = "abcdefghijkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789"
        return f"bit.ly/{''.join(r.choice(chars) for _ in range(7))}"
    if style == 2:
        return f"https://{slug}{r.choice(BAD_KW)}.{r.choice(BAD_TLD)}/{r.choice(BAD_KW)}"
    if style == 3:
        return f"http://{r.randint(11, 223)}.{r.randint(1, 250)}.{r.randint(1, 250)}.{r.randint(1, 250)}/{r.choice(BAD_KW)}"
    return f"tinyurl.com/{r.choice(BAD_KW)}{r.randint(100, 999)}"


def fill(template: str, r: random.Random) -> str:
    amt = r.choice([4500, 9800, 15000, 25000, 49999, 75000, 250000, 500000, 2500000])
    values = {
        "bank": r.choice(BANKS),
        "amt": f"{amt:,}",
        "fee": r.choice(["999", "1,500", "2,999", "4,500", "8,000"]),
        "bal": f"{r.randint(2000, 400000):,}",
        "phone": rand_phone(r),
        "badlink": rand_badlink(r),
        "goodlink": r.choice(GOOD_LINKS),
        "upi": f"{r.choice(['rahul','amit','sunita','vikram','help','refund'])}{r.randint(10, 99)}@{r.choice(UPI_HANDLES)}",
        "otp": str(r.randint(100000, 999999)),
        "acct": str(r.randint(1000, 9999)),
        "hrs": r.choice(["2", "3", "6", "12", "24"]),
        "pct": r.choice(["25", "30", "40", "50", "100"]),
        "days": r.choice(["7", "10", "15", "30"]),
        "date": f"{r.randint(1, 28)}-{r.randint(1, 12):02d}-2026",
        "month": r.choice(MONTHS),
        "time": f"{r.randint(9, 17)}:{r.choice(['00', '30'])}",
        "name": r.choice(NAMES),
        "service": r.choice(SERVICES),
        "order": str(r.randint(100000, 999999)),
        "store": r.choice(STORES),
    }
    out = template
    for k, v in values.items():
        out = out.replace("{" + k + "}", v)
    return out


# --------------------------------------------------------------------------
# SCAM templates:  category -> language -> [templates]
# --------------------------------------------------------------------------
SCAM = {
    "kyc_block": {
        "en": [
            "Dear customer, your {bank} account will be BLOCKED today. Update your KYC immediately: {badlink}",
            "URGENT: {bank} KYC expired. Your account will be suspended in {hrs} hours. Click {badlink} to verify PAN and Aadhaar now.",
        ],
        "hinglish": ["Priya grahak, aapka {bank} account aaj raat band ho jayega. KYC update karne ke liye abhi click karein: {badlink}"],
        "hi": ["प्रिय ग्राहक, आपका {bank} खाता आज बंद कर दिया जाएगा। KYC अपडेट करने के लिए तुरंत यहाँ क्लिक करें: {badlink}"],
        "mr": ["प्रिय ग्राहक, तुमचे {bank} खाते आज बंद होईल. KYC अपडेट करण्यासाठी त्वरित येथे क्लिक करा: {badlink}"],
    },
    "otp_request": {
        "en": [
            "This is {bank} customer care. We have sent a code to your phone. Please tell us the OTP to stop the unauthorised transaction of Rs {amt}.",
            "Sir, I am calling from {bank}. Your card is blocked. Share the 6 digit OTP and your card number to reactivate it.",
        ],
        "hinglish": ["Main {bank} se bol raha hoon. Aapke phone par OTP aaya hai, woh batayiye warna aapka account freeze ho jayega."],
        "hi": ["मैं {bank} से बोल रहा हूँ। आपके फ़ोन पर एक OTP आया है, कृपया उसे बताइए वरना आपका खाता फ्रीज़ हो जाएगा।"],
        "mr": ["मी {bank} मधून बोलतोय. तुमच्या फोनवर आलेला OTP सांगा, नाहीतर तुमचे खाते गोठवले जाईल."],
    },
    "digital_arrest": {
        "en": [
            "This is an officer from the Cyber Crime branch. A parcel in your name contains illegal items. You are under digital arrest. Do not disconnect this video call or tell anyone.",
            "Your Aadhaar is linked to a money laundering case. CBI will arrest you today. Transfer Rs {amt} to the safe RBI account for verification.",
        ],
        "hinglish": ["Aapke naam par ek parcel pakda gaya hai jisme drugs mile hain. Aap digital arrest mein hain. Kisi ko mat batana aur call mat kaatna."],
        "hi": ["आपके नाम से एक पार्सल पकड़ा गया है जिसमें अवैध सामान मिला है। आप डिजिटल अरेस्ट में हैं। किसी को न बताएं और कॉल न काटें।"],
        "mr": ["तुमच्या नावावर आलेल्या पार्सलमध्ये बेकायदेशीर वस्तू सापडल्या आहेत. तुम्ही डिजिटल अरेस्टमध्ये आहात. कोणालाही सांगू नका आणि कॉल कट करू नका."],
    },
    "upi_collect": {
        "en": [
            "You have received Rs {amt} from the refund department. Approve the collect request and enter your UPI PIN to receive the money.",
            "Sorry sir, I sent Rs {amt} to your UPI by mistake. Please send it back to {upi} immediately.",
        ],
        "hinglish": ["Aapke account mein Rs {amt} bheje gaye hain. Paisa lene ke liye request accept karein aur apna UPI PIN daalein."],
        "hi": ["आपके खाते में Rs {amt} भेजे गए हैं। पैसे पाने के लिए रिक्वेस्ट स्वीकार करें और अपना UPI पिन डालें।"],
        "mr": ["तुमच्या खात्यात Rs {amt} पाठवले आहेत. पैसे मिळवण्यासाठी रिक्वेस्ट स्वीकारा आणि तुमचा UPI पिन टाका."],
    },
    "lottery_prize": {
        "en": [
            "Congratulations! You have won Rs {amt} in the KBC lucky draw. Pay a processing fee of Rs {fee} to claim your prize. Call {phone}.",
            "You are the lucky winner of a free gift voucher worth Rs {amt}. Claim now {badlink} offer expires today.",
        ],
        "hinglish": ["Badhai ho! Aapne KBC lucky draw mein Rs {amt} jeete hain. Inaam lene ke liye Rs {fee} processing fee jama karein. Sampark: {phone}"],
        "hi": ["बधाई हो! आपने KBC लकी ड्रॉ में Rs {amt} जीते हैं। इनाम पाने के लिए Rs {fee} प्रोसेसिंग शुल्क जमा करें। संपर्क करें: {phone}"],
        "mr": ["अभिनंदन! तुम्ही KBC लकी ड्रॉमध्ये Rs {amt} जिंकले आहेत. बक्षीस मिळवण्यासाठी Rs {fee} प्रक्रिया शुल्क भरा. संपर्क: {phone}"],
    },
    "electricity_cut": {
        "en": [
            "Dear consumer, your electricity connection will be disconnected tonight at 9:30 PM due to unpaid bill. Call {phone} immediately and update your bill.",
            "Final notice: power supply will be cut today. Pay pending amount via {badlink} to avoid disconnection.",
        ],
        "hinglish": ["Priya upbhokta, bijli bill update na hone ki wajah se aaj raat 9:30 baje aapka connection kat jayega. Turant is number par sampark karein: {phone}"],
        "hi": ["प्रिय उपभोक्ता, बिजली बिल अपडेट न होने के कारण आज रात 9:30 बजे आपका कनेक्शन काट दिया जाएगा। तुरंत इस नंबर पर संपर्क करें: {phone}"],
        "mr": ["प्रिय ग्राहक, वीज बिल अपडेट न केल्यामुळे आज रात्री 9:30 वाजता तुमचे वीज कनेक्शन तोडले जाईल. त्वरित या क्रमांकावर संपर्क करा: {phone}"],
    },
    "tax_refund": {
        "en": [
            "Income Tax Department: you are eligible for a refund of Rs {amt}. Submit your bank details at {badlink} within 24 hours.",
            "Your tax refund of Rs {amt} is approved but failed due to wrong account number. Re-enter your account details here: {badlink}",
        ],
        "hinglish": ["Income Tax vibhag: aapka Rs {amt} ka refund approve hua hai. 24 ghante mein apni bank details yahan bharein: {badlink}"],
        "hi": ["आयकर विभाग: आप Rs {amt} के रिफंड के पात्र हैं। 24 घंटे के भीतर अपनी बैंक जानकारी यहाँ जमा करें: {badlink}"],
        "mr": ["आयकर विभाग: तुम्ही Rs {amt} च्या परताव्यासाठी पात्र आहात. 24 तासांत तुमची बँक माहिती येथे भरा: {badlink}"],
    },
    "family_emergency": {
        "en": [
            "Hello Grandpa, it's me. I am in trouble, I had an accident. Please send Rs {amt} to this number right now and don't tell Mom and Dad.",
            "Hi Dadi, my phone is broken, this is my new number. I am stuck at the police station, please transfer Rs {amt} urgently. Don't tell anyone.",
        ],
        "hinglish": ["Hello Dadaji, main bol raha hoon. Main mushkil mein hoon, accident ho gaya hai. Abhi Rs {amt} bhej do aur Mummy Papa ko mat batana."],
        "hi": ["नमस्ते दादाजी, मैं बोल रहा हूँ। मैं मुसीबत में हूँ, एक्सीडेंट हो गया है। अभी Rs {amt} भेज दीजिए और मम्मी पापा को मत बताना।"],
        "mr": ["नमस्कार आजोबा, मी बोलतोय. मी अडचणीत आहे, अपघात झाला आहे. आत्ता Rs {amt} पाठवा आणि आई बाबांना सांगू नका."],
    },
    "pension_stop": {
        "en": [
            "Your pension will be stopped from next month. Verify your Aadhaar and bank details now at {badlink} to continue receiving pension.",
            "Pension department notice: life certificate not received. Call {phone} today and share your account number or your pension will be cancelled.",
        ],
        "hinglish": ["Aapki pension agle mahine se band ho jayegi. Pension jaari rakhne ke liye abhi Aadhaar aur bank details verify karein: {badlink}"],
        "hi": ["आपकी पेंशन अगले महीने से बंद कर दी जाएगी। पेंशन जारी रखने के लिए अभी आधार और बैंक विवरण सत्यापित करें: {badlink}"],
        "mr": ["तुमची पेन्शन पुढील महिन्यापासून बंद होईल. पेन्शन चालू ठेवण्यासाठी आत्ताच आधार आणि बँक तपशील पडताळा: {badlink}"],
    },
    "parcel_customs": {
        "en": [
            "Your parcel is held at customs. Pay Rs {fee} clearance fee at {badlink} to release it, otherwise it will be returned.",
            "Courier alert: delivery failed due to incomplete address. Pay Rs {fee} redelivery charge here {badlink} within {hrs} hours.",
        ],
        "hinglish": ["Aapka parcel customs mein ruka hai. Chhudane ke liye Rs {fee} clearance fee is link par bharein: {badlink}"],
        "hi": ["आपका पार्सल कस्टम में रोका गया है। छुड़ाने के लिए इस लिंक पर Rs {fee} क्लियरेंस शुल्क भरें: {badlink}"],
        "mr": ["तुमचे पार्सल कस्टममध्ये अडवले आहे. सोडवण्यासाठी या लिंकवर Rs {fee} क्लिअरन्स शुल्क भरा: {badlink}"],
    },
    "fake_investment": {
        "en": [
            "Join our VIP stock tips group. Guaranteed {pct}% returns in {days} days with zero risk. Invest Rs {amt} today. WhatsApp {phone}.",
            "Double your money in {days} days! Limited seats for our trading scheme, assured profit. Pay Rs {amt} now to join.",
        ],
        "hinglish": ["Hamare VIP stock tips group se judein. {days} din mein {pct}% guaranteed return, koi risk nahi. Aaj hi Rs {amt} lagayein. WhatsApp: {phone}"],
        "hi": ["हमारे VIP स्टॉक टिप्स ग्रुप से जुड़ें। {days} दिन में {pct}% गारंटीड रिटर्न, कोई जोखिम नहीं। आज ही Rs {amt} लगाएं। WhatsApp: {phone}"],
        "mr": ["आमच्या VIP स्टॉक टिप्स ग्रुपमध्ये सामील व्हा. {days} दिवसांत {pct}% हमखास परतावा, कोणताही धोका नाही. आजच Rs {amt} गुंतवा. WhatsApp: {phone}"],
    },
    "sim_block": {
        "en": [
            "TRAI notice: your SIM card will be blocked in 2 hours due to illegal activity. Press 9 to speak to an officer.",
            "Your mobile number is linked to fraud and will be disconnected today. Call {phone} to verify your Aadhaar immediately.",
        ],
        "hinglish": ["TRAI notice: aapka SIM card 2 ghante mein block ho jayega kyunki isse illegal activity hui hai. Officer se baat karne ke liye 9 dabayein."],
        "hi": ["TRAI सूचना: अवैध गतिविधि के कारण आपका सिम कार्ड 2 घंटे में बंद कर दिया जाएगा। अधिकारी से बात करने के लिए 9 दबाएं।"],
        "mr": ["TRAI सूचना: बेकायदेशीर कारवाईमुळे तुमचे सिम कार्ड 2 तासांत बंद केले जाईल. अधिकाऱ्याशी बोलण्यासाठी 9 दाबा."],
    },
    "remote_access": {
        "en": [
            "Your computer has a virus. Call Microsoft support {phone}. Install AnyDesk and share the 9 digit code so our engineer can fix it.",
            "Your bank refund is ready. Download QuickSupport app and tell us the code so we can credit the money to your account.",
        ],
        "hinglish": ["Aapke phone mein virus hai. AnyDesk install karein aur 9 digit code batayein taaki hamare engineer ise theek kar sakein."],
        "hi": ["आपके फ़ोन में वायरस है। AnyDesk इंस्टॉल करें और 9 अंकों का कोड बताएं ताकि हमारे इंजीनियर इसे ठीक कर सकें।"],
        "mr": ["तुमच्या फोनमध्ये व्हायरस आहे. AnyDesk इन्स्टॉल करा आणि 9 अंकी कोड सांगा म्हणजे आमचे इंजिनिअर तो दुरुस्त करू शकतील."],
    },
    "insurance_bonus": {
        "en": [
            "Your LIC policy bonus of Rs {amt} is pending. Pay a GST fee of Rs {fee} to release the amount. Call {phone}.",
            "Policy maturity amount Rs {amt} is ready. To receive it, deposit a small registration fee of Rs {fee} today.",
        ],
        "hinglish": ["Aapki LIC policy ka Rs {amt} ka bonus pending hai. Rakam paane ke liye Rs {fee} GST fee jama karein. Call: {phone}"],
        "hi": ["आपकी LIC पॉलिसी का Rs {amt} का बोनस लंबित है। राशि पाने के लिए Rs {fee} GST शुल्क जमा करें। कॉल करें: {phone}"],
        "mr": ["तुमच्या LIC पॉलिसीचा Rs {amt} चा बोनस प्रलंबित आहे. रक्कम मिळवण्यासाठी Rs {fee} GST शुल्क भरा. कॉल करा: {phone}"],
    },
    "card_block": {
        "en": [
            "Your {bank} debit card has been blocked. To unblock, click {badlink} and enter your card number, expiry and CVV.",
            "{bank} ALERT: Rs {amt} spent on your card. If not you, login at {badlink} with your net banking password to cancel.",
        ],
        "hinglish": ["Aapka {bank} debit card block ho gaya hai. Unblock karne ke liye {badlink} par card number, expiry aur CVV daalein."],
        "hi": ["आपका {bank} डेबिट कार्ड ब्लॉक हो गया है। अनब्लॉक करने के लिए {badlink} पर कार्ड नंबर, एक्सपायरी और CVV डालें।"],
        "mr": ["तुमचे {bank} डेबिट कार्ड ब्लॉक झाले आहे. अनब्लॉक करण्यासाठी {badlink} वर कार्ड नंबर, एक्सपायरी आणि CVV टाका."],
    },
    "task_job": {
        "en": [
            "Earn Rs {amt} daily from home by liking videos. No experience needed. Join Telegram {badlink} now, limited seats.",
            "Part time job offer: complete simple online tasks and get paid instantly. Deposit Rs {fee} to unlock your first task. WhatsApp {phone}.",
        ],
        "hinglish": ["Ghar baithe roz Rs {amt} kamayein, bas videos like karein. Koi experience nahi chahiye. Abhi Telegram join karein: {badlink}"],
        "hi": ["घर बैठे रोज़ Rs {amt} कमाएं, बस वीडियो लाइक करें। किसी अनुभव की ज़रूरत नहीं। अभी टेलीग्राम जॉइन करें: {badlink}"],
        "mr": ["घरबसल्या रोज Rs {amt} कमवा, फक्त व्हिडिओ लाईक करा. अनुभवाची गरज नाही. आत्ताच टेलिग्राम जॉईन करा: {badlink}"],
    },
    "fake_customer_care": {
        "en": [
            "Sir your Aadhaar-linked account shows suspicious login. Our senior manager will call you now, please pick up and follow his steps, do not tell the branch.",
            "We detected a fraud on your account. Move your savings to the safe account {upi} to protect it, our bank officer will guide you.",
        ],
        "hinglish": ["Sir aapke account mein suspicious login dikha hai. Apne paise surakshit account {upi} mein transfer karein, hamare officer aapko guide karenge."],
        "hi": ["आपके खाते में संदिग्ध लॉगिन दिखा है। अपनी जमा राशि सुरक्षित खाते {upi} में ट्रांसफर करें, हमारे अधिकारी आपका मार्गदर्शन करेंगे।"],
        "mr": ["तुमच्या खात्यात संशयास्पद लॉगिन दिसले आहे. तुमची बचत सुरक्षित खात्यात {upi} ट्रान्सफर करा, आमचे अधिकारी तुम्हाला मार्गदर्शन करतील."],
    },
}

# --------------------------------------------------------------------------
# SAFE templates (including hard negatives: genuine OTPs, fraud warnings...)
# --------------------------------------------------------------------------
SAFE = {
    "bank_debit_alert": {
        "en": [
            "Rs {amt} debited from your {bank} A/c XX{acct} on {date}. Avl Bal Rs {bal}. If this was not you, contact your branch.",
            "Your {bank} account XX{acct} is debited with Rs {amt} on {date} for UPI payment. Balance Rs {bal}.",
        ],
        "hinglish": ["Aapke {bank} khate XX{acct} se Rs {amt} {date} ko kate gaye. Bachat rashi Rs {bal}."],
        "hi": ["आपके {bank} खाते XX{acct} से Rs {amt} {date} को निकाले गए। शेष राशि Rs {bal}।"],
        "mr": ["तुमच्या {bank} खात्यातून XX{acct} Rs {amt} {date} रोजी वजा झाले. शिल्लक Rs {bal}."],
    },
    "credit_pension": {
        "en": [
            "Your pension for {month} has been credited to A/c XX{acct}. Amount Rs {amt}. Available balance Rs {bal}.",
            "Rs {amt} credited to your {bank} A/c XX{acct} on {date}. Thank you for banking with us.",
        ],
        "hinglish": ["Aapki {month} ki pension A/c XX{acct} mein jama ho gayi hai. Rashi Rs {amt}."],
        "hi": ["आपकी {month} की पेंशन खाते XX{acct} में जमा कर दी गई है। राशि Rs {amt}।"],
        "mr": ["तुमची {month} ची पेन्शन खात्यात XX{acct} जमा झाली आहे. रक्कम Rs {amt}."],
    },
    "genuine_otp": {
        "en": [
            "{otp} is your OTP for {service} login. Valid for 10 minutes. Do not share this OTP with anyone.",
            "{otp} is the OTP for your transaction of Rs {amt} at {service}. {bank} never asks for your OTP. Do not share it.",
        ],
        "hinglish": ["{otp} aapka {service} OTP hai. Ise kisi ke saath share na karein. 10 minute tak valid."],
        "hi": ["{otp} आपका {service} OTP है। इसे किसी के साथ साझा न करें। 10 मिनट के लिए मान्य।"],
        "mr": ["{otp} हा तुमचा {service} OTP आहे. तो कोणाशीही शेअर करू नका. 10 मिनिटांसाठी वैध."],
    },
    "family_chat": {
        "en": [
            "Dadi, we will reach home by 6 pm on Sunday. Please keep dinner ready. Love you!",
            "Papa, I have sent the money for your medicines to your account. Please check the app and call me when free.",
        ],
        "hinglish": ["Dadi, hum Sunday ko shaam 6 baje tak ghar pahunch jayenge. Khana ready rakhna. Pranam!"],
        "hi": ["दादी, हम रविवार को शाम 6 बजे तक घर पहुँच जाएंगे। खाना तैयार रखिए। प्रणाम!"],
        "mr": ["आजी, आम्ही रविवारी संध्याकाळी 6 वाजेपर्यंत घरी पोहोचू. जेवण तयार ठेवा. नमस्कार!"],
    },
    "delivery_update": {
        "en": [
            "Your order #{order} from {service} has been shipped and will arrive by {date}. Track it in the app.",
            "Out for delivery: your package #{order} will reach you today between 2 PM and 6 PM. Thank you for shopping with us.",
        ],
        "hinglish": ["Aapka {service} order #{order} ship ho gaya hai aur {date} tak pahunch jayega. App mein track karein."],
        "hi": ["आपका {service} ऑर्डर #{order} भेज दिया गया है और {date} तक पहुँच जाएगा। ऐप में ट्रैक करें।"],
        "mr": ["तुमची {service} ऑर्डर #{order} पाठवली आहे आणि {date} पर्यंत पोहोचेल. अॅपमध्ये ट्रॅक करा."],
    },
    "appointment": {
        "en": [
            "Reminder: you have an appointment with Dr. {name} at {time} on {date} at City Hospital. Please carry your previous reports.",
            "Your blood test report is ready. You can collect it from the lab between 9 AM and 5 PM.",
        ],
        "hinglish": ["Yaad dilana: Dr. {name} ke saath aapki appointment {date} ko {time} baje hai. Purani reports saath layein."],
        "hi": ["अनुस्मारक: Dr. {name} के साथ आपकी अपॉइंटमेंट {date} को {time} बजे है। कृपया पुरानी रिपोर्ट साथ लाएं।"],
        "mr": ["स्मरणपत्र: Dr. {name} यांच्यासोबत तुमची अपॉइंटमेंट {date} रोजी {time} वाजता आहे. कृपया जुने रिपोर्ट सोबत आणा."],
    },
    "bill_reminder": {
        "en": [
            "Your electricity bill of Rs {amt} for {month} is generated. Due date {date}. You can pay on the official app or at the nearest office.",
            "Your broadband bill of Rs {amt} is due on {date}. Pay using the official website {goodlink} or ignore if already paid.",
        ],
        "hinglish": ["Aapka {month} ka bijli bill Rs {amt} bana hai. Antim tithi {date}. Official app ya najdiki office mein bhugtan karein."],
        "hi": ["आपका {month} का बिजली बिल Rs {amt} बन गया है। अंतिम तिथि {date}। आधिकारिक ऐप या नज़दीकी कार्यालय में भुगतान करें।"],
        "mr": ["तुमचे {month} चे वीज बिल Rs {amt} तयार झाले आहे. शेवटची तारीख {date}. अधिकृत अॅपवर किंवा जवळच्या कार्यालयात भरा."],
    },
    "family_money": {
        "en": [
            "Beta, I transferred Rs {amt} to your account for the {service} bill. Please check once and call me in the evening.",
            "Mummy, I have sent you the money for groceries. Check your account and tell me if it has not come.",
            "Papa, I paid your hospital bill online today. The receipt is in your WhatsApp. Take care and rest well.",
            "Hi Nani, I booked your train tickets for {date}. Sending you the details on the family group.",
        ],
        "hinglish": [
            "Beta, maine tumhare account mein Rs {amt} bhej diye hain {service} bill ke liye. Ek baar check kar lena aur shaam ko call karna.",
            "Mummy, maine aapko dawai ke paise bhej diye hain. Account check kar lijiye, na aaye to bataiye.",
        ],
        "hi": ["बेटा, मैंने तुम्हारे खाते में Rs {amt} भेज दिए हैं {service} बिल के लिए। एक बार देख लेना और शाम को फ़ोन करना।"],
        "mr": ["बाळा, मी तुझ्या खात्यात Rs {amt} पाठवले आहेत {service} बिलासाठी. एकदा बघ आणि संध्याकाळी फोन कर."],
    },
    "greeting": {
        "en": [
            "Wishing you and your family a very happy Diwali! May this festival bring health and joy.",
            "Good morning! Hope you are keeping well. Do not forget your evening walk today.",
        ],
        "hinglish": ["Aapko aur aapke parivar ko Diwali ki bahut bahut shubhkamnayein! Swasth rahein."],
        "hi": ["आपको और आपके परिवार को दीपावली की हार्दिक शुभकामनाएँ! स्वस्थ रहें।"],
        "mr": ["तुम्हाला आणि तुमच्या कुटुंबाला दिवाळीच्या हार्दिक शुभेच्छा! निरोगी रहा."],
    },
    "medicine_reminder": {
        "en": [
            "Reminder: take your BP tablet after breakfast. Next doctor visit on {date}.",
            "Your prescription refill is ready at {store}. Please collect it this week.",
        ],
        "hinglish": ["Yaad dilana: nashte ke baad BP ki goli lein. Agli doctor visit {date} ko hai."],
        "hi": ["अनुस्मारक: नाश्ते के बाद बीपी की गोली लें। अगली डॉक्टर विज़िट {date} को है।"],
        "mr": ["स्मरणपत्र: नाश्त्यानंतर बीपीची गोळी घ्या. पुढील डॉक्टर भेट {date} रोजी आहे."],
    },
    "society_notice": {
        "en": [
            "Society meeting on Sunday at 11 AM in the club house. Water supply will be off tomorrow from 10 AM to 12 noon.",
            "Free health check-up camp at the community hall on Saturday 9 AM to 1 PM. All senior citizens are welcome.",
        ],
        "hinglish": ["Society ki meeting Sunday ko subah 11 baje club house mein hai. Kal 10 se 12 baje paani nahi aayega."],
        "hi": ["सोसायटी की बैठक रविवार को सुबह 11 बजे क्लब हाउस में है। कल सुबह 10 से 12 बजे तक पानी बंद रहेगा।"],
        "mr": ["सोसायटीची बैठक रविवारी सकाळी 11 वाजता क्लब हाऊसमध्ये आहे. उद्या सकाळी 10 ते 12 पाणी बंद राहील."],
    },
    "store_promo": {
        "en": [
            "Weekend offer: flat 20% off on groceries at {store}. Visit the store or order in the app. T&C apply.",
            "Thank you for shopping at {store}. Your bill of Rs {amt} is saved. Rate your experience in the app.",
        ],
        "hinglish": ["Weekend offer: {store} par grocery par 20% ki chhoot. Store par aayein ya app se order karein."],
        "hi": ["वीकेंड ऑफर: {store} पर किराने के सामान पर 20% की छूट। स्टोर पर आएं या ऐप से ऑर्डर करें।"],
        "mr": ["वीकेंड ऑफर: {store} मध्ये किराणा मालावर 20% सूट. दुकानात या किंवा अॅपवरून ऑर्डर करा."],
    },
    "fraud_warning": {
        "en": [
            "Beware of fraud: never share your OTP, PIN or CVV with anyone. {bank} will never call to ask for them.",
            "Safety tip from {bank}: do not click on links in unknown messages. Report suspicious calls on 1930.",
        ],
        "hinglish": ["Dhokhadhadi se savdhan: apna OTP, PIN ya CVV kisi ko na batayein. {bank} kabhi call karke yeh nahi maangta."],
        "hi": ["धोखाधड़ी से सावधान: अपना OTP, पिन या CVV किसी को न बताएं। {bank} कभी फ़ोन करके ये नहीं माँगता।"],
        "mr": ["फसवणुकीपासून सावध रहा: तुमचा OTP, पिन किंवा CVV कोणालाही सांगू नका. {bank} कधीही फोन करून हे मागत नाही."],
    },
    "emi_reminder": {
        "en": [
            "Your EMI of Rs {amt} is due on {date}. Please keep sufficient balance in your account. Ignore if already paid.",
            "Your loan statement for {month} is available in the official app. No action is needed.",
        ],
        "hinglish": ["Aapki Rs {amt} ki EMI {date} ko deya hai. Kripya khate mein paryapt balance rakhein. Pehle se bhara ho to ignore karein."],
        "hi": ["आपकी Rs {amt} की EMI {date} को देय है। कृपया खाते में पर्याप्त शेष रखें। पहले से भरी हो तो अनदेखा करें।"],
        "mr": ["तुमचा Rs {amt} चा EMI {date} रोजी देय आहे. कृपया खात्यात पुरेशी शिल्लक ठेवा. आधीच भरला असल्यास दुर्लक्ष करा."],
    },
    "clinic_call": {
        "en": [
            "Hello, I am calling from the clinic to confirm your appointment tomorrow at 11 AM. Please call back on the clinic number if you want to reschedule.",
            "Namaste, this is the pharmacy. Your medicines are ready, we can deliver them to your home today. You can pay cash on delivery.",
        ],
        "hinglish": ["Namaste, main clinic se bol raha hoon. Kal subah 11 baje ki aapki appointment confirm karni thi."],
        "hi": ["नमस्ते, मैं क्लिनिक से बोल रहा हूँ। कल सुबह 11 बजे की आपकी अपॉइंटमेंट की पुष्टि करनी थी।"],
        "mr": ["नमस्कार, मी क्लिनिकमधून बोलतोय. उद्या सकाळी 11 वाजताच्या तुमच्या अपॉइंटमेंटची खात्री करायची होती."],
    },
    "official_service": {
        "en": [
            "Your Aadhaar address update request has been received. Check the status at {goodlink}. No payment is required.",
            "Your train ticket PNR is confirmed for {date}. Check details on the official IRCTC app. Have a safe journey.",
        ],
        "hinglish": ["Aapka Aadhaar address update request mil gaya hai. Status official site par dekhein. Koi bhugtan zaruri nahi."],
        "hi": ["आपका आधार पता अपडेट अनुरोध प्राप्त हो गया है। स्थिति आधिकारिक वेबसाइट पर देखें। कोई भुगतान आवश्यक नहीं।"],
        "mr": ["तुमची आधार पत्ता अद्ययावत करण्याची विनंती मिळाली आहे. स्थिती अधिकृत वेबसाइटवर पहा. कोणतेही पैसे भरण्याची गरज नाही."],
    },
}

# --------------------------------------------------------------------------
# Noise
# --------------------------------------------------------------------------
PREFIXES = ["", "", "", "", "FWD: ", "Fwd: ", "Important! ", "Sir, ", "Madam, ", "FYI ", "Please note: "]
SUFFIXES = ["", "", "", "", " Regards", " Thank you", " Team", " !!", " 🙏", " 📢", " ⚠️"]


def add_noise(text: str, r: random.Random) -> str:
    if r.random() < 0.15:
        text = text.upper() if text.isascii() else text
    elif r.random() < 0.15:
        text = text.lower()
    if r.random() < 0.20 and len(text) > 20:                # typo: drop a character
        i = r.randint(3, len(text) - 3)
        text = text[:i] + text[i + 1:]
    if r.random() < 0.10:                                    # doubled spaces
        text = text.replace(" ", "  ", 2)
    return r.choice(PREFIXES) + text + r.choice(SUFFIXES)


def build_rows() -> list[dict]:
    r = random.Random(SEED)
    rows: list[dict] = []
    for label, bank in ((1, SCAM), (0, SAFE)):
        for category, langs in bank.items():
            for lang, templates in langs.items():
                for i, tpl in enumerate(templates):
                    tid = f"{'scam' if label else 'safe'}-{category}-{lang}-{i}"
                    seen = set()
                    for _ in range(SAMPLES_PER_TEMPLATE * 3):
                        if len(seen) >= SAMPLES_PER_TEMPLATE:
                            break
                        text = add_noise(fill(tpl, r), r)
                        if text in seen:
                            continue
                        seen.add(text)
                        rows.append({"text": text, "label": label, "category": category,
                                     "language": lang, "template_id": tid})
    return rows


def assign_split(rows: list[dict]) -> None:
    """Hold out ~25% of templates (per label + language) as an unseen test set."""
    r = random.Random(SEED + 1)
    groups: dict[tuple, list[str]] = {}
    for row in rows:
        groups.setdefault((row["label"], row["language"]), [])
        if row["template_id"] not in groups[(row["label"], row["language"])]:
            groups[(row["label"], row["language"])].append(row["template_id"])
    test_ids: set[str] = set()
    for key, ids in groups.items():
        r.shuffle(ids)
        n_test = max(1, round(len(ids) * 0.25))
        test_ids.update(ids[:n_test])
    for row in rows:
        row["split"] = "test" if row["template_id"] in test_ids else "train"


def main() -> None:
    rows = build_rows()
    assign_split(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["text", "label", "category", "language", "template_id", "split"])
        w.writeheader()
        w.writerows(rows)
    n_scam = sum(r["label"] for r in rows)
    n_test = sum(r["split"] == "test" for r in rows)
    print(f"Wrote {len(rows)} rows to {OUT}  (scam={n_scam}, safe={len(rows) - n_scam}, test={n_test})")


if __name__ == "__main__":
    main()
