"""Builds naeolokani.com/portfolio as plain static HTML.

Edit the PROJECTS list below, then run from the repo root:
    python3 tools/build_portfolio.py
Images live in portfolio/assets/img/. The Catalyst page also refreshes its
episode art from naeolokani.com/catalyst/ in the browser, so new episodes
appear on their own."""
import html, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = os.path.join(ROOT, "portfolio")

CATS = ["Technical Work", "Media", "Community", "Photography"]
CAT_INTRO = {
    "Technical Work": "Things I have built, from websites to search tools.",
    "Media": "Shows and pieces of media I host or produce.",
    "Community": "Festivals, coalitions, and gatherings built with Hawaiʻi communities.",
    "Photography": "Portraits and photos made along the way.",
}
def cslug(c): return c.lower().replace(" ", "-")

OLELO_IMG = "https://substackcdn.com/image/fetch/$s_!YpxD!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F57ee8eb5-e203-4941-a1f3-84817323c76c_1456x1048.png"

# Each section is (heading, text) or (heading, html, True) when it contains links.
PROJECTS = [
    dict(slug="the-catalyst", title="The Catalyst", cat="Media",
         img="the-catalyst.jpg", img_alt="The Catalyst title card", pos="left center",
         short="A twice-monthly tech segment on Bytemarks Café, Hawaiʻi Public Radio. Each episode spotlights a company, project, or research shaping technology in Hawaiʻi and the Pacific, from drones mapping a heiau on Kauaʻi to ahupuaʻa thinking on Mars.",
         facts=[("Airs", "Twice a month on HPR-1"), ("Since", "May 2026"), ("Episodes", "12 and counting", "episode-count")],
         sections=[
            ('Overview', 'The Catalyst runs inside Bytemarks Café, the local tech program Burt Lum has hosted for nearly two decades. He offered airtime and wide creative latitude, and the segment settles where technology and culture meet across the islands. Mahalo, Burt, for the trust.'),
            ('Approach', 'Rather than an outpost of Silicon Valley, Hawaiʻi is framed as an abundant place with plenty of valleys of its own. Each installment also raises critical questions about how the islands choose, build, and adapt their tools.'),
            ('Origin', 'The idea took shape in a narrative change course with HIR and Culture Hack Labs, conceived as a small intervention: a few minutes that leave listeners with a fresh view of tech at home. When local news runs thin, national and international stories get reframed through an island lens.'),
            ('Coverage', 'Past topics include Eahou Fest in Mōʻiliʻili, a $1.25M NSF grant for homegrown environmental sensors, a UH study on cooling data centers, AI across all ten UH campuses, and the Abundant Intelligences partnership at UH West Oʻahu.'),
            ('Episode art', 'Artwork for every installment comes from Midjourney. Prompts shift with each story while the look holds steady: scanned screen-print photo collage, cyanotype duotone, heavy grain, creative photorealism.'),
         ],
         gallery_title="Gallery", gallery_cols=3, live_episodes=True,
         gallery=[("catalyst/2026-12-04.webp", "Episode art for Imagining AI's Future at West Oʻahu", "Imagining AI's Future at West Oʻahu", "/catalyst/episodes/2026-12-04-imagining-ais-future-at-west-oahu/"), ("catalyst/2026-11-20.webp", "Episode art for Ahupuaʻa on Mars", "Ahupuaʻa on Mars", "/catalyst/episodes/2026-11-20-ahupuaa-on-mars/"), ("catalyst/2026-11-06.webp", "Episode art for The Pacific at the Table", "The Pacific at the Table", "/catalyst/episodes/2026-11-06-the-pacific-at-the-table/"), ("catalyst/2026-10-16.webp", "Episode art for Centuries of Practice", "Centuries of Practice", "/catalyst/episodes/2026-10-16-centuries-of-observation/"), ("catalyst/2026-10-02.webp", "Episode art for Take Only What You Need", "Take Only What You Need", "/catalyst/episodes/2026-10-02-take-only-what-you-need/"), ("catalyst/2026-08-21.webp", "Episode art for Open a Window", "Open a Window", "/catalyst/episodes/2026-08-21-open-a-window/"), ("catalyst/2026-08-07.webp", "Episode art for Like Electricity", "Like Electricity", "/catalyst/episodes/2026-08-07-like-electricity/"), ("catalyst/2026-07-17.webp", "Episode art for Guided by ʻĀina", "Guided by ʻĀina", "/catalyst/episodes/2026-07-17-guided-by-aina/"), ("catalyst/2026-07-03.webp", "Episode art for Liquid Networks", "Liquid Networks", "/catalyst/episodes/2026-07-03-liquid-networks/"), ("catalyst/2026-06-19.webp", "Episode art for A Homegrown Nervous System", "A Homegrown Nervous System", "/catalyst/episodes/2026-06-19-a-homegrown-nervous-system/"), ("catalyst/2026-06-05.webp", "Episode art for The Heiau as Ancestor", "The Heiau as Ancestor", "/catalyst/episodes/2026-06-05-the-heiau-as-ancestor/"), ("catalyst/2026-05-15.webp", "Episode art for A SXSW for the Pacific", "A SXSW for the Pacific", "/catalyst/episodes/2026-05-15-a-sxsw-for-the-pacific/")],
         links=[("Listen to episodes", "/catalyst/"), ("Leimomi on HPR ↗", "https://www.hawaiipublicradio.org/people/leimomi")]),

    dict(slug="olelo-noeau-search", title="ʻŌlelo Noʻeau Search", cat="Technical Work",
         img=OLELO_IMG, img_alt="Screenshot of the ʻŌlelo Noʻeau Search tool",
         short="A free, mobile-friendly search tool for Mary Kawena Pukui’s ʻŌlelo Noʻeau, the landmark collection of Hawaiian proverbs and poetical sayings. Launched as a hoʻokupu for Mahina ʻŌlelo Hawaiʻi 2026, with keyword highlighting, index tags, source links, and a daily proverb.",
         facts=[("Launched", "February 2026"), ("Visitors", "2,985 in six months"), ("Page views", "5,561 in six months")],
         sections=[
            ('Overview', 'Tūtū Pukui’s proverbs, searchable from any phone or desktop. Built for Hawaiian-language learners, kumu hula, scholars, and the simply curious, the site went live during Mahina ʻŌlelo Hawaiʻi.'),
            ('Lineage', 'It’s a light redesign resting on Stephen Trussel’s long-running concordance at <a href="https://www.trussel2.com/">trussel2.com</a>, one of the few corners of the web that also hosts dictionaries for Pacific languages such as Yapese. I first stumbled onto his work through second language studies, and every result is meant to point readers back to it.', True),
            ('Reach', 'Search engines account for roughly 1,250 visitors, led by Bing, Google, and DuckDuckGo. Close to 60 percent arrive on desktop, a sign that people sit down to study with it. The busiest stretch came in September 2026, when <a href="https://www.instagram.com/reels/DdE8AkKvY-B/">an Instagram post</a> recommending it for learning Hawaiian drew 560 visitors in a single month.', True),
            ('Essay', 'A companion piece on Substack weighs access and design justice, intellectual property and royalties for cultural knowledge, semantic drift over time, and how AI translation could blur who gets credited as author.'),
         ],
         links=[("Try ʻŌlelo Noʻeau Search ↗", "https://www.olelonoeau.com"), ("Read the essay on Substack ↗", "https://leiimomii.substack.com/p/hauoli-mahina-olelo-hawaii")]),

    dict(slug="eahou-fest", title="Eahou Fest", cat="Community",
         img="eahou-fest.jpg", img_alt="Eahou Fest 2024 poster, September 12 to 14", pos="center 30%",
         short="A three-day festival in Honolulu, September 12–14, 2024, celebrating moʻolelo and ea through technology, culture, education, and interactive media. Organized by Purple Maiʻa with Hālau ʻŌhia, with workshops, panels, a Pasifika film showcase, and a night mākeke.",
         facts=[("Dates", "September 12–14, 2024"), ("Organizers", "Purple Maiʻa with Hālau ʻŌhia"), ("Role", "Planning team")],
         sections=[
            ('Overview', 'The festival gathered people to collaborate, learn, and build lasting change. Thursday centered moʻolelo, kaʻao, and design thinking; Friday turned to education, wellness, and food sovereignty; Saturday closed on housing solutions and the circular economy.'),
            ('Program', 'Kekuhi gave the keynote, and the hālau ran a weekend of workshops. Friday evening, Hoʻi Hou Nā Wai and the Nite Mākeke filled the Japanese Cultural Center in Mōʻiliʻili, and a Pasifika film showcase screened during the run. Passes cost $18.93, a nod to 1893.'),
            ('From idea to festival', 'The concept shifted more than once, from a park festival to a one-day conference before settling into its final form. I sat on the planning committee with Ashlynn Miyashiro, Keoni DeFranco, Makana Waikiki, Tiare Ribeaux, and Hālau ʻŌhia; once the brand and story locked in, momentum followed.'),
            ('Looking ahead', 'The most rewarding part was meeting the artists, practitioners, and organizations eager to take part. The model could grow into a framework for circular conferences that truly serve their host communities.'),
         ],
         gallery=[("eahou-fest-2.jpg", "Kekuhi spotlight poster for the Eahou Fest keynote"), ("eahou-fest-3.jpg", "Eahou Fest tote bag")],
         links=[("eahoufest.com ↗", "https://eahoufest.com")]),

    dict(slug="website-mea", title="Website Mea", cat="Technical Work", hidden=True,  # hidden until Leimomi updates it
         img="website-mea.jpg", img_alt="The Lahaina Community Land Trust team at the Hoʻomau Maui Festival", pos="center 30%",
         short="Websites built with Native Hawaiian founders in Mālama Design Studio, Purple Maiʻa’s nine-month accelerator funded by OHA. The 2024 cohort included Lahaina Community Land Trust, The Lei Bar, Lāʻi Hauola, SBH Taro, and Kino Konnections, plus HFD Explorers and La Hoihoi Ea.",
         facts=[("Program", "Mālama Design Studio"), ("Year", "2024"), ("Role", "Web design and development")],
         sections=[
            ('Overview', 'The second cohort, in 2024, brought in 10 businesses and 5 nonprofits. HFD Explorers and La Hoihoi Ea joined as bonus builds alongside the core roster.'),
            ('The Lei Bar', 'Sunshine runs The Lei Bar as a for-profit LLC. We went from mood boards to wireframes and trialed two platforms before landing on Squarespace, the one she felt most at ease in. On a short timeline, I judge success by how comfortable an owner feels keeping things up afterward, and by the end Sunshine had a story she felt confident representing and selling.'),
            ('Lahaina Community Land Trust', 'The land trust needed one home for its core information, a donation hub, and a working CRM to grow trust, funding, volunteers, and staff. I helped assemble a brand guide and design assets, and launch came in under three weeks alongside project manager Noelle Bali and an engaged board. Since then, the trust has acquired a parcel and appeared on Last Week Tonight with John Oliver.'),
            ('Team', 'Builds like these are collaborative. In 2024 I partnered with Hunter Kawailiʻulā and Pōhaikealoha Panoke, plus contractors for branding and photography. Beyond the cohort, I occasionally edit pages on purplemaia.org, including Eahou Fest, Waiw.ai Studio, Food+ Policy, and the fundraiser.'),
         ],
         gallery=[("website-mea-2.jpg", "The Lei Bar website"), ("website-mea-3.jpg", "Lahaina Community Land Trust website")],
         links=[("The Lei Bar ↗", "https://theleibar.com"), ("Lahaina Community Land Trust ↗", "https://www.lahainacommunitylandtrust.com")]),

    dict(slug="photos", title="Photography", cat="Photography",
         img="photography/12-faces.jpg", img_alt="A couple wearing lei, smiling together under a wooden pavilion",
         short="Portraits of community members, made in the field with Purple Maiʻa for projects and organizational materials. Shot in natural light on a Fujifilm X-Pro2, the series documents the people behind the work, not just the places and projects.",
         facts=[("Year", "2024"), ("Camera", "Fujifilm X-Pro2")],
         sections=[
            ("Overview", "Photography was never officially part of my job. It became a way to record who we worked alongside, not only where we went or what we built. Images from 2024 have since found their way into websites and print pieces for several different organizations."),
            ("Approach", "Some frames are portraiture; others are detail shots, like hands sorting seed jars at a workbench, lei taking shape over a table of blossoms, or a lion dance costume up close. Subjects stand in their own element: among breadfruit and kalo, beside drying beds, under hala."),
            ("Up next", "Medium format, and learning to light a studio."),
         ],
         gallery_cols=3,
         gallery=[("photography/01.jpg", 'Red lion dance costume up close'), ("photography/03.jpg", 'Farmer in a Makaʻu Farmers shirt and cap among breadfruit leaves'), ("photography/04.jpg", 'Smiling farmer in a Makaʻu Farmers shirt and cap among breadfruit leaves'), ("photography/05.jpg", 'Man in a red shirt standing in a forest'), ("photography/06.jpg", 'Man standing on a log beside a kalo patch'), ("photography/07.jpg", 'Man in a cap and white t-shirt beneath hala trees'), ("photography/08.jpg", 'Man throwing a shaka beside drying beds at a farm'), ("photography/09.jpg", 'Man in a maroon shirt seated on a garden bench'), ("photography/10.jpg", 'Man in a camouflage jacket in a forest clearing'), ("photography/11.jpg", 'Two farmers among banana and kalo plants'), ("photography/12.jpg", 'Couple smiling together under a wooden pavilion'), ("photography/13.jpg", 'Two people at work in a small roastery kitchen'), ("photography/14.jpg", 'Man in a red Lahaina shirt at an outdoor event'), ("photography/15.jpg", 'Hula dancers in yellow performing under a tent'), ("photography/16.jpg", 'Woman wearing a lei, making lei at a table of flowers'), ("photography/17.jpg", 'Hands sorting plant materials and jars at a workbench')],
         links=[]),
]

# Projects marked hidden=True stay here but are not published.
PROJECTS = [p for p in PROJECTS if not p.get("hidden")]

def e(s): return html.escape(s, quote=True)

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#d6e4f0">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;1,400&display=swap">
<link rel="stylesheet" href="{css}">
</head>
<body>
"""

def img_src(name, prefix):
    return e(name) if name.startswith("http") else f"{prefix}assets/img/{name}"

def pos_style(p):
    return f' style="object-position: {p["pos"]}"' if p.get("pos") else ""

def card(p, up=""):
    return f"""    <li class="card">
      <a href="{up}{p['slug']}/">
        <img src="{img_src(p['img'], up)}" alt="{e(p['img_alt'])}"{pos_style(p)} loading="lazy">
        <span class="cat">{e(p['cat'])}</span>
        <h2>{e(p['title'])}</h2>
        <p>{e(p['short'])}</p>
      </a>
    </li>"""

def cat_nav(current, up):
    items = [("All", up or "./", current is None)] + [(c, f"{up}{cslug(c)}/", c == current) for c in CATS]
    links = "".join(
        f'<a href="{href}"' + (' aria-current="page"' if on else '') + f'>{e(label)}</a>'
        for label, href, on in items)
    return f'<nav class="filters" aria-label="Categories">{links}</nav>'

def listing(title, lede, current, projects, up):
    cards = "\n".join(card(p, up) for p in projects)
    back = '<a class="home" href="/">Leimomi Bong</a>' if current is None else '<a class="home" href="../">← Portfolio</a>'
    return HEAD.format(title=f"{title} — Leimomi Bong", desc=lede, css=f"{up}assets/style.css") + f"""<main>
  <header class="site">
    {back}
    <h1>{e(title)}</h1>
    <p class="lede">{e(lede)}</p>
  </header>

  {cat_nav(current, up)}

  <ul class="grid">
{cards}
  </ul>
</main>
</body>
</html>
"""

def index():
    return listing("Portfolio", "Selected work in radio, web, community, and photography.", None, PROJECTS, "")

def category(c):
    return listing(c, CAT_INTRO[c], c, [p for p in PROJECTS if p["cat"] == c], "../")

def facts(p):
    return "".join(f"<div><dt>{e(f[0])}</dt><dd" + (f' id="{f[2]}"' if len(f) > 2 else "") + f">{e(f[1])}</dd></div>" for f in p["facts"])

def body(p):
    out = "".join(f"""  <section>
    <h2>{e(s[0])}</h2>
    <p>{s[1] if len(s) > 2 else e(s[1])}</p>
  </section>
""" for s in p["sections"])
    if p.get("gallery"):
        def item(g):
            img = f'<img src="../assets/img/{g[0]}" alt="{e(g[1])}" loading="lazy">'
            if len(g) > 3: img = f'<a href="{e(g[3])}">{img}</a>'
            return f"      <figure>{img}<figcaption>{e(g[2])}</figcaption></figure>" if len(g) > 2 else "      " + img
        imgs = "\n".join(item(g) for g in p["gallery"])
        cls = "gallery cols-3" if p.get("gallery_cols") == 3 else "gallery"
        out += f"""  <section>
    <h2>{e(p.get("gallery_title", "Photos"))}</h2>
    <div class="{cls}"{' id="episode-art"' if p.get("live_episodes") else ""}>
{imgs}
    </div>
  </section>
"""
    if p["links"]:
        out += '  <nav class="links">' + "".join(f'<a href="{e(u)}">{e(l)}</a>' for l, u in p["links"]) + "</nav>\n"
    return out

def page(i, p):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    return HEAD.format(title=f"{p['title']} — Leimomi Bong", desc=p["short"],
                       css="../assets/style.css") + f"""<main class="project">
  <a class="back" href="../">← Portfolio</a>
  <header>
    <h1>{e(p['title'])}</h1>
    <p class="lede">{e(p['short'])}</p>
    <a class="cat" href="../{cslug(p['cat'])}/">{e(p['cat'])}</a>
  </header>
  <img class="hero" src="{img_src(p['img'], '../')}" alt="{e(p['img_alt'])}"{pos_style(p)}>
  <dl class="facts">{facts(p)}</dl>
{body(p)}  <footer class="next">
    <span>Next</span>
    <a href="../{nxt['slug']}/">{e(nxt['title'])} →</a>
  </footer>
</main>
{LIVE_EPISODES if p.get("live_episodes") else ""}</body>
</html>
"""

# On the live site, refresh the episode art from naeolokani.com/catalyst/ so new
# episodes appear without rebuilding. The saved copies above are the fallback.
LIVE_EPISODES = """<script>
(async () => {
  const grid = document.getElementById('episode-art');
  if (!grid) return;
  try {
    const res = await fetch('/catalyst/');
    if (!res.ok) return;
    const doc = new DOMParser().parseFromString(await res.text(), 'text/html');
    const eps = [...doc.querySelectorAll('.index li a')].map(a => {
      const slug = a.getAttribute('href').replace(/^episodes\\//, '').replace(/\\/$/, '');
      return { slug, date: slug.slice(0, 10), title: a.querySelector('.t')?.textContent.trim() || '' };
    }).filter(ep => /^\\d{4}-\\d\\d-\\d\\d$/.test(ep.date));
    if (!eps.length) return;
    grid.replaceChildren(...eps.map(ep => {
      const fig = document.createElement('figure');
      const link = Object.assign(document.createElement('a'), { href: `/catalyst/episodes/${ep.slug}/` });
      const img = Object.assign(document.createElement('img'), {
        src: `/catalyst/images/${ep.date}.webp`, alt: `Episode art for ${ep.title}`, loading: 'lazy' });
      img.onerror = () => { img.onerror = () => fig.remove(); img.src = `/catalyst/images/${ep.date}.jpg`; };
      const cap = document.createElement('figcaption');
      cap.textContent = ep.title;
      link.append(img); fig.append(link, cap);
      return fig;
    }));
    const count = document.getElementById('episode-count');
    if (count) count.textContent = `${eps.length} and counting`;
  } catch (err) { /* keep the saved gallery */ }
})();
</script>
"""

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)

write(os.path.join(P, "index.html"), index())
for c in CATS:
    write(os.path.join(P, cslug(c), "index.html"), category(c))
for i, p in enumerate(PROJECTS):
    write(os.path.join(P, p["slug"], "index.html"), page(i, p))
print("ok")
