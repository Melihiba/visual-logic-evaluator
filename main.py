# İşlem önceliği: NOT > AND > XOR > OR
ONCELIK = {"NOT": 4, "AND": 3, "XOR": 2, "OR": 1}

# 1. Lexer (Tokenizer): Metni anlamlı parçalara ayırır
def tokenize(ifade):
    # Parantezlerin etrafına boşluk ekleyerek ayrışmalarını sağlıyoruz
    duzenli = ifade.upper().replace("(", " ( ").replace(")", " ) ")
    return duzenli.split()

# 2. Parser (Shunting-Yard): İşlem önceliği ve parantezleri çözer (Infix -> Postfix)
def infix_to_postfix(tokens):
    cikti = []
    yigin = []

    for token in tokens:
        if token == "(":
            yigin.append(token)
        elif token == ")":
            while yigin and yigin[-1] != "(":
                cikti.append(yigin.pop())
            yigin.pop()  # '(' karakterini yığından at
        elif token in ONCELIK:
            # NOT sağdan sola, diğerleri soldan sağa birleşir
            while yigin and yigin[-1] in ONCELIK:
                if (token != "NOT" and ONCELIK[yigin[-1]] >= ONCELIK[token]) or (
                    token == "NOT" and ONCELIK[yigin[-1]] > ONCELIK[token]
                ):
                    cikti.append(yigin.pop())
                else:
                    break
            yigin.append(token)
        else:
            # Değişken (A, B, C...)
            cikti.append(token)

    while yigin:
        cikti.append(yigin.pop())

    return cikti

# 3. Evaluator (Sayısal Tasarım): Postfix ifadeyi yığınla hesaplar
def postfix_coz(postfix, degerler):
    yigin = []

    for token in postfix:
        if token == "NOT":
            a = yigin.pop()
            yigin.append(1 - a)  # 0 -> 1, 1 -> 0
        elif token in ("AND", "OR", "XOR"):
            sag = yigin.pop()
            sol = yigin.pop()
            if token == "AND":
                yigin.append(sol & sag)
            elif token == "OR":
                yigin.append(sol | sag)
            elif token == "XOR":
                yigin.append(sol ^ sag)
        else:
            yigin.append(degerler[token])

    return yigin[0]

if __name__ == "__main__":
    ifade = input("Mantıksal ifadeyi girin (Örn: (A AND B) OR (NOT C)): ")
    tokens = tokenize(ifade)
    
    # İfadedeki benzersiz değişkenleri otomatik bul
    degiskenler = sorted({t for t in tokens if t not in ONCELIK and t not in ("(", ")")})
    
    degerler = {}
    for d in degiskenler:
        degerler[d] = int(input(f"{d} değeri (0 veya 1): "))

    postfix = infix_to_postfix(tokens)
    sonuc = postfix_coz(postfix, degerler)

    print(f"Postfix hali : {' '.join(postfix)}")
    print(f"Sonuç        : {sonuc}")
    