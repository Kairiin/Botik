# Botiku disainisüsteem (8-süsteem)

Allikas: `preview/index.html` (tokenid `:root`, lõpus plokk "8-süsteem"), `build.py` (alamlehtede lisad).

- **Vahed** `--s1..--s10`: 8, 8, 16, 24, 32, 48, 64, 96, 144, 192 px. Ühtegi muud px/em/rem/vw vahet ei kasutata.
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
