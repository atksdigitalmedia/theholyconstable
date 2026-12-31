#!/usr/bin/env python3
"""Builds the static pages of theholyconstable site.

Run from the repo root:  python3 tools/build.py
Edit the BOOKS list (and the page sections below) to change content; every page
shares the same head, header, readers' list and footer.
House rule: no em dashes or en dashes anywhere in the copy.
"""
import json, math, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://theholyconstable.vercel.app'   # change to https://theholyconstable.ca once the domain is live
# To put a book on sale: set status='out' and add its Amazon.ca link and formats below.
AMAZON = {
  1: 'https://www.amazon.ca/dp/106971982X',
  2: 'https://www.amazon.ca/dp/1069719838',
  3: 'https://www.amazon.ca/dp/1069719846',
  4: 'https://www.amazon.ca/dp/1069719854',
}
FORMATS = {1: 'in Kindle and paperback', 2: 'in paperback', 3: 'in paperback', 4: 'in paperback'}

BOOKS = [
  dict(n=1, word='One', slug='until-the-end-of-the-world', title='Until the End of the World', cls='b1',
       art='art1', cover='book1', years='1357 to 1367', status='out',
       hook='A king who loved a woman the kingdom would not accept.',
       cover_alt='Two carved tombs in a candlelit abbey church',
       desc=[
        'Portugal, 1357. Pedro I comes to the throne two years after his father had Inês de Castro killed at Coimbra. He stammers, hunts, keeps the law hard and his table open, and he has not forgiven anyone.',
        'Over ten years he moves her body seventeen leagues to Alcobaça, goes after the three men blamed for her death, and dispenses a justice so personal that his people call him the Executioner. His secretary, Gonçalo Vasques, writes down every case.',
        'Two of his sons are called João, one by Inês and one by Teresa, a Galician lady, and the kingdom will remember only one of them. At the far end of the last hall, a boy of six named Nuno Álvares Pereira is asleep. He will become Constable of Portugal, and a saint.'],
       cast=[('Pedro I', 'King of Portugal from 1357. He stammers, hunts, and keeps a justice so hard that his people call him the Executioner.'),
             ('Inês de Castro', 'Killed at Coimbra in 1355. She speaks only in three remembered scenes.'),
             ('Gonçalo Vasques', 'The king’s secretary, who writes down every case.'),
             ('Teresa', 'A Galician lady, mother of the king’s son João.'),
             ('Fernando', 'Pedro’s heir, son of his lawful queen.'),
             ('Nuno Álvares Pereira', 'Six years old, asleep at the far end of the hall.')]),
  dict(n=2, word='Two', slug='the-dying-kingdom', title='The Dying Kingdom', cls='b2',
       art='art2', cover='book2', years='1371 to 1383', status='out',
       hook='Portugal, 1371. The king has married another man’s wife.',
       cover_alt='A torn royal banner of Portugal on a castle wall walk, with a crown and a sealed letter',
       desc=[
        'Fernando of Portugal is young, handsome and already pledged to a princess of Aragon. He wants Leonor Teles, the wife of a lord of Beira. When a Lisbon tailor brings the city to the palace gate, the king sends down word that the lady is no wife of his. He marries her anyway. Afterwards, hands are cut off.',
        'For twelve years the new queen keeps her place at the centre of a failing kingdom. The wars with Castile go badly. A fleet goes down at Saltes. The king’s half-brother kills his own secret wife, the queen’s sister, on a rumour no one can trace. The Master of Avis is arrested at Évora, and when riders come in the night with letters, the knight who holds him will not act on them. The king’s only daughter is promised to four husbands in turn and married to a fifth, the King of Castile. When Fernando dies in 1383, the kingdom is promised to her, a girl of ten and now Queen of Castile, and the towns begin to refuse her.',
        'At the edge of all this stands the Prior’s son, Nuno Álvares Pereira. He is so small when he comes to court that no harness in Santarém fits him until the Master of Avis lends the one he wore as a child. He wants to live like Galahad and is married at sixteen. He lays his first ambush in the vineyards below Lisbon. The last time the book sees him, he is walking out of a royal wedding feast at Elvas, past a table he has just brought down.'],
       cast=[('Leonor Teles', 'The wife of a lord of Beira, who becomes Fernando’s queen and holds her place for twelve years.'),
             ('Fernando I', 'King from 1367: young, handsome, and pledged to a princess of Aragon when he chooses otherwise.'),
             ('Maria Teles', 'The queen’s sister, and the secret wife of the king’s half-brother.'),
             ('Fernão Vasques', 'The Lisbon tailor who brings the city to the palace gate.'),
             ('The Master of Avis', 'The king’s half-brother, arrested at Évora.'),
             ('Nuno Álvares Pereira', 'The Prior’s son, who wants to live like Galahad.')]),
  dict(n=3, word='Three', slug='the-defender-of-the-realm', title='The Defender of the Realm', cls='b3',
       art='art3', cover='book3', years='1383 to 1385', status='out',
       hook='Lisbon, December 1383. The Master of Avis has decided that Andeiro must die, and that he will do it himself.',
       cover_alt='A painted battle banner on an open plain at dusk, with a helmet and a lantern',
       desc=[
        'What follows is a kingdom choosing sides. The queen flees the city, the King of Castile crosses the border to claim the crown for his wife, and many of Portugal’s lords ride to meet him.',
        'Nuno Álvares Pereira, twenty-three years old, goes the other way. Within a year he is holding the open plain at Atoleiros and Lisbon is under siege by land and river. In the spring of 1385, at Coimbra, the question of who should be king is argued out before the whole realm.'],
       cast=[('The Master of Avis', 'Pedro’s son by Teresa, who kills Count Andeiro and is named ruler and defender of the realm.'),
             ('Leonor Teles', 'The queen regent, who leaves Lisbon in December 1383.'),
             ('Nuno Álvares Pereira', 'Twenty-three, who goes the other way.'),
             ('João das Regras', 'The lawyer who argues the Master’s case at Coimbra.'),
             ('Silvestre Esteves', 'Lisbon’s proctor, a voice of the city through the siege.'),
             ('The King of Castile', 'Who crosses the border to claim the crown for his wife.'),
             ('Pedro Fernández de Velasco', 'His chamberlain, before the walls of Lisbon.')]),
  dict(n=4, word='Four', slug='where-the-banner-stood', title='Where the Banner Stood', cls='b4',
       art='art4', cover='book4', years='1385 to 1389', status='out',
       hook='He held the ground at Aljubarrota. Then he kept paying for it.',
       cover_alt='A torn banner on a staff in the heather at dusk, with a fallen banner bearing the red cross of Santiago at its foot',
       desc=[
        'Portugal, spring 1385. The Cortes at Coimbra have made the Master of Avis king, and Nuno Álvares Pereira his constable. The King of Castile still claims the crown for his wife, and in the summer he crosses the border with an army far larger than any the new king can raise.',
        'On a Monday in August, on a heath below Aljubarrota, the Portuguese hold their ground. By midnight the King of Castile has reached Santarém, and one of the constable’s brothers lies dead among the Castilians.',
        'The war goes on for four more years. The constable carries it into Castile and kneels between two rocks at Valverde while his men beg him to send the banner forward. The Duke of Lancaster lands in Galicia to claim Castile, and his daughter Philippa comes to Oporto to marry the King of Portugal. In 1389 the war ends without a battle, in a hall at Monção, where a truce is read aloud and the King of Castile still calls himself King of Portugal.'],
       cast=[('Nuno Álvares Pereira', 'Constable of Portugal at twenty-five, who holds the ground at Aljubarrota.'),
             ('João I', 'The Master of Avis, king since the Cortes at Coimbra.'),
             ('The King of Castile', 'Who still claims the crown for his wife.'),
             ('Pero López de Ayala', 'A Castilian lord and chronicler, taken prisoner on the field.'),
             ('The Duke of Lancaster', 'Who lands in Galicia to claim the crown of Castile.'),
             ('Philippa of Lancaster', 'His daughter, who comes to Oporto to marry the king.')]),
  dict(n=5, word='Five', slug='the-name-he-kept', title='The Name He Kept', cls='b5',
       art='art5', cover='book5', years='1390 to 1433', status='soon',
       hook='The war is won. Now the king’s counsellors say the constable holds half the kingdom.',
       cover_alt='A folded Welsh cloth and a clay lamp on a chest in a bare stone cell, with a low orange light in the window',
       desc=[
        'Portugal, October 1390. King Juan of Castile falls from his horse at Alcalá and dies, and the crown goes to a boy. A truce of fifteen years follows. The constable, who has won the war, finds that the peace is harder to hold.',
        'At court the counsel runs against him, and the talk is that he holds half the kingdom. At Oporto a settlement makes his vassals the king’s. Then the war comes back. Badajoz is taken for the king while the constable is elsewhere, and at Villalba the mantle is dragged off his back and he rides on in his doublet, under the raised swords of his own men.',
        'An arbitration at Olivença names a penalty of a hundred thousand marks of gold, and in 1411 the peace is sealed. In 1415 the fleet sails for Ceuta, and at the Fez gate the king gives an order that the constable is on no account to go out.',
        'Nuno ends his life among the friars of the Carmo, the house he built in Lisbon. He dies in 1431, and the king follows him two years later. Lopes’s chronicle stops in 1411, and for the constable’s last sixteen years the old Life gives about two printed pages. This book is built on those pages.'],
       cast=[('Nuno Álvares Pereira', 'Constable of Portugal, Count of Barcelos, Ourém and Arraiolos. He dies in 1431, at seventy.'),
             ('João I', 'The king, until his death at Lisbon on 14 August 1433.'),
             ('Philippa of Lancaster', 'The queen, until her death in the summer of 1415.'),
             ('Duarte', 'The king’s heir, who is prince by the last chapters.'),
             ('Beatriz', 'The constable’s daughter.'),
             ('The Infante Dinis', 'Son of King Pedro, who lives in Castile and comes in by Sabugal calling himself king.')]),
]
LATER = [
]
NAV = [('/#books', 'The books', 'books'), ('/history', 'History', 'history'), ('/companion', 'Companion', 'companion'), ('/about', 'Author', 'about')]

e = html.escape

def head(title, desc, path, img='/img/social.jpg'):
    t = 'The Holy Constable' if title == 'The Holy Constable' else title + ' | The Holy Constable'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}{img}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='4' fill='%2315110c'/%3E%3Cpath d='M14 5h4v8h8v4h-8v10h-4V17H6v-4h8z' fill='%23d8b26a'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Cinzel+Decorative:wght@700&family=EB+Garamond:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
'''

def header(cur):
    links = ''.join(f'<a href="{h}"' + (' aria-current="page"' if k == cur else '') + f'>{t}</a>' for h, t, k in NAV)
    return f'''<header class="top"><div class="wrap"><a class="mark" href="/">The Holy Constable</a><nav class="nav" aria-label="Site">{links}</nav></div></header>
'''

LIST = '''<section class="band list" id="list">
  <div class="wrap">
    <h2 class="gilt">The readers’ list</h2>
    <p>All five books are out. Join the list to hear first about what comes next: the age of Portuguese voyages, the Kingdom of León and Galicia, and the birth of Portugal.</p>
    <form class="signup" novalidate>
      <label class="sr" for="email-%s">Email address</label>
      <input type="email" id="email-%s" name="email_address" placeholder="Your email address" autocomplete="email" required>
      <button class="btn fill" type="submit">Join the list</button>
    </form>
    <p class="msg" role="status"></p>
  </div>
</section>
'''

FOOT = '''<footer class="foot">
  <div class="wrap">
    <nav aria-label="Footer"><a href="/">Home</a><a href="/#books">The books</a><a href="/history">History</a><a href="/companion">Companion</a><a href="/about">Author</a></nav>
    <span class="imprint"><img src="/img/woodland-fox-mark.png" width="33" height="40" alt="Woodland Fox" loading="lazy">© 2026 Guilherme Nunes. Woodland Fox Publishing, Toronto.</span>
  </div>
</footer>
<script src="/js/site.js"></script>
</body>
</html>
'''

def write(rel, text):
    assert '—' not in text and '–' not in text, rel + ' contains a dash'
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(text)

def buy(b, cls='btn fill'):
    if b['status'] == 'out':
        return f'<a class="{cls}" data-buy="{b["n"]}" href="{AMAZON[b["n"]]}">Buy on Amazon.ca</a><span class="tag"><b>Available now</b> {FORMATS[b["n"]]}.</span>'
    return '<a class="btn" href="#list">Get notified</a><span class="tag"><b>Coming soon</b></span>'

# ---------------------------------------------------------------- home
def home():
    covers = ''.join(f'<a class="{b["cls"]}" href="/books/{b["slug"]}"><img src="/img/{b["cover"]}.jpg" width="760" height="1216" alt="Cover of {e(b["title"])}"></a>' for b in BOOKS)
    ladder = ''
    for b in BOOKS:
        ladder += f'''<article class="rung {b["cls"]}">
  <img class="art" src="/img/{b["art"]}.jpg" alt="" loading="lazy">
  <div class="rin">
    <a class="cov" href="/books/{b["slug"]}"><img src="/img/{b["cover"]}.jpg" width="760" height="1216" loading="lazy" alt="Cover of {e(b["title"])}"></a>
    <div>
      <p class="kicker">Book {b["word"]} <span>{b["years"]}</span></p>
      <h3><a href="/books/{b["slug"]}">{e(b["title"])}</a></h3>
      <p class="hook">{e(b["hook"])}</p>
      <div class="status"><a class="btn" href="/books/{b["slug"]}">About the book</a>{buy(b) if b["status"]=="out" else '<span class="tag"><b>Coming soon</b></span>'}</div>
    </div>
  </div>
</article>
'''
    later = ''.join(f'<div class="later"><p class="kicker">Book {l["word"]} <span>{l["years"]}</span></p><p>{e(l["text"])}</p><p class="tag">In preparation</p></div>' for l in LATER)
    css = '''<style>
.hero{position:relative;min-height:min(92vh,900px);display:grid;align-items:end;overflow:hidden;background:var(--night)}
.hero .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:72% 28%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(21,17,12,.96) 0%,rgba(21,17,12,.82) 34%,rgba(21,17,12,.2) 68%,rgba(21,17,12,.05) 100%),linear-gradient(0deg,var(--night) 0%,rgba(21,17,12,0) 30%)}
.hero .in{position:relative;z-index:1;max-width:1240px;margin:0 auto;width:100%;padding:clamp(96px,14vh,160px) max(5vw,16px) clamp(150px,18vw,230px)}
.hero h1{font-size:clamp(46px,8vw,104px);font-weight:700;max-width:7.5em;filter:drop-shadow(0 3px 14px rgba(0,0,0,.7))}
.hero .lede{font-size:clamp(19px,1.9vw,23px);max-width:29em;margin:24px 0 8px;text-shadow:0 1px 12px #000}
.hero .by{color:var(--mute);font-style:italic;margin-bottom:28px}
.ctas{display:flex;flex-wrap:wrap;gap:12px}
@media(max-width:760px){.hero::after{background:linear-gradient(0deg,var(--night) 8%,rgba(21,17,12,.86) 48%,rgba(21,17,12,.25) 100%)}.hero .bg{object-position:62% 20%}.hero .in{padding-top:46vh}}
.shelf{position:relative;z-index:2;margin:clamp(-200px,-15vw,-110px) auto 0;max-width:1180px;padding:0 max(5vw,16px);display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(10px,2vw,26px);align-items:end}
.shelf a{display:block;box-shadow:0 34px 60px -22px #000,0 0 0 1px rgba(216,178,106,.25);border-radius:2px;transition:transform .3s}
.shelf a:hover{transform:translateY(-6px)}
.shelf a:nth-child(even){margin-bottom:24px}
.intro{text-align:center}
.intro p{font-size:clamp(20px,2vw,25px);max-width:32em;margin:0 auto;color:#e9d8b6}
.intro p span{display:block;margin-top:14px;font-size:18px;color:var(--mute);font-style:italic}
#books{padding:0}
.rung{position:relative;overflow:hidden;background:var(--tone);border-top:1px solid rgba(216,178,106,.18)}
.rung .art{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.32;filter:saturate(.85)}
.rung::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,var(--tone) 18%,rgba(0,0,0,.25) 100%),radial-gradient(50% 70% at 18% 60%,var(--glow),transparent 70%)}
.rin{position:relative;z-index:2;max-width:1240px;margin:0 auto;display:grid;grid-template-columns:minmax(0,260px) minmax(0,1fr);gap:clamp(24px,5vw,72px);align-items:center;padding:clamp(48px,7vw,96px) max(5vw,16px)}
.rung .cov img{box-shadow:0 30px 50px -20px #000,0 0 0 1px rgba(255,255,255,.12);border-radius:2px}
.rung .kicker{color:var(--acc)}.rung .kicker span{color:var(--mute);letter-spacing:.04em;margin-left:10px}
.rung h3{font-size:clamp(32px,4.4vw,56px)}.rung h3 a{color:var(--ink);text-decoration:none}
.rung .hook{font-size:clamp(20px,2.1vw,26px);font-style:italic;color:#f1dfb8;max-width:26em;margin:18px 0 26px}
.status{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}
.tag{font-size:17px;color:var(--mute);font-style:italic;margin:0}.tag b{font-style:normal;font-weight:500;color:var(--ink)}
@media(max-width:640px){.rin{grid-template-columns:minmax(0,1fr)}.rung .cov{max-width:200px}}
.laters{display:grid;grid-template-columns:repeat(auto-fit,minmax(0,1fr));gap:0;border-top:1px solid var(--line)}
.later{padding:clamp(36px,5vw,64px) max(5vw,16px);border-right:1px solid var(--line);background:var(--night2)}
.later:last-child{border-right:0}
.later p{max-width:30em}.later .kicker span{color:var(--mute);letter-spacing:.04em;margin-left:10px}
@media(max-width:700px){.laters{grid-template-columns:minmax(0,1fr)}.later{border-right:0;border-bottom:1px solid var(--line)}}
.teaser .wrap{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(28px,5vw,80px);position:relative;z-index:1}
.teaser h2{font-size:clamp(32px,4.2vw,52px);margin-bottom:22px}
.teaser .illum{font-size:clamp(18px,1.6vw,20px)}
.ways{list-style:none;margin:0;padding:0;align-self:center}
.ways li{border-top:1px solid var(--vline);padding:20px 0}
.ways a{font:600 22px/1.2 var(--display);text-decoration:none;color:var(--vink)}
.ways a:hover{color:var(--rubric)}
.ways span{display:block;color:var(--vmute);margin-top:6px}
@media(max-width:860px){.teaser .wrap{grid-template-columns:minmax(0,1fr)}}
</style>
'''
    body = f'''<header class="hero">
  <img class="bg" src="/img/art3.jpg" alt="" fetchpriority="high">
  <div class="in">
    <p class="kicker">A novel in five books</p>
    <h1 class="gilt">The Holy Constable</h1>
    <p class="lede">The life of Saint Nuno Álvares Pereira and the kingdom he fought for, told close to the chronicles of medieval Portugal.</p>
    <p class="by">By Guilherme Nunes</p>
    <div class="ctas"><a class="btn fill" data-buy="1" href="{AMAZON[1]}">Get Book One</a><a class="btn" href="#books">See the books</a></div>
  </div>
</header>
<div class="shelf" aria-label="The books so far">{covers}</div>

<section class="band intro">
  <p>Portugal, 1357 to 1433. A king who could not forgive, a queen the chronicles never forgave, a city that chose its own defender, and a knight’s son who became a saint.<span>Five novels, in order. All five are written.</span></p>
</section>

<section id="books" aria-label="The books">
{ladder}{'<div class="laters">' + later + '</div>' if later else ''}
</section>

<section class="band vellum teaser">
  <div class="wrap">
    <div>
      <p class="kicker">The history behind the novels</p>
      <h2>A saint who began as a soldier</h2>
      <p class="illum">Nuno Álvares Pereira was a prior’s son who became Constable of Portugal, won the battles that kept the kingdom its own, and then gave away his lands and entered the Carmelite house he had founded in Lisbon. The Church canonised him in 2009. These novels follow him, and the people around him, through the chronicles that recorded them.</p>
    </div>
    <ul class="ways">
      <li><a href="/history">The history</a><span>Saint Nuno, the chronicle of the years, and the sources.</span></li>
      <li><a href="/companion">The Reader’s Companion</a><span>The royal family tree, a map of the war of 1383 to 1385, and who is who.</span></li>
    </ul>
  </div>
</section>
'''
    write('index.html', head('The Holy Constable', 'The Holy Constable: five novels on the life of Saint Nuno Álvares Pereira and the Portuguese crisis of 1383 to 1385, written close to the chronicles of Fernão Lopes. By Guilherme Nunes.', '/')
          + '<meta name="claude:search" content="Author website for a five-book historical fiction series set in medieval Portugal. Readers browse the books, the history, a reader’s companion with a family tree and map, and join a mailing list. Dark candlelit pages with gold capitals and parchment reading sections.">\n'
          + css + '</head>\n<body>\n' + header('home') + body + LIST % ('h', 'h') + FOOT)

# ---------------------------------------------------------------- book pages
def book(i):
    b = BOOKS[i]
    prev = BOOKS[i-1] if i > 0 else None
    nxt = BOOKS[i+1] if i + 1 < len(BOOKS) else None
    cast = ''.join(f'<li><b>{e(n)}</b><span>{e(t)}</span></li>' for n, t in b['cast'])
    desc = ''.join(f'<p>{e(p)}</p>' for p in b['desc'])
    pn = ''
    if prev: pn += f'<a class="pn {prev["cls"]}" href="/books/{prev["slug"]}"><span>Book {prev["word"]}</span>{e(prev["title"])}</a>'
    else: pn += '<span></span>'
    if nxt: pn += f'<a class="pn nx {nxt["cls"]}" href="/books/{nxt["slug"]}"><span>Book {nxt["word"]}</span>{e(nxt["title"])}</a>'
    else: pn += '<a class="pn nx" href="/#books"><span>The series</span>All five books</a>'
    css = '''<style>
.bh{position:relative;overflow:hidden;background:var(--tone)}
.bh .art{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.45}
.bh::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,var(--tone) 22%,rgba(0,0,0,.35) 100%),linear-gradient(0deg,var(--tone) 0%,transparent 40%),radial-gradient(45% 70% at 22% 55%,var(--glow),transparent 70%)}
.bh .wrap{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,360px) minmax(0,1fr);gap:clamp(28px,5vw,80px);align-items:center;padding:clamp(48px,7vw,104px) max(5vw,16px)}
.bh .cov img{box-shadow:0 40px 70px -24px #000,0 0 0 1px rgba(255,255,255,.14);border-radius:2px}
.bh .kicker{color:var(--acc)}
.bh h1{font-size:clamp(38px,5.6vw,72px);font-weight:700}
.bh .hook{font-size:clamp(21px,2.2vw,27px);font-style:italic;color:#f1dfb8;max-width:24em;margin:20px 0 10px}
.bh .yrs{color:var(--mute);margin-bottom:26px}
.status{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}
.tag{font-size:17px;color:var(--mute);font-style:italic;margin:0}.tag b{font-style:normal;font-weight:500;color:var(--ink)}
@media(max-width:700px){.bh .wrap{grid-template-columns:minmax(0,1fr)}.bh .cov{max-width:240px}}
.story .wrap{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(28px,5vw,80px)}
.story .d p{font-size:clamp(18px,1.6vw,20px);max-width:34em}
.story .d p:first-child::first-letter{float:left;font:700 3.4em/.9 var(--display);color:var(--acc);margin:.06em .1em 0 0}
.story .series{color:var(--mute);font-style:italic;border-top:1px solid var(--line);padding-top:18px;margin-top:26px}
.cast h2{font-size:24px;margin-bottom:14px;color:var(--acc)}
.cast ul{list-style:none;margin:0;padding:0}
.cast li{padding:14px 0;border-top:1px solid var(--line)}
.cast b{display:block;font:600 18px/1.3 var(--display);color:var(--ink)}
.cast span{color:var(--mute);font-size:17px}
@media(max-width:860px){.story .wrap{grid-template-columns:minmax(0,1fr)}}
.pns{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-top:1px solid var(--line)}
.pn{display:block;padding:32px max(5vw,16px);text-decoration:none;color:var(--ink);font:600 clamp(20px,2.2vw,26px)/1.2 var(--display);background:var(--tone,var(--night2))}
.pn span{display:block;font:500 16px/1.4 var(--body);font-style:italic;color:var(--mute);margin-bottom:6px}
.pn.nx{text-align:right}.pn:hover{filter:brightness(1.15)}
</style>
'''
    body = f'''<main class="{b["cls"]}">
<section class="bh">
  <img class="art" src="/img/{b["art"]}.jpg" alt="">
  <div class="wrap">
    <div class="cov"><img src="/img/{b["cover"]}.jpg" width="760" height="1216" alt="Cover of {e(b["title"])}: {e(b["cover_alt"])}"></div>
    <div>
      <p class="kicker">Book {b["word"]} of The Holy Constable</p>
      <h1>{e(b["title"])}</h1>
      <p class="hook">{e(b["hook"])}</p>
      <p class="yrs">Portugal, {b["years"]}</p>
      <div class="status">{buy(b)}</div>
    </div>
  </div>
</section>
<section class="band story">
  <div class="wrap">
    <div class="d">{desc}<p class="series">{e(b["title"])} is the {["first","second","third","fourth","fifth"][i]} novel of The Holy Constable, a five-book series on the life of Saint Nuno Álvares Pereira, written close to the medieval chronicles of Fernão Lopes. An Author’s Note sets out what is recorded, what is disputed and what is invented.</p></div>
    <aside class="cast"><h2>In these pages</h2><ul>{cast}</ul><p class="tag" style="margin-top:18px"><a href="/companion">The full Reader’s Companion</a></p></aside>
  </div>
</section>
<nav class="pns" aria-label="Other books">{pn}</nav>
</main>
'''
    write(f'books/{b["slug"]}.html', head(b['title'], f'{b["title"]}, Book {b["word"]} of The Holy Constable by Guilherme Nunes. {b["hook"]}', f'/books/{b["slug"]}', f'/img/{b["cover"]}.jpg')
          + '<meta name="claude:search" content="A book page for a historical novel set in medieval Portugal, showing its cover, description, main characters and where to buy it. Dark candlelit design in the colours of the cover.">\n'
          + css + '</head>\n<body>\n' + header('books') + body + LIST % (b['n'], b['n']) + FOOT)

# ---------------------------------------------------------------- history
CHRON = [
  ('Book One', 'Until the End of the World', '/books/until-the-end-of-the-world', [
    ('Jan 1355', 'Inês de Castro is killed at Coimbra, on the order of Pedro’s father, King Afonso IV.'),
    ('1357', 'On 11 April, at Lisbon, Teresa, a Galician lady, bears Pedro a son, João. Pedro becomes king the same year.'),
    ('June 1360', 'At Cantanhede, Pedro swears that Inês was his lawful wife. In the same month, Nuno Álvares Pereira is born.'),
    ('1364', 'The boy João is made Master of the Order of Avis.'),
    ('18 Jan 1367', 'Pedro dies, and his son Fernando is king.')]),
  ('Book Two', 'The Dying Kingdom', '/books/the-dying-kingdom', [
    ('1371', 'Fernando turns from a royal match to Leonor Teles, the wife of a lord of Beira.'),
    ('1373', 'Nuno, thirteen, is armed in the harness the Master of Avis wore as a boy.'),
    ('Aug 1376', 'Nuno marries Leonor de Alvim.'),
    ('1379', 'Maria Teles, the queen’s sister, is killed at Coimbra by the king’s half-brother.'),
    ('1383', 'Fernando’s daughter Beatriz is married to the King of Castile.'),
    ('22 Oct 1383', 'Fernando dies. The crown is promised to Beatriz, now Queen of Castile.')]),
  ('Book Three', 'The Defender of the Realm', '/books/the-defender-of-the-realm', [
    ('6 Dec 1383', 'The Master of Avis kills Count Andeiro in the queen’s palace at Lisbon.'),
    ('Dec 1383', 'Lisbon names the Master ruler and defender of the realm. The queen leaves the city.'),
    ('6 Apr 1384', 'Atoleiros. Nuno’s men, on foot, hold the open plain against Castilian horse.'),
    ('29 May to 3 Sep 1384', 'The King of Castile besieges Lisbon by land and river, until plague breaks his camp.'),
    ('1384', 'Nuno’s brother Fernão Pereira is killed at Vila Viçosa.'),
    ('6 Apr 1385', 'At Coimbra the Cortes choose the Master as King João I. Nuno is made Constable.')]),
  ('Book Four', 'Where the Banner Stood', '/books/where-the-banner-stood', [
    ('14 Aug 1385', 'Aljubarrota.'),
    ('9 May 1386', 'The Treaty of Windsor binds Portugal to England.'),
    ('14 Feb 1387', 'João marries Philippa of Lancaster.'),
    ('Nov 1389', 'The truce of Monção ends the war without a battle.')]),
  ('Book Five', 'The Name He Kept', '/books/the-name-he-kept', [
    ('1411', 'Peace with Castile.'),
    ('1415', 'Ceuta is taken. Philippa dies.'),
    ('Apr 1422', 'Nuno enters the Carmelite house in Lisbon.'),
    ('1431', 'Nuno dies there, in his seventy-first year.'),
    ('1433', 'King João I dies.')]),
]

def history():
    chron = ''
    for i, (bk, title, link, evs) in enumerate(CHRON):
        t = f'<a href="{link}">{e(title)}</a>' if link else e(title)
        items = ''.join(f'<li><time>{d}</time><p>{e(x)}</p></li>' for d, x in evs)
        chron += f'<section class="leaf"><h3><span>{bk}</span>{t}</h3><ol>{items}</ol></section>'
    css = '''<style>
.ph{position:relative;overflow:hidden;text-align:center;background:radial-gradient(60% 90% at 50% 100%,rgba(214,150,60,.22),transparent 70%),var(--night)}
.ph h1{font-size:clamp(40px,6vw,76px);font-weight:700}
.ph p{max-width:32em;margin:18px auto 0;color:#e2d1ae;font-size:clamp(19px,1.8vw,22px)}
.nuno .wrap{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(28px,5vw,80px);position:relative;z-index:1}
.nuno h2{font-size:clamp(32px,4.2vw,52px)}
.nuno .sub{font-style:italic;color:var(--vmute);font-size:21px;margin-top:16px}
.nuno .txt p{font-size:clamp(18px,1.6vw,20px);max-width:36em}
@media(max-width:860px){.nuno .wrap{grid-template-columns:minmax(0,1fr)}}
.chron{position:relative;z-index:1}
.chron>h2{font-size:clamp(32px,4.2vw,52px);text-align:center}
.chron>p{text-align:center;max-width:34em;margin:14px auto 40px;color:var(--vmute);font-style:italic}
.book-col{max-width:980px;margin:0 auto;border:1px solid var(--vline);outline:6px double rgba(158,35,23,.35);outline-offset:-14px;padding:clamp(28px,5vw,64px) clamp(20px,5vw,72px);background:rgba(255,248,230,.35)}
.leaf{margin-bottom:clamp(30px,4vw,48px)}
.leaf:last-child{margin-bottom:0}
.leaf h3{font-size:clamp(24px,2.8vw,34px);margin-bottom:14px;border-bottom:1px solid var(--vline);padding-bottom:12px}
.leaf h3 span{display:block;font:italic 400 18px/1.4 var(--body);color:var(--rubric);letter-spacing:0;margin-bottom:4px}
.leaf h3 a{color:var(--vink);text-decoration:none}.leaf h3 a:hover{color:var(--rubric)}
.leaf ol{list-style:none;margin:0;padding:0}
.leaf li{display:grid;grid-template-columns:9.5em minmax(0,1fr);gap:18px;padding:10px 0}
.leaf time{font:600 16px/1.6 var(--display);color:var(--rubric)}
.leaf li:nth-child(even) time{color:var(--lapis)}
.leaf li p{margin:0}
.leaf li:first-child p::first-letter{float:left;font:700 2.6em/1 "Cinzel Decorative",var(--display);color:#f5e3b0;background:var(--lapis);padding:.1em .14em .06em;margin:.04em .14em 0 0;border:2px solid var(--gild)}
.leaf:nth-child(even) li:first-child p::first-letter{background:var(--rubric)}
.leaf:last-child{opacity:.85}
@media(max-width:560px){.leaf li{grid-template-columns:minmax(0,1fr);gap:2px}}
.src .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,80px)}
.src h2{font-size:clamp(30px,4vw,48px);margin-bottom:20px}
.src p{max-width:36em}
.srcs{list-style:none;margin:0;padding:0}
.srcs li{padding:18px 0;border-top:1px solid var(--line)}
.srcs b{display:block;font:600 19px/1.3 var(--display);color:var(--gold);margin-bottom:4px}
.srcs span{color:var(--mute)}
@media(max-width:860px){.src .wrap{grid-template-columns:minmax(0,1fr)}}
</style>
'''
    body = f'''<header class="band ph">
  <p class="kicker">The history</p>
  <h1 class="gilt">What happened, and how we know</h1>
  <p>The novels invent the private rooms. The events, the dates and many of the words spoken come from the chronicles.</p>
</header>

<section class="band vellum nuno">
  <div class="wrap">
    <div>
      <p class="kicker">The life</p>
      <h2>Saint Nuno Álvares Pereira</h2>
      <p class="sub">1360 to 1431. Soldier, Constable of Portugal, Carmelite brother.</p>
    </div>
    <div class="txt">
      <p class="illum">Nuno was born in June 1360, one of the thirty-two children of Álvaro Gonçalves Pereira, Prior of the Hospitallers in Portugal, and Iria Gonçalves. At thirteen he was armed for the first time, in a harness lent by the boy who would become his king. At sixteen he was married to Leonor de Alvim, a widow of the Minho.</p>
      <p>When King Fernando died in 1383 and the crown passed to his daughter, Queen of Castile, most of Portugal’s great lords accepted it. Nuno took the side of the Master of Avis. He won at Atoleiros in April 1384, was made Constable at Coimbra in April 1385, and commanded at Aljubarrota that August.</p>
      <p>In peace he gave away much of what he had won to the men who had fought for him. In April 1422 he entered the Carmelite house he had founded in Lisbon, and lived there as a lay brother until he died, in his seventy-first year. The Church beatified him in 1918 and canonised him on 26 April 2009.</p>
    </div>
  </div>
</section>

<section class="band vellum chron" style="border-top:1px solid var(--vline)">
  <h2>The chronicle of the years</h2>
  <p>Dates as the chronicles give them, in the calendar of the time.</p>
  <div class="book-col">{chron}</div>
</section>

<section class="band src">
  <div class="wrap">
    <div>
      <h2>Written from the chronicles</h2>
      <p>The people in these novels were real, and the main events follow the chronicles. The great speeches are translated afresh from the medieval Portuguese.</p>
      <p>What the chronicles leave out, the novels supply: private rooms, thoughts, conversations no one wrote down. Where a chronicler hedges, the novel hedges with him. Violence is shown as plainly as the chronicles record it, and never invented where they are silent.</p>
      <p>Every book ends with an Author’s Note that sets out what is recorded, what is disputed and what is invented.</p>
    </div>
    <ul class="srcs">
      <li><b>Fernão Lopes</b><span>Commissioned by King Duarte in 1434 to write the histories of the kings of Portugal. His chronicles of Pedro, Fernando and João I are the backbone of the series, written for the house of Avis about half a century after the events.</span></li>
      <li><b>The Estoria de Dom Nuno Álvrez Pereyra</b><span>The early life of the Constable, and the source for much of what is known of his youth, his battles and his last years.</span></li>
      <li><b>Pero López de Ayala</b><span>Chronicler of Juan I of Castile, read beside Lopes for the other side of the border.</span></li>
      <li><b>Gomes Eanes de Zurara</b><span>Lopes’s successor, whose chronicle of Ceuta carries the story into Book Five.</span></li>
    </ul>
  </div>
</section>
'''
    write('history.html', head('The history', 'The history behind The Holy Constable: the life of Saint Nuno Álvares Pereira, a chronicle of the years 1355 to 1433, and the medieval sources the novels are written from.', '/history')
          + '<meta name="claude:search" content="History page for a historical fiction series: a short life of a medieval Portuguese saint, an illuminated-manuscript style timeline of events from 1355 to 1433, and the chronicles the novels draw on. Parchment pages with red and blue initials.">\n'
          + css + '</head>\n<body>\n' + header('history') + body + LIST % ('x', 'x') + FOOT)

# ---------------------------------------------------------------- companion
MAP = json.load(open(os.path.join(ROOT, 'tools', 'map_paths.json')))
def mp(lat, lon):
    c = math.cos(math.radians(39.5)); k = 188
    return ((lon + 9.75) * c * k, (42.2 - lat) * k)
PLACES = [  # name, lat, lon, label dx, dy, anchor
  ('Oporto', 41.15, -8.61, 10, 5, 'start'), ('Coimbra', 40.21, -8.43, 10, 5, 'start'),
  ('Aljubarrota', 39.57, -8.93, 10, 0, 'start'), ('Santarém', 39.24, -8.69, 10, 0, 'start'),
  ('Torres Vedras', 39.09, -9.26, -10, -6, 'end'), ('Alenquer', 39.05, -9.01, 10, 12, 'start'),
  ('Lisbon', 38.72, -9.14, -10, -2, 'end'), ('Almada', 38.66, -9.16, -10, 16, 'end'),
  ('Fronteira', 39.06, -7.65, 10, -4, 'start'), ('Elvas', 38.88, -7.16, 10, -2, 'start'),
  ('Vila Viçosa', 38.78, -7.42, 0, 22, 'middle'), ('Beja', 38.01, -7.86, 10, 5, 'start'),
]
WAR = [  # number, place, when, what, book
  (1, 'Elvas', '1383', 'The royal wedding feast. Nuno brings down a table and walks out.', 'Two'),
  (2, 'Lisbon', '6 Dec 1383', 'The Master of Avis kills Count Andeiro.', 'Three'),
  (3, 'Alenquer', 'Dec 1383', 'The queen leaves Lisbon for her own town.', 'Three'),
  (4, 'Beja', 'Dec 1383', 'The admiral Lançarote Pessanha is killed by the townspeople.', 'Three'),
  (5, 'Oporto', 'Winter 1383 to 1384', 'The city declares for the Master.', 'Three'),
  (6, 'Santarém', 'Jan 1384', 'The King of Castile comes to the queen at Santarém.', 'Three'),
  (7, 'Coimbra', 'Feb to Mar 1384', 'The queen is arrested and sent to Castile.', 'Three'),
  (8, 'Fronteira', '6 Apr 1384', 'Atoleiros. Nuno’s men, on foot, hold the plain near Fronteira.', 'Three'),
  (9, 'Lisbon', '29 May to 3 Sep 1384', 'The siege of Lisbon by land and river.', 'Three'),
  (10, 'Almada', 'Summer 1384', 'Across the Tagus from the besieged city.', 'Three'),
  (11, 'Vila Viçosa', '1384', 'Nuno’s brother Fernão Pereira is killed.', 'Three'),
  (12, 'Torres Vedras', 'Jan 1385', 'A plot against the Master’s life.', 'Three'),
  (13, 'Coimbra', '6 Apr 1385', 'The Cortes choose the Master as king.', 'Three'),
  (14, 'Aljubarrota', '14 Aug 1385', 'The battle that decides the war.', 'Four'),
]
TREE = '''<div class="tree">
  <div class="gen"><div class="p king"><b>Afonso IV</b><i>King of Portugal</i></div></div>
  <div class="gen"><div class="p king"><b>Pedro I</b><i>King 1357 to 1367</i></div></div>
  <div class="gen three">
    <div class="branch">
      <p class="w">with Constança Manuel, his queen</p>
      <div class="p"><b>Maria</b></div>
      <div class="p king"><b>Fernando I</b><i>King 1367 to 1383</i><em>married Leonor Teles</em></div>
      <div class="p sub"><b>Beatriz</b><i>born 1372 or 1373</i><em>Queen of Castile, wife of Juan I</em></div>
    </div>
    <div class="branch">
      <p class="w">with Inês de Castro</p>
      <div class="p"><b>Prince João</b></div>
      <div class="p"><b>Prince Dinis</b></div>
      <div class="p"><b>Princess Beatriz</b></div>
    </div>
    <div class="branch">
      <p class="w">with Teresa, a Galician lady</p>
      <div class="p king"><b>João, Master of Avis</b><i>King João I, 1385 to 1433</i><em>married Philippa of Lancaster, 1387</em></div>
      <div class="p sub"><b>Duarte, Pedro, Henrique, Isabel, João, Fernando</b><i>the children of the marriage who lived</i></div>
      <div class="p sub"><b>Afonso, Count of Barcelos</b><i>born before the marriage</i></div>
    </div>
  </div>
</div>
<div class="tree pereira">
  <div class="gen"><div class="p"><b>Álvaro Gonçalves Pereira</b><i>Prior of the Hospital</i><em>with Iria Gonçalves</em></div></div>
  <div class="gen two">
    <div class="branch"><div class="p saint"><b>Nuno Álvares Pereira</b><i>1360 to 1431, Constable</i><em>married Leonor de Alvim, 1376</em></div>
      <div class="p sub"><b>Beatriz Pereira</b><i>married Afonso, Count of Barcelos, João I’s son</i><em>from them, the house of Bragança</em></div></div>
    <div class="branch"><p class="w">among his brothers</p>
      <div class="p"><b>Pedro Álvares Pereira</b><i>Prior after their father</i></div>
      <div class="p"><b>Diogo Álvares Pereira</b></div>
      <div class="p"><b>Fernão Pereira</b><i>killed at Vila Viçosa, 1384</i></div></div>
  </div>
</div>
'''
CAST = [
  ('The royal house', [
    ('Pedro I', 'King of Portugal, 1357 to 1367. Stammers, hunts, keeps a hard justice.', 'One'),
    ('Inês de Castro', 'Killed at Coimbra in 1355. Pedro later swore she had been his wife.', 'One'),
    ('Fernando I', 'Pedro’s heir, king from 1367 to 1383.', 'One, Two'),
    ('Leonor Teles', 'Fernando’s queen, regent after his death.', 'Two, Three'),
    ('Beatriz of Portugal', 'Their daughter, married to the King of Castile in 1383.', 'Two, Three'),
    ('João, Master of Avis', 'Pedro’s son by Teresa. Ruler and defender of the realm, then king.', 'One to Three'),
    ('Prince João and Prince Dinis', 'Pedro’s sons by Inês.', 'One, Two')]),
  ('Nuno and his family', [
    ('Nuno Álvares Pereira', 'Born 1360. Constable of Portugal from 1385.', 'One to Three'),
    ('Álvaro Gonçalves Pereira', 'His father, Prior of the Hospital, counsellor to three kings.', 'One, Two'),
    ('Iria Gonçalves', 'His mother, lady of the bedchamber to Fernando’s daughter.', 'Two, Three'),
    ('Leonor de Alvim', 'His wife, married in 1376.', 'Two'),
    ('Pedro, Diogo and Fernão Pereira', 'His brothers. Two go over to Castile; Fernão dies at Vila Viçosa.', 'Two, Three')]),
  ('Court and city', [
    ('Gonçalo Vasques', 'Pedro’s secretary.', 'One'),
    ('Maria Teles', 'The queen’s sister.', 'Two'),
    ('Fernão Vasques', 'The Lisbon tailor who speaks for the city in 1371.', 'Two'),
    ('João Fernandes Andeiro', 'Count of Ourém, close to the queen. Killed on 6 December 1383.', 'Two, Three'),
    ('Álvaro Pais', 'A Lisbon citizen who counsels the Master.', 'Three'),
    ('João das Regras', 'The Master’s chancellor, who argues his case at Coimbra.', 'Three'),
    ('Silvestre Esteves', 'Lisbon’s proctor, a voice of the city.', 'Three')]),
  ('Castile', [
    ('Juan I', 'King of Castile, Beatriz’s husband, who claims Portugal.', 'Two, Three'),
    ('Pedro Fernández de Velasco', 'His chamberlain and envoy.', 'Two, Three')]),
]

def companion():
    places = ''
    nums = {}
    for n, pl, *_ in WAR: nums.setdefault(pl, []).append(str(n))
    for name, la, lo, dx, dy, anc in PLACES:
        x, y = mp(la, lo)
        num = ', '.join(nums.get(name, []))
        cls = 'pl four' if name == 'Aljubarrota' else 'pl'
        places += f'<g class="{cls}"><circle cx="{x:.1f}" cy="{y:.1f}" r="6"/><text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{anc}">{e(name)} <tspan>{num}</tspan></text></g>'
    lx, ly = 600 - 140, mp(40.3, -7)[1]
    sx, sy = mp(37.9, -10.45)
    svg = f'''<svg viewBox="0 0 700 1053" role="img" aria-label="Map of Portugal and the border with Castile, marking the places of the war of 1383 to 1385">
<defs><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="8" stroke="#b49a6c" stroke-width="1.2"/></pattern></defs>
<rect width="700" height="1053" fill="#cfe0dc" opacity=".55"/><g transform="translate(140,0)">
<path d="{MAP["es"]}" fill="#e3d2ad"/><path d="{MAP["es"]}" fill="url(#hatch)" opacity=".55" stroke="#9c8156" stroke-width="1"/>
<path d="{MAP["pt"]}" fill="#f4e8cc" stroke="#7b5a2e" stroke-width="1.6"/>
<text class="land" x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle">CASTILE</text>
<text class="sea" x="{sx:.0f}" y="{sy:.0f}">The Ocean Sea</text>
{places}</g>
</svg>'''
    war = ''.join(f'<li><span class="n">{n}</span><div><b>{e(pl)}</b> <time>{w}</time><p>{e(t)}</p><em>Book {bk}</em></div></li>' for n, pl, w, t, bk in WAR)
    cast = ''
    for grp, people in CAST:
        rows = ''.join(f'<li><b>{e(n)}</b><span>{e(t)}</span><em>Book{"s" if "," in bk or "to" in bk else ""} {bk}</em></li>' for n, t, bk in people)
        cast += f'<div class="grp"><h3>{e(grp)}</h3><ul>{rows}</ul></div>'
    css = '''<style>
.ph{text-align:center;background:radial-gradient(60% 90% at 50% 100%,rgba(214,150,60,.22),transparent 70%),var(--night)}
.ph h1{font-size:clamp(40px,6vw,76px);font-weight:700}
.ph p{max-width:34em;margin:18px auto 0;color:#e2d1ae;font-size:clamp(19px,1.8vw,22px)}
.jump{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:26px}
.cp{position:relative;z-index:1}
.cp>h2{font-size:clamp(30px,4vw,48px);text-align:center}
.cp>.note{text-align:center;max-width:36em;margin:12px auto 36px;color:var(--vmute);font-style:italic}
.tree{max-width:1100px;margin:0 auto;text-align:center}
.gen{display:flex;justify-content:center;position:relative;padding-bottom:26px}
.gen+.gen::before{content:"";position:absolute;top:-26px;left:50%;height:26px;border-left:2px solid var(--gild)}
.gen.three,.gen.two{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;border-top:2px solid var(--gild);padding-top:22px;margin-top:0}
.gen.two{grid-template-columns:repeat(2,minmax(0,1fr));max-width:760px;margin:0 auto}
.branch{display:flex;flex-direction:column;align-items:center;gap:10px}
.w{margin:0;font-style:italic;color:var(--rubric);font-size:17px}
.p{background:#fbf3de;border:1px solid var(--vline);box-shadow:0 2px 0 rgba(120,85,40,.15);padding:10px 14px;max-width:300px;width:100%}
.p b{display:block;font:600 17px/1.25 var(--display)}
.p i,.p em{display:block;font-size:16px;color:var(--vmute)}
.p em{font-style:italic;color:var(--rubric)}
.p.king{border-top:4px solid var(--rubric)}
.p.saint{border-top:4px solid var(--lapis);background:#fff7e2}
.p.sub{margin-top:4px;position:relative}
.p.sub::before{content:"";position:absolute;top:-14px;left:50%;height:12px;border-left:1px dashed var(--gild)}
.pereira{margin-top:56px;padding-top:40px;border-top:1px solid var(--vline)}
@media(max-width:760px){.gen.three,.gen.two{grid-template-columns:minmax(0,1fr);border-top:0;padding-top:0}.branch{border-top:2px solid var(--gild);padding-top:16px}}
.mapw{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(24px,4vw,56px);max-width:1180px;margin:0 auto;align-items:start}
.mapw svg{width:100%;height:auto;border:1px solid var(--vline);outline:6px double rgba(158,35,23,.3);outline-offset:-12px;background:#f2e5c6}
.mapw svg .pl circle{fill:var(--rubric);stroke:#fff6de;stroke-width:2}
.mapw svg .pl.four circle{fill:var(--lapis)}
.mapw svg text{font:600 19px/1 Cinzel,Georgia,serif;fill:#2b1e12;paint-order:stroke;stroke:#f4e8cc;stroke-width:5px;stroke-linejoin:round}
.mapw svg tspan{fill:var(--rubric);font-family:"EB Garamond",Georgia,serif;font-weight:500}
.mapw svg .land{font-size:28px;letter-spacing:.3em;fill:#7a6141;stroke:none}
.mapw svg .sea{font:italic 22px "EB Garamond",Georgia,serif;fill:#3c5a58;stroke:none}
.war{list-style:none;margin:0;padding:0}
.war li{display:grid;grid-template-columns:34px minmax(0,1fr);gap:14px;padding:12px 0;border-top:1px solid var(--vline)}
.war .n{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--rubric);color:#fff6de;font:600 14px/1 var(--display)}
.war li:last-child .n{background:var(--lapis)}
.war b{font:600 17px/1.3 var(--display)}
.war time{color:var(--rubric);font-style:italic}
.war p{margin:2px 0 0}
.war em{font-size:16px;color:var(--vmute)}
@media(max-width:860px){.mapw{grid-template-columns:minmax(0,1fr)}.mapw svg{max-width:520px;margin:0 auto;display:block}}
.casts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,4vw,56px);max-width:1180px;margin:0 auto}
.grp h3{font-size:22px;color:var(--rubric);border-bottom:2px solid var(--gild);padding-bottom:8px;margin-bottom:6px}
.grp ul{list-style:none;margin:0;padding:0}
.grp li{padding:12px 0;border-bottom:1px solid var(--vline)}
.grp b{display:block;font:600 18px/1.3 var(--display)}
.grp span{display:block}
.grp em{font-size:16px;color:var(--vmute)}
@media(max-width:760px){.casts{grid-template-columns:minmax(0,1fr)}}
.aljkey{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 24px;margin:0 auto 28px;font-size:17px;color:var(--vmute)}
.aljkey span{display:inline-flex;align-items:center;gap:8px}.aljkey i{width:20px;height:10px;border-radius:2px;display:inline-block}
.aljw{--pt:var(--lapis);--cs:var(--rubric);--acc:var(--gild);--ink:var(--vink);--mute:var(--vmute);--line:#d9c49c;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,500px),1fr));gap:36px;max-width:1240px;margin:0 auto}
.aljw figure{margin:0}
.aljw svg{width:100%;height:auto;display:block;background:#f2e5c6;border:1px solid var(--vline);outline:4px double rgba(158,35,23,.25);outline-offset:-9px}
.aljw svg text{font:500 13px "EB Garamond",Georgia,serif;fill:var(--ink)}
.aljw svg .t{font-weight:600}
.aljw svg .m{fill:var(--mute);font-size:12px;font-style:italic}
.aljw svg .pt{fill:var(--pt)}.aljw svg .cs{fill:var(--cs)}.aljw svg .ac{fill:var(--acc)}
.aljw .road{stroke:var(--line);stroke-width:10;fill:none;stroke-linecap:round}
.aljw .ptb{fill:var(--pt)}.aljw .csb{fill:var(--cs)}
.aljw .pts{stroke:var(--pt);fill:none;stroke-width:2.5}
.aljw .css{stroke:var(--cs);fill:none;stroke-width:2.5}
.aljw .dash{stroke-dasharray:6 5}
.aljw .acs{stroke:var(--acc);fill:none;stroke-width:2.5}
.aljw figcaption{font-size:16px;color:var(--vmute);margin-top:10px;font-style:italic}
.aljsrc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,4vw,56px);max-width:1180px;margin:40px auto 0}
.aljsrc h3{font-size:22px;color:var(--rubric);border-bottom:2px solid var(--gild);padding-bottom:8px;margin-bottom:6px}
.aljsrc ul{margin:0;padding-left:20px}.aljsrc li{padding:6px 0}
@media(max-width:760px){.aljsrc{grid-template-columns:minmax(0,1fr)}}
</style>
'''
    ALJ = open(os.path.join(ROOT, 'tools', 'aljubarrota_plates.html')).read()
    body = f'''<header class="band ph">
  <p class="kicker">For readers</p>
  <h1 class="gilt">The Reader’s Companion</h1>
  <p>The royal family, the war of 1383 to 1385 on a map, the battle of Aljubarrota, and who is who, drawn from the same chronicles as the novels.</p>
  <div class="jump"><a class="btn" href="#tree">Family tree</a><a class="btn" href="#map">The map</a><a class="btn" href="#aljubarrota">Aljubarrota</a><a class="btn" href="#cast">Who is who</a></div>
</header>

<section class="band vellum cp" id="tree">
  <h2>The royal house</h2>
  <p class="note">The tree shows how things turned out. If you would rather not know yet, start with the map.</p>
  {TREE}
</section>

<section class="band vellum cp" id="map" style="border-top:1px solid var(--vline)">
  <h2>The war of 1383 to 1385</h2>
  <p class="note">The places of Books Two and Three, in the order things happened there.</p>
  <div class="mapw">{svg}<ol class="war">{war}</ol></div>
</section>

<section class="band vellum cp" id="aljubarrota" style="border-top:1px solid var(--vline)">
  <h2>Aljubarrota, 14 August 1385</h2>
  <p class="note">The battle at the heart of Book Four, as Fernão Lopes describes it. North is up in every panel, and the shapes and distances are schematic. Lopes says the ground was open and level, with no hill or valley to help either army.</p>
  <div class="aljkey"><span><i style="background:var(--lapis)"></i>Portuguese</span><span><i style="background:var(--rubric)"></i>Castilian</span><span><i style="background:var(--gild)"></i>Reconstructed, not stated in the chronicle</span></div>
  <div class="aljw">{ALJ}</div>
  <div class="aljsrc">
    <div><h3>What the chronicle states</h3><ul>
      <li>The Portuguese first stood across the road facing Leiria.</li>
      <li>The Castilians went past the Portuguese left toward Aljubarrota, and the whole Portuguese order faced about, the van passing through the rear.</li>
      <li>The numbers on each side, the doubled Castilian van and the two long crossbow shots between the lines.</li>
      <li>Pacheco and Egas Coelho coming up from Porto de Mós near the tip of the Castilian right wing.</li>
      <li>The Castilian wings crowding in behind their van, the van broken like a gate, and the Portuguese wings turning in.</li>
      <li>The fight lasted under half a short hour, and a small church of Saint George was later built where the constable’s banner stood.</li>
    </ul></div>
    <div><h3>What the map has to guess</h3><ul>
      <li>The line of the Castilian march round the Portuguese position.</li>
      <li>Which side each Portuguese wing stood on after the turn. Lopes names right and left only for the first order.</li>
      <li>Which Castilian wing belonged to Alcántara and which to Calatrava.</li>
      <li>Where the Master of Alcántara’s horsemen came round to the baggage. Lopes says only that they were at the Portuguese backs.</li>
    </ul></div>
  </div>
</section>

<section class="band vellum cp" id="cast" style="border-top:1px solid var(--vline)">
  <h2>Who is who</h2>
  <p class="note">The main figures of the first three books, all of them real.</p>
  <div class="casts">{cast}</div>
</section>
'''
    write('companion.html', head('The Reader’s Companion', 'A reader’s companion to The Holy Constable: the family tree of the Portuguese royal house, a map of the war of 1383 to 1385, and who is who.', '/companion')
          + '<meta name="claude:search" content="Reader companion page for a historical fiction series set in medieval Portugal: a royal family tree, a map of the 1383 to 1385 war with numbered places, and a cast list. Parchment pages with red and blue manuscript colours.">\n'
          + css + '</head>\n<body>\n' + header('companion') + body + LIST % ('c', 'c') + FOOT)

# ---------------------------------------------------------------- about
def about():
    css = '''<style>
.ah{position:relative;overflow:hidden;background:var(--night)}
.ah .art{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%;opacity:.28}
.ah::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(0deg,var(--night) 0%,rgba(21,17,12,.6) 60%,rgba(21,17,12,.85) 100%)}
.ah .wrap{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(28px,5vw,80px);align-items:end;padding:clamp(80px,12vw,160px) max(5vw,16px) clamp(48px,6vw,80px)}
.ah h1{font-size:clamp(42px,6vw,80px);font-weight:700}
.ah .name{font:italic 22px/1.5 var(--body);color:var(--mute);margin-top:16px}
.ah .bio p{font-size:clamp(18px,1.6vw,21px);max-width:34em}
.ah .bio p:first-child{font-size:clamp(21px,2vw,26px);color:#f1dfb8}
@media(max-width:860px){.ah .wrap{grid-template-columns:minmax(0,1fr)}}
.facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border-block:1px solid var(--line)}
.facts div{background:var(--night2);padding:28px max(3vw,16px)}
.facts b{display:block;font:600 clamp(28px,3.4vw,42px)/1 var(--display);margin-bottom:10px}
.facts span{color:var(--mute)}
@media(max-width:640px){.facts{grid-template-columns:minmax(0,1fr)}}
</style>
'''
    body = '''<section class="ah">
  <img class="art" src="/img/art1.jpg" alt="">
  <div class="wrap">
    <div>
      <p class="kicker">The author</p>
      <h1 class="gilt">Guilherme Nunes</h1>
      <p class="name">Guilherme Nunes is the author’s own name, William Nunes, written in Portuguese.</p>
    </div>
    <div class="bio">
      <p>Guilherme Nunes writes historical fiction about medieval Portugal, keeping close to the chronicles of Fernão Lopes.</p>
      <p>The Holy Constable follows the life of Saint Nuno Álvares Pereira across five books, from the reign of Pedro I to the Constable’s death in the Carmelite house he founded. Each novel is built on the chronicles first: the events, the dates and the great speeches come from the sources, and the Author’s Note at the end of every book says plainly what is recorded, what is disputed and what is invented.</p>
      <p>He lives in Toronto. His books are published by Woodland Fox Publishing.</p>
    </div>
  </div>
</section>
<div class="facts">
  <div><b class="gilt">Five</b><span>novels in the series, in order</span></div>
  <div><b class="gilt">Four</b><span>in print, with the fifth written</span></div>
  <div><b class="gilt">1357 to 1433</b><span>the years the series covers</span></div>
</div>
'''
    write('about.html', head('Guilherme Nunes', 'Guilherme Nunes writes historical fiction about medieval Portugal, keeping close to the chronicles of Fernão Lopes. Author of The Holy Constable.', '/about', '/img/social.jpg')
          + '<meta name="claude:search" content="Author page for a writer of historical fiction about medieval Portugal, with a short biography and a mailing list sign-up. Dark candlelit design with gold lettering.">\n'
          + css + '</head>\n<body>\n' + header('about') + body + LIST % ('a', 'a') + FOOT)

if __name__ == '__main__':
    home()
    for i in range(len(BOOKS)): book(i)
    history(); companion(); about()
    print('built')
