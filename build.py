"""Build preview subpages from index.html (style, header, footer) and pages.json (text copied from botikaed.ee)."""
import hashlib, html, json, pathlib, re

root = pathlib.Path(__file__).parent
out = root / 'preview'
data = json.loads((root / 'pages.json').read_text())
LINKS = {'baar': 'siseruumid.html', 'aed': 'aed.html', 'sinu-sundmus': 'sinu-sundmus.html', 'ettevotetele': 'ettevotetele.html',
         'toimumas': 'sundmused.html', 'galerii': 'galerii.html', 'blogi': 'lood.html', 'kontakt': 'kontakt.html', 'en': 'en.html', 'teemad': 'teemad.html', 'lugu-kairiin': 'lugu-kairiin.html', 'kogukond': 'kogukond.html', 'privaatsus': 'privaatsus.html', 'joogid': 'joogid.html', 'lugu-juula': 'lugu-juula.html', 'lugu-tanel': 'lugu-tanel.html', 'teema-disko': 'teema-disko.html', 'teema-pikk-laud': 'teema-pikk-laud.html', 'teema-talvine-loke': 'teema-talvine-loke.html', 'teema-aiapidu': 'teema-aiapidu.html', 'teema-tanavatoit': 'teema-tanavatoit.html', 'teema-kevadlaat': 'teema-kevadlaat.html'}

index = (out / 'index.html').read_text()
for slug, file in LINKS.items():
    index = index.replace(f'href="https://botikaed.ee/{slug}"', f'href="{file}"')
index = index.replace('<a class="logo" href="#">', '<a class="logo" href="index.html">')
(out / 'index.html').write_text(index)

css = re.search(r'<style>(.*?)</style>', index, re.S).group(1)
(out / 'sub.css').write_text(css.replace('url(', 'url(') + '''
header nav a[aria-current],.menu a[aria-current]{text-decoration:underline}
.tbl{width:100%;border-collapse:collapse;margin:var(--s4) 0}
.tbl th{text-align:left;font-weight:700;padding:var(--s2) var(--s3) var(--s2) 0;color:var(--deepgreen)}
.tbl td{padding:var(--s2) var(--s3) var(--s2) 0;vertical-align:top}
.tbl tbody tr:nth-child(odd){background:var(--mist1)}
.text:has(>.tbl){max-width:none}
.text:has(>.tbl)>:not(.tbl){max-width:66ch}
.tbl th,.tbl td{padding-right:var(--s5)}
.tbl th:first-child,.tbl td:first-child{padding-left:var(--s3)}
.shots a{display:block}
.page .how.block,.page .packs,.page .clients{padding-inline:0}
.docs{display:flex;flex-wrap:wrap;gap:var(--s3);margin-top:var(--s4)}
@media(max-width:700px){.tbl,.tbl tbody,.tbl tr,.tbl td{display:block}.tbl thead{display:none}.tbl tr{padding:var(--s2)}.tbl td{padding:0}.tbl td:first-child{font-weight:700}}
blockquote{margin:var(--s4) 0;padding:0}
blockquote p{font-size:var(--lead);line-height:var(--lh-lead)}
blockquote .by{margin-top:var(--s2);color:var(--tint);font-size:var(--small)}

.page{padding:0 var(--m) var(--s8)}
.page>.hero,.page>.clients,.page>.packs,.page>.facts,.page>.story{margin-inline:calc(var(--m) * -1)}
.page>.hero{min-height:624px;margin-bottom:var(--s7)}
.page>.clients,.page>.packs{padding-inline:var(--m);margin-block:var(--s8) 0}
.page>.plan{margin:var(--s8) calc(var(--m) * -1) 0}
.hero .card{min-height:424px}
.facts{background:var(--green);color:var(--on);list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:var(--s5);padding:var(--s6) var(--m);margin-block:var(--s7)}
.facts b{display:block;font:700 var(--head)/var(--lh-head) var(--head-font)}
.facts span{font-family:var(--type)}
.story{background:var(--ink);color:var(--on);padding:var(--s8) var(--m);margin-top:var(--s8);display:grid;gap:var(--s4)}
.page .story h2{color:var(--blush);margin:0}
.story dl{display:grid;grid-template-columns:minmax(0,10em) minmax(0,1fr);gap:var(--s2) var(--s4);max-width:62ch;font-family:var(--type)}
.story dt{color:var(--blush)}
.page .text{font-size:var(--body);line-height:var(--lh)}
.page .text ul{columns:2 16em}
.split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s7);align-items:center;margin-top:var(--s8)}
.split h2{margin:0}
.split>img{aspect-ratio:4/3;object-fit:cover}
.split:nth-of-type(even)>:is(img,.gal){order:-1}
@media (max-width:1000px){.split{grid-template-columns:minmax(0,1fr)}.split>:is(img,.gal),.split:nth-of-type(even)>:is(img,.gal){order:-1}}
.page h2{margin:var(--s7) 0 var(--s4);font-size:var(--head)}
.page .cards h3,.page .steps li{font-size:var(--lead)}
.text{max-width:62ch;display:grid;gap:var(--s4)}
.text ul{padding-left:var(--s4)}
.text a,.q a{display:inline-block;padding-block:var(--s2)}
.page .shots{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(320px,100%),1fr));gap:var(--s4);margin-top:var(--s7)}
.shots img{aspect-ratio:3/2;object-fit:cover}
.page details.q{max-width:62ch}
.cta{margin-top:var(--s7)}
.jump{display:flex;flex-wrap:wrap;gap:var(--s2);margin-top:var(--s6);font-family:var(--type)}
.jump a{display:inline-flex;align-items:center;min-height:48px;padding:0 14px;border:1px solid var(--green);border-radius:var(--r);text-decoration:none}
''')
stamp = lambda f: hashlib.md5((out / f).read_bytes()).hexdigest()[:8]
ver = stamp('sub.css')
index = re.sub(r'src="site\.js[^"]*"', f'src="site.js?{stamp("site.js")}"', index)
(out / 'index.html').write_text(index)
header = re.search(r'<header>.*?</header>', index, re.S).group(0).replace('href="#paring"', 'href="index.html#paring"')
footer = re.search(r'<footer>.*?</footer>', index, re.S).group(0)
head = index[:index.index('<style>')]

e = html.escape
def texts(slug, tags=('p', 'h3', 'h4', 'li', 'h2')):
    return [(t, v) for t, v in data[slug][1:] if t in tags]  # [0] is the browser title
def paras(items):
    return ''.join(f'<p>{e(v)}</p>' for v in items)
CAT = 'https://media.voog.com/0000/0046/7833/files/BOTIK%20KATALOOG.pdf'
def photos(slug):
    if slug == 'sinu-sundmus':  # plaan ja kollaaž on katalooogi lehed: klõps avab kataloogi
        alts = ['Botiku skeem: baar, klaasmaja, katuseaed, aiatorn, saalid', 'Botiku kataloogi kollaaž: katuseaed, klaasmaja, pop-up aiaköök']
        imgs = [u for t, u in data[slug] if t == 'img']
        return ('<div class="shots">' + ''.join(f'<div><a href="{CAT}" target="_blank" rel="noopener" aria-label="Ava Botiku kataloog (PDF)"><img src="https:{u}" alt="{a}" loading="lazy"></a></div>' for u, a in zip(imgs, alts)) + '</div>'
                '<p class="docs"><a class="btn" href="' + CAT + '" target="_blank" rel="noopener">Ava kataloog (PDF, 26 MB)</a> <a class="btn" href="' + CAT + '" download="BOTIK KATALOOG.pdf">Laadi alla</a></p>')
    return '<div class="shots">' + ''.join(f'<div><img src="https:{u}" alt="Foto Botikust" loading="lazy"></div>'
                                           for t, u in data[slug] if t == 'img') + '</div>'
def ul(items):
    return '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'
MOTION = """<script src="site.js"></script>
<script>
document.documentElement.classList.add('js');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
document.querySelector('.hero .card')?.classList.add('shutter-card');
document.querySelector('.hero>img')?.classList.add('drift-img');
document.querySelectorAll('.page>:not(.hero) h2,.split>img,.split>.gal,.facts li,.cards>li,.logos li,.shots>div,.text>p,.page details.q,.story dl').forEach((el,i)=>{el.classList.add('rise');el.style.transitionDelay=(i%3)*80+'ms';io.observe(el)});
</script>"""
def tiles(items):
    return '<ul class="tiles">' + ''.join(f'<li><span class="ico ico-{k}" aria-hidden="true"></span>{e(x)}</li>' for k, x in items) + '</ul>'

def facts(*items):
    return '<ul class="facts">' + ''.join(f'<li><b>{a}</b><span>{c}</span></li>' for a, c in items) + '</ul>'
def block(name, only=None):
    s = (root / f'{name}.html').read_text().replace(' rise', '')
    if only:
        cards = [c for c in re.findall(r'      <li><div class="crop.*?data-kava="\w+">.*?</li>\n', s, re.S) if re.search(r'data-kava="(\w+)"', c).group(1) in only]
        assert len(cards) == len(only)
        s = re.sub(r'(<ul class="cards">\n).*?(    </ul>)', lambda m: m.group(1) + ''.join(cards) + m.group(2), s, flags=re.S)
    return s
HERO = {'baar': ('g4.jpg', 'Peo- ja üritusruumid Tallinnas Koplis.'), 'aed': ('g5.jpg', 'Metsik sala-aed, lõke ja klaasmaja.'),
        'sinu-sundmus': ('g15.jpg', 'Sünnipäevast kontserdini, 15–450+ külalist.'), 'ettevotetele': ('g55.jpg', 'Suvepäev, jõulupidu või seminar. Tulete kohale, ülejäänu sünnib koos meiega.'),
        'toimumas': ('g13.jpg', 'Muusika, komöödia ja kogukonnaõhtud.'), 'blogi': ('g44.jpg', 'Inimesed, aed ja õhtud.'),
        'kontakt': ('g21.jpg', 'Marati 5a, Põhjala tehas, Kopli.')}
# the enquiry form and its script live only in index.html; the company page gets a copy
FORM = re.search(r'<section class="plan block" id="paring">.*?</section>', index, re.S).group(0).replace(' class="rise"', '')
QUICK = '  <section class="plan quick" id="kirjuta"><h2>Kirjuta meile</h2><p>Kirjuta lühidalt oma mõtted või jäta kontakt, siis võtame ühendust.</p><form class="quick-form" novalidate><label for="q-name">Nimi <input id="q-name" name="name" autocomplete="name" required></label><label for="q-contact">E-post või telefon <input id="q-contact" name="contact" autocomplete="email" required></label><label for="q-msg">Sinu sõnum <textarea id="q-msg" name="msg" rows="4"></textarea></label><button class="btn" type="submit">Saada sõnum</button><p class="sent" role="status"></p><p class="fine">Kasutame sinu andmeid ainult vastamiseks. Vaata <a href="privaatsus.html">privaatsustingimusi</a>.</p></form></section>'
FORM_JS = '<script>\n' + index[index.index('// Planner'):index.rindex('</script>')] + '</script>'

# practical facts: only what the owners confirmed (wheelchair yes, dogs yes, viewing by agreement). Unknowns live in TANEL.md, not on the site.
SEASON = ('<h2>Ruumid ja hooajad</h2><table class="tbl"><thead><tr><th scope="col">Ruum</th><th scope="col">Suurus</th><th scope="col">Millal</th><th scope="col">Sobib</th></tr></thead><tbody>'
  '<tr><td>Suur saal</td><td>200 m², lagi 4 m</td><td>aastaringselt</td><td>seminar kuni 200 istekohta, peod, kontserdid (450+ aprillist novembrini)</td></tr>'
  '<tr><td>Väike saal</td><td>45 m²</td><td>aastaringselt, soe</td><td>väiksem seltskond, koosolek, vestlusõhtu</td></tr>'
  '<tr><td>Klaasmaja</td><td>20 m², kamin</td><td>aastaringselt</td><td>alates 15 inimesest: tiimiüritus, naisteõhtu, õhtusöök</td></tr>'
  '<tr><td>Sala-aed</td><td>aed ja õueala 400 m²</td><td>kevadest sügiseni, talvel lõke</td><td>suvepäev, aiapidu, tseremoonia</td></tr>'
  '<tr><td>Katuseaed</td><td>200 m²</td><td>juunist septembri lõpuni, kokkuleppel</td><td>tseremoonia, esitlus, väiksem pidu</td></tr>'
  '<tr><td>Aiaköök</td><td>õueköök</td><td>suvel</td><td>toit aias; teine variant on Kopli Köök üle ukse</td></tr>'
  '</tbody></table><p>Talvel mahub kogu Botikusse umbes sada inimest.</p>')
GOOD2 = ('<h2>Hea teada</h2>' + tiles([('check', 'ratastooliga pääseb ligi'), ('check', 'koerad on lubatud'), ('cal', 'pidu kuni kella 2-ni, erikokkuleppel kauem'),
         ('food', 'toit: Kopli Köök üle ukse, suvel aiaköök või kokkuleppel oma toitlustaja'), ('mic', 'saal, tehnika ja baar ühes kohas'),
         ('help', 'vaatama tulemiseks kirjuta või helista, lepime aja kokku')]))
QUOTE = ('<h2>Mida kliendid ütlevad</h2>'
         '<blockquote><p>„Botik on justkui roheline oaas, kuhu argisest saginast ja linnamürast peitu minna. Ühtlasi on Botikus super heatujuline ja abivalmis tiim, kes oma „kõike saab“ suhtumisega loob igal sammul tunde, et oled seal oodatud.“</p><p class="by">Pipedrive</p></blockquote>'
         '<blockquote><p>„Botik oli meie meeleolukale suvepeole suurepärane toimumispaik – hubane ja ruumikas. Ei oskaks soovida paremat kohta, mis sobiks nii hästi loovuse ja sõpruse tähistamiseks!“</p><p class="by">Wedia</p></blockquote>'
         '<blockquote><p>„Õhtuleht Kirjastuse suvepäev sujus tänu professionaalsele ja vastutulelikule korraldustiimile väga ladusalt. Tanel ja Juula Botikust mõtlevad kaasa ja leiavad just sinu ettevõttele kõige sobilikuma variandi, et päev oleks meeleolukas ja põnevate tegevustega sisustatud.“</p><p class="by">Õhtuleht Kirjastus</p></blockquote>')
EXTRA = {'sinu-sundmus': '<div class="text">' + SEASON + GOOD2 + '</div>', 'ettevotetele': '<div class="text">' + QUOTE + SEASON + GOOD2 + '</div>'}

COMM = '<p class="comm">Botik on kogukonna maja: siia on teretulnud nii alustavad loojad kui need, kes tahavad lihtsalt oma sünnipäeva, firmapidu või tiimipäeva pidada. <a href="kogukond.html">Loe, kuidas</a>.</p>\n'
FLEX = '<div class="text"><h2>Teeme asja sinu moodi</h2><ul><li><strong>Üks kokkulepitud summa.</strong> Varem sättima tulemine, ukse avamine ja ruumi seadmine ei maksa juurde.</li><li><strong>Mõtleme koos läbi ruumiplaani.</strong> Meil on kogemust ja teame, kuidas teised on seda teinud.</li><li><strong>Oleme koha peal abivalmid.</strong></li><li><strong>Joogid sinu maitse järgi.</strong> Kui sind huvitab jook, mida baaris pole, ostame selle sisse. <a href="joogid.html">Vaata joogivalikut</a>.</li></ul></div>\n'
def page(slug, title, body, form=False):
    file = LINKS[slug]
    h = header.replace(f'href="{file}"', f'href="{file}" aria-current="page"')
    top = f'<h1>{title}</h1>'
    if slug in HERO:
        img, lead = HERO[slug]
        top = f'<section class="hero"><img src="img/{img}" alt=""><div class="card"><h1>{title}</h1><p>{lead}</p><a class="btn" href="index.html#paring">Küsi pakkumist</a></div></section>'
    doc = head.replace(re.search(r'<title>.*?</title>', head).group(0), f'<title>{title if title.startswith("Botik") else title + " · Botik"}</title>')
    desc = re.sub(r'<[^>]+>', '', HERO[slug][1]) if slug in HERO else 'Botik: aiabaar ja sündmuskoht Põhjala tehases, Koplis, Marati 5a, Tallinnas.'
    url = 'https://botikaed.ee/' + file.removesuffix('.html')
    doc = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', doc)
    doc = doc.replace('<link rel="canonical" href="https://botikaed.ee/">', f'<link rel="canonical" href="{url}">')
    doc = doc.replace('<meta property="og:url" content="https://botikaed.ee/">', f'<meta property="og:url" content="{url}">')
    doc = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', doc)
    doc = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', doc)
    doc = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', doc, flags=re.S)
    extra = EXTRA.get(slug, '')
    comm = '' if slug in ('en', 'kogukond') else COMM
    flex = FLEX if slug in ('sinu-sundmus', 'ettevotetele') else ''
    cta = '' if slug in ('kontakt', 'kogukond') else '<p class="cta"><a class="btn" href="index.html#paring">Küsi pakkumist</a></p>\n'
    doc += f'<link rel="stylesheet" href="sub.css?{ver}">\n</head>\n<body>\n{h}\n<main class="page" id="main" tabindex="-1">\n{top}\n{body}{extra}\n{flex}{comm}{cta}</main>\n{footer}\n{MOTION.replace("site.js", "site.js?" + stamp("site.js"))}\n</body>\n</html>\n'
    if form:  # ask on this page instead of sending the visitor to the home page
        doc = doc.replace('<p class="cta"><a class="btn" href="index.html#paring">Küsi pakkumist</a></p>\n', FORM)
        doc = doc.replace('index.html?kava=', '?kava=').replace('index.html#paring', '#paring').replace('</body>', FORM_JS + '\n</body>')
        assert 'index.html#paring' not in doc and 'id="planner"' in doc and ' rise"' not in FORM
    if slug == 'en':
        doc = doc.replace('<html lang="et">', '<html lang="en">', 1).replace('og:locale" content="et_EE"', 'og:locale" content="en_GB"')
        doc = re.sub(r'<nav aria-label="Peamenüü">.*?</nav>', '<nav aria-label="Main"><span><a href="index.html" lang="et" hreflang="et">Eesti keeles</a></span><span><a href="en.html" aria-current="page" lang="en" hreflang="en">EN</a></span></nav>', doc, flags=re.S)
        doc = re.sub(r'<details class="menu">.*?</details>', '', doc, flags=re.S)
        for a, c in [('Mine põhisisu juurde', 'Skip to content'), ('aria-label="Helista +372 5908 9283"', 'aria-label="Call +372 5908 9283"'), ('>Helista<', '>Call<'), ('>Küsi pakkumist<', '>Request a quote<'), ('aria-label="Peamenüü"', 'aria-label="Main"')]:
            doc = doc.replace(a, c)
    (out / file).write_text(doc)

# curated photos from Desktop/BOTIK "Venueplace valik", resized copies in preview/img/g
AED = ['5-1_Aed_loojang5', '0-02_Aed_ohtu3', '5-2_Aed_paev5', '0-10_Aed_paev8', '5-4_Aed_paev7', '2-3_Aed_paev4', '5-3_Aed_paev_DJ', '6-5_Aed_ohtu', '5-5_Aed_paev_deko2']
KATUS = ['4-1_Katus4', '4-2_Katus5', '4-3_Katus3', '4-4_Katus2']
KLAAS = ['3-1_Kasvuhoone2', '3-2_Kasvuhoone4', '3-3_Kasvuhoone7', '3-4_Pikklaud8', '3-5_Kasvuhoone6']
SAAL = ['0-01_kaanepilt_Pikklaud5', '1-4_Interjoor5', '2-2_Interjoor8', '1-2_Pikklaud3', '0-06_Pikklaud', '2-4_Toit', '0-05_Baar2', '1-6_Linamae78_baar', '1-0b_Linamae79_kokteililauad']
PEOD = ['0-09_kontsert10', '6-3_kontsert9', '0-04_Interjoor6', '1-0a_Linamae45_saal', '6-6_Linamae47_laserid', '6-0b_Linamae102_esineja', '6-4_DJ', '6-1_Emotsioon', '1-5_Emotsioon5']
from hdd import H  # photos from the external drive
AED += H['aed']; KATUS += H['katus']; KLAAS += H['klaas']
def gal(label, files, kind='gal'):
    assert all((out / f'img/g/{f}.jpg').exists() for f in files), files
    return f'<div class="{kind}"><ul>' + ''.join(f'<li><img src="img/g/{f}.jpg" alt="{label}, foto {i}" loading="lazy"></li>' for i, f in enumerate(files, 1)) + '</ul></div>'

SUUR = ['0-09_kontsert10', '6-3_kontsert9', '6-6_Linamae47_laserid', '6-0b_Linamae102_esineja']  # confirmed by the user
NAITUS = ['F11', 'D01']
VESTLUS = ['R10', 'R09', 'R11', 'R12']
LUULE = ['M55', 'M57', 'M54', 'M58']
VAIKE = ['g3', 'B01', 'B02', 'B03', 'B10', 'B11', 'B07', 'V15', 'V16']
BAAR = ['big_baar1', 'B14', 'B09', '0-05_Baar2', '1-6_Linamae78_baar']
SUUR += H['suur']; VAIKE += H['vaike']; BAAR += H['baar']; VESTLUS += H['vestlus']; LUULE += H['luule']
def split(img, alt, title, inner):
    picture = img if img.startswith('<') else f'<img src="img/{img}" alt="{alt}" loading="lazy">'
    return f'<div class="split"><div class="text"><h2>{title}</h2>{inner}</div>{picture}</div>'
NOTE = '<p><small>Eelvaate märkus: kontrolli, kas foto on sellest saalist.</small></p>'
page('baar', 'Siseruumid', '<div class="text">' + paras(v for t, v in texts('baar', ('p',))) + '</div>'
     + split(gal('Suur saal', SUUR), '', 'Suur saal', tiles([('area', '200 m², lagi 4 m'), ('users', 'konverents kuni 200 istekohta'), ('music', 'kontsert 450+ inimesele aprillist novembrini'), ('mic', 'helisüsteem, mikrofon, projektor, meeleoluvalgus')]))
     + split(gal('Väike saal', VAIKE), '', 'Väike saal', tiles([('area', '45 m²'), ('users', 'hubane, väiksemale seltskonnale'), ('flame', 'soe ka talvel, päris kaminatuli')]))
     + split(gal('Baar', BAAR), '', 'Baar ja aed ühes', paras(['Kokteilid, veinid, õlu ja alkoholivabad joogid. Joogi saab ka otse aknabaarist aeda.']))
     + '<h2>Pildid saalidest ja baarist</h2>' + gal('Saalid ja baar', SAAL + PEOD, 'album'))
aed = [v for t, v in texts('aed', ('p',))]
page('aed', 'Aed', '<div class="text">' + paras(aed[:1]) + '</div>'
     + split(gal('Sala-aed', AED), '', 'Sala-aed', paras(aed[1:3]) + tiles([('area', 'aed ja õueala 400 m²'), ('flame', 'lõke ja kiiged'), ('food', 'õueköök popup-köögiks või cateringile')]))
     + split(gal('Katuseaed', KATUS), '', 'Katuseaed ja -terrass', tiles([('sun', '200 m², juunist septembri lõpuni'), ('users', 'tseremooniaks, esitluseks, väiksemaks sünnipäevaks, pildistamiseks'), ('help', 'ei kuulu automaatselt iga broneeringu sisse, lepime eraldi kokku')]))
     + split(gal('Klaasmaja', KLAAS), '', 'Klaasmaja', tiles([('area', '20 m², kaminaga, ka talvel'), ('food', 'õhtusöögiks või tiimisündmuseks'), ('screen', 'soovi korral ekraan koolituseks')])))
ev = data['sinu-sundmus']
faq_at = next(i for i, (t, v) in enumerate(ev) if v == 'Korduma kippuvad küsimused')
# capacity decided 7 Dec: 50–450+ (live-site FAQ text still has the old figures)
CAP = [('Tahan korraldada suurt kontserti kuni 500 inimesele.', 'Tahan korraldada suurt kontserti 450+ inimesele.'),
       ('Oleme võõrustanud kuni 900 inimesega avalikke pidusid.', 'Korraldame ka suuri avalikke pidusid.'),
       ('Botikusse mahub 15 kuni 900 külalist', 'Botikusse mahub 50–450+ külalist'),
       ('kui ka kuni 900 inimesega avalikke pidusid', 'kui ka suuri avalikke pidusid')]
def cap(x):
    for a, b in CAP:
        x = x.replace(a, b)
    return x
qa = [(t, cap(v)) for t, v in ev[faq_at + 1:]]
assert not any('900' in v for _, v in qa)
items = [f'<details class="q"><summary>{e(v)}</summary><p>{e(qa[i + 1][1])}</p></details>' for i, (t, v) in enumerate(qa) if t == 'h3']
GROUPS = [('Sündmused ja mahutavus', range(0, 6)), ('Ruumid', [6, 7, 8, 9, 14]), ('Toit, joogid ja tehnika', [10, 11, 12, 13, 17, 18, 19, 20, 21]), ('Hind, broneerimine ja asukoht', [15, 16, 22, 23, 24, 25])]
assert sorted(i for _, g in GROUPS for i in g) == list(range(len(items))), len(items)
faq = ''.join(f'<h2>{n}</h2>' + ''.join(items[i] for i in g) for n, g in GROUPS)
page('sinu-sundmus', 'Sinu sündmus', split('g15.jpg', 'Seltskond laua ümber', 'Sinu inimesed, sinu õhtu', paras(['Sünnipäevad, juubelid, pulmad ja muud erapeod. Üldjuhul on kogu Botik privaatselt sinu päralt.'])) + block('packs', ['naisteohtu', 'pidu', 'juubel', 'noored', 'yllatus', 'pere', 'pulm', 'pikklaud', 'teema', 'djpidu', 'yhispidu', 'lopupidu', 'piletiohtu']) + '<div class="text">'
     + paras(['Pakume unikaalset ja inspireerivat keskkonda mistahes sündmuse korraldamiseks. Botikus on 7 aasta jooksul toimunud üle 1000 sündmuse.',
              'Aega saab veeta nii siseruumides kui ka privaatses aias. Baar on avatud ning koos partneri Kopli Köögiga pakume värsket kõhutäidet.',
              'Mahume vastu võtma 15–450+ külalist: väiksem seltskond klaasmajja, suurem saali ja aeda.'])
     + '<p><a href="teemad.html">Ei oska peole teemat valida? Saad inspiratsiooni siit.</a></p>'
     + '<p><a href="ettevotetele.html">Korraldad firma sündmust? Vaata lehte Ettevõtetele.</a></p>'
     + '</div>' + photos('sinu-sundmus') + faq, form=True)

co = [v for t, v in data['ettevotetele'] if t == 'p']
intro = next(v for v in co if v.startswith('Firmasündmuste')).replace('meiegaUnusta', 'meiega. Unusta')
nature = next(v for v in co if v.startswith('Botik on ootamatu'))
rooms = next(v for v in co if v.startswith('Meile ei meeldi raamid'))
page('ettevotetele', 'Ettevõtetele', block('clients') + '<div class="text">' + paras([intro]) + '</div>'
     + block('packs', ['suvepaev', 'joulupidu', 'seminar', 'koolitus', 'tiimipaev', 'klient'])
     + split('g12.jpg', 'Õhtupäike aias', 'Ruumid ja korraldusabi', paras([rooms]) + tiles([('food', 'toit partnerilt (näiteks Kopli Köök) või ise kaasa'), ('mic', 'helisüsteem, mikrofon, projektor'), ('check', 'meisterdamise töötuba vanadest kummikutest')])
             + '<p><a href="https://media.voog.com/0000/0046/7833/files/Botik%20Booklet%20Web.pdf">Ava booklet (PDF)</a></p><p><a href="sinu-sundmus.html">Korduma kippuvad küsimused</a></p>')
     + block('how'), form=True)  # client story goes here once a client has agreed

page('toimumas', 'Avalikud sündmused', '<div class="text">'
     + paras(['Botik on aeg-ajalt lahti kõikidele meie sõpradele: kogukonnaüritused, komöödiaõhtud, muusikaüritused ja muudki.',
              'Kinnitatud sündmused kuupäeva, algusaja ja piletilingiga lisame siia. Praegu leiad need sotsiaalmeediast.'])
     + '<p><a href="https://www.facebook.com/botikbar/events">Facebooki sündmused</a> · <a href="https://www.instagram.com/botik_bar">Instagram</a></p>'
     + '</div><h2>Mis meil on olnud</h2><p class="text">Botik on lava ka loomeinimestele.</p>'
     + split(gal('Näitus', NAITUS), '', 'Näitused', paras(['Fotod ja kunst saalis, akende ja seinte peal, aed taustaks.']))
     + split(gal('Vestlusõhtu', VESTLUS), '', 'Vestlusõhtud', paras(['Külaline, mikrofon ja saalitäis kuulajaid.']))
     + split(gal('Luuleõhtu', LUULE), '', 'Luuleõhtud', paras(['Hämar saal, soe valgus ja autorid oma tekstidega.']))
     + split(gal('Komöödiaõhtu', H['komoodia']), '', 'Komöödiaõhtud', paras(['Püstijalakomöödia saalis, publik lähedal.']))
     + split(gal('Töötuba', H['tootuba']), '', 'Töötoad', paras(['Käed tööle, näiteks meisterdamine vanadest kummikutest.']))
     + split(gal('Mälumäng', H['malumang']), '', 'Mälumängud', paras(['Võistkonnad laudade ümber ja küsimused terveks õhtuks.']))
     + '<div class="text"><h2>Too oma idee Botikusse</h2><p>Kontsert, mänguõhtu, näitus või vestlusring: sina tood sisu ja eestvedamise, meie ruumi ja kokkulepitud toe. Piletid, turundus, tehnika ja kulud lepime enne kokku.</p><p><a href="index.html#paring">Räägi oma ideest</a></p></div>')

ALBUMS = [('Aed', AED), ('Katuseaed', KATUS), ('Klaasmaja', KLAAS), ('Suur saal', SUUR), ('Väike saal ja baar', VAIKE + BAAR + [f for f in SAAL if f not in BAAR]),
          ('Aiaköök ja toit', H['aiakook']), ('DJ-peod', H['djpidu']), ('Kontserdid ja peod', PEOD), ('Teemapeod ja festivalid', H['teema']),
          ('Suvepäevad ja koosviibimised', H['suvi']), ('Jõulud ja talv', H['joulud']), ('Vestlus- ja luuleõhtud', VESTLUS + LUULE),
          ('Komöödia, töötoad ja mälumängud', H['komoodia'] + H['tootuba'] + H['malumang']), ('Botik taevast', H['taevast'])]
jump = '<p class="jump">' + ''.join(f'<a href="#a{i}">{n}</a>' for i, (n, _) in enumerate(ALBUMS)) + '</p>'
page('galerii', 'Galerii', jump + ''.join(f'<h2 id="a{i}">{n}</h2>' + gal(n, list(dict.fromkeys(f)), 'album') for i, (n, f) in enumerate(ALBUMS)))

# theme ideas: our own photos set the mood, decoration ideas are links to Pinterest (never copied pictures)
THEMES = [
    ('Disko ja neoon', ['h03-15', 'h03-10', 'h03-22', 'h03-02', 'h03-05'], 'Värvilised tuled, peegelkera meeleolu ja tantsupõrand. Riietuseks kõik, mis särab.', 'disco party decor neon'),
    ('Pikk laud kasvuhoones', ['h24-23', 'h27-00', 'h15-08', 'h15-07'], 'Üks pikk laud, küünlad ja rohelus ümber. Sobib sünnipäevale, kus tahad päriselt juttu ajada.', 'long table greenhouse dinner decor'),
    ('Talvine lõkkeõhtu', ['h27-01', 'h07-02', 'h05-18', 'h27-02'], 'Lõke, kamin, pleedid ja soojad joogid. Lumi teeb poole kujundusest ise ära.', 'cozy winter bonfire party'),
    ('Aiapidu keset rohelust', ['h12-19', 'h12-05', 'h10-03', 'h12-06'], 'Lillekroonid, klaaspurgid, valgusketid ja kerged riided. Aed on juba pool dekoratsiooni.', 'garden party boho decor'),
    ('Tänavatoidu festival', ['h04-06', 'h24-11', 'h04-04', 'h16-10'], 'Väikesed letid, paberist menüüd ja toit, mida saab püsti süüa.', 'street food party decor'),
    ('Rahvalik kevadlaat', ['h08-00', 'h08-14', 'h08-04', 'h01-12'], 'Mustrilised rätid, vimplid, laulud ja väike turg õues.', 'folk spring fair party decor'),
]
def pin(q):
    return f'<p><a href="https://www.pinterest.com/search/pins/?q={q.replace(" ", "%20")}" target="_blank" rel="noopener">Dekoratsiooniideed Pinterestis</a></p>'
# one article per theme (own URL and title for search). Practical facts come from the site's own FAQ.
ARTICLES = {  # name: (slug, where in Botik, what to bring)
    'Disko ja neoon': ('teema-disko', 'Disko sobib suurde saali: 200 m², lagi 4 m, helisüsteem ja meeleoluvalgus on kohapeal. Vaheajal saab aeda hingama.', 'Läikivad kangad, peegelkild, helkivad käepaelad ja riietumisjuhis kutsele. Oma DJ või esitusloend.'),
    'Pikk laud kasvuhoones': ('teema-pikk-laud', 'Väiksemale seltskonnale sobib klaasmaja: 20 m², kaminaga, kasutatav ka talvel. Suurema laua saame läbi rääkida saalis.', 'Laudlina või -jooksja, küünlad, nimesildid ja lilled. Küünlad on lubatud, kui need on turvaliselt asetatud.'),
    'Talvine lõkkeõhtu': ('teema-talvine-loke', 'Aias on lõke, sees kamin. Talvel mahub kogu Botikusse umbes sada inimest.', 'Soojad riided, pleedid, kindad ja midagi lõkke kohal küpsetamiseks. Joogikaardile glögi küsi pakkumisse.'),
    'Aiapidu keset rohelust': ('teema-aiapidu', 'Pidu käib sala-aias, aed ja õueala on kokku 400 m². Katuseaed on juunist septembri lõpuni ja kokkuleppel.', 'Valgusketid, klaaspurgid, lilled ja pleedid jahedaks õhtuks. Vihma puhuks mõelge sisevariant läbi.'),
    'Tänavatoidu festival': ('teema-tanavatoit', 'Õueköök sobib popup-köögile või cateringile. Toidu saab partnerilt, näiteks Kopli Köögist, või tuua ise.', 'Käsitsi kirjutatud menüüd, paberist nõud ja väikesed sildid, mis näitavad, kust mida saab.'),
    'Rahvalik kevadlaat': ('teema-kevadlaat', 'Laadaks sobib aed ja õueala (400 m²): letid, väike lava ja lõke saavad kõrvuti.', 'Vimplid, mustrilised rätid ja linad, korvid ning esinejad, kui soovite elavat muusikat.'),
}
assert [n for n, *_ in THEMES] == list(ARTICLES)
GOOD = ('<h2>Hea teada</h2>' + tiles([('cal', 'pidu kuni kella 2-ni, erikokkuleppel kauem'), ('check', 'kaunistama võib tulla varem'),
        ('food', 'toit partnerilt või ise kaasa'), ('image', 'näitame pilte varasematest pidudest')]))
for name, pics, txt, q in THEMES:
    slug, where, bring = ARTICLES[name]
    others = ''.join(f'<li><a href="{ARTICLES[o][0]}.html">{o}</a></li>' for o in ARTICLES if o != name)
    page(slug, name, f'<div class="text"><p>{txt} Allolevad pildid on Botikust ja näitavad meeleolu.</p></div>'
         + split(gal(name, pics), '', 'Kus Botikus', f'<p>{where}</p>')
         + f'<div class="text"><h2>Mida kaasa võtta</h2><p>{bring} Dekoratsioonid tood ise, meie ruumid sobivad paljude teemadega.</p>' + pin(q) + GOOD
         + f'<h2>Teised teemad</h2><ul>{others}</ul></div>')
page('teemad', 'Teemapeo ideed', '<div class="text"><p>Ei oska peole teemat valida? Siit saad hoogu. Pildid on Botikust ja näitavad meeleolu, mitte valmis kujundust.</p></div>'
     + ''.join(split(gal(n, p), '', n, f'<p>{txt}</p><p><a href="{ARTICLES[n][0]}.html">Loe lähemalt: {n}</a></p>') for n, p, txt, q in THEMES))

# draft: the bracketed parts are for Kairiin to fill in, nothing about the person is made up
page('lugu-kairiin', 'Kairiin: mida ma Botikus teen', '<div class="text"><p><strong>Mustand, mitte avaldamiseks.</strong></p>'
     '<h2>Kes ma olen</h2><p>Tere, mina olen Kairiin. [Üks kuni kaks lauset: kust tuled ja kuidas Botikusse jõudsid.]</p>'
     '<h2>Mida ma teen</h2><p>[Sinu ülesanded Botikus, tavaliste sõnadega.]</p>'
     '<h2>Üks tavaline päev</h2><p>[Mis hommikul esimesena ette võtad ja millega päev lõpeb.]</p>'
     '<h2>Minu lemmiknurk</h2><p>[Koht Botikus, mis sulle kõige rohkem meeldib, ja miks.]</p></div>')


DR = '<p><strong>Mustand, mitte avaldamiseks.</strong> Kohad [nurksulgudes] täidab inimene ise; midagi ei ole tema kohta välja mõeldud.</p>'
def person(slug, name, extra):
    page(slug, name + ': mida ma Botikus teen', '<div class="text">' + DR
         + f'<h2>Kes ma olen</h2><p>[Mina olen {name}. Üks-kaks lauset: kust tuled ja kuidas Botikusse jõudsid.]</p>'
         + extra + '<h2>Üks tavaline päev</h2><p>[Mis hommikul esimesena ette võtad, mis päeval juhtub ja millega päev lõpeb. Näiteks: kes tuleb, mida valmis seada, mis kell uks lahti.]</p>'
         '<h2>Minu lemmiknurk</h2><p>[Koht Botikus, mis sulle kõige rohkem meeldib, ja miks.]</p>'
         '<h2>Kellele ma tahaksin ust avada</h2><p>[Missugust alustajat, loojat või kogukonnaprojekti tahaksid siin näha?]</p></div>')
person('lugu-juula', 'Juula', '<h2>Mida ma teen</h2><p>[Sinu ülesanded: päringud, kokkulepped, päev kohapeal. Telefoni +372 5908 9283 vastad sina.]</p>')
person('lugu-tanel', 'Tanel', '<h2>Mida ma teen</h2><p>[Taneli ülesanded Botikus ja lugu sellest, miks Botik tehti.]</p>')
page('kogukond', 'Botik ja kogukond', '<div class="text"><p><strong>Mustand: kontrolli ja täienda enne avaldamist.</strong></p>'
     '<p>Botik ei ole ainult sündmuskoht. Avasime 2019. aasta kevadel, kui Põhjala tehas oli alles ärkamas, ja tahtsime baari, kuhu saab tulla kogu perega. Tehas oli kunagi kummivabrik, nüüd on see koht, kus inimesed teevad, näevad ja kohtuvad. Siin on ruumi igaühele, kellel on plaan: väikesel loojal ja sünnipäevalapsel, tiimil ja naabril.</p>'
     '<h2>Alustavale loojale</h2><p>Meie ruumid, aed ja lava on mõeldud ka neile, kes alles alustavad: muusikud, humoristid, mälumängurid, käsitöölised, moe- ja kunstiinimesed. Sina tood sisu, meie ruumi, tehnika ja abikäe. [Täida: mis tingimustel alustajaid toetame.]</p>'
     '<h2>Sinu päevale ja õhtule</h2><p>Sünnipäev, juubel, pulm, firmapidu, tiimipäev või koolitus: tule oma inimestega ja tunne end koduselt. Aitame läbi mõelda ruumi ja päeva kulgu, meil on kogemust ning oleme koha peal abivalmid. Summa lepime kokku ühe korraga ja varem sättima tulemine ei maksa juurde.</p>'
     '<h2>Mida siin juba on juhtunud</h2><ul><li>Komöödia ja stand-up õhtud (Comedy Estonia).</li><li>Mälupuravik ja teised mängud.</li><li>Aiakontserdid ja Sofar Soundsi õhtud.</li><li>Moeshow (ERKI) ja kokteiliõhtud (World Class).</li><li>Koerte sõbrapäev, kus tutvusid inimesed ja nende koerad.</li></ul>'
     '<h2>Meie inimesed</h2><p>Botikus on näod, mitte kontor: <a href="lugu-juula.html">Juula</a>, <a href="lugu-tanel.html">Tanel</a> ja <a href="lugu-kairiin.html">Kairiin</a> räägivad, mida nad siin teevad.</p>'
     '<h2>Üks päev Botikus</h2><p>Loe, <a href="blogi-botik-paeval-ja-ohtul.html">kuidas üks reede võib siin kulgeda</a>.</p></div>' + gal('Botik kogukonnas', ['h12-19', '6-3_kontsert9', '6-5_Aed_ohtu']) + QUICK.replace('Kirjuta meile', 'Räägi meile oma ideest').replace('Kirjuta lühidalt oma mõtted või jäta kontakt, siis võtame ühendust.', 'Kas oled looja, korraldad oma päeva või ei tea veel? Kirjuta lühidalt, siis mõtleme koos.'))

page('joogid', 'Joogid', '<div class="text"><p><strong>Mustand: täpse valiku ja nimed kinnitab Tanel.</strong> Hindu siia ei pane: need on pakkumises selgelt kirjas.</p>'
     '<p>Meie baari menüü on lai, aga lihtne. Peame oluliseks puhtaid, traditsioonilisi maitseid ja kodumaist toorainet, kus saab.</p>'
     '<h2>Mis meil on</h2><ul><li><strong>Kokteilid.</strong> Klassikud ja hooajalised. Suvel noppid aiast rohelise oksa otse kokteili sisse.</li><li><strong>Veinid.</strong> [Täida: valged, punased, vahuvein.]</li><li><strong>Õlu.</strong> [Täida: kraanist ja pudelist, kohalikud.]</li><li><strong>Alkoholivabad joogid.</strong> [Täida: limonaadid, alkoholivabad kokteilid, kohv ja tee.]</li><li><strong>Talvel.</strong> Glögi ja kuum punš, mida joob lõkke ääres.</li></ul>'
     '<h2>Sinu peole sobivaks</h2><p>Soovi korral teeme sinu peole ühe-kaks erikokteili. Kui sulle meeldib mõni jook, mida meil pole, ostame selle sisse: meil on lepingud suuremate joogitarnijatega, nii et lemmikšampus või -vein tuleb ka sinu õhtule.</p>'
     '<h2>Näidismenüüd</h2><p>Need on näited, mitte kinnitatud menüüd. Täpse valiku lepime kokku sinu seltskonnaga.</p>'
     '<h3>Tüdrukute õhtu</h3><ul><li>Cosmopolitan</li><li>[Vahuveinikokteil]</li><li>[Alkoholivaba kokteil]</li><li>Väike suupistelaud Kopli Köögist, kui soovid</li></ul>'
     '<h3>Firma jõulupidu</h3><ul><li>Glögi ja kuum punš</li><li>Õlu ja vein</li><li>Alkoholivabad joogid</li></ul>'
     '<h3>Suveõhtu aias</h3><ul><li>Tsitruseline kokteil rohelise oksaga aiast</li><li>Õlu ja vein</li><li>Alkoholivabad joogid</li></ul>'
     '<p>Tahad oma menüüd? <a href="sinu-sundmus.html">Vaata, kuidas õhtu võiks kulgeda</a> või <a href="kontakt.html">kirjuta meile</a>.</p></div>' + gal('Joogid Botikus', ['5-1_Aed_loojang5', '6-5_Aed_ohtu']))


from posts import POSTS, DRAFT
LINKS.update({slug: slug + '.html' for slug, *_ in POSTS})
for slug, title, pics, lead, secs in POSTS:
    page(slug, title, '<div class="text">' + DRAFT + f'<p>{lead}</p>' + ''.join(f'<h2>{h}</h2>' + (t if t.startswith('<') else f'<p>{t}</p>') for h, t in secs) + '</div>' + gal(title, pics))

stories = [('Firmasuvepäevad Tallinnas: kuidas korraldada päev, mida meenutatakse soojusega veel aastaid hiljem?', 'Igal sügisel', 'firmasuvepaevad-tallinnas-kuidas-korraldada-paev-mida-meenutatakse-soojusega-veel-aastaid-hiljem'),
           ('Loodus, rohelus ja rahu linnamelu keskel', 'Eestlased on', 'loodus-rohelus-ja-rahu-linnamelu-keskel'),
           ('Mina olen kuus, Botik on kuus ja meil tuleb pidu', 'Ma olen kuus', 'mina-olen-kuus-botik-on-kuus-ja-meil-tuleb-pidu-ehk-tahtsad-maailma-asjad-labi-kuueaas')]
STORY_PICS = [['5-2_Aed_paev5', '2-3_Aed_paev4', '5-4_Aed_paev7'], ['V10', 'V11', '3-5_Kasvuhoone6'], ['6-1_Emotsioon', '6-3_kontsert9', '6-5_Aed_ohtu']]
POSTLINKS = ''.join(split(gal(t, pics), '', t, f'<p>{lead}</p><p><a href="{slug}.html">Loe</a></p>') for slug, t, pics, lead, _ in POSTS)
body = (POSTLINKS + split(gal('Teemapeo ideed', ['h03-15', 'h24-23', 'h27-01']), '', 'Teemapeo ideed', '<p>Kuus meeleolu, millest oma peo teema leida.</p><p><a href="teemad.html">Vaata ideid</a></p>')
        + split(gal('Botikus', ['h12-19', 'h12-05']), '', 'Kairiin: mida ma Botikus teen', '<p>Mustand: lugu ootab täiendamist.</p><p><a href="lugu-kairiin.html">Loe mustandit</a></p>'))
for (title, start, slug), pics in zip(stories, STORY_PICS):
    first = next(v for t, v in data['blogi'] if v.startswith(start))
    teaser = first[:220].rsplit(' ', 1)[0] + ' …'
    body += split(gal(e(title), pics), '', e(title), f'<p>{e(teaser)}</p><p><a href="https://botikaed.ee/blogi/{slug}">Loe kogu lugu (praegusel saidil)</a></p>')
body += split(gal('Tanel', ['h12-19']), '', 'Tanel: mida ma Botikus teen', '<p>Mustand: lugu ootab täiendamist.</p><p><a href="lugu-tanel.html">Loe mustandit</a></p>') + split(gal('Juula', ['h12-05']), '', 'Juula: mida ma Botikus teen', '<p>Mustand: lugu ootab täiendamist.</p><p><a href="lugu-juula.html">Loe mustandit</a></p>') + split(gal('Botik kogukonnas', ['6-3_kontsert9']), '', 'Botik ja kogukond', '<p>Ruum väikestele loojatele, alustajatele ja naabritele.</p><p><a href="kogukond.html">Loe lähemalt</a></p>')
page('blogi', 'Botiku lood', body)

page('kontakt', 'Kontakt', '<div class="text"><p>Mõni küsimus jäi õhku? Võta meiega ühendust.</p>'
     '<p>Juula<br><a href="tel:+37259089283">+372 5908 9283</a><br><a href="mailto:botik@pohjalatehas.ee">botik@pohjalatehas.ee</a></p>'
     '<p>Botik ja aed OÜ, reg 14717492<br>Marati 5a, 11712 Tallinn</p>'
     '<p>Trammid 1 ja 2, bussid 32 ja 72.</p><p>Tahad ruume enne näha? Kirjuta või helista, siis lepime kokku aja, millal saad tulla.</p>'
     '<p><a href="https://www.google.com/maps/search/?api=1&amp;query=Marati+5a+Tallinn">Ava kaardil</a></p></div>' + photos('kontakt') + QUICK)

page('privaatsus', 'Privaatsustingimused', '<div class="text"><p>Kehtivad alates 10. novembrist 2026. Siin on kirjas, milliseid andmeid Botik sinu kohta kogub, milleks neid kasutame ja millised on sinu õigused.</p>'
 '<h2>Kes andmeid töötleb</h2><p>Botik ja Aed OÜ (registrikood 14717492)<br>Registriaadress: Ketta tn 2, Tallinn<br>Botiku asukoht: Marati 5a, Tallinn (Põhjala tehas)<br>E-post: <a href="mailto:botik@pohjalatehas.ee">botik@pohjalatehas.ee</a></p>'
 '<h2>Milliseid andmeid kogume ja milleks</h2><ul><li><strong>Päringud ja broneeringud.</strong> Kui küsid pakkumist või broneerid ürituse, kogume nime, e-posti, telefoni, ettevõtte nime ja ürituse andmed. Neid on vaja, et vastata, teha pakkumine ja korraldada üritus.</li>'
 '<li><strong>Tagasiside.</strong> Tagasiside vormis kogume hinnangu ja kommentaari. E-posti küsime ainult siis, kui soovid meilt uudiseid.</li>'
 '<li><strong>Uudised ja pakkumised.</strong> Saadame e-kirju ainult neile, kes on selleks nõusoleku andnud. Klientidele võime saata pakkumisi sarnaste teenuste kohta. Igas kirjas saab loobuda.</li>'
 '<li><strong>Kodulehe külastus.</strong> Statistika- ja reklaamiküpsiseid kasutame ainult sinu nõusolekul. Vt lõiku „Küpsised“.</li></ul>'
 '<h2>Kellega andmeid jagame</h2><p>Kasutame usaldusväärseid teenusepakkujaid, kes töötlevad andmeid meie juhiste järgi:</p><ul><li>Zoho (Bigin): kliendihaldus</li><li>Google (Workspace, Forms, Analytics, Ads): e-post, vormid, statistika ja reklaam</li><li>Meta (Facebook, Instagram): reklaam</li><li>Voog: kodulehe majutus</li><li>raamatupidaja: arved</li></ul>'
 '<p>Mõni neist teenustest võib andmeid töödelda väljaspool Euroopa Liitu. Sel juhul kaitsevad andmeid Euroopa Komisjoni kinnitatud lepingutingimused või EL–USA andmekaitseraamistik.</p>'
 '<h2>Kui kaua andmeid hoiame</h2><ul><li>Kliendiandmed (kes on Botikus ürituse korraldanud): kuni 7 aastat pärast viimast üritust või suhtlust.</li><li>Päringud, millest üritust ei tulnud: kuni 5 aastat pärast viimast suhtlust.</li><li>Arved: 7 aastat, nagu nõuab raamatupidamise seadus.</li><li>Turundusnõusolek: kuni võtad selle tagasi.</li><li>Küpsised: kuni 2 aastat või kuni muudad oma valikut.</li></ul>'
 '<h2 id="kupsised">Küpsised</h2><ul><li><strong>Vajalikud:</strong> hoiavad lehe töös ja jätavad meelde sinu küpsisevaliku.</li><li><strong>Statistika:</strong> Google Analytics, et näha, kuidas lehte kasutatakse.</li><li><strong>Reklaam:</strong> Meta Pixel ja Google\'i küpsised, et näidata Botiku reklaami inimestele, kes on lehte külastanud.</li></ul>'
 '<p>Statistika- ja reklaamiküpsised laaditakse ainult sinu nõusolekul. Valikut saad igal ajal muuta lehe allosas lingiga „Küpsiste seaded“. <button type="button" class="linkbtn" data-cookies>Ava küpsiste seaded</button></p>'
 '<h2>Sinu õigused</h2><p>Sul on õigus oma andmetega tutvuda, neid parandada, lasta need kustutada, piirata nende kasutamist ja esitada vastuväide. Nõusoleku saad igal ajal tagasi võtta. Kirjuta meile: <a href="mailto:botik@pohjalatehas.ee">botik@pohjalatehas.ee</a>.</p>'
 '<p>Kui leiad, et oleme sinu andmeid valesti kasutanud, võid pöörduda <a href="https://www.aki.ee">Andmekaitse Inspektsiooni</a> poole.</p>'
 '<h2 lang="en">Privacy policy (in English)</h2><p lang="en">Botik ja Aed OÜ (reg. code 14717492, registered address Ketta tn 2, Tallinn; Botik is located at Marati 5a, Tallinn; botik@pohjalatehas.ee) processes the data you give us when you send an enquiry or book an event (name, e-mail, phone, company, event details) to answer you and organise the event. We send newsletters only with your consent. Statistics and advertising cookies (Google Analytics, Meta Pixel, Google Ads) are used only with your consent; change your choice with the “Cookie settings” link at the bottom of the page. Our service providers are Zoho, Google, Meta, Voog and our accountant. We keep client data up to 7 years after the last event or contact, enquiries that did not lead to an event up to 5 years, invoices 7 years. You have the right to access, correct or delete your data, restrict or object to its use, and withdraw consent at any time. Contact us, or the Estonian Data Protection Inspectorate (aki.ee).</p></div>')

EN = ('<div class="text" lang="en"><p><strong>Botik is a hidden garden bar and event venue in the old Põhjala factory in Kopli, Tallinn (Marati 5a).</strong> '
 'Birthdays, weddings, company parties, seminars, concerts: your people, your evening.</p>'
 '<h2>At a glance</h2><ul><li>Capacity: 15 to 450+ guests. Small groups (from 15) fit the glasshouse; big parties use the hall and the garden. About 100 in winter.</li>'
 '<li>Spaces: large hall (200 m², ceiling 4 m), small hall (45 m²), secret garden, glasshouse with a fireplace, tower terrace, rooftop garden (June to September, by agreement).</li>'
 '<li>On site: bar, sound system, microphone, projector, mood lighting. Food from our partner Kopli Köök across the door, from the garden kitchen in summer, or from your own caterer by agreement.</li>'
 '<li>Parties can run until 2 a.m. (longer by agreement). Wheelchair access. Dogs are welcome.</li>'
 '<li>Price: we make an individual offer (rental fee or a minimum bar spend).</li></ul>'
 '<h2>Spaces and seasons</h2><table class="tbl"><thead><tr><th scope="col">Space</th><th scope="col">Size</th><th scope="col">When</th><th scope="col">Good for</th></tr></thead><tbody>'
 '<tr><td>Large hall</td><td>200 m², 4 m ceiling</td><td>all year</td><td>seminars up to 200 seats, parties, concerts (450+ April to November)</td></tr>'
 '<tr><td>Small hall</td><td>45 m²</td><td>all year, heated</td><td>small groups, meetings, talks</td></tr>'
 '<tr><td>Glasshouse</td><td>20 m², fireplace</td><td>all year</td><td>from 15 people: team events, ladies’ nights, dinners</td></tr>'
 '<tr><td>Secret garden</td><td>400 m² with yard</td><td>spring to autumn, bonfire in winter</td><td>summer days, garden parties, ceremonies</td></tr>'
 '<tr><td>Rooftop garden</td><td>200 m²</td><td>June to end of September, by agreement</td><td>ceremonies, presentations, small parties</td></tr>'
 '<tr><td>Garden kitchen</td><td>outdoor kitchen</td><td>summer</td><td>food in the garden; the other option is Kopli Köök</td></tr></tbody></table>'
 '<h2>What people ask us for</h2><ul><li>Company parties and Christmas parties (about 100 in winter)</li><li>Summer days and team days, from 15 people</li><li>Birthdays with dancing, weddings and welcome evenings</li>'
 '<li>DJ nights, concerts, stand-up and ticketed shows by outside organisers</li></ul>'
 '<blockquote><p>“Our garden, rooms and team are designed to let events unfold naturally, without excessive staging or forced formats. You simply show up. The rest comes to life with us.”</p><p class="by">Botik</p></blockquote>'
 '<h2>Come and see</h2><p>Write or call and we will agree a time when you can visit.</p>'
 '<p>Juula<br><a href="tel:+37259089283">+372 5908 9283</a><br><a href="mailto:botik@pohjalatehas.ee">botik@pohjalatehas.ee</a><br>Marati 5a, 11712 Tallinn. Trams 1 and 2, buses 32 and 72.</p>'
 '<p><a href="https://www.google.com/maps/search/?api=1&amp;query=Marati+5a+Tallinn">Open map</a> · <a href="index.html">Eesti keeles (Estonian)</a></p></div>')
page('en', 'Botik: garden bar and event venue in Tallinn', EN)

# self-check: every card's button has a matching option in the enquiry form
missing = set(re.findall(r'data-kava="(\w+)"', (root / 'packs.html').read_text())) - set(re.findall(r'<option value="(\w+)"', index))
assert not missing, missing

# self-check: every local link and anchor resolves, no menu link still points at the live pages
for f in ['index.html', *LINKS.values()]:
    s = (out / f).read_text()
    for href in re.findall(r'(?<!rel="canonical" )href="([^"]+)"', s):
        if href.startswith(('http', 'mailto', 'tel')):
            assert href.rsplit('botikaed.ee/', 1)[-1] not in LINKS or f == 'en.html' or href == 'https://botikaed.ee/' + f.removesuffix('.html'), (f, href)
            continue
        file, _, anchor = href.partition('#')
        file = file.partition('?')[0]
        target = out / (file or f)
        assert target.exists(), (f, href)
        assert not anchor or f'id="{anchor}"' in target.read_text(), (f, href)
print('built', len(LINKS), 'pages, links ok')
