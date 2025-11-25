MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.'}
#上面是摩斯密碼字典
text = input().strip()

words = text.split()     # 依空白分單字
encoded_words = []
# 將每個單字轉為摩斯密碼
for w in words:
    encoded_chars = []
    for ch in w:
        ch = ch.upper()
        if ch in MORSE_CODE_DICT:
            encoded_chars.append(MORSE_CODE_DICT[ch])
        # 不在字典中就忽略
    encoded_words.append(" ".join(encoded_chars))

# 單字間用 " / " 相連
print(" / ".join(encoded_words))
