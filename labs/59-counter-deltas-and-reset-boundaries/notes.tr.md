# Gün 59 — Sayaç Farkları ve Sıfırlanma Sınırları

## Temel kavram

Birikimli sayaçlar sıfırlanabilir. Negatif fark veya nesil değişimi aralığı geçersiz kılar; uzun boşluklar sıfır trafik değil bilinmeyendir. Sayaç genişliği bilinmeden taşma varsayılmaz.

## Çözümlü örnek

t=0 counter=100, t=5 counter=150, aynı nesil: fark 50. B neslinde 3 değerine geçilirse fark bilinmez.

## Yerel uygulama

```sh
python counter_review.py
python -m unittest -v test_lab.py
```

[Uygulama](counter_review.py) ve [regresyon testlerini](test_lab.py) incele. Çalıştırmadan önce negatif ve sınır durumlarının sonucunu tahmin et.

## Mini görev

İzin verilen örnekleme sınırında sıfır fark ile sınır dışındaki pozitif farkı karşılaştır.

## Sınırlamalar

Yalnızca sentetik verileri kullan. Varsayımları ve bilinmeyen sonuçları ayrı kaydet; bu model üretim kontrolü değildir.
