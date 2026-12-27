#!/usr/bin/env python3
"""Günün özetini siteye ekler.

Kullanım: python3 tools/yayinla.py GUN.json
Dosyayı denetler, data/YYYY-MM-DD.json olarak yazar ve data/index.json'u yeniler.
Hata varsa hiçbir şey yazmadan 1 koduyla çıkar.
"""
import json, re, sys
from pathlib import Path

KONU = {"ai", "tech", "science", "space", "eng", "code"}
GUN = re.compile(r"\d{4}-\d\d-\d\d")
VERI = Path(__file__).resolve().parent.parent / "data"


def denetle(d):
    hata = []
    if not isinstance(d, dict) or not GUN.fullmatch(str(d.get("date", ""))):
        return ["date alanı YYYY-MM-DD olmalı"]
    haberler = d.get("stories")
    if not isinstance(haberler, list) or not haberler:
        return ["stories boş"]
    kimlik, adres = set(), set()
    for i, h in enumerate(haberler):
        ad = f"haber {i + 1}"
        if not isinstance(h, dict):
            hata.append(f"{ad}: nesne değil")
            continue
        if not re.fullmatch(r"[A-Za-z0-9-]+", str(h.get("id", ""))) or h["id"] in kimlik:
            hata.append(f"{ad}: id geçersiz veya yinelenmiş")
        if not str(h.get("url", "")).startswith("https://") or h["url"] in adres:
            hata.append(f"{ad}: url geçersiz veya yinelenmiş")
        kimlik.add(h.get("id"))
        adres.add(h.get("url"))
        if h.get("t") not in KONU:
            hata.append(f"{ad}: konu geçersiz")
        if not GUN.fullmatch(str(h.get("d", ""))):
            hata.append(f"{ad}: d alanı geçersiz")
        if not h.get("src"):
            hata.append(f"{ad}: src boş")
        for dil in ("en", "tr"):
            m = h.get(dil)
            if not isinstance(m, dict) or not all(isinstance(m.get(k), str) and m[k].strip() for k in "tsdw"):
                hata.append(f"{ad}: {dil} metni eksik")
        n = h.get("n", [])
        if not isinstance(n, list) or not all(isinstance(x, dict) and x.get("v") and x.get("l") for x in n):
            hata.append(f"{ad}: n alanı geçersiz")
    return hata


def main():
    d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    hata = denetle(d)
    if hata:
        sys.exit("Yazılmadı:\n" + "\n".join(hata))
    VERI.mkdir(exist_ok=True)
    (VERI / f"{d['date']}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    gunler = sorted((p.stem for p in VERI.glob("*.json") if GUN.fullmatch(p.stem)), reverse=True)
    (VERI / "index.json").write_text(json.dumps({"days": gunler}) + "\n", encoding="utf-8")
    print(f"{d['date']}: {len(d['stories'])} haber yazıldı, arşivde {len(gunler)} gün var.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main()
