def eng_to_bodo(text):

    special_dict = {
        "Germany": "जारमानि",
        "mahatma": "महात्मा",
        "gandhi": "गांधी",
        "rabindra": "रवीन्द्र",
        "kolkata": "कोलकाता",
        "mumbai": "मुंबई",
        "bangalore": "बैंगलोर",
        "hyderabad": "हैदराबाद",
        "lucknow": "लखनऊ",
        "varanasi": "वाराणसी",
        "patna": "पटना",
        "ahmedabad": "अहमदाबाद",
        "google": "गूगल",
        "school": "स्कूल",
        "doctor": "डॉक्टर",
        "police": "पुलिस",
        "station": "स्टेशन",
    }

    single_letter_map = {
        "a": "ए", "b": "बी", "c": "सी", "d": "दि", "e": "ई",
        "f": "एफ", "g": "जी", "h": "एच", "i": "आइ", "j": "जे",
        "k": "के", "l": "एल", "m": "एम", "n": "एन", "o": "ओ",
        "p": "पी", "q": "क्यू", "r": "आर", "s": "एस", "t": "टी",
        "u": "यू", "v": "वी", "w": "डब्ल्यू", "x": "एक्स", "y": "वाई", "z": "ज़ेड"
    }

    words = text.split()
    result_words = []

    for word in words:
        low = word.lower()

        # --- CASE 1: special dictionary ---
        if low in special_dict:
            result_words.append(special_dict[low])
            continue

        # --- CASE 2: single letter (upper/lower) ---
        if len(word) == 1 and low in single_letter_map:
            result_words.append(single_letter_map[low])
            continue

        # --- CASE 3: normal transliteration ---
        result_words.append(transliterate_word(word))

    return " ".join(result_words)


def transliterate_word(word):
    # --- special name endings ---
    if word.lower().endswith("as"):
        base = word[:-2]
        return transliterate_word(base) + "ास"

    clusters = {
        "ndra": "न्द्र", "shri": "श्री",
        "tra": "त्र", "dra": "द्र",
        "ksha": "क्ष", "jna": "ज्ञ",
        "lh": "ल्ह",  "tion": "सोन",# Delhi fix
    }

    vowels = {
        "aa": "आ", "ai": "ऐ", "au": "औ",
        "ii": "ई", "ee": "ई",
        "oo": "ऊ", "uu": "ऊ",
        "a": "अ", "i": "इ", "u": "उ", "e": "ए", "o": "ओ",
    }

    matras = {
        "aa": "ा", "ai": "ै", "au": "ौ",
        "ii": "ी", "ee": "ी",
        "oo": "ू", "uu": "ू",
        "i": "ि", "u": "ु", "e": "े", "o": "ो",
        "a": "",  # inherent
    }

    consonants = {
        "k": "क", "kh": "ख", "g": "ग", "gh": "घ",
        "ch": "च", "j": "ज", "t": "त", "th": "थ",
        "d": "द", "dh": "ध", "n": "न", "p": "प",
        "ph": "फ", "b": "ब", "bh": "भ", "m": "म",
        "y": "य", "r": "र", "l": "ल", "v": "व", "w": "व",
        "s": "स", "sh": "श", "h": "ह",
        "z": "ज़", "q": "क़", "x": "क्स"
    }

    text = word.lower()
    result = ""
    i = 0
    while i < len(text):
        # clusters
        matched = False
        for cl in sorted(clusters, key=len, reverse=True):
            if text.startswith(cl, i):
                result += clusters[cl]
                i += len(cl)
                matched = True
                break
        if matched:
            continue

        # consonants
        cons = None
        if text[i:i+2] in consonants:
            cons = consonants[text[i:i+2]]
            i += 2
        elif text[i] in consonants:
            cons = consonants[text[i]]
            i += 1

        if cons:
            v = None
            for vlen in (2,1):
                if i+vlen <= len(text) and text[i:i+vlen] in vowels:
                    v = text[i:i+vlen]
                    i += vlen
                    break
            if v:
                result += cons + matras[v]
            else:
                result += cons
            continue

        # standalone vowel
        for vlen in (2,1):
            if i+vlen <= len(text) and text[i:i+vlen] in vowels:
                result += vowels[text[i:i+vlen]]
                i += vlen
                break
        else:
            result += text[i]
            i += 1

    return result
