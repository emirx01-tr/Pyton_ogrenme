def sayhello(name = "user"):
    return("sa " + name)

msg = sayhello("emir")
print(msg)


def total(num1,num2):
    return(num1+num2)

result = total(20,3)
print(result)


def yasHesapla(dogumYili):
    return(2026-dogumYili)

result = yasHesapla(2005)
print(result)



def Emeklilik(dogumYili , isim):
    yas=yasHesapla(dogumYili)
    emeklilik = 65 - yas

    if emeklilik>0:
        print(f"emekliliğinize {emeklilik} yıl kaldı ")
    else:
        print("zaten emeklisin aq")

Emeklilik(2005 , "emir")