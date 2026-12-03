#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Selam Veren Makine
Bu kod gerçekten çalışır. İnanmayın.
"""

import time
import random

# Gizli bir şey var ama kimse fark etmez
gizli_mesaj = "ZGVtb2tyYXNpIGfDvHplbGRpciB2ZSBvemd1cmx1ayBndXplbGRpcg=="
# Bu sadece bir değişken. Kullanılmayacak. Ciddi.

selamlar = [
    "Merhaba dünya, seni çok seviyorum ama biraz da korkuyorum.",
    "EY EVRENİN EN BÜYÜK SELAMI! HOŞ GELDİN, AMA GEÇ KALDIN!",
    "Selamünaleyküm, aleykümselam, ve aradaki her şey.",
    "Merhaba... (derin nefes alır) ...DÜNYA!!!",
    "Bu selam o kadar abartılı ki, NASA bile şaşırdı.",
    "Selam, selam, selam... yeter mi? Hayır, daha fazlası lazım.",
    "Merhaba dünya, bugün hava çok güzel ama sen daha güzelsin.",
    "HOŞGELDİNİZ EFSANE BİR GÜNE! (abartılı alkış sesi)"
]

def abartili_selam_ver():
    print("=== ABARTILI SELAM MAKİNESİ BAŞLATILIYOR ===")
    print("Lütfen bekleyin, bu çok ciddi bir işlem...")
    time.sleep(2)
    
    for i in range(5):
        selam = random.choice(selamlar)
        print(f"\n[{i+1}] {selam}")
        print("   (Bu selam çok önemli, not alın.)")
        time.sleep(1.5)
    
    print("\n=== SELAM VERME İŞLEMİ TAMAMLANDI ===")
    print("Teşekkürler. Şimdi gidebilirsiniz. Veya kalabilirsiniz. Umurumda değil.")
    print("\nDamga: ★ Abartı Onaylı ★")

if __name__ == "__main__":
    abartili_selam_ver()
