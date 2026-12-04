/* UI strings: English, Hindi, Marathi.  Server-generated text (verdicts, reasons, advice)
   comes translated from the API; this file covers everything else. */
(function () {
  "use strict";

  var S = {
    en: {
      skip: "Skip to content",
      "tab.check": "Check", "tab.lookup": "Number / link", "tab.learn": "Learn", "tab.family": "Family",
      "check.title": "Got a message you are unsure about?",
      "check.lead": "Paste it here. We will tell you if it is a scam, and why.",
      "check.label": "The message",
      "check.placeholder": "Paste the SMS, WhatsApp or email text here",
      "check.speak": "Speak it", "check.stop": "Stop", "check.listening": "Listening... read the message aloud.",
      "check.nomic": "Voice input does not work in this browser. Please type or paste the message.",
      "check.micdenied": "Microphone is blocked. Allow it in the browser settings, or type the message.",
      "check.paste": "Paste", "check.nopaste": "Could not paste automatically. Press and hold in the box and choose Paste.",
      "check.clear": "Clear",
      "check.go": "Is this safe?", "check.checking": "Checking...",
      "check.try": "Try an example",
      "check.empty": "Please paste or type a message first.",
      "check.fail": "Something went wrong. Check your internet and try again.",
      "result.risk": "Scam risk", "result.low": "Low", "result.mid": "Medium", "result.high": "High",
      "result.type": "Looks like", "result.why": "Why we think so", "result.todo": "What to do now",
      "result.links": "Links in the message", "result.report": "Report this scam", "result.reported": "Thank you. Reported.",
      "result.share": "Show to family", "result.copied": "Copied. Paste it into a message to your family.",
      "result.alerted": "We have alerted {name}.", "result.alerted_log": "{name} will see this on the Family page.",
      "result.nofamily": "Tip: add a family member on the Family tab and we will alert them about dangerous messages.",
      "result.official": "Official website", "result.helpline": "Lost money? Call 1930 now.",
      "lookup.title": "Check a number, UPI ID or link",
      "lookup.lead": "Someone called or sent you something? Type it here before you reply or pay.",
      "lookup.label": "Phone number, UPI ID or web link", "lookup.go": "Check this",
      "lookup.empty": "Type a phone number, UPI ID or link first.",
      "lookup.report": "Report this", "lookup.type.phone": "Phone number", "lookup.type.upi": "UPI ID", "lookup.type.url": "Web link",
      "lookup.unknown": "Not known yet",
      "learn.title": "Scams to watch out for", "learn.lead": "Short and simple. Read one a day.",
      "learn.spot": "How to spot it", "learn.do": "What to do",
      "learn.lost": "Already lost money or shared details?",
      "learn.lost2": "Call the cybercrime helpline right now, then report at cybercrime.gov.in",
      "family.title": "Tell a family member",
      "family.lead": "If a message looks dangerous, we can alert someone you trust so they can help you.",
      "family.yourname": "Your name", "family.gname": "Family member's name",
      "family.gphone": "Their mobile number", "family.gemail": "Their email (optional)",
      "family.save": "Save and connect",
      "family.done": "Connected. Alerts will go to your family member.",
      "family.codeintro": "Give them this family code. They use it on the Family page to see your checks.",
      "family.open": "Open the family page", "family.change": "Use a different family member",
      "family.need": "Please enter your name and your family member's name.",
      "family.contact": "Please give a mobile number or an email so we can reach them.",
      /* guardian page */
      "g.title": "Family page", "g.lead": "Enter the family code your parent or grandparent gave you.",
      "g.code": "Family code", "g.open": "Open", "g.back": "Back to the app",
      "g.hello": "Protecting {name}", "g.since": "Connected since {date}",
      "g.scam": "Dangerous", "g.doubtful": "Doubtful", "g.safe": "Safe",
      "g.totals": "All checks so far", "g.last14": "Last 14 days", "g.recent": "Recent checks",
      "g.alerts": "Alerts sent to you", "g.empty": "No checks yet. When {name} checks a message, it appears here.",
      "g.noalerts": "No alerts yet.", "g.all": "All", "g.kind.message": "Message", "g.kind.lookup": "Number / link",
      "g.alerted": "You were alerted", "g.top": "Most common scam types",
      "g.ch.log": "Saved here (email and SMS are not set up on this server)", "g.ch.email": "Sent by email", "g.ch.sms": "Sent by SMS",
      "g.failed": "Could not send",
      "g.tips.title": "If you see a dangerous alert",
      "g.tips.1": "Call them straight away, kindly. Do not blame them.",
      "g.tips.2": "Ask if they shared an OTP, PIN or sent money. If yes, call the bank and 1930 at once.",
      "g.tips.3": "Agree on a family code word that any real emergency call must include.",
      "g.refresh": "Refresh", "g.updated": "Updated {time}",
      "g.err": "That family code was not found. Check it and try again.",
      "g.chart": "Checks per day"
    },
    hi: {
      skip: "सीधे सामग्री पर जाएं",
      "tab.check": "जाँचें", "tab.lookup": "नंबर / लिंक", "tab.learn": "सीखें", "tab.family": "परिवार",
      "check.title": "कोई संदेश संदिग्ध लग रहा है?",
      "check.lead": "उसे यहाँ चिपकाएं। हम बताएंगे कि यह ठगी है या नहीं, और क्यों।",
      "check.label": "संदेश",
      "check.placeholder": "SMS, व्हाट्सऐप या ईमेल का संदेश यहाँ चिपकाएं",
      "check.speak": "बोलकर बताएं", "check.stop": "रुकें", "check.listening": "सुन रहे हैं... संदेश ज़ोर से पढ़िए।",
      "check.nomic": "इस ब्राउज़र में आवाज़ से लिखना काम नहीं करता। कृपया संदेश टाइप करें या चिपकाएं।",
      "check.micdenied": "माइक्रोफ़ोन बंद है। ब्राउज़र सेटिंग में अनुमति दें, या संदेश टाइप करें।",
      "check.paste": "चिपकाएं", "check.nopaste": "अपने-आप चिपक नहीं पाया। बॉक्स में उँगली दबाए रखें और चिपकाएं चुनें।",
      "check.clear": "मिटाएं",
      "check.go": "क्या यह सुरक्षित है?", "check.checking": "जाँच रहे हैं...",
      "check.try": "एक उदाहरण देखें",
      "check.empty": "पहले कोई संदेश चिपकाएं या टाइप करें।",
      "check.fail": "कुछ गड़बड़ हुई। इंटरनेट जाँचें और फिर कोशिश करें।",
      "result.risk": "ठगी का खतरा", "result.low": "कम", "result.mid": "मध्यम", "result.high": "अधिक",
      "result.type": "यह लगता है", "result.why": "हमें ऐसा क्यों लगता है", "result.todo": "अब क्या करें",
      "result.links": "संदेश में दिए लिंक", "result.report": "इस ठगी की रिपोर्ट करें", "result.reported": "धन्यवाद। रिपोर्ट हो गई।",
      "result.share": "परिवार को दिखाएं", "result.copied": "कॉपी हो गया। इसे अपने परिवार को संदेश में भेजें।",
      "result.alerted": "हमने {name} को सूचित कर दिया है।", "result.alerted_log": "{name} इसे परिवार पेज पर देख सकेंगे।",
      "result.nofamily": "सुझाव: परिवार टैब में किसी परिजन को जोड़ें, हम खतरनाक संदेशों पर उन्हें सूचित करेंगे।",
      "result.official": "आधिकारिक वेबसाइट", "result.helpline": "पैसे गँवा दिए? अभी 1930 पर कॉल करें।",
      "lookup.title": "नंबर, UPI ID या लिंक जाँचें",
      "lookup.lead": "किसी ने कॉल किया या कुछ भेजा? जवाब देने या भुगतान करने से पहले यहाँ लिखें।",
      "lookup.label": "फ़ोन नंबर, UPI ID या वेब लिंक", "lookup.go": "इसे जाँचें",
      "lookup.empty": "पहले कोई फ़ोन नंबर, UPI ID या लिंक लिखें।",
      "lookup.report": "इसकी रिपोर्ट करें", "lookup.type.phone": "फ़ोन नंबर", "lookup.type.upi": "UPI ID", "lookup.type.url": "वेब लिंक",
      "lookup.unknown": "अभी जानकारी नहीं",
      "learn.title": "इन ठगियों से सावधान रहें", "learn.lead": "छोटा और सरल। रोज़ एक पढ़ें।",
      "learn.spot": "कैसे पहचानें", "learn.do": "क्या करें",
      "learn.lost": "पैसे गँवा दिए या जानकारी दे दी?",
      "learn.lost2": "अभी साइबर अपराध हेल्पलाइन पर कॉल करें, फिर cybercrime.gov.in पर रिपोर्ट करें",
      "family.title": "परिवार के किसी सदस्य को बताएं",
      "family.lead": "यदि कोई संदेश खतरनाक लगे तो हम आपके किसी भरोसेमंद व्यक्ति को सूचित कर सकते हैं ताकि वे आपकी मदद करें।",
      "family.yourname": "आपका नाम", "family.gname": "परिजन का नाम",
      "family.gphone": "उनका मोबाइल नंबर", "family.gemail": "उनका ईमेल (वैकल्पिक)",
      "family.save": "सहेजें और जोड़ें",
      "family.done": "जुड़ गया। सूचनाएं आपके परिजन को जाएंगी।",
      "family.codeintro": "उन्हें यह पारिवारिक कोड दें। वे इसे परिवार पेज पर डालकर आपकी जाँचें देख सकते हैं।",
      "family.open": "परिवार पेज खोलें", "family.change": "दूसरे परिजन को जोड़ें",
      "family.need": "कृपया अपना नाम और परिजन का नाम लिखें।",
      "family.contact": "कृपया मोबाइल नंबर या ईमेल दें ताकि हम उनसे संपर्क कर सकें।",
      "g.title": "परिवार पेज", "g.lead": "आपके माता-पिता या दादा-दादी ने जो पारिवारिक कोड दिया है, वह डालें।",
      "g.code": "पारिवारिक कोड", "g.open": "खोलें", "g.back": "ऐप पर वापस जाएं",
      "g.hello": "{name} की सुरक्षा", "g.since": "{date} से जुड़े हैं",
      "g.scam": "खतरनाक", "g.doubtful": "संदिग्ध", "g.safe": "सुरक्षित",
      "g.totals": "अब तक की सभी जाँचें", "g.last14": "पिछले 14 दिन", "g.recent": "हाल की जाँचें",
      "g.alerts": "आपको भेजी गई सूचनाएं", "g.empty": "अभी कोई जाँच नहीं। जब {name} कोई संदेश जाँचेंगे तो वह यहाँ दिखेगा।",
      "g.noalerts": "अभी कोई सूचना नहीं।", "g.all": "सभी", "g.kind.message": "संदेश", "g.kind.lookup": "नंबर / लिंक",
      "g.alerted": "आपको सूचित किया गया", "g.top": "सबसे आम ठगी के प्रकार",
      "g.ch.log": "यहाँ सहेजा गया (इस सर्वर पर ईमेल और SMS चालू नहीं हैं)", "g.ch.email": "ईमेल से भेजा गया", "g.ch.sms": "SMS से भेजा गया",
      "g.failed": "भेज नहीं पाए",
      "g.tips.title": "खतरनाक सूचना मिले तो",
      "g.tips.1": "तुरंत प्यार से उन्हें कॉल करें। उन्हें दोष न दें।",
      "g.tips.2": "पूछें कि क्या उन्होंने OTP, पिन बताया या पैसे भेजे। यदि हाँ, तो तुरंत बैंक और 1930 पर कॉल करें।",
      "g.tips.3": "परिवार में एक गुप्त शब्द तय करें जो हर असली आपात कॉल में बोला जाए।",
      "g.refresh": "ताज़ा करें", "g.updated": "{time} को अपडेट",
      "g.err": "वह पारिवारिक कोड नहीं मिला। जाँचकर फिर कोशिश करें।",
      "g.chart": "प्रति दिन जाँचें"
    },
    mr: {
      skip: "थेट मजकुराकडे जा",
      "tab.check": "तपासा", "tab.lookup": "नंबर / लिंक", "tab.learn": "शिका", "tab.family": "कुटुंब",
      "check.title": "एखादा संदेश संशयास्पद वाटतोय?",
      "check.lead": "तो इथे पेस्ट करा. ही फसवणूक आहे का आणि का, ते आम्ही सांगू.",
      "check.label": "संदेश",
      "check.placeholder": "SMS, व्हॉट्सअॅप किंवा ईमेलचा मजकूर इथे पेस्ट करा",
      "check.speak": "बोलून सांगा", "check.stop": "थांबा", "check.listening": "ऐकत आहे... संदेश मोठ्याने वाचा.",
      "check.nomic": "या ब्राउझरमध्ये आवाजाने लिहिणे चालत नाही. कृपया संदेश टाइप करा किंवा पेस्ट करा.",
      "check.micdenied": "मायक्रोफोन बंद आहे. ब्राउझर सेटिंगमध्ये परवानगी द्या किंवा संदेश टाइप करा.",
      "check.paste": "पेस्ट करा", "check.nopaste": "आपोआप पेस्ट झाले नाही. बॉक्समध्ये बोट दाबून ठेवा आणि पेस्ट निवडा.",
      "check.clear": "पुसा",
      "check.go": "हे सुरक्षित आहे का?", "check.checking": "तपासत आहे...",
      "check.try": "एक उदाहरण पहा",
      "check.empty": "आधी संदेश पेस्ट करा किंवा टाइप करा.",
      "check.fail": "काहीतरी चुकले. इंटरनेट तपासा आणि पुन्हा प्रयत्न करा.",
      "result.risk": "फसवणुकीचा धोका", "result.low": "कमी", "result.mid": "मध्यम", "result.high": "जास्त",
      "result.type": "हे वाटते", "result.why": "आम्हाला असे का वाटते", "result.todo": "आता काय करावे",
      "result.links": "संदेशातील लिंक", "result.report": "या फसवणुकीची तक्रार करा", "result.reported": "धन्यवाद. तक्रार नोंदवली.",
      "result.share": "कुटुंबाला दाखवा", "result.copied": "कॉपी झाले. हे तुमच्या कुटुंबाला संदेशात पाठवा.",
      "result.alerted": "आम्ही {name} यांना कळवले आहे.", "result.alerted_log": "{name} हे कुटुंब पानावर पाहू शकतील.",
      "result.nofamily": "सूचना: कुटुंब टॅबमध्ये एका नातेवाईकाला जोडा, धोकादायक संदेशांबद्दल आम्ही त्यांना कळवू.",
      "result.official": "अधिकृत वेबसाइट", "result.helpline": "पैसे गेले? आत्ताच 1930 वर कॉल करा.",
      "lookup.title": "नंबर, UPI ID किंवा लिंक तपासा",
      "lookup.lead": "कोणी कॉल केला किंवा काही पाठवले? उत्तर देण्यापूर्वी किंवा पैसे भरण्यापूर्वी इथे लिहा.",
      "lookup.label": "फोन नंबर, UPI ID किंवा वेब लिंक", "lookup.go": "हे तपासा",
      "lookup.empty": "आधी फोन नंबर, UPI ID किंवा लिंक लिहा.",
      "lookup.report": "याची तक्रार करा", "lookup.type.phone": "फोन नंबर", "lookup.type.upi": "UPI ID", "lookup.type.url": "वेब लिंक",
      "lookup.unknown": "अजून माहिती नाही",
      "learn.title": "या फसवणुकींपासून सावध रहा", "learn.lead": "छोटे आणि सोपे. रोज एक वाचा.",
      "learn.spot": "कशी ओळखावी", "learn.do": "काय करावे",
      "learn.lost": "पैसे गेले किंवा माहिती दिली?",
      "learn.lost2": "आत्ताच सायबर गुन्हे हेल्पलाइनला कॉल करा, मग cybercrime.gov.in वर तक्रार करा",
      "family.title": "कुटुंबातील एकाला सांगा",
      "family.lead": "एखादा संदेश धोकादायक वाटला तर आम्ही तुमच्या विश्वासू व्यक्तीला कळवू शकतो म्हणजे ते तुम्हाला मदत करू शकतील.",
      "family.yourname": "तुमचे नाव", "family.gname": "नातेवाईकाचे नाव",
      "family.gphone": "त्यांचा मोबाईल नंबर", "family.gemail": "त्यांचा ईमेल (ऐच्छिक)",
      "family.save": "जतन करा आणि जोडा",
      "family.done": "जोडले गेले. सूचना तुमच्या नातेवाईकाला जातील.",
      "family.codeintro": "त्यांना हा कौटुंबिक कोड द्या. ते कुटुंब पानावर टाकून तुमच्या तपासण्या पाहू शकतात.",
      "family.open": "कुटुंब पान उघडा", "family.change": "दुसऱ्या नातेवाईकाला जोडा",
      "family.need": "कृपया तुमचे नाव आणि नातेवाईकाचे नाव लिहा.",
      "family.contact": "कृपया मोबाईल नंबर किंवा ईमेल द्या म्हणजे आम्ही त्यांच्याशी संपर्क साधू शकू.",
      "g.title": "कुटुंब पान", "g.lead": "तुमच्या आई-वडिलांनी किंवा आजी-आजोबांनी दिलेला कौटुंबिक कोड टाका.",
      "g.code": "कौटुंबिक कोड", "g.open": "उघडा", "g.back": "अॅपवर परत जा",
      "g.hello": "{name} यांचे संरक्षण", "g.since": "{date} पासून जोडलेले",
      "g.scam": "धोकादायक", "g.doubtful": "संशयास्पद", "g.safe": "सुरक्षित",
      "g.totals": "आतापर्यंतच्या सर्व तपासण्या", "g.last14": "मागील 14 दिवस", "g.recent": "अलीकडील तपासण्या",
      "g.alerts": "तुम्हाला पाठवलेल्या सूचना", "g.empty": "अजून तपासणी नाही. {name} यांनी संदेश तपासला की तो इथे दिसेल.",
      "g.noalerts": "अजून सूचना नाही.", "g.all": "सर्व", "g.kind.message": "संदेश", "g.kind.lookup": "नंबर / लिंक",
      "g.alerted": "तुम्हाला कळवले गेले", "g.top": "सर्वात सामान्य फसवणुकीचे प्रकार",
      "g.ch.log": "इथे जतन केले (या सर्व्हरवर ईमेल आणि SMS सुरू नाहीत)", "g.ch.email": "ईमेलने पाठवले", "g.ch.sms": "SMS ने पाठवले",
      "g.failed": "पाठवता आले नाही",
      "g.tips.title": "धोकादायक सूचना मिळाली तर",
      "g.tips.1": "लगेच प्रेमाने त्यांना कॉल करा. त्यांना दोष देऊ नका.",
      "g.tips.2": "OTP, पिन सांगितला का किंवा पैसे पाठवले का ते विचारा. असल्यास लगेच बँकेला आणि 1930 ला कॉल करा.",
      "g.tips.3": "कुटुंबात एक गुप्त शब्द ठरवा जो प्रत्येक खऱ्या आणीबाणीच्या कॉलमध्ये असेल.",
      "g.refresh": "ताजे करा", "g.updated": "{time} ला अद्ययावत",
      "g.err": "तो कौटुंबिक कोड सापडला नाही. तपासून पुन्हा प्रयत्न करा.",
      "g.chart": "दररोजच्या तपासण्या"
    }
  };

  var EXAMPLES = {
    en: [
      { label: "Bank KYC message", text: "Dear customer, your SBI account will be BLOCKED today. Update your KYC immediately: http://sbi-kyc-update.xyz/verify" },
      { label: "Call about a parcel", text: "Your Aadhaar is linked to a parcel with illegal items. You are under digital arrest. Do not disconnect this video call or tell anyone." },
      { label: "Normal bank alert", text: "Rs 4,500 debited from your SBI A/c XX1234 on 12-03-2026. Avl Bal Rs 25,000. If this was not you, contact your branch." }
    ],
    hi: [
      { label: "बैंक KYC संदेश", text: "प्रिय ग्राहक, आपका SBI खाता आज बंद कर दिया जाएगा। KYC अपडेट करने के लिए तुरंत यहाँ क्लिक करें: http://sbi-kyc-update.xyz/verify" },
      { label: "पार्सल वाला कॉल", text: "आपके नाम से एक पार्सल पकड़ा गया है जिसमें अवैध सामान मिला है। आप डिजिटल अरेस्ट में हैं। किसी को न बताएं और कॉल न काटें।" },
      { label: "सामान्य बैंक संदेश", text: "आपके SBI खाते XX1234 से Rs 4,500 निकाले गए। शेष राशि Rs 25,000। यदि यह आप नहीं थे तो अपनी शाखा से संपर्क करें।" }
    ],
    mr: [
      { label: "बँक KYC संदेश", text: "प्रिय ग्राहक, तुमचे SBI खाते आज बंद होईल. KYC अपडेट करण्यासाठी त्वरित येथे क्लिक करा: http://sbi-kyc-update.xyz/verify" },
      { label: "पार्सलचा कॉल", text: "तुमच्या नावावर आलेल्या पार्सलमध्ये बेकायदेशीर वस्तू सापडल्या आहेत. तुम्ही डिजिटल अरेस्टमध्ये आहात. कोणालाही सांगू नका आणि कॉल कट करू नका." },
      { label: "सामान्य बँक संदेश", text: "तुमच्या SBI खात्यातून XX1234 Rs 4,500 वजा झाले. शिल्लक Rs 25,000. हे तुम्ही केले नसल्यास शाखेशी संपर्क साधा." }
    ]
  };

  var KEY = "suraksha.lang";
  var lang = "en";
  try {
    var saved = localStorage.getItem(KEY);
    if (saved && S[saved]) lang = saved;
  } catch (e) { /* storage blocked: fall back to English */ }

  var api = {
    get lang() { return lang; },
    t: function (key, vars) {
      var s = (S[lang] && S[lang][key]) || S.en[key] || key;
      if (vars) Object.keys(vars).forEach(function (k) { s = s.replace("{" + k + "}", vars[k]); });
      return s;
    },
    examples: function () { return EXAMPLES[lang] || EXAMPLES.en; },
    apply: function (root) {
      root = root || document;
      root.querySelectorAll("[data-i18n]").forEach(function (el) { el.textContent = api.t(el.getAttribute("data-i18n")); });
      root.querySelectorAll("[data-i18n-ph]").forEach(function (el) { el.setAttribute("placeholder", api.t(el.getAttribute("data-i18n-ph"))); });
      document.documentElement.setAttribute("lang", lang);
      document.querySelectorAll(".lang-btn").forEach(function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-lang") === lang ? "true" : "false");
      });
    },
    set: function (l) {
      if (!S[l]) return;
      lang = l;
      try { localStorage.setItem(KEY, l); } catch (e) { /* ignore */ }
      api.apply();
      document.dispatchEvent(new CustomEvent("langchange", { detail: l }));
    },
    speechLocale: function () { return { en: "en-IN", hi: "hi-IN", mr: "mr-IN" }[lang]; }
  };
  window.I18N = api;
})();
