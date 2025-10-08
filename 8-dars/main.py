a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))

if a > 0 and b > 0:
    print("Ikkala son musbat")
elif a < 0 and b < 0:
    print("Ikkala son manfiy")
else:
    print("Sonlardan biri musbat, biri manfiy yoki 0")

yosh = int(input("Yoshingizni kiriting: "))

if yosh < 18:
    print("Yoshingiz yetarli emas")
else:
    print("Xush kelibsiz!")

a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))

if a > 0 and b > 0:
    if a > b:
        print("Ikkalasi musbat va birinchi son katta")
    elif b > a:
        print("Ikkalasi musbat va ikkinchi son katta")
    else:
        print("Ikkalasi musbat va teng")
else:
    print("Hech bo‘lmaganda bittasi musbat emas")

b1 = int(input("1-baho: "))
b2 = int(input("2-baho: "))
b3 = int(input("3-baho: "))
b4 = int(input("4-baho: "))
b5 = int(input("5-baho: "))

umumiy = b1 + b2 + b3 + b4 + b5

if  umumiy >= 25:
    print("Umumiy baho:", umumiy, "- A'lo natija!")
else:
    print("Umumiy baho:", umumiy, "- Yana harakat qiling!")

login = input("Login kiriting: ")
parol = input("Parol kiriting: ")

if not (login == "admin" and parol == "12345"):
    print("Xato login yoki parol")
else:
    print("Tizimga xush kelibsiz!")