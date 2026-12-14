"""Builds naeolokani.com/portfolio as plain static HTML.

Edit the PROJECTS list below, then run from the repo root:
    python3 tools/build_portfolio.py
Images live in portfolio/assets/img/. The Catalyst page also refreshes its
episode art from naeolokani.com/catalyst/ in the browser, so new episodes
appear on their own."""
import pathlib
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

def catalyst_slots(today=None):
    """Count 1st and 3rd Friday air slots from the first episode (2026-05-15) through today."""
    import datetime as dt
    today = today or dt.date.today()
    start, n = dt.date(2026, 5, 15), 0
    y, m = start.year, start.month
    while dt.date(y, m, 1) <= today:
        fridays = [dt.date(y, m, d) for d in range(1, 22) if dt.date(y, m, d).weekday() == 4]
        n += sum(1 for f in (fridays[0], fridays[2]) if start <= f <= today)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return n

OLELO_IMG = "https://substackcdn.com/image/fetch/$s_!YpxD!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F57ee8eb5-e203-4941-a1f3-84817323c76c_1456x1048.png"

# Each section is (heading, text) or (heading, html, True) when it contains links.
PROJECTS = [
    dict(slug="the-catalyst", title="The Catalyst", cat=["Media", "Technical Work"],
         img="the-catalyst.jpg", img_alt="The Catalyst title card", pos="left center",
         short="A twice-monthly tech segment on Bytemarks Café, Hawaiʻi Public Radio. Each episode spotlights a company, project, or research shaping technology in Hawaiʻi and the Pacific, from drones mapping a heiau on Kauaʻi to ahupuaʻa thinking on Mars.",
         facts=[("Airs", "Twice a month on HPR-1"), ("Since", "May 2026"), ("Episodes", f"12/{catalyst_slots()}", "episode-count")],
         sections=[
            ('Overview', 'The Catalyst runs inside Bytemarks Café, the local tech program Burt Lum has hosted for nearly two decades. He offered airtime and wide creative latitude, and the segment settles where technology and culture meet across the islands. Mahalo, Burt, for the trust.'),
            ("Approach", "Rather than an outpost of Silicon Valley, Hawaiʻi is framed as an abundant place with plenty of valleys of its own, where the islands’ own problems come first and culture and spirituality belong in how technology gets designed. The segment makes that case in the plain, reported language of public radio, so ideas usually confined to movement spaces start to sound like common sense. Each installment also asks critical questions about how the islands choose, build, and adapt their tools."),
            ("Window of discourse", '<figure class="matrix"><p class="matrix-lede">Language is a tool, and like a map, it holds power: it shapes what we can imagine for the future. With The Catalyst, we’re redrawing the map of what technology and innovation in Hawaiʻi can look, feel, and sound like. The window of discourse below is a tool from <a href=\"https://www.culturehack.io/\">Culture Hack Labs</a>.</p><p class="matrix-hint">Swipe to see the full diagram ↔</p><div class="matrix-wrap">{MATRIX}</div><div class="matrix-outcomes"><h3>What could a shifted window make possible?</h3><p class=\"matrix-start\">A few places to start:</p><ul><li>More investment in local startups</li><li>More Native Hawaiian computer science graduates</li><li>Tech jobs that keep graduates in Hawaiʻi</li><li>A more diversified economy</li><li>More locally owned companies</li><li>More voices shaping tech policy</li></ul></div><script>document.querySelectorAll(\".matrix-wrap\").forEach(w => { w.scrollLeft = (w.scrollWidth - w.clientWidth) / 2; });</script><figcaption>The vertical axis tracks who holds wealth, power, and voice, from concentrated to distributed networks. Circle size suggests how much room a narrative takes up in public conversation; placements are illustrative.</figcaption></figure>', True),
            ('Origin', 'The idea took shape in a narrative change course with HIR and Culture Hack Labs, conceived as a small intervention: a few minutes that leave listeners with a fresh view of technology in the islands. When local news runs thin, national and international stories get reframed through an island lens.'),
            ('Episode art', 'Artwork for every installment comes from Midjourney. Prompts shift with each story while the look holds steady: scanned screen-print photo collage, cyanotype duotone, heavy grain, creative photorealism.'),
            ('Site design', 'The background is a brain-coral pattern grown in p5.js with Gray–Scott reaction–diffusion, and each aired episode plants a new seed. Visitors can stir, color, and wash the reef, and every gesture rings soft bells built in Tone.js.'),
            ("Up next", "A tech and culture publication, likely digital-first, that takes the segment’s angle further: longer reporting, more voices, and room to dig into stories a few minutes of airtime can only open."),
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
         img="eahou/01.jpg", img_alt="Eahou Fest 2024 poster, September 12 to 14", pos="center 30%",
         short="Eahou Fest is a three-day festival celebrating moʻolelo and ea through technology, culture, education, and interactive media. It brings our community together to collaborate, learn, and create lasting change.",
         facts=[("Dates", "September 12–14, 2024"), ("Role", "Co-lead Organizer"), ("Also", "Graphic design, website, newsletter")],
         sections=[
            ("", "The journey from concept to execution was wildly dynamic. Our vision evolved from a park festival to a one-day conference, before finally taking shape as a three-day event. Thanks to our talented and agile team, the final production came together swiftly. Once we established our branding (funny story, ask Ashlynn, or any of our designers about the this!) we built momentum around the \"Eahou Fest\" identity and created the engaging content showcased below."),
            ("", "For me, the most inspiring aspect was connecting with the diverse artists, individuals, and organizations eager to participate—a testament to Purple Maiʻa's respected position in our community. There's growing enthusiasm about making Eahou Fest an annual gathering to explore ea and advance the philosophical principles outlined in our manifesto. As someone passionate about process and systems, I see potential for developing this into a framework for organizing circular conferences that truly serve a community."),
            ("", "Check out the full <a href=\"https://freight.cargo.site/m/H2090723999181359857000853638920/FireShot-Capture-006---Purple-Maia-Foundation-Mail----Eahou-Fest-Wrap-Up---Staff-Shout-Out_---mail.google.com.png\">email recap</a>.", True),
            ("Team Players", '<div class="team"><div><h3>Planning</h3><ul><li>Ashlynn Miyashiro</li><li>Hālau ʻŌhia</li><li>Keoni DeFranco</li><li>Leimomi Bong</li><li>Makana Waikiki</li><li>Tiare Ribeaux</li></ul></div><div><h3>Support</h3><ul><li>Ikaika Bishop - Awa Workshop</li><li>Kaikaina &amp; Waiw.ai Studio - ‘Ōpio Engagement</li><li>Mālama Team - Panels and Workshops</li><li>Nicole Brodie - Admin</li><li>Victor Lee - Food and Beverage</li></ul></div><div><h3>Funders</h3><ul><li>Donavan Kealoha and Kelsey Amos 🙏🏽</li></ul></div><div><h3>Volunteers</h3><ul><li>Purple Maiʻa ʻŌhana - Magic and Encouragement!</li></ul></div><div><h3>Community</h3><ul><li>Ashley Luka - Illustrator</li><li>Emma Koa - Designer</li><li>Liliʻuokalani Trust</li><li>Mana Maoli</li></ul></div></div>', True),
         ],
         gallery_ratio="4 / 5",
         gallery_cols=3,
         gallery=[("eahou/01.jpg", 'Eahou Fest 2024 poster, September 12 to 14'), ("eahou/02.jpg", 'Two organizers at the Eahou Fest merch table with shirts and hats'), ("eahou/03.jpg", 'Poster for the $18.93 three-day pass'), ("eahou/04.jpg", 'Map of the Nite Mākeke layout on Beretania Street'), ("eahou/05.jpg", 'Eahou Fest tote bag'), ("eahou/06.jpg", 'Kekuhi spotlight poster for the keynote'), ("eahou/07.jpg", 'Poster for Hālau ʻŌhia workshops at Eahou Fest'), ("eahou/08.jpg", 'Two attendees with Eahou Fest lanyards'), ("eahou/09.jpg", 'Poster on the meaning of Kamōʻiliʻili, with a historic map'), ("eahou/10.jpg", 'Group photo of attendees under the festival tent'), ("eahou/11.jpg", 'Illustrated portrait in a yellow Eahou Fest shirt'), ("eahou/12.jpg", 'Eahou Fest t-shirt design'), ("eahou/13.jpg", 'Poster for the Pasifika film showcase'), ("eahou/14.jpg", 'Poster for Hoʻi Hou Nā Wai on Friday, September 13'), ("eahou/15.jpg", 'Poster for the Nite Mākeke at the Japanese Cultural Center'), ("eahou/16.jpg", 'Schedule for moʻolelo, kaʻao, and design thinking'), ("eahou/17.jpg", 'Schedule for education, wellness, and food sovereignty'), ("eahou/18.jpg", 'Schedule for housing solutions and the circular economy')],
         links=[("Eahou Fest ↗", "https://purplemaia.org/eahoufest/")]),

    dict(slug="hackathons", title="Hackathons", cat="Community",
         img="hackathons/build4good.jpg", img_alt="Leimomi Bong leading a brainstorm at a flip chart during a Purple Maiʻa build session", pos="center 35%",
         short="Community hackathons, build days, and workshops hosted by Purple Maiʻa from 2023 to 2025. Cultural practitioners, students, and technologists formed cross-disciplinary teams around a themed challenge, valuing co-design and place-based learning over shipping a startup.",
         facts=[("Role", "Coordinator and technical staff"), ("Owned", "Event websites, recruitment, onboarding, technical packets, archiving, open-source follow-up"), ("Team", "Keoni DeFranco (ideation and hosting), Mālama Design, Purple Maiʻa staff"), ("Years", "2023–2025")],
         sections=[
            ("Overview", "Where most hackathons open with a problem statement and a countdown, these began on location: at a historic fishing village in Puna, at <a href=\"https://halau.purplemaia.org/\">Hālau ʻĪnana</a> in Moʻiliʻili, or in a co-design session with the people a solution would serve. Unlike the organization’s earlier venture-focused events, there was no expectation to form a company or pitch investors. Turnout held strong regardless, with some participants traveling internationally to take part.", True),
            ("Approach", "Programming centered on building pilina (relationship) with ʻāina (land) and with community. Code was one medium among several; facilitators prioritized collaboration, cultural grounding, and shared ownership of outcomes. Guiding questions:"),
            ("", '<div><ul class="list"><li>How can the lāhui (the Hawaiian people as a nation) adopt AI and emerging technology responsibly while carrying forward the moʻolelo (stories and histories) and ethics handed down?</li><li>What changes when a build cycle begins on the land, alongside its stewards?</li><li>What does it take to build with, rather than for, the people who will use the result?</li><li>How can kūpuna ʻike (knowledge passed down from elders) shape software without being flattened by it?</li></ul></div>', True),
            ("Team", "Keoni DeFranco led ideation and often hosted the events. Each one was a substantial undertaking: Mālama Design provided organizing support, drawing on engineers and designers from across Purple Maiʻa, and logistics extended to provided meals, late-night staffing, and on-site photography."),
            ("Kūkaʻi Creators, 2023", "A free immersive weekend co-designed by Revitalize Puna, a state-funded initiative, and Mālama Studios. It opened in the field at Kahuwai Historic Fishing Village, where participants restored a hōlua sled and captured the site with 3D LiDAR. In Pāhoa, teams adapted Puna moʻolelo into visual work using art, design, and AI tools, then shared it at a public showcase. No prior experience was required. Coverage: <a href=\"https://bigislandnow.com/2023/08/15/revitalize-puna-purple-maia-launch-kukai-creators-immersive-learning-event/\">Big Island Now</a>.", True),
            ("Build4Good, 2023", "A machine learning and AI hackathon for social impact, held December 8–10 on Oʻahu. Challenge tracks spanned climate change, social justice, clean energy, and nonprofits. Kickoff and team formation led into mentor-guided coding and modeling, with guest talks from Hawaiʻi companies Hohonu, Shifted Energy, and Legislative.ai. Final demos went before a judging panel scoring innovation, societal impact, and technical excellence; the winning team presented a machine learning approach to assessing coral health. Purple Maiʻa CTO David Pickett previewed the event on <a href=\"https://bytemarkscafe.org/2023/11/02/episode-792-hawaiian-telcom-digital-equity-awardees-build4good-hackathon-nov-1-2023/\">Bytemarks Café</a>.", True),
            ("Mauka2Makai Impact Challenge, 2025", "The <a href=\"https://purplemaia.org/mauka2makai/\">Mauka2Makai Impact Challenge</a> ran in stages, pairing ʻāina stewards with designers and engineers. The Design4ʻĀina Ideathon (March 15–16, virtual and then in person) generated sustainability concepts for Hawaiʻi. The Build4ʻĀina Hackathon (April 4–6) carried those concepts into prototypes for the KILO Dashboard, which integrates kūpuna ʻike with modern technology to support the restoration of ahupuaʻa, land divisions running from mountain to sea.", True),
            ("", "The hackathon moved between venues: grounding in kilo (close observation) with land caretakers at The Nation of Hawaiʻi, build sessions in Moʻiliʻili, and demos at the Office of Hawaiian Affairs. Participants organized into sensor, back-end, language model, and front-end tracks, and the front-end group deployed a <a href=\"https://ahupuaa-dashboard.labs.purplemaia.org/\">working dashboard</a>. Decks from every team are archived on <a href=\"https://github.com/PurpleMaia/build4aina\">GitHub</a>.", True),
            ("Internal hackathons", "Purple Maiʻa also hosted internal hackathons for staff and partner organizations, co-led by its technology team. These sessions introduced AI-assisted development, or “vibe coding,” to nonprofits, educators, and local residents."),
            ("", '<figure class="wide"><img src="../assets/img/hackathons/kukai-group.jpg" alt="Kūkaʻi Creators participants gathered under a large tree in Puna" loading="lazy"><figcaption>Kūkaʻi Creators, Puna, 2023</figcaption></figure>', True),
         ],
         gallery=[("hackathons/kukai-creators.jpg", "Kūkaʻi Creators branding: experiential learning designed to spark innovations"), ("hackathons/kukai-moolelo.jpg", "Editions of the moʻolelo Lāʻieikawai, including S. N. Haleʻole’s text and Dietrich Varez’s illustrated retelling, laid out for a Kūkaʻi Creators reading session"), ("hackathons/build4good-flyer.jpg", "Build4Good flyer: a machine learning and AI hackathon for social impact, December 8 to 10, 2023, at Hālau ʻĪnana"), ("hackathons/build4good-winners.jpg", "The winning Build4Good team presenting their project, assessing coral health via machine learning"), ("hackathons/mauka2makai.jpg", "Mauka2Makai Impact Challenge poster: dream, prototype, create"), ("hackathons/build4aina.jpg", "Build4ʻĀina Hackathon title card from Purple Maiʻa, over a brain coral texture")],
         gallery_justified=True, gallery_title="Gallery",
         links=[("Kūkaʻi Creators on Big Island Now ↗", "https://bigislandnow.com/2023/08/15/revitalize-puna-purple-maia-launch-kukai-creators-immersive-learning-event/"), ("Build4Good on Bytemarks Café ↗", "https://bytemarkscafe.org/tag/build4good/"), ("Build4ʻĀina on GitHub ↗", "https://github.com/PurpleMaia/build4aina")]),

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
         gallery_ratio="2 / 3",
         gallery_cols=3,
         gallery=[("photography/03.jpg", 'Farmer in a Makaʻu Farmers shirt and cap among breadfruit leaves'), ("photography/04.jpg", 'Smiling farmer in a Makaʻu Farmers shirt and cap among breadfruit leaves'), ("photography/05.jpg", 'Man in a red shirt standing in a forest'), ("photography/06.jpg", 'Man standing on a log beside a kalo patch'), ("photography/07.jpg", 'Man in a cap and white t-shirt beneath hala trees'), ("photography/08.jpg", 'Man throwing a shaka beside drying beds at a farm'), ("photography/09.jpg", 'Man in a maroon shirt seated on a garden bench'), ("photography/10.jpg", 'Man in a camouflage jacket in a forest clearing'), ("photography/11.jpg", 'Two farmers among banana and kalo plants'), ("photography/12.jpg", 'Couple smiling together under a wooden pavilion'), ("photography/13.jpg", 'Two people at work in a small roastery kitchen'), ("photography/14.jpg", 'Man in a red Lahaina shirt at an outdoor event'), ("photography/15.jpg", 'Hula dancers in yellow performing under a tent'), ("photography/16.jpg", 'Woman wearing a lei, making lei at a table of flowers'), ("photography/17.jpg", 'Hands sorting plant materials and jars at a workbench')],
         links=[]),
]

MATRIX = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "matrix.svg")).read().strip()
for p_ in PROJECTS:
    p_["sections"] = [(sec[0], sec[1].replace("{MATRIX}", MATRIX), *sec[2:]) for sec in p_["sections"]]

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
<meta name="theme-color" content="#ebebea">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&display=swap">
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
        <span class="cat">{e(' · '.join(cats(p)))}</span>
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
    return HEAD.format(title=f"{title} — Leimomi Bong", desc=lede, css=f"{up}assets/style.css?v=10") + f"""<main>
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
    return listing(c, CAT_INTRO[c], c, [p for p in PROJECTS if c in cats(p)], "../")

def facts(p):
    return "".join(f"<div><dt>{e(f[0])}</dt><dd" + (f' id="{f[2]}"' if len(f) > 2 else "") + f">{e(f[1])}</dd></div>" for f in p["facts"])

ROOT_IMG = pathlib.Path(__file__).resolve().parent.parent / "portfolio" / "assets" / "img"

def cats(p):
    return p["cat"] if isinstance(p["cat"], list) else [p["cat"]]

def body(p):
    # An unheaded section continues the one before it, so its paragraphs sit together.
    groups = []
    for s in p["sections"]:
        t = s[1] if len(s) > 2 else e(s[1])
        t = t if t.startswith(("<div", "<figure")) else f"<p>{t}</p>"
        if s[0] or not groups or t.startswith("<figure"): groups.append([s[0], [t]])
        else: groups[-1][1].append(t)
    out = "".join(
        "  <section>\n" + (f"    <h2>{e(h)}</h2>\n" if h else "") + "".join(f"    {t}\n" for t in ts) + "  </section>\n"
        for h, ts in groups)
    if p.get("gallery"):
        def item(g):
            img = f'<img src="../assets/img/{g[0]}" alt="{e(g[1])}" loading="lazy">'
            if p.get("gallery_justified"):
                # Rows share one height: each image grows in proportion to its width/height ratio.
                import subprocess
                out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(ROOT_IMG / g[0])], capture_output=True, text=True).stdout.split()
                w, h = int(out[out.index("pixelWidth:") + 1]), int(out[out.index("pixelHeight:") + 1])
                return f'      <div class="j" style="--ar: {w / h:.4f}">{img}</div>'
            if len(g) > 3: img = f'<a href="{e(g[3])}">{img}</a>'
            return f"      <figure>{img}<figcaption>{e(g[2])}</figcaption></figure>" if len(g) > 2 else "      " + img
        imgs = "\n".join(item(g) for g in p["gallery"])
        cls = "gallery cols-3" if p.get("gallery_cols") == 3 else "gallery"
        if p.get("gallery_masonry"): cls += " masonry"
        if p.get("gallery_justified"): cls = "gallery justified"
        out += f"""  <section>
    <h2>{e(p.get("gallery_title", "Photos"))}</h2>
    <div class="{cls}"{' id="episode-art"' if p.get("live_episodes") else ""}{f' style="--tile: {p["gallery_ratio"]}"' if p.get("gallery_ratio") else ""}>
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
                       css="../assets/style.css?v=10") + f"""<main class="project">
  <a class="back" href="../">← Portfolio</a>
  <header>
    <h1>{e(p['title'])}</h1>
    <p class="lede">{e(p['short'])}</p>
    <span class="cats">{' · '.join(f'<a class="cat" href="../{cslug(c)}/">{e(c)}</a>' for c in cats(p))}</span>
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
    const slots = (() => {
      const start = Date.UTC(2026, 4, 15), now = Date.now(); let n = 0;
      for (let y = 2026, m = 4; Date.UTC(y, m, 1) <= now; m === 11 ? (y++, m = 0) : m++) {
        const fr = []; for (let d = 1; d <= 21; d++) if (new Date(Date.UTC(y, m, d)).getUTCDay() === 5) fr.push(d);
        for (const d of [fr[0], fr[2]]) { const air = Date.UTC(y, m, d + 1, 4, 30); if (Date.UTC(y, m, d) >= start && air <= now) n++; }
      }
      return n;
    })();
    if (count) count.textContent = `${eps.length}/${Math.max(slots, eps.length)}`;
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
