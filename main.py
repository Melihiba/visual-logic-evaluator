# 1. Temel mantık kapıları
def hesapla(sol, operator, sag):
    if operator == "AND":
        return sol & sag

    elif operator == "OR":
        return sol | sag

    elif operator == "XOR":
        return sol ^ sag

    else:
        raise ValueError(f"Bilinmeyen operatör: {operator}")



# 2. Metni parçalama (Basit tokenizer)
def ifade_coz(ifade, degerler):
    parcalar = ifade.upper().split() # A and B -> ['A', 'AND', 'B']

    if len(parcalar) != 3:
        raise ValueError("Şimdilik sadece 'A AND B' formatında 3 parça girian")

    sol_degisken, operator, sag_degisken = parcalar

    sol_deger = degerler[sol_degisken]
    sag_deger = degerler[sag_degisken]

    return hesapla(sol_deger, operator, sag_deger)



# 3. Kullanıcı etkileşimi (Test alanı)    
if __name__ == "__main__":
    ifade = input("Mantıksal ifadeyi girin (Örn: A AND B): ")
    a = int(input("A degeri (0 ya da 1): "))
    if a != 0 or 1:
        raise ValueError("Lütfen 0 veya 1 değerlerini giriniz!")
    b = int(input("B degeri (0 ya da 1): "))
    if b != 0 or 1:
        raise ValueError("Lütfen 0 veya 1 değerlerini giriniz!")
    degerler = {"A": a, "B": b}
    sonuc = ifade_coz (ifade, degerler)

    print(f"Sonuc: {sonuc}")
    