Python kaynak kodları bu klasörde bulunmaktadır.

## 7. Kod Mimarisi ve Fonksiyonların Açıklaması

Program, temel mantık kapıları kullanılarak 4-bit ikilik sayıların toplanmasını sağlar.

- **AND(a,b):** İki giriş de 1 olduğunda 1 sonucunu üretir.
- **OR(a,b):** Girişlerden en az biri 1 olduğunda 1 sonucunu üretir.
- **XOR(a,b):** Girişler birbirinden farklı olduğunda 1 sonucunu üretir.
- **half_adder(a,b):** İki bitin toplamını ve elde değerini hesaplar.
- **full_adder(a,b,cin):** İki bit ve önceki basamaktan gelen elde bitini kullanarak toplam ve yeni elde değerini hesaplar.

### Algoritmanın Çalışma Mantığı

1. Kullanıcıdan iki adet 4-bit ikilik sayı alınır.
2. Girilen sayıların uzunluğu ve yalnızca 0 ile 1 rakamlarından oluşup oluşmadığı kontrol edilir.
3. Toplama işlemi en sağdaki bitten başlanarak gerçekleştirilir.
4. Her basamakta Full Adder fonksiyonu kullanılır.
5. Oluşan elde değeri bir sonraki basamağa aktarılır.
6. Dört basamak tamamlandığında toplam sonucu ve varsa taşma biti ekrana yazdırılır.

Program, Ripple-Carry (Elde Aktarmalı) toplama algoritmasını temel almaktadır.
