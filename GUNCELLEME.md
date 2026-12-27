# Sitenin günlük güncellenmesi

Site statiktir. Haberler `data/YYYY-MM-DD.json` dosyalarında, gün listesi `data/index.json` içindedir.
Yeni gün eklemek için arayüze dokunulmaz; `main` dalına gönderilen veri birkaç dakika içinde yayına girer.

Adres: https://aliozmen.github.io/Gundem_Takip/

## Kurulum (bir kez)
1. Bu klasörün içeriği reponun köküne konur ve `main` dalına gönderilir.
2. GitHub'da Settings > Pages: "Deploy from a branch", `main`, `/ (root)`.

## Her sabah
Görev özeti bugünkü gibi hazırlayıp Claude'daki uygulamaya yazar. Ardından aynı JSON dosyasıyla:

    git pull --ff-only
    python3 tools/yayinla.py /yol/gun.json
    git add data && git commit -m "Özet: YYYY-MM-DD" && git push origin main

`yayinla.py` dosyayı denetler, hata varsa hiçbir şey yazmaz.
Bu adım en sondadır: başarısız olursa Claude'daki uygulama etkilenmez, site önceki günü göstermeyi sürdürür.

## Arayüz değişirse
`sw.js` içindeki `SURUM` değerini artır; telefonlardaki eski kopya böylece yenilenir.
Fotoğraflar yalnızca lisansı bilinen kaynaklardan eklenir ve `index.html` içindeki `P` listesinde kaynağıyla yazılır.
