# Gün 58 — Akış Penceresi Boşlukları ve Gözlem Sınırları

## Öğrenme hedefi

İzleme aralıkları gözlem fırsatlarını tanımlar, trafik yokluğunu kanıtlamaz. Yarı açık aralıkları birleştir ve eksik süreyi açıkça raporla.

## Çözümlü örnek

12 saniyelik pencerede [0,5), [3,8), [10,12) aralıkları [8,10) gözlem boşluğu bırakır.

## Yerel uygulama

`flow_gaps.py` dosyasındaki sentetik örnekleri çalıştır. Önce sonucu tahmin et, ardından assertion sonuçlarıyla karşılaştır. Gerçek sistem, ağ bağlantısı veya kimlik bilgisi gerekmez.

## Tekrar soruları

1. Olumlu bir sonuca varmadan önce hangi değişmez koşul doğrulanmalı?
2. Örnekteki sınır durumunun sonucu nedir?
3. Bu model hangi sonuçları desteklemez?

## Mini görev

Uygun olduğu ölçüde boş girdi, tam sınır ve çelişkili girdi için birer örnek ekle. Çalıştırmadan önce beklenen sonucu yaz.

## Sınırlamalar

Bu bir eğitim modelidir; üretim güvenlik kontrolü değildir. Bilinmeyen sonuçları doğrulanmış negatiflerden ayır.
