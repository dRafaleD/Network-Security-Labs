# Gün 61 — Sayaç Hız Sınırları ve Örnekleme

## Kavram

Sayaç artışının bilinen üst sınırı benzersiz, belirsiz ve tutarsız farkları ayırmayı sağlar. Olası farklar modüler fark ve modülün negatif olmayan katlarının toplamıdır. Model güvenilir nesil bilgisi, monoton artış ve geçerli muhafazakâr hız sınırı varsayar; cihazın gerçek sıfırlanma davranışını çıkarmaz.

## Çözümlü örnek

Modül 256 iken 250→4 için adaylar 10, 266, 522… . Üst sınır 20 yalnızca 10'u; 266 iki adayı; 9 hiçbir adayı kabul eder.

## Yerel uygulama

[Kodu](lab.py) oku, sonucu tahmin et ve testleri çalıştır.

```sh
python -m unittest -v test_lab.py
```

[Testleri](test_lab.py) incele; bir sınır değerini değiştir ve beklenen sonucu kaydet.

## Mini görev

Sentetik örnekleme aralıkları tablosu oluştur ve benzersiz yorumlanan farkların oranını raporla. Eksik aralıkların neden sıfır trafik sayılamayacağını açıkla.

## Tekrar

- Sonucun varsayımları neler?
- Hangi durumda çekimser kalınmalı?
- Üretim ortamında hangi ek kontrol gerekli?

Yalnızca sentetik yerel veriler kullan.

[English](notes.md)
