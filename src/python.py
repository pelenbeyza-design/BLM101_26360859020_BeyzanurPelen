#BMG 1.Grup Proje

def AND(a,b):
   if a == 1 and b == 1:
       return 1
   else:
       return 0

def OR(a,b):
    if a == 1 or b == 1:
        return 1
    else:
        return 0

def XOR(a,b):
    if a!=b:
        return 1
    else:
        return 0

def half_adder(a,b):

    sum= XOR(a,b)
    carry= AND(a,b)
    return sum, carry

def full_adder(a,b,cin):
#1. yol normal kapı kullanarak
    # s1=XOR(a,b)
    # s2=XOR(s1,cin)
    # c1=AND(a,b)
    # c2=AND(s1,cin)
    # cout=OR(c1,c2)
    # return s2, cout
#2. yol yarım toplayıcı kullanarak
    s1,c1=half_adder(a,b)
    s2,c2=half_adder(s1,cin)
    cout=OR(c1,c2)
    return s2,cout

while True:

    sayi1 = input("\nilk binary sayiyi girin: " )
    print()
    sayi2 = input("ikinci binary sayiyi girin: ")
    print()
    
    gecerli=True
    for c in sayi1:
        if c!="0" and c!="1": # 0 veya 1 dışında sayi girilince if fonksiyonu sayesinde başa döndürtür
            gecerli= False
    for c in sayi2:
        if c!="0" and c!="1":
            gecerli= False

    if len(sayi1) !=4 or len(sayi2) !=4 or gecerli ==False:
        print("Lütfen 4 haneli, sadece 0 ve 1 içeren sayilar girin.")

    else:
        sonuc=""
        elde=0
        for i in range(1,5):
            toplam,elde=full_adder(int(sayi1[-i]),int(sayi2[-i]),elde) #sayıları tersten okumasını sağlayarak LSB den toplanmaya başlanıyor
            print(f"{i}. basamağin sonucu {toplam}, eldesi {elde}\n")

            sonuc= str(toplam)+ sonuc #toplanılan sayıyı sola ekler
        print(f"sayilarin toplami: {sonuc}")
        if elde==1:
             print(f"taşma biti: {elde}")
        break
