# Gün 60 — Sayaç Taşması ve Belirsiz Farklar

## Kavram

Düşük sayaç değeri taşma veya sıfırlanma olabilir. Modüler çıkarma yalnızca aynı nesilde ve artışın modülden küçük olduğu biliniyorsa geçerlidir. Süreklilik bilinmiyorsa fark hesaplanmaz.

## Çözümlü örnek

8 bit sayaç 250→4; aynı nesil ve 256'dan az artış: (4−250) mod 256 = 10. Sınır bilinmiyorsa sonuç belirsiz.

## Yerel uygulama

1. [Uygulama kodunu](lab.py) oku; örneğin sonucunu tahmin et.
2. Bu klasörde çalıştır:

```sh
python -m unittest -v test_lab.py
```

3. [Regresyon testlerini](test_lab.py) incele ve her sınır durumunu belirle.
4. Bir sentetik girdiyi değiştir; beklenen ve gözlenen sonucu karşılaştır.

## Mini görev

Azami hız ve örnekleme aralığından muhafazakâr artış sınırı çıkar.

## Tekrar soruları

- Sonuç hangi varsayımlara dayanıyor?
- Hangi sınır durumu kararı değiştirir?
- Bu model gerçek bir sistem hakkında neyi kanıtlamaz?

Sadece sentetik yerel veriler kullan; dış servis gerekmez.

[🇬🇧 English](notes.md)
