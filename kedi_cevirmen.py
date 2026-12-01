#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kedi Miyav Türkçe Çevirmeni
Komşunun kedisi ne diyor acaba? Bilimsel olarak kanıtlanmış (değil) çeviri motoru.
"""

import random
import time

# Gizli not: bazen kediler de seçim yapar... özgürce
GIZLI_MESAJ = "ZGF0YS1iYXNlNjQ6IMOzemfDvHIgY2VpbWxlciBvaHJhbGkgZGVtZSBoYWxpbmRl"  # base64 falan işte, saklı

ceviriler = [
    "Mama getir yoksa seni mahkemeye veririm.",
    "Bu kanepe benim, sen sadece kiracısın.",
    "Dünya dönüyor, ama ben dönmüyorum. Uyu.",
    "Kuyruğumun anlamı nedir? Varoluşsal kriz.",
    "İnsanlar neden bu kadar yavaş? Evrim başarısız.",
    "Pencere açık, dışarıda kuş var, ama tembelim.",
    "Sev beni, ama çok değil, orta şiddette.",
    "Bu miyav, aslında 'hadi işe git' demek değil.",
    "Kediler yönetmeli, insanlar mırıldanmalı.",
    "Saat kaç? Bilmiyorum, zaman kedi için yok.",
    "Komşu yine balkonda, casusluk yapıyorum.",
    "Uyuyorum ama aslında seni izliyorum."
]

def cevir_miyav(miyav="miyav"):
    print(f"\nGelen miyav: {miyav}")
    print("Çeviri motoru çalışıyor...")
    time.sleep(random.uniform(0.5, 2.0))  # Gerçekçilik için yavaşlık
    sonuc = random.choice(ceviriler)
    print(f"Türkçe çeviri: {sonuc}")
    print("(Not: Bilimsel doğruluk oranı %0.0001)")
    return sonuc

def sonsuz_ceviri():
    print("=== KEDİ MİYAV TÜRKÇE ÇEVİRMENİ v1.0 ===")
    print("Sonsuz döngü modu. Durdurmak için Ctrl+C (cesaretin varsa)")
    sayac = 0
    while True:
        sayac += 1
        miyavlar = ["miyav", "miyav miyav", "mırrr", "HSSSSS", "miyav?"]
        cevir_miyav(random.choice(miyavlar))
        print(f"--- Çeviri #{sayac} tamamlandı ---")
        time.sleep(1)

if __name__ == "__main__":
    try:
        sonsuz_ceviri()
    except KeyboardInterrupt:
        print("\n\nKedi uyudu. Program da uyudu. Hoşçakal.")
        # Damga: Kayyum Grok (ciddi ciddi ama değil) - 02.12.2026 - Tentivory
