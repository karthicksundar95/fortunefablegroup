# Writes every page of the site. Run from anywhere: uv run --with pillow python tools/build-pages.py
import re, pathlib
S=str(pathlib.Path(__file__).resolve().parent.parent)+'/'
old=open(S+'brand/site-fable-v1/index.html').read()
sym=re.search(r'<svg class="brand__symbol".*?</svg>',old,re.S)[0]; lock=re.search(r'<svg class="brand__lockup".*?</svg>',old,re.S)[0]; foot=re.search(r'<div class="footer-lockup".*?</div>',old,re.S)[0]
MAIL='hello@fortunefable.com'
TAG='<span class="tag">Sample</span>'
def page(file,title,desc,body,extra='',scripts='<script src="script.js"></script>',top=False):
    nav=''.join(f'\n        <a href="{u}"{" aria-current=\"page\"" if u==file else ""}>{t}</a>' for t,u in (('The group','company.html'),('Businesses','index.html#businesses' if not top else '#businesses'),('Stories','stories.html'),('What’s next','next.html'),('News','news.html'),('Careers','careers.html'),('Contact','index.html#contact' if not top else '#contact')))
    html=f'''<!doctype html>
<!-- data-draft shows sample content. Remove the attribute and every sample disappears. -->
<html lang="en" data-draft>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="theme-color" content="#08130d" />
    <meta name="description" content="{desc}" />
    <title>{title}</title>
    <link rel="icon" href="assets/favicon.svg" type="image/svg+xml" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <meta property="og:type" content="website" />
    <meta property="og:image" content="assets/og.jpg" />
    <meta name="twitter:card" content="summary_large_image" />{extra}
    <link rel="stylesheet" href="styles.css" />
  </head>
  <body>
    <div class="seam" aria-hidden="true"></div>
    <a class="skip-link" href="#{'about' if top else 'main'}">Skip to content</a>
    <header class="site-header{'' if top else ' is-solid'}"{'' if top else ' data-inner'}>
      <a class="brand" href="index.html" aria-label="Fortune Fable Group, home">
        <span class="brand__gold"></span>
      </a>
      <button class="menu-button" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav id="site-nav" class="site-nav" aria-label="Main navigation">{nav}
      </nav>
    </header>

    <main id="main">
{body}
    </main>

    <footer class="site-footer on-black">
      <div class="footer-lockup brand__gold" role="img" aria-label="Fortune Fable Group"></div>
      <div class="footer-links">
        <ul>
          <li><a href="company.html">The group</a></li>
          <li><a href="commitments.html">Commitments</a></li>
          <li><a href="stories.html">Stories</a></li>
          <li><a href="next.html">What’s next</a></li>
          <li><a href="news.html">News</a></li>
          <li><a href="press.html">Press</a></li>
          <li><a href="careers.html">Careers</a></li>
        </ul>
        <ul>
          <li><a href="https://enkanter-ai.vercel.app/" target="_blank" rel="noreferrer">Enkanter.ai</a></li>
          <li><a href="index.html#fable-erp">FableERP</a></li>
          <li><a href="https://eyalvathukaravel.org/" target="_blank" rel="noreferrer">Eyalvathu Karavel Foundation</a></li>
          <li><a href="https://openhorizon-seven.vercel.app/" target="_blank" rel="noreferrer">Open Horizon</a></li>
          <li><a href="https://openclass-pi.vercel.app/" target="_blank" rel="noreferrer">OpenClass</a></li>
          <li><a href="index.html#afield">Afield</a></li>
          <li><a href="https://kota-jewels.vercel.app/websites/kota-jewels/v1/" target="_blank" rel="noreferrer">Kota Jewels</a></li>
        </ul>
        <ul>
          <li><a href="mailto:{MAIL}">{MAIL}</a></li>
        </ul>
        <ul>
          <li><a href="privacy.html">Privacy</a></li>
          <li><a href="accessibility.html">Accessibility</a></li>
          <li><a href="legal.html">Legal and credits</a></li>
        </ul>
      </div>
      <div class="footer-end small">
        <span>© 2026 Fortune Fable Group</span>
        <a href="#main">Back to top</a>
      </div>
    </footer>
    <p class="draft-note">Draft with samples</p>
    {scripts}
  </body>
</html>
'''
    open(S+file,'w').write(html)
from PIL import Image
SZ={n:Image.open(S+f'assets/chapters/{n}-2000.webp').size for n in('foundation','horizon','class','clay','kota','erp','afield')}
def img(n,alt=''): return f'<img src="assets/chapters/{n}-2000.webp" srcset="assets/chapters/{n}-1000.webp 1000w, assets/chapters/{n}-2000.webp 2000w" sizes="(max-width: 760px) 100vw, 60vw" alt="{alt}" width="{SZ[n][0]}" height="{SZ[n][1]}" loading="lazy" />'
def gilt(n,alt='',wide=False):
    a=img(n,alt)
    if wide: a=a.replace('60vw','100vw')
    return a+a.replace(f'{n}-2000',f'{n}-gold-2000').replace(f'{n}-1000',f'{n}-gold-1000').replace(f'alt="{alt}"','alt=""').replace('<img ','<img class="gilt" ')
def ext(u,t,c='go'): return f'<a class="{c}" href="{u}" target="_blank" rel="noreferrer">{t}</a>'

KOLAM='<svg class="kolam" viewBox="-24 -24 268 268" aria-hidden="true"><path pathLength="1" d="M11.0 11.0Q22.0 -15.4 33.0 11.0Q44.0 22.0 55.0 33.0Q66.0 44.0 77.0 55.0Q88.0 66.0 99.0 77.0Q110.0 88.0 121.0 99.0Q132.0 110.0 143.0 121.0Q154.0 132.0 165.0 143.0Q176.0 154.0 187.0 165.0Q198.0 176.0 209.0 187.0Q235.4 198.0 209.0 209.0Q198.0 235.4 187.0 209.0Q176.0 198.0 165.0 187.0Q154.0 176.0 143.0 165.0Q132.0 154.0 121.0 143.0Q110.0 132.0 99.0 121.0Q88.0 110.0 77.0 99.0Q66.0 88.0 55.0 77.0Q44.0 66.0 33.0 55.0Q22.0 44.0 11.0 33.0Q-15.4 22.0 11.0 11.0ZM55.0 11.0Q66.0 -15.4 77.0 11.0Q88.0 22.0 99.0 33.0Q110.0 44.0 121.0 55.0Q132.0 66.0 143.0 77.0Q154.0 88.0 165.0 99.0Q176.0 110.0 187.0 121.0Q198.0 132.0 209.0 143.0Q235.4 154.0 209.0 165.0Q198.0 176.0 187.0 187.0Q176.0 198.0 165.0 209.0Q154.0 235.4 143.0 209.0Q132.0 198.0 121.0 187.0Q110.0 176.0 99.0 165.0Q88.0 154.0 77.0 143.0Q66.0 132.0 55.0 121.0Q44.0 110.0 33.0 99.0Q22.0 88.0 11.0 77.0Q-15.4 66.0 11.0 55.0Q22.0 44.0 33.0 33.0Q44.0 22.0 55.0 11.0ZM99.0 11.0Q110.0 -15.4 121.0 11.0Q132.0 22.0 143.0 33.0Q154.0 44.0 165.0 55.0Q176.0 66.0 187.0 77.0Q198.0 88.0 209.0 99.0Q235.4 110.0 209.0 121.0Q198.0 132.0 187.0 143.0Q176.0 154.0 165.0 165.0Q154.0 176.0 143.0 187.0Q132.0 198.0 121.0 209.0Q110.0 235.4 99.0 209.0Q88.0 198.0 77.0 187.0Q66.0 176.0 55.0 165.0Q44.0 154.0 33.0 143.0Q22.0 132.0 11.0 121.0Q-15.4 110.0 11.0 99.0Q22.0 88.0 33.0 77.0Q44.0 66.0 55.0 55.0Q66.0 44.0 77.0 33.0Q88.0 22.0 99.0 11.0ZM143.0 11.0Q154.0 -15.4 165.0 11.0Q176.0 22.0 187.0 33.0Q198.0 44.0 209.0 55.0Q235.4 66.0 209.0 77.0Q198.0 88.0 187.0 99.0Q176.0 110.0 165.0 121.0Q154.0 132.0 143.0 143.0Q132.0 154.0 121.0 165.0Q110.0 176.0 99.0 187.0Q88.0 198.0 77.0 209.0Q66.0 235.4 55.0 209.0Q44.0 198.0 33.0 187.0Q22.0 176.0 11.0 165.0Q-15.4 154.0 11.0 143.0Q22.0 132.0 33.0 121.0Q44.0 110.0 55.0 99.0Q66.0 88.0 77.0 77.0Q88.0 66.0 99.0 55.0Q110.0 44.0 121.0 33.0Q132.0 22.0 143.0 11.0ZM187.0 11.0Q198.0 -15.4 209.0 11.0Q235.4 22.0 209.0 33.0Q198.0 44.0 187.0 55.0Q176.0 66.0 165.0 77.0Q154.0 88.0 143.0 99.0Q132.0 110.0 121.0 121.0Q110.0 132.0 99.0 143.0Q88.0 154.0 77.0 165.0Q66.0 176.0 55.0 187.0Q44.0 198.0 33.0 209.0Q22.0 235.4 11.0 209.0Q-15.4 198.0 11.0 187.0Q22.0 176.0 33.0 165.0Q44.0 154.0 55.0 143.0Q66.0 132.0 77.0 121.0Q88.0 110.0 99.0 99.0Q110.0 88.0 121.0 77.0Q132.0 66.0 143.0 55.0Q154.0 44.0 165.0 33.0Q176.0 22.0 187.0 11.0Z" /><circle cx="22.0" cy="22.0" r="3.4" /><circle cx="22.0" cy="66.0" r="3.4" /><circle cx="22.0" cy="110.0" r="3.4" /><circle cx="22.0" cy="154.0" r="3.4" /><circle cx="22.0" cy="198.0" r="3.4" /><circle cx="66.0" cy="22.0" r="3.4" /><circle cx="66.0" cy="66.0" r="3.4" /><circle cx="66.0" cy="110.0" r="3.4" /><circle cx="66.0" cy="154.0" r="3.4" /><circle cx="66.0" cy="198.0" r="3.4" /><circle cx="110.0" cy="22.0" r="3.4" /><circle cx="110.0" cy="66.0" r="3.4" /><circle cx="110.0" cy="110.0" r="3.4" /><circle cx="110.0" cy="154.0" r="3.4" /><circle cx="110.0" cy="198.0" r="3.4" /><circle cx="154.0" cy="22.0" r="3.4" /><circle cx="154.0" cy="66.0" r="3.4" /><circle cx="154.0" cy="110.0" r="3.4" /><circle cx="154.0" cy="154.0" r="3.4" /><circle cx="154.0" cy="198.0" r="3.4" /><circle cx="198.0" cy="22.0" r="3.4" /><circle cx="198.0" cy="66.0" r="3.4" /><circle cx="198.0" cy="110.0" r="3.4" /><circle cx="198.0" cy="154.0" r="3.4" /><circle cx="198.0" cy="198.0" r="3.4" /></svg>'
home=f'''      <section class="prologue" aria-labelledby="hero-title" data-prologue>
        <div class="prologue-stage">
          <picture>
            <source media="(max-aspect-ratio: 1/1)" srcset="assets/prologue-portrait.webp" />
            <img class="prologue-still" src="assets/prologue-wide.webp" alt="" width="2000" height="1250" fetchpriority="high" />
          </picture>
          <canvas class="prologue-canvas" aria-hidden="true"></canvas>
          <div class="prologue-title" data-from="-1" data-to="0.2">
            <h1 class="monument" id="hero-title">Every fortune<br />begins as<br />a <b>story.</b></h1>
            <p class="lead">We build and look after seven businesses, from software to jewellery.</p>
          </div>
          <p class="line" data-from="0.24" data-to="0.42">Someone <b>tells</b> it.</p>
          <p class="line line--right" data-from="0.42" data-to="0.6">Someone <b>believes</b> it.</p>
          <p class="line line--centre" data-from="0.6" data-to="0.79">Then someone <b>builds</b> it.</p>
          <div class="prologue-tools" data-from="-1" data-to="0.88">
            <button type="button" data-sound aria-pressed="false">Sound off</button>
            <a href="#about">Skip the opening</a>
          </div>
        </div>
      </section>

      <section id="about" class="band reveal">
        <div class="split">
          <h2 class="display">Fortune is what we build. Fable is the story it <b>leaves behind.</b></h2>
          <div class="copy">
            {KOLAM}
            <p class="lead">Each business runs on its own terms, with its own name, customers and craft.</p>
            <p>What they share is patience, honest products and a duty to the communities around them.</p>
            <a class="go" href="company.html">How the group works</a>
          </div>
        </div>
        <dl class="record" aria-label="The group in numbers">
          <div><dt>7</dt><dd>businesses, across technology, education, clothing, jewellery and community</dd></div>
          <div data-sample><dt>2024</dt><dd>the year the first of them began {TAG}</dd></div>
          <div data-sample><dt>24</dt><dd>people working across the group {TAG}</dd></div>
          <div data-sample><dt>3</dt><dd>places we work from: Chennai, Bengaluru, London {TAG}</dd></div>
        </dl>
      </section>

      <section class="lock on-black" aria-labelledby="lock-title" data-lock>
        <div class="lock-frame">
          <img class="lock-still" src="assets/gold-mark.webp" alt="The Fortune Fable Group mark in polished gold: two letters F, locked together" width="1440" height="810" loading="lazy" />
          <canvas aria-hidden="true"></canvas>
          <h2 class="line" id="lock-title">Neither is whole without <b>the other.</b></h2>
          <label class="glow"><span>Move the light</span><input type="range" min="0" max="100" value="44" /></label>
          <a class="go" href="company.html#mark">What the mark means</a>
        </div>
      </section>

      <section id="businesses" class="on-black" aria-labelledby="stories-title">
        <div class="band contents reveal">
          <h2 class="display" id="stories-title">Seven stories, still being <b>written.</b></h2>
          <ol class="index">
            <li><a href="#enkanter"><span class="lead">One</span><strong class="title">Enkanter.ai</strong><em>Technology</em></a></li>
            <li><a href="#fable-erp"><span class="lead">Two</span><strong class="title">FableERP</strong><em>Business software</em></a></li>
            <li><a href="#open-horizon"><span class="lead">Three</span><strong class="title">Open Horizon</strong><em>Study abroad</em></a></li>
            <li><a href="#openclass"><span class="lead">Four</span><strong class="title">OpenClass</strong><em>Learning</em></a></li>
            <li><a href="#afield"><span class="lead">Five</span><strong class="title">Afield</strong><em>Clothing</em></a></li>
            <li><a href="#kota"><span class="lead">Six</span><strong class="title">Kota Jewels</strong><em>Jewellery</em></a></li>
            <li><a href="#foundation"><span class="lead">Seven</span><strong class="title">Eyalvathu Karavel Foundation</strong><em>Community</em></a></li>
          </ol>
        </div>

        <article id="enkanter" class="chapter chapter--enkanter" data-chapter aria-labelledby="t1">
          <div class="chapter-frame">
            <div class="media" aria-hidden="true"><video src="assets/chapters/enkanter.mp4" poster="assets/chapters/enkanter-2000.webp" muted loop playsinline preload="none"></video><img class="gilt" src="assets/chapters/enkanter-gold-2000.webp" srcset="assets/chapters/enkanter-gold-1000.webp 1000w, assets/chapters/enkanter-gold-2000.webp 2000w" sizes="100vw" alt="" width="2000" height="1500" loading="lazy" /></div>
            <p class="line">A good idea was waiting for someone to <b>build it.</b></p>
            <div class="foot">
              <div class="about">
                <h3 class="title" id="t1">Enkanter.ai</h3>
                <p class="measure">Software products, AI systems and digital growth for businesses, from one team and from first idea to launch.</p>
                {ext('https://enkanter-ai.vercel.app/','Visit Enkanter.ai')}
              </div>
              <ul class="works" aria-label="Sites built by Enkanter">
                <li>{ext('https://kuehandkopi-tn8c.vercel.app/','Kueh &amp; Kopi <span>Live site</span>','')}</li>
                <li>{ext('https://astrix-omega.vercel.app/','Astrix <span>Live site</span>','')}</li>
                <li>{ext('https://lik-mu.vercel.app/','Lik <span>Live site</span>','')}</li>
              </ul>
            </div>
          </div>
        </article>

        <article id="fable-erp" class="chapter chapter--erp" data-chapter aria-labelledby="t2">
          <div class="chapter-frame">
            <p class="line">The owner asked<br />where the money went.<br />Every number <b>answered.</b></p>
            <div class="slip" role="img" aria-label="One typed line, bill fresh 5x tomato @32 gst5, becomes a bill for 5 kg of tomatoes at 32 rupees each, with 5 percent tax: 168 rupees in total.">
              <p class="typed"><span>bill fresh 5x tomato @32 gst5</span></p>
              <p><span>Tomato, 5 kg at ₹32</span><span>₹160.00</span></p>
              <p><span>Tax, 5%</span><span>₹8.00</span></p>
              <p><strong>Total</strong><strong>₹168.00</strong></p>
            </div>
            <div class="text">
              <div class="about">
                <h3 class="title" id="t2">FableERP</h3>
                <p class="measure">Accounts, stock, sales and purchasing in one place, with every figure traceable to where it came from. Restaurants come first.</p>
                <p class="status">In development</p>
              </div>
            </div>
          </div>
        </article>

        <article id="open-horizon" class="chapter chapter--horizon" data-chapter aria-labelledby="t3">
          <div class="chapter-frame">
            <div class="media" aria-hidden="true">{gilt('horizon','',True)}</div>
            <p class="line">A student reached the edge of the map and <b>kept going.</b></p>
            <ul class="places" aria-label="Destinations"><li>United Kingdom</li><li>Canada</li><li>Australia</li><li>Europe</li></ul>
            <div class="foot">
              <h3 class="title" id="t3">Open Horizon</h3>
              <p class="measure">Personal guidance for studying and working abroad: the right course, a strong application, the visa and the move.</p>
              {ext('https://openhorizon-seven.vercel.app/','Visit Open Horizon')}
            </div>
          </div>
        </article>

        <article id="openclass" class="chapter chapter--class" data-chapter aria-labelledby="t4">
          <div class="chapter-frame">
            <div class="media">{gilt('class','A young man writing in a notebook under a single desk lamp')}</div>
            <div class="text">
              <p class="line">Machines learned to think. Someone had to <b>teach the people.</b></p>
              <ol class="lesson">
                <li><strong class="lead">See the idea</strong><p>Understand it without the jargon.</p></li>
                <li><strong class="lead">Build it live</strong><p>Turn the lesson into working code.</p></li>
                <li><strong class="lead">Make it yours</strong><p>Apply it to a problem you care about.</p></li>
              </ol>
              <div class="about">
                <h3 class="title" id="t4">OpenClass</h3>
                <p class="measure">A live online studio for understanding AI by making with it, in small classes, over eight guided sessions.</p>
                {ext('https://openclass-pi.vercel.app/','Visit OpenClass')}
              </div>
            </div>
          </div>
        </article>

        <article id="afield" class="chapter chapter--afield" data-chapter aria-labelledby="t5">
          <div class="chapter-frame">
            <div class="media" aria-hidden="true">{gilt('afield')}</div>
            <p class="line">Everyone else<br />wore <i>grey.</i></p>
            <div class="about">
              <h3 class="title" id="t5">Afield</h3>
              <p class="measure">Streetwear in black, with one source of heat, for people who go a little further.</p>
              <p class="status">In development</p>
            </div>
          </div>
        </article>

        <article id="kota" class="chapter chapter--kota" data-chapter aria-labelledby="t6">
          <div class="chapter-frame">
            <div class="media media--clay" aria-hidden="true">{gilt('clay')}</div>
            <div class="media media--worn" aria-hidden="true">{img('kota')}</div>
            <p class="line"><span>What began in clay</span> <span><b>came to be worn.</b></span></p>
            <div class="foot about">
              <h3 class="title" id="t6">Kota Jewels</h3>
              <p class="measure">Jewellery drawn from India’s terracotta tradition. In development; its site is a working prototype.</p>
              {ext('https://kota-jewels.vercel.app/websites/kota-jewels/v1/','Visit Kota Jewels')}
            </div>
          </div>
        </article>

        <article id="foundation" class="chapter chapter--foundation" data-chapter aria-labelledby="t7">
          <div class="chapter-frame">
            <div class="media">{img('foundation','Hands stirring a wide pot of food with a long wooden paddle, in steam and golden light')}</div>
            <div class="text">
              <div class="verse">
                <p class="verse-tamil" lang="ta"><span>இயல்வது</span> <span><b>கரவேல்</b></span></p>
                <p class="lead">Do not withhold what you are able to give.</p>
                <p class="measure">The poet Avvaiyar taught this line to children in Tamil, many centuries ago. Our foundation carries it as its name. The rest of the group is asked to live by it.</p>
              </div>
              <div class="given">
                <p class="title">A child cannot learn on an empty plate.</p>
                <div class="about">
                  <h3 class="lead" id="t7">Eyalvathu Karavel Foundation</h3>
                  <p class="measure">Meals and learning support for children in Tamil Nadu. More than 365 days of food distribution, documented in photographs open to everyone.</p>
                  {ext('https://eyalvathukaravel.org/','Visit the foundation')}
                </div>
              </div>
            </div>
          </div>
        </article>
      </section>

      <section class="band reveal" aria-labelledby="moral">
        <h2 class="display" id="moral">The moral of the story.</h2>
        <ol class="rows">
          <li><h3 class="title">Independence</h3><p>Each business keeps its own identity, leadership and pace.</p></li>
          <li><h3 class="title">Patience</h3><p>We favour lasting value over fast noise.</p></li>
          <li><h3 class="title">Craft</h3><p>Fewer things, made properly.</p></li>
          <li><h3 class="title">Responsibility</h3><p>Success is shared with the communities we serve.</p></li>
        </ol>
      </section>

      <section class="band on-black reveal" aria-labelledby="from">
        <h2 class="display" id="from">Longer reads.</h2>
        <ol class="reads">
          <li><a href="stories.html#photo-diary"><img src="assets/chapters/foundation-1000.webp" alt="" width="1000" height="1500" loading="lazy" /><strong class="lead">Why every meal has a date</strong><span>Eyalvathu Karavel Foundation</span></a></li>
          <li><a href="stories.html#one-line"><img src="assets/chapters/erp-1000.webp" alt="" width="1000" height="625" loading="lazy" /><strong class="lead">The number that could explain itself</strong><span>FableERP</span></a></li>
          <li><a href="stories.html#made-of-earth"><img src="assets/chapters/clay-1000.webp" alt="" width="1000" height="1500" loading="lazy" /><strong class="lead">Before it is jewellery, it is earth</strong><span>Kota Jewels</span></a></li>
        </ol>
      </section>

      <section id="contact" class="ending" aria-labelledby="ending-title">
        <div class="ending-view">
          <picture>
            <source media="(max-aspect-ratio: 1/1)" srcset="assets/day-portrait.webp" />
            <img src="assets/day-wide.webp" alt="" width="2000" height="1125" loading="lazy" />
          </picture>
          <h2 class="display" id="ending-title">The next<br />chapter is<br /><b>unwritten.</b></h2>
        </div>
        <p class="ending-note"><a class="go" href="next.html">The questions we are working on</a></p>
        <div class="routes">
          <div><h3 class="title">Bring us an idea</h3><p>For founders with something worth building and the patience to build it well.</p><a class="go" href="mailto:{MAIL}?subject=An%20idea">Write to us</a></div>
          <div><h3 class="title">Work alongside us</h3><p>For partners, investors and anyone who wants to help the foundation reach further.</p><a class="go" href="mailto:{MAIL}?subject=Partnership">Start a conversation</a></div>
          <div><h3 class="title">Tell the story</h3><p>For journalists who need facts, pictures or a person to speak to.</p><a class="go" href="mailto:{MAIL}?subject=Press">Ask the group</a></div>
        </div>
      </section>'''
page('index.html','Fortune Fable Group','The parent of seven businesses across technology, education, clothing, jewellery and community.',home,top=True,
 extra='\n    <link rel="preload" as="image" href="assets/prologue-wide.webp" media="(min-aspect-ratio: 1/1)" />\n    <link rel="preload" as="image" href="assets/prologue-portrait.webp" media="(max-aspect-ratio: 1/1)" />',
 scripts='<script src="prologue.js"></script>\n    <script src="gold.js"></script>\n    <script src="script.js"></script>')

def head(t,l): return f'''      <div class="page-head">
        <h1 class="display">{t}</h1>
        <p class="lead">{l}</p>
      </div>
'''
row=lambda a,b,s=False: f'          <li{" data-sample" if s else ""}><h3 class="title">{a}</h3><p>{b}{" "+TAG if s else ""}</p></li>\n'
page('company.html','The group | Fortune Fable Group','How Fortune Fable Group owns, backs and looks after its seven businesses.',
 head('One parent.<br />Seven lives.','We own the businesses we build. That gives them time, a shared set of standards and someone to call.')+
 '''      <section class="section" aria-labelledby="how"><h2 class="title" id="how">What the group does</h2>
        <ol class="rows">
'''+row('Begins','We start businesses ourselves, from a need we have seen first hand.')+row('Backs','We pay for the slow part: research, design and getting the first version right.')+row('Shares','Technology, design and teaching skills move between the businesses. Enkanter builds, OpenClass teaches, the foundation keeps us honest.')+row('Steps back','Each business has its own name, its own customers and its own decisions.')+'''        </ol>
      </section>
      <section class="section" aria-labelledby="lead" data-sample><h2 class="title" id="lead">Leadership</h2>
        <ol class="rows">
'''+row('Founder and chair','Name to confirm. Sets direction and decides what the group will not do.',1)+row('Enkanter.ai and FableERP','Name to confirm. Leads product, engineering and AI across the group.',1)+row('Education','Name to confirm. Leads OpenClass and Open Horizon.',1)+row('Kota Jewels and Afield','Name to confirm. Leads design, making and retail.',1)+row('The foundation','Name to confirm. Leads daily distribution and its public record.',1)+'''        </ol>
      </section>
      <section class="section" aria-labelledby="time" data-sample><h2 class="title" id="time">The story so far</h2>
        <ol class="rows">
'''+row('2024','The foundation’s daily food distribution begins in Tamil Nadu.',1)+row('2025','Enkanter.ai takes on its first client work.',1)+row('2026','Open Horizon and OpenClass open. Work begins on Afield, FableERP and Kota Jewels. The group takes one name.',1)+'''        </ol>
      </section>
      <section class="section mark" aria-labelledby="mark"><div class="mark-figure" aria-hidden="true"><img src="assets/gold-mark.webp" alt="" width="1440" height="810" loading="lazy" /></div>
        <div class="prose"><h2 class="title" id="mark">The name and the mark</h2>
        <p>A fortune is what people build. A fable is what they leave behind: a short story that an older person hands to a younger one because it might be useful. We wanted a name that asked for both.</p>
        <p>The mark is the letter F, twice. One stands upright. The other is the same letter, turned around. Apart, each has an open side. Together they lock into one solid block, and the line between them stays visible, because the two are joined and not merged.</p>
        <p>That is also how the group works. Each business keeps its own shape. None of them stands alone.</p>
        <p><a class="go" href="press.html">Download the mark</a></p></div>
      </section>
      <section class="section" aria-labelledby="ask"><h2 class="title" id="ask">Questions people ask</h2>
        <div class="faq">
          <details><summary class="lead">Are the seven businesses separate?</summary><p class="measure">Yes. Each has its own name, its own customers and its own website. The group owns them, sets shared standards and helps them share skills.</p></details>
          <details><summary class="lead">Can I donate to the foundation?</summary><p class="measure">Not yet. Eyalvathu Karavel is completing its formal registration and is not accepting donations from the public. You can offer time or a partnership through <a href="https://eyalvathukaravel.org/" target="_blank" rel="noreferrer">its own website</a>.</p></details>
          <details><summary class="lead">Can I buy shares in the group?</summary><p class="measure">No. Fortune Fable Group is not listed on any stock exchange, and nobody is authorised to sell shares in it online. If someone offers you some, please tell us.</p></details>
          <details><summary class="lead">Can I buy from Afield or Kota Jewels, or use FableERP, today?</summary><p class="measure">Not yet. All three are in development. The Kota Jewels site is a prototype you can look around.</p></details>
          <details><summary class="lead">Do you take ideas from outside?</summary><p class="measure">We begin most of our businesses ourselves, but we read every serious idea. A page is enough: the need, who has it, and what you have tried.</p></details>
          <details><summary class="lead">Who do I write to?</summary><p class="measure"><a href="mailto:hello@fortunefable.com">hello@fortunefable.com</a> reaches the group. For an order, a class, an application or a project, the business itself will answer faster.</p></details>
        </div>
      </section>''')

news=[('new-name','2026-12-28','28 December 2026','A new name and a new mark','The company behind our seven businesses is now Fortune Fable Group. The mark is two letter Fs that lock into a single block: one for fortune, one for fable. Neither shape is complete on its own, and the line of light between them runs through everything on this site.'),
('on-record','2026-12-28','December 2026','More than 365 days of meals, on the record','Eyalvathu Karavel Foundation has now documented more than 365 days of food distribution. Almost every distribution day has a dated photograph, and the archive goes back more than two years. The foundation publishes only the figures it can verify.'),
('openclass','2026-12-28','December 2026','OpenClass takes enquiries for its next classes','OpenClass teaches people to understand AI by making with it. There are three programmes: AI Foundations, LLM Builders and Applied Agents. AI Foundations runs live online over eight guided sessions and ends with a working project.')]
page('news.html','News | Fortune Fable Group','News from Fortune Fable Group and its seven businesses.',
 head('News','What has changed across the group, in plain words.')+'      <section class="section" aria-label="Stories">\n'+''.join(f'''        <article class="story" id="{i}">
          <time datetime="{d}">{s}</time>
          <div class="prose"><h2 class="title">{t}</h2><p>{b}</p></div>
        </article>
''' for i,d,s,t,b in news)+'      </section>')

page('careers.html','Careers | Fortune Fable Group','Work with Fortune Fable Group and its seven businesses.',
 head('Come and write<br />a chapter.','Seven small businesses, each with room for people who finish what they start.')+
 '''      <section class="section" aria-labelledby="open" data-sample><h2 class="title" id="open">Open roles</h2>
        <ol class="rows">
'''+row('Product engineer','Enkanter.ai. Chennai or remote.',1)+row('AI tutor','OpenClass. Remote, part time.',1)+row('Student adviser','Open Horizon. Bengaluru.',1)+'''        </ol>
      </section>
      <section class="section" aria-labelledby="kinds"><h2 class="title" id="kinds">The kinds of work</h2>
        <ol class="rows">
'''+row('Building','Software, AI systems and websites, at Enkanter.ai and FableERP.')+row('Teaching','Live lessons and guided projects, at OpenClass.')+row('Advising','Courses, applications, visas and the move abroad, at Open Horizon.')+row('Making','Jewellery and clothing, from first sketch to finished piece, at Kota Jewels and Afield.')+row('Serving','Packing, handing out and recording meals, with the foundation in Tamil Nadu.')+'''        </ol>
      </section>
      <section class="section"><div class="prose"><h2 class="title">Write to us anyway</h2>
        <p>If you do not see your role, tell us which of the seven businesses you would join and what you would make better there. A short letter is more useful to us than a long CV.</p>
        <p><a class="go" href="mailto:'''+MAIL+'''?subject=Careers">Write to the group</a></p></div>
      </section>''')

page('privacy.html','Privacy | Fortune Fable Group','How this website treats your information.',
 head('Privacy','This site is built to know as little about you as possible.')+f'''      <section class="section"><div class="prose">
        <h2 class="title">What this site collects</h2>
        <p>Nothing directly. There are no cookies, no analytics, no advertising tools, no forms and no accounts. Fonts, pictures and video are served from this site itself.</p>
        <h2 class="title">When you write to us</h2>
        <p>If you email us, we receive your address and whatever you choose to tell us. We use it to reply.</p>
        <h2 class="title">Our businesses</h2>
        <p>Each business in the group has its own website and its own practices. When you follow a link to one of them, its terms apply.</p>
        <h2 class="title">Hosting</h2>
        <p>Like every website, this one runs on a server that may briefly log technical details such as an IP address, for security.</p>
        <p data-sample>Hosting provider, how long emails are kept, and the person responsible for data to be added. {TAG}</p>
        <h2 class="title">Questions</h2>
        <p>Write to <a href="mailto:{MAIL}?subject=Privacy">{MAIL}</a>.</p>
      </div></section>''')
px=lambda i:f'<a href="https://www.pexels.com/photo/{i}/" target="_blank" rel="noreferrer">photo {i}</a>'
page('legal.html','Legal and credits | Fortune Fable Group','Company details, image credits and terms for the Fortune Fable Group website.',
 head('Legal and credits','Who we are on paper, and whose work appears here.')+f'''      <section class="section"><div class="prose">
        <div data-sample><h2 class="title">Company</h2><p>Registered name, registration number, place of registration and registered address to be added. {TAG}</p></div>
        <h2 class="title">Photographs</h2>
        <p>The opening film and the closing picture were made with AI image and video tools from our own 3D drawing of the logo. The place and the two figures are not real.</p>
        <p>Some photographs are recoloured so that one object looks gold or green before the picture returns to its own colours. The gold pot and the green jacket are effects, not products. The gold mark is a computer rendering.</p>
        <p>Some chapters use licensed stock photographs. They illustrate the subject. The people shown are not our staff, students or beneficiaries.</p>
        <p>Eyalvathu Karavel Foundation: Pexels, {px(12098786)}.<br />Open Horizon: Pexels, {px(1751133)}.<br />OpenClass: Pexels, {px(33940741)}.<br />Kota Jewels, clay: Pexels, {px(3692083)}.<br />Kota Jewels, portrait: from the Kota Jewels website.<br />Enkanter.ai, film: from the Enkanter.ai website.<br />FableERP: a real screen, showing a demonstration restaurant and made-up figures.<br />Afield: photograph by Reynier Carl, <a href="https://unsplash.com/photos/a-woman-wearing-a-white-jacket-and-sunglasses-87m1_NfKld4" target="_blank" rel="noreferrer">Unsplash</a>, recoloured.</p>
        <h2 class="title">Typefaces</h2>
        <p>Bodoni Moda and Noto Serif Tamil, both under the SIL Open Font License.</p>
        <h2 class="title">Use of this site</h2>
        <p>The name, the mark and the opening scene belong to Fortune Fable Group. Please ask before you reuse them. Nothing here is an offer of investment.</p>
      </div></section>''')

def essay(i,img_,alt,who,title,lead,paras,link):
    return f'''      <article class="essay" id="{i}">
        <div class="essay-image">{img(img_,alt).replace("60vw","100vw")}</div>
        <div class="essay-body">
          <header><p>{who}</p><h2 class="display">{title}</h2></header>
          <div class="prose"><p class="lead">{lead}</p>{"".join(f"<p>{x}</p>" for x in paras)}<p>{link}</p></div>
        </div>
      </article>
'''
page('stories.html','Stories | Fortune Fable Group','Longer reads from the businesses of Fortune Fable Group.',
 head('Longer reads.','How the work is done, told by what was learned doing it.')+
 essay('photo-diary','foundation','Hands stirring a wide pot of food with a long wooden paddle, in steam and golden light','Eyalvathu Karavel Foundation','Why every meal has a date',
 'Anyone can say that children were fed. The foundation decided to be able to show it.',
 ['Eyalvathu Karavel is a personal initiative, run close to home and close to every day. On almost every distribution day, someone also takes a photograph. The dated archive now covers more than 365 days of meals, across more than two years.',
  'The point is not to put hunger on display. The foundation holds that dignity must travel with the meal, and that need must never become a person’s identity. It also believes trust is built by being accountable. The diary has to serve both.',
  'That sets a limit on what it claims. The foundation reports what it can verify: days documented, one school stationery drive, years of photographs. It does not guess at lives changed.',
  'The foundation is completing its formal registration and is not taking donations yet. Until it does, the work is paid for from within.'],
 ext('https://eyalvathukaravel.org/','See the photo diary'))+
 essay('one-line','erp','FableERP showing one typed line and the purchase invoice it became','FableERP','The number that could explain itself',
 'Most business software is good at storing answers and bad at saying where they came from.',
 ['FableERP’s design started with what people say about the systems they already use. Two complaints kept returning. Entering something simple takes too many screens. And once a report looks wrong, nobody trusts the next one, so the figures are rebuilt in a spreadsheet.',
  'The answer to the first was to let people type. “bill fresh 5x tomato @32 gst5” is a full purchase: the supplier, the quantity, the price and the tax. The finished bill appears beside the line as it is typed. People who prefer forms can fill in the bill instead, and the line writes itself, which teaches the shorthand.',
  'The answer to the second was a trail. Open an invoice and you can follow it to the order it came from, the payment, the ingredients used and every entry it made in the books. Some reports do not open that trail yet. They will.',
  'FableERP can also suggest things, such as an order for stock that is about to run out. It never places the order. The software drafts, and a person decides.'],
 '<a class="go" href="index.html#fable-erp">See its chapter</a>')+
 essay('made-of-earth','clay','Hands shaping wet clay on a potter’s wheel','Kota Jewels','Before it is jewellery, it is earth',
 'Terracotta jewellery starts as a small piece of earth and ends as something worn close to the face.',
 ['The making is slow in a useful way. The clay is cleaned and worked with water. Beads and pendants are shaped by hand, with tools or in moulds, and the holes for thread are made while the clay is still soft. Then it dries, and then it is fired. Hurry any of these and the piece cracks.',
  'Kota Jewels begins from the terracotta of Bankura, in West Bengal, where makers in places such as Panchmura turn clay into patterned horses and elephants. The hope is to bring that care to pieces for everyday life, with clear agreements, fair pay and repeat orders for the people who make them.',
  'It is still a hope. Kota is a concept in development: its catalogue is a prototype, and its makers and materials are not yet confirmed. Its site says so, and says which pictures show other people’s work. When there are partners to name, they will be named.'],
 ext('https://kota-jewels.vercel.app/websites/kota-jewels/v1/our-story.html','Read Kota’s own story')))

ques=[('Enkanter.ai','How small can a team be and still build something large?','One team now takes a product from first idea to launch, with AI systems doing part of the work. We are learning which parts should stay human.'),
('FableERP','What would a business be like if every number could explain itself?','Invoices, stock and payments already can. The main financial reports come next, then shops beyond restaurants.'),
('Open Horizon','Why should good advice depend on who your parents know?','Choosing a course, a country and a visa is hard to do alone. We want honest guidance to be ordinary.'),
('OpenClass','What should people still learn by hand when a machine can do it?','Our answer so far is to build the thing once yourself. Every class ends with something that works.'),
('Afield','Can clothes be made in small numbers and still be fairly priced?','We are about to find out. Afield is starting with small drops.'),
('Kota Jewels','How do you carry a craft forward without taking it from the people who keep it?','Kota Jewels is still looking for its makers. We want to agree fair terms first, name them, and only then sell what they make.'),
('Eyalvathu Karavel Foundation','What would it take for no child to plan a school day around hunger?','Turning up, almost every day. After that: registration, partners, and school kits for more classrooms.')]
page('next.html','What’s next | Fortune Fable Group','Seven questions the businesses of Fortune Fable Group are working on.',
 head('Seven questions we have not answered.','A plan tells you what a company expects. A question tells you what it cares about.')+
 '      <section class="section" aria-label="The questions">\n        <ol class="questions">\n'+''.join(f'          <li><p>{b}</p><div><h2 class="line">{q}</h2><p class="measure">{a}</p></div></li>\n' for b,q,a in ques)+'''        </ol>
        <p class="after"><a class="go" href="mailto:'''+MAIL+'''?subject=One%20of%20your%20questions">Tell us if you are working on one of them</a></p>
      </section>''')

page('commitments.html','Commitments | Fortune Fable Group','What Fortune Fable Group and its businesses hold themselves to.',
 head('What we hold ourselves to.','Short enough to remember, and plain enough to be checked.')+
 '''      <section class="section" aria-labelledby="now"><h2 class="title" id="now">What you can check today</h2>
        <ol class="rows">
'''+row('Publish what we can verify','The foundation reports the days it has documented and leaves out what it cannot prove.')+row('Dignity travels with the meal','Help is offered with respect. Need is never used as decoration, and we say when a photograph is a stock picture.')+row('Say when a machine made it','The film that opens this site was made with AI tools. <a href="legal.html">We say so</a>, and will keep saying so.')+row('Software drafts, people decide','FableERP can suggest an order or an entry. A person has to submit it.')+row('Collect as little as possible','This site has no cookies, no analytics and no forms. <a href="privacy.html">Read how it treats you</a>.')+row('Credit the maker','Pictures, crafts and typefaces that are not ours are <a href="legal.html">named</a>.')+'''        </ol>
      </section>
      <section class="section" aria-labelledby="soon" data-sample><h2 class="title" id="soon">What we are putting in place</h2>
        <ol class="rows">
'''+row('Keeping children safe','A written policy for everyone who works near children or photographs them, across the foundation and OpenClass.',1)+row('Speaking up','One private address for staff, students, customers and suppliers to raise a concern.',1)+row('Fair suppliers','A one-page standard for the people who make and deliver for Kota Jewels and Afield.',1)+row('A yearly account','One page each year: what we promised, what we did, and what we missed.',1)+'''        </ol>
      </section>''')

logo=lambda n,t,d: f'<li class="{"on-black" if d else ""}"><a href="assets/press/{n}.svg" download><img src="assets/press/{n}.svg" alt="" loading="lazy" /><span>{t}</span></a></li>'
page('press.html','Press | Fortune Fable Group','Facts, descriptions and logos for journalists writing about Fortune Fable Group.',
 head('Press.','Facts, descriptions and logos. Use them freely in reporting about the group.')+
 '''      <section class="section" aria-labelledby="words"><h2 class="title" id="words">The group in words</h2>
        <ol class="rows">
          <li><h3 class="title">One sentence</h3><p>Fortune Fable Group is the parent of seven businesses across technology, education, clothing, jewellery and community work.</p></li>
          <li><h3 class="title">One paragraph</h3><p>Fortune Fable Group begins, owns and looks after seven businesses: Enkanter.ai (technology), FableERP (business software), Open Horizon (study abroad), OpenClass (learning AI by making), Afield (clothing), Kota Jewels (jewellery) and the Eyalvathu Karavel Foundation (meals and learning support for children in Tamil Nadu). Each keeps its own name, customers and decisions. FableERP, Afield and Kota Jewels are in development.</p></li>
          <li><h3 class="title">The name</h3><p>Always “Fortune Fable Group” in full. Eyalvathu Karavel comes from a line by the Tamil poet Avvaiyar: do not withhold what you are able to give.</p></li>
          <li data-sample><h3 class="title">Fast facts</h3><p>First business began in 2024. 24 people. Chennai, Bengaluru and London. '''+TAG+'''</p></li>
        </ol>
      </section>
      <section class="section" aria-labelledby="logos"><h2 class="title" id="logos">The mark</h2>
        <ul class="logos">
          '''+'\n          '.join([logo('horizontal-black','Horizontal, black',0),logo('two-line-black','Two lines, black',0),logo('symbol-black','Symbol, black',0),logo('horizontal-white','Horizontal, white',1),logo('two-line-white','Two lines, white',1),logo('symbol-white','Symbol, white',1)])+'''
        </ul>
        <div class="prose"><p>Please keep the mark in one colour, leave clear space around it, and do not redraw, tilt or separate the two letters.</p>
        <p><a class="go" href="assets/press/fortune-fable-group-logos.zip" download>Download all six logos</a></p></div>
      </section>
      <section class="section"><div class="prose"><h2 class="title">Ask us</h2>
        <p>For an interview, a picture or a fact to check, write to us and say when your deadline is.</p>
        <p><a class="go" href="mailto:'''+MAIL+'''?subject=Press">Write to the press desk</a></p></div>
      </section>''')

page('accessibility.html','Accessibility | Fortune Fable Group','How this website works for people with different needs, and what is not good enough yet.',
 head('Accessibility','This site should work for everyone who wants to read it.')+'''      <section class="section"><div class="prose">
        <h2 class="title">What we have done</h2>
        <p>Every page can be used with a keyboard. The opening film can be skipped, and its words are ordinary text. If your device asks for less motion, the film and the scrolling effects are replaced by still pictures. Sound is off until you turn it on. Pages work on a screen 320 pixels wide and without JavaScript.</p>
        <h2 class="title">What is not good enough yet</h2>
        <p>The Tamil line in the foundation’s chapter is faint until you scroll to it. We have tested with automated tools and a keyboard, but not yet with people who use screen readers every day.</p>
        <h2 class="title">Tell us</h2>
        <p>If something here does not work for you, please write to us. Say which page and what you were trying to do.</p>
        <p><a class="go" href="mailto:'''+MAIL+'''?subject=Accessibility">Report a problem</a></p></div>
      </section>''')
