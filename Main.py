import sys

# Lazım olan məlumatlar
kod = "1234"
balans = 0.0
borc = 0.0
gedis_sayi = 0
limit = 100.0

# Statistika üçün
cemi_gedis = 0
cemi_odenis = 0.0
cemi_endirim = 0.0
cemi_artim = 0.0

# Giriş hissəsi
cehd = 3
while cehd > 0:
    parol = input("PIN kodu yaz: ")
    if parol == kod:
        print("Xoş gəldin!")
        break
    else:
        cehd -= 1
        print(f"Səhvdir. {cehd} haqqın qaldı.")

if cehd == 0:
    print("Haqqın bitdi, sistem bağlandı.")
    sys.exit()

# Menyu
while True:
    print("\n--- MetroKart ---")
    print("1. Balans")
    print("2. Pul yüklə")
    print("3. Keçid et")
    print("4. Statistika")
    print("0. Çıxış")
    
    sec = input("Seç: ")

    if sec == "1":
        print(f"\nBalans: {balans:.2f} AZN")
        if borc > 0:
            print(f"Borcun: {borc:.2f} AZN")

    elif sec == "2":
        mebleg = float(input("Nə qədər yükləyirsən? "))
        if 0 < mebleg <= limit:
            cemi_artim += mebleg
            if borc > 0:
                if mebleg >= borc:
                    mebleg -= borc
                    borc = 0
                    balans += mebleg
                else:
                    borc -= mebleg
            else:
                balans += mebleg
            print("Yükləndi!")
        else:
            print("Məbləğ düz deyil.")

    elif sec == "3":
        # Qiymətlər
        if cemi_gedis == 0:
            qiymet, end = 0.40, 0.0
        elif 1 <= cemi_gedis <= 3:
            qiymet, end = 0.36, 0.04
        else:
            qiymet, end = 0.30, 0.10

        if balans >= qiymet:
            balans -= qiymet
            cemi_gedis += 1
            cemi_odenis += qiymet
            cemi_endirim += end
            print(f"Keçdin. Balans: {balans:.2f}")
        elif 0.30 <= balans < qiymet:
            print("Pul azdır. Təcili keçid edilsin? (h/y)")
            r = input()
            if r.lower() == 'h':
                balans = 0
                borc += 0.10
                cemi_gedis += 1
                cemi_odenis += 0.30
                print("Təcili keçid edildi.")
        else:
            print("Balans çatmir!")

    elif sec == "4":
        print(f"\nGediş: {cemi_gedis}")
        print(f"Ödəniş: {cemi_odenis:.2f}")
        print(f"Endirim: {cemi_endirim:.2f}")
        print(f"Yüklənən: {cemi_artim:.2f}")

    elif sec == "0":
        print("Sağ ol!")
        break
