# Botiku disainisüsteem (8-süsteem)

Allikas: `preview/index.html` (tokenid `:root`, lõpus plokk "8-süsteem"), `build.py` (alamlehtede lisad).

- **Vahed** `--s2..--s10`: 8, 16, 24, 32, 48, 64, 96, 144, 192 px (`--s1` on eemaldatud, oli sama mis `--s2`). Ühtegi muud px/em/rem/vw vahet ei kasutata.
- **Kirjasuurused** `--small`/`--body` 16, `--lead` 24, `--head` 32 (mobiil) / 40 (≥1000px). Kaks fonti: Intro Alt (pealkirjad, nupud, nav), Anonymous Pro (tekst).
- **Joonekõrgus** `--lh` 24, `--lh-lead` 32, `--lh-head` 40 / 48.
- **Raadius** `--r` 4 (kaardid, nupud, väljad, pildid; kerge ümarus, mitte pehme), ringe pole.
- **Ikoonid**: Lucide, joon 1,25 px, teravad otsad (sobib masinakirjaga), `--ico` 24 (reas), `--ico-l` 32 (kaartidel). Üks komplekt, värv `currentColor`.
- **Värvid** ainult tokenitest: `--white --mist1..4 --ink --tint --muted --green --deepgreen --blush --pink --pink-soft --error --black`, joon tumedal `--line-on-dark`, varjud `--shadow`, `--shadow-s`, taustakate `--scrim`.
- **Ruudustik**: 12 veergu, vahe 24, äär `--m` 24 / 40 (≥640) / 64 (≥1000) / 96 (≥1600). Puudutusala vähemalt 48.
- **Kaardid**: info-kaart (`.tiles li`, `.glance>div`): hele `--mist1`, ikoon keskel üleval, tekst all. Kava-kaart (`.packs .cards>li`): tumeroheline, pilt, 3 punkti, "Rohkem infot".

## Vorm ja olekud

- Väljad: 48 px kõrged, raadius `--r`; viga: 2 px `--error` kontuur (`:user-invalid`).
- Nupud: 48 px kõrged, raadius `--r`, üks täidetud ja üks kontuurnupp.
- Kavade karussell: kaardi laius `min(344px,82vw)`, vahe `--s4`, nooled `.rail`.

## Uued komponendid (16.12.2026)

- **Küpsiste dialoog** (`.cc`, `site.js`): kolm võrdse kaaluga nuppu (Nõustun kõigiga, Ainult vajalikud, Valin ise), valik `localStorage`'is 2 aastat, sündmus `botik-consent`. Taustakate `--scrim` (`rgba(17,17,17,.85)`) on lightboxi taust.
- **Lihtne vorm** (`.quick`): nimi, e-post või telefon, sõnum; kasutatakse Kontakti ja Kogukonna lehel. Pikk vorm (`#paring`) on avalehel, Sinu sündmus ja Ettevõtetele lehel. Ühel lehel on ainult üks.
- **Tekstiplokk** (`.welcome`, `.flexi`): vasakule joondatud, lugemislaius 66ch, vahed `--s3`.
- **Footeri logo** (`.flogo`): sama pilt mis päises, roheline, footer on valge.
- **Linknupp** (`.linkbtn`): nupp, mis näeb välja nagu link (Küpsiste seaded).
- **Kogukonna kaardid**: samad kaardid mis `.paths`, kaks tükki kõrvuti.

## Teadaolevad võlad

- Murdepunkte on 8 (424, 520, 640, 1000, 1100, 1119, 1279), süsteemis peaks olema 640, 1000, 1600.
- Mõned valitsejad on määratud mitmes "override" plokis (`.menu`, `.packs ul.cards`, `.brief .glance dt`) ja `!important` on 7 kohas.
- Ringid (`50%`) on kolmes kohas, kuigi põhimõte on "ringe pole".
