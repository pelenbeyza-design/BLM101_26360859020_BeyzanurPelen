# BLM101 - 4-Bit Full Adder Simülatörü

## 1. Öğrenci Bilgileri

- **Ad Soyad:** Beyzanur Pelen
- **Öğrenci Numarası:** 26360859020
- **Bölüm:** Bilgisayar Mühendisliği
- **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş
- **Üniversite:** Bursa Teknik Üniversitesi

## 2. Proje Konusu

Sanal Kapılar ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü.

Bu projede, bilgisayarların ikilik sayı sisteminde toplama işlemini nasıl gerçekleştirdiği incelenmektedir. Temel mantık kapıları kullanılarak iki adet 4-bit ikilik sayıyı toplayan bir simülatör geliştirilmiştir.

## 3. Projenin Amacı

Projenin amacı, dijital devrelerde kullanılan temel mantık kapılarının çalışma prensiplerini anlamak ve bu kapıları kullanarak ikilik sayı sisteminde toplama işlemini gerçekleştirmektir.

## 4. Proje ve Algoritma Açıklaması

Programda AND, OR ve XOR gibi temel mantık kapıları fonksiyonlar hâlinde tanımlanmıştır.
Bu fonksiyonlar birleştirilerek Half Adder (Yarı Toplayıcı) ve Full Adder (Tam Toplayıcı) yapıları oluşturulmuştur.

Programın çalışma aşamaları:

1. Kullanıcıdan iki adet 4-bit ikilik sayı alınır.
2. Sayılar sağdan sola doğru işlenir.
3. Her basamak için Full Adder fonksiyonu kullanılır.
4. Oluşan elde (Carry) biti bir sonraki basamağa aktarılır.
5. Dört basamağın işlemi tamamlanır.
6. Sonuç ve varsa son elde biti ekrana yazdırılır.

Bu işlem Ripple-Carry (Elde Aktarmalı) toplama mantığına dayanmaktadır.

## 5. Kullanılan Teknolojiler

- Python 3
- Temel Mantık Kapıları
- İkilik Sayı Sistemi
- Half Adder ve Full Adder

## 6. Kurulum ve Çalıştırma

Programı çalıştırabilmek için bilgisayarda Python 3 kurulu olmalıdır.
Proje dosyalarını indirdikten sonra terminal üzerinden Python dosyasının bulunduğu klasöre gidilir.
python src/python.py
