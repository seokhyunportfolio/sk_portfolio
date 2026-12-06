"""Page content, copied from the Wix Studio site (and the Figma file for NOAT / Threshold).

Body spec lines (canvas px, 1262 wide; on Figma pages: Figma px of the 1728 frame):
  S top,height bg [lc=lineColour]        new section (Figma pages: S height bg)
  T x,y,w,h style colour [align] :: text  text  (\n = new line, [label](url) = link)
  I x,y,w,h W:file [contain] [fx=..]      image (W: = Wix media file)
  V x,y,w,h V:file [W:poster] [fx=..]     muted looping video
  L x,y,w,h [colour]                      line
  P x,y,w,h assets/file                   grey placeholder until assets/<file> exists
  A x,y,w,h url :: label                  pill button
  CAR x,y,w,h gap= cells= ch= names=      image carousel (Previous / Next)
  TCAR x,y,w,h :: title::text || ...      text carousel
fx: grow (zooms out while scrolling in), col (shrinks while scrolling past), fade (default)
"""

ORDER = ['noat', 'threshold-network', 'imone-korean-bbq', 'rok-army-summer', 'samsung-gamer-training',
         'rood-collective', 'itv-competition', 'g12-studios', 'posters']

LOREM = 'Lorem ipsum'
VI4 = 'Visual Identity\nUX & UI Design\nArt Direction\nIllustration'
NOAT5 = 'Visual Identity\nVerbal Identity\nProduct Design\nPhotography\nArt Direction'

def std(what, timeline, company=LOREM):
    return [[('Role', LOREM), ('Industry', LOREM), ('What I did', what)],
            [('Company', company), ('Timeline', timeline), ('Design', 'Seokhyun Yoon')]]

PAGES = {}

PAGES['noat'] = dict(
    name='NOAT', figma=True, page_bg='#f7f7f7',
    hero={'bg': '#8a8a8a', 'img': 'W:312506_1c3a83faf7144037bea51acb51493b49~mv2.jpg'},
    details=[[('Role', 'In-house Graphic Designer'), ('Industry', 'Consumer Goods'), ('What I did', NOAT5)],
             [('Company', 'NOAT'), ('Timeline', 'Q4 2025 - Q4 2026'), ('Design', 'Evian Varu (Lead)\nSeokhyun Yoon')]],
    title=('NOAT', 'Nicotine without the noise.'),
    intro="Most nicotine pouches come in round, brightly coloured cans. NOAT doesn't.\nBorn in Sweden, NOAT introduced a more understated alternative: twenty pouches in a slim, white paper case, designed to blend into everyday life like a personal accessory rather than a conventional nicotine product.\n\nIts minimalist identity established a distinctive premium position in Sweden, but created a challenge in other markets, where consumers needed more clarity around flavour, heritage and product experience.\n\nWorking alongside Lead Designer Evian, I supported NOAT's brand development across the US, UK and Sweden, creating marketing assets, developing POS and OOH materials, managing direct communication with production suppliers, and supporting promotional and social media campaigns.\n\nWorking closely with regional sales teams, I translated local customer insights into market-specific graphics and messaging, adapting the brand's communication without compromising its identity. All while navigating some of the strictest advertising regulations in the category.",
    tagline='Blend in to stand out.',
    next=('threshold-network', 'Threshold Network', VI4),
    body=r'''
S 2627 #f7f7f7
P 32,80,840,666 noat/01-hand-pack.jpg
V 1072,80,624,1050 assets/noat/02-pack.mp4 assets/noat/02-pack-poster.jpg rate=1.15
P 32,1290,838,1257 noat/03-billboard.jpg
P 1021,1290,675,800 noat/04-social-post.jpg
S 1260 #f7f7f7
P 370.8,80,986.3,1100 noat/05-laptop.jpg
S 1385 #f7f7f7
T 32,80,168,23 fl #2f2f2f :: Photography
T 250,80,840,92 fb #2f2f2f :: I contributed to the creative direction and on-set photography, shaping compositions and atmosphere around the principle of Blend in to stand out. Rather than placing the pouch centre stage, the imagery positioned it subtly within everyday environments, featuring real people in authentic settings. All photography adhered to advertising compliance, avoiding any depiction of people using the pouch orally.
CAR 32,222,1664,1083 gap=42 ch=1000 cells=750,750,750,900,750,750,1416 names=noat/photo-1.jpg,noat/photo-2.jpg,noat/photo-3.jpg,noat/photo-4.jpg,noat/photo-5.jpg,noat/photo-6.jpg,noat/photo-7.jpg
S 1355 #f7f7f7
T 32,80,168,23 fl #2f2f2f :: Verbal Identity
T 250,80,805,115 fb #2f2f2f :: NOAT is quiet, transparent, clear and neutral. It doesn't push; it presents. Strict nicotine advertising regulations meant all messaging had to target adults and avoid health claims. Working with the marketing team, I tailored messaging to each market: product benefits in Sweden, and flavour, heritage and experience in the US and UK, where the format was less familiar. I also adapted graphic placements to reach the right audience, recognising that buyers and end users weren't always the same.
TCAR 252.5,634,330,320 :: Market: US::Flavour and nicotine strength appealed to existing pouch users, smokers and non-users alike. Messaging highlighted these USPs alongside Swedish heritage, using accessible, experience-led language rather than technical terms. || Market: UK::Flavour and strength remained key, supported by messaging around NOAT's brand ethos and environmental values. Fast delivery was also highlighted to support online-only sales. || Market: Sweden::Messaging focused on product USPs, including microplastics, oral experience and longevity. Strict advertising rules required factual, product-led communication rather than promotional prompts such as Try this.
P 624.5,275,851,1000 noat/verbal-identity.jpg
S 1112 #f7f7f7
P 101,80,1526,952 noat/truck.jpg
S 3704 #f7f7f7
P 0,80,1728,1152 noat/uk-wide.jpg
T 32,1352,386,23 fl #2f2f2f :: In the UK, sales are exclusively online.
T 32,1387,386,92 fb #2f2f2f :: With no physical retail presence, sales were driven through e-commerce, Meta ads and e-retail platforms. I created tailored visual assets to support each channel.
P 522,1352,1174,1000 noat/orders-before-9pm.jpg
P 32,2472,1664,1152 noat/kino.jpg
S 3692 #f7f7f7
T 32,80,120,23 fl #2f2f2f :: Out of Home
T 202,80,630,69 fb #2f2f2f :: The refreshed identity met the public through a series of OOH posters: a white pack, a single pouch and a light grey field, with just enough words to tell people what they were looking at.
P 32,199,1664,1152 noat/ooh-1.jpg
P 110,1471,738,1121 noat/ooh-2.jpg
P 880,1471,738,1121 noat/ooh-3.jpg
P 264,2712,1200,900 noat/ooh-4.jpg
S 3944 #f7f7f7
T 341,80,170,23 fl #2f2f2f :: Vending Machine
T 561,80,630,69 fb #2f2f2f :: The refreshed identity met the public through a series of OOH posters: a white pack, a single pouch and a light grey field, with just enough words to tell people what they were looking at.
P 341,199,1046,1152 noat/vending-1.jpg
P 32,1471,654,664 noat/vending-2.jpg
P 941,1471,755,1121 noat/vending-3.jpg
P 341,2712,1046,1152 noat/vending-4.jpg
S 3290 #f7f7f7
T 32,80,120,23 fl #2f2f2f :: Point of Sale
T 202,80,586,69 fb #2f2f2f :: In store, POS displays put the pack and pouch at eye level and explain the format in a few clear words, helping first-time buyers understand NOAT before they pick it up.
P 32,199,1664,1000 noat/pos-1.jpg
P 154,1319,694,800 noat/pos-2.jpg
P 880,1319,694,800 noat/pos-3.jpg
P 32,2239,802,716 noat/pos-4.jpg
P 894,2239,802,971 noat/pos-5.jpg
''')

PAGES['threshold-network'] = dict(
    name='Threshold Network', figma=True, page_bg='#f7f7f7',
    hero={'bg': '#8a8a8a', 'ph': 'threshold/hero.jpg'},
    details=[[('Role', 'Lead Designer'), ('Industry', 'Fintech,\nDecentralised Finance (DeFi)'), ('What I did', VI4)],
             [('Agency', 'OFF+BRAND'), ('Timeline', 'Q4 2025'), ('Design', 'Seokhyun Yoon (Lead)\nCassandre Levrard\nDavide P'),
              ('3D', 'Jason Kerley\nBartek Radziejewski'), ('Development', 'Youness')]],
    title=('Threshold Network', 'Most vaults have one key.\nThreshold has many.'),
    intro="Threshold Network is a decentralised protocol that brings Bitcoin onto other blockchains through tBTC, allowing users to lend, borrow and earn without selling their Bitcoin. Its security relies on multiple independent operators sharing control, with a threshold of agreement required to unlock the vault.\n\nDespite being built for institutional-level security, its website told a different story. Grainy textures, angled illustrations and neon icons made it feel more like a crypto community board than a trusted financial platform. Its strongest asset, security, was also getting lost in a visually dense and noisy interface.\n\nCollaborating with OFF+BRAND, I led the design direction alongside a team of designers, redesigning Threshold's website to balance financial credibility with its crypto-native identity. I refined the illustrations into precise line work and built the visual system around the circle, symbolising independent operators working together to secure Bitcoin. The result was a calmer, more confident digital experience built on clarity and structure.",
    tagline='makes Bitcoin usable in every market that matters.',
    next=('imone-korean-bbq', 'Imone Korean BBQ', 'Brand Identity'),
    body=r'''
S 1007 #f7f7f7
T 176,80,608,23 fl #2f2f2f :: The previous user interface design for Threshold Network
P 176,127,1376,800 threshold/01-previous-ui.jpg
S 1071 #f7f7f7
T 32,80,386,23 fl #2f2f2f :: Illustration Evolution
T 32,115,386,115 fb #2f2f2f :: We moved away from the grainy, 45-degree illustration style towards fine lines and controlled geometry. Precise forms signal accuracy and trust, essentials for institutional adoption, while keeping the brand's technical DNA.
P 468,80,1228,911 threshold/02-illustration.jpg
S 3280 #f7f7f7
P 32,160,825,800 threshold/03-coins.jpg
P 1057,160,639,585 threshold/04-coin-motion.jpg
T 1057,787,639,23 fl #2f2f2f :: Coins in Motion
T 1057,822,610,92 fb #2f2f2f :: At the heart of the site, coins flip from Bitcoin orange to tBTC black, turning the product's promise into a single moment. I created the 2D vector artwork for both coins and art-directed their motion, which 3D artists Jason Kerley and Bartek Radziejewski brought to life.
P 32,1080,1664,1000 threshold/05-mobile.jpg
P 32,2200,1664,1000 threshold/06-studio.jpg
S 1385 #f7f7f7
T 32,80,194,23 fl #2f2f2f :: One System, Every Page
T 276,80,630,92 fb #2f2f2f :: Beyond the homepage, we carried the system across the wider site, from the Vision and Developer pages to a dedicated space for institutions. Each page speaks to a different audience, but shares the same circles, line work and quiet confidence, so Threshold feels like one brand wherever you land.
CAR 0,222,1728,1083 gap=0 ch=1000 cells=1728,1728,1728,1728 names=threshold/07-page-1.jpg,threshold/07-page-2.jpg,threshold/07-page-3.jpg,threshold/07-page-4.jpg
S 2027 #f7f7f7
T 32,80,386,23 fl #2f2f2f :: BTC Transformation
T 32,115,386,115 fb #2f2f2f :: To show Bitcoin becoming something more useful, we borrowed from a bitmap aesthetic. Pixel-built marks and a circuit-like diagram in monospaced type trace how tBTC flows into lending, derivatives, stablecoins and payments.
P 639,80,1057,900 threshold/08-btc.jpg
P 32,1030,1664,917 threshold/09-diagram.jpg
S 1691 #f7f7f7
T 32,80,157,23 fl #2f2f2f :: Proof in Numbers
T 239,80,511,69 fb #2f2f2f :: Rather than explaining security in paragraphs, we let the figures speak. Large, clean numerals and a single highlighted card put the network's track record front and centre.
P 32,191,1664,470 threshold/10-numbers.jpg
P 32,711,1174,900 threshold/11-hierarchy.jpg
T 1310,711,386,23 fl #2f2f2f :: Clear Hierarchy
T 1310,746,386,207 fb #2f2f2f :: A white opening, alternating light and dark sections and a single purple accent replace the all-over dark gradient. Repeated icon grids became a timeline, an accordion and diagrams, so complex information unfolds step by step.  A new Institutional entry point in the navigation speaks directly to the audience the brand needed to win.
''')

PAGES['imone-korean-bbq'] = dict(
    name='Imone Korean BBQ', dark=True, page_bg='#000',
    hero={'bg': '#242424'},
    details=[[('Role', 'Freelance Brand Designer'), ('Industry', 'F&B'), ('What I did', 'Full Brand Identity\nVideo Editing\nLogo Design\nMenu Design')],
             [('Company', LOREM), ('Timeline', 'Q1 2024'), ('Design', 'Seokhyun Yoon')]],
    title=('Imone Korean BBQ', 'Family heritage.\nModern Korean dining.'),
    intro='This brand identity project for "Imone BBQ", a new korean restaurant opening in New Malden in Auguat 2024, Involved collaborating with the client on visual direction, editorial design, and merchandise, crafting a cohesive and compelling identity. Imone BBQ blends authentic Korean flavours with modern innovation, emphasising communal dining and life\'s simple pleasures.\n\nThe identity merges traditional Korean symbolism with contemporary minimal design, creating a visuallly rich and modern brand that resonates with the essence of communal dining and culinary tradition',
    tagline='Blend in to stand out.',
    next=('rok-army-summer', 'ROK Army & Summer', 'Illustration'),
    body=r'''
S 1235,1024 #000 lc=#bf1721
L 379,1235,1,1024
L 892,1235,1,1024
I 379,1686,513,573 W:312506_02ca66decd37448e84a7621c2a2d2787~mv2.jpg fx=col
S 2259,730 #000
V 20,2309,1222,630 V:312506_4b582ea88121458a890f03be33f613f7 W:312506_4b582ea88121458a890f03be33f613f7f000.jpg fx=grow
L 0,2259,1262,1 #bf1721
S 2989,507 #000
I 74,3024,1124,444 W:312506_063c50b463a64695a439c05583b819db~mv2.png contain
T 861,3399,112,21 lbl15n #bf1721 center :: Final Logos
S 3496,1473 #000
T 452,3545,359,21 lbl15 #bf1721 center :: LOGO
T 393,3582,475,79 cap16 #bf1721 center :: The name "이모네 (IMONE)" means "Aunt's House" in Korean.\nThe logo design blends traditional warmth with modern dining preferences striking a balance between tradition and modern simplicity.
I 478,3841,306,277 W:312506_31bf292df06a451cb221d251fd065bb9~mv2.png contain
T 452,4243,359,21 lbl15 #bf1721 center :: GRAPHIC MOTIVE
T 391,4281,481,77 cap16 #bf1721 center :: The stamp above the logo is a key element of the brand's Korean identity, designed for expansion and commercial use. It features a pictorial representation of a traditional Korean roof and a rice bowl.
I 222,4511,348,353 W:312506_f38f61acdc8c40879f4b4f214c8770f5~mv2.jpeg
I 687,4512,353,353 W:312506_56eb9674a5d341879078820b75480ed1~mv2.jpg
L 0,4968,1262,1 #bf1721
S 4969,524 #000
I 20,4995,599,499 W:312506_6cce4b8b8b134df6a63a814356ad8237~mv2.jpg
I 643,4995,599,499 W:312506_749a4146fc1c40aa934166307459dcef~mv2.jpg
S 5493,755 #000
I 20,5513,1222,735 W:312506_c68679aa64e84bc3a69dac8ab993f552~mv2.jpg fx=grow
S 6248,818 #000
I 20,6268,599,798 W:312506_a76e0caa333349e685ee1f30c367abeb~mv2.jpg
I 643,6268,599,798 W:312506_90ed5de4c7484ea693a647741d49d6de~mv2.jpg
S 7066,2012 #000
I 20,7086,599,636 W:312506_e93c8517a8af460db4a3262e0ec0bdf1~mv2.jpg
I 643,7086,599,636 W:312506_ae759829bf414e43885ec63b656f2adc~mv2.jpg
I 20,7747,599,636 W:312506_ce5f97fb9c7846c5a7e965126b251616~mv2.jpg
I 643,7747,599,636 W:312506_686861944a544395af98c05dbfadc121~mv2.jpg
I 20,8403,1222,658 W:312506_34cf27e469d547379561782b050e6cb5~mv2.jpg fx=grow
S 9078,2251 #000
I 364,9153,533,440 W:312506_0e2f21555d04441faa74222b13838963~mv2.jpg
I 153,9677,337,371 W:312506_8e7e0fabec8449ae9ffef8ce280d1408~mv2.png contain
I 472,9677,337,371 W:312506_b9f37badfd514e9ea391f525d61d8d77~mv2.png contain
I 791,9677,337,371 W:312506_7d4081d62c1f4fe993cd6531ac62a4d5~mv2.png contain
I 297,10136,687,458 W:312506_0c93ba61d22b41d290395289110aa20d~mv2.jpg
I 94,10613,646,430 W:312506_0e01bbed51b040b09d8b85bd7823025d~mv2.png contain
I 522,10613,646,430 W:312506_6393a37822124c598b77dcbb22d40a64~mv2.png contain
I 94,10871,646,430 W:312506_6393a37822124c598b77dcbb22d40a64~mv2.png contain
I 522,10871,646,430 W:312506_0e01bbed51b040b09d8b85bd7823025d~mv2.png contain
L 0,11328,1262,1 #2b8a5c
''')

PAGES['samsung-gamer-training'] = dict(
    name='Samsung Gamer Training', dark=True, page_bg='#000',
    hero={'bg': '#000', 'vid': 'V:312506_f36e869faab04256860c6b0f5b8533e4', 'poster': 'W:312506_f36e869faab04256860c6b0f5b8533e4f000.jpg', 'box': (335, 103, 592, 592)},
    details=std('Identity\n2D Motion', '2023'),
    title=('Samsung Gamer Training', 'Lorem ipsum dolor sit amet.'),
    intro="Samsung Gamer Training (SGT) is a brand identity project developed as part of a university live brief, creating a unique visual identity for an event showcasing Samsung’s cutting-edge gaming hardware. Positioned as a sub-brand, SGT aligns with Samsung’s sleek aesthetic while appealing specifically to Gen Z gamers and the competitive gaming community.",
    tagline='Lorem ipsum dolor sit amet.',
    next=('rood-collective', 'Rood Collective', '2D Motion\nEditorial\nEvent Managing'),
    body=r'''
S 1108,726 #2f2f2f
I 50,1159,1160,625 W:312506_921954f80b114b0294999cb7ff055589~mv2.jpg fx=grow
S 1834,454 #2f2f2f
V 347,1885,566,352 V:312506_f36e869faab04256860c6b0f5b8533e4 W:312506_f36e869faab04256860c6b0f5b8533e4f002.jpg
S 2288,293 #2f2f2f
T 584,2313,93,21 lbl15 #c81bff center :: LOGO
T 354,2350,553,205 cap16 #c81bff center :: SGT’s logo and visual identity break away from Samsung’s traditional corporate feel, embracing a bold, tech-forward personality that resonates with gamers. The design draws inspiration from sci-fi interfaces, futuristic gaming HUDs, and Samsung’s cutting-edge gaming hardware.\n \nThe animated logo amplifies this concept further—fragmented circuit-like elements emerge, grow, and fuse together to reveal the final logotype, mirroring the gamer’s progress & journey to mastery.
S 2580,698 #000
I 119,2696,263,472 W:312506_6e2b374aa4c248c8a4f751421cdd491c~mv2.jpg
V 455,2754,352,352 V:312506_1b37f896fac34d128bb30d2de6503fb3/360p/mp4/file.mp4 W:312506_1b37f896fac34d128bb30d2de6503fb3f000.jpg
I 880,2690,263,472 W:312506_a8cdb11758304ea898799debec658ed6~mv2.jpg
S 3279,900 #000
I 23,3295,599,868 W:312506_93c7b229e8ca486bb7f87a2db6615eac~mv2.jpg
I 641,3295,597,868 W:312506_9aabbf5785354a739e1eb497cced78e1~mv2.jpg
S 4178,698 #000
I 19,4178,1220,611 W:312506_c6d5f9be99d64a77b0f1dce6ee68a9bd~mv2.jpg fx=grow
S 4877,494 #000
L 0,4877,1262,1 #c81bff
I 50,4905,213,209 W:312506_39a62715832c4b4b95f0352ff8e534a8~mv2.png contain
I 278,4905,219,216 W:312506_22b89b65a4f94d0b85ab16a8659a2ae0~mv2.png contain
I 518,4905,219,216 W:312506_d080b76d17c94dd38ffddea904a4b820~mv2.png contain
I 749,4905,222,217 W:312506_924cb725759e414ea7fc03fd91f0d9d3~mv2.png contain
I 987,4905,222,217 W:312506_e2c53932ea004590bb0f04099b6ba7db~mv2.png contain
T 77,5137,159,21 lbl15n #c81bff center :: Level 1
T 308,5137,159,21 lbl15n #c81bff center :: Level 2
T 548,5137,159,21 lbl15n #c81bff center :: Level 3
T 780,5137,159,21 lbl15n #c81bff center :: Level 4
T 1019,5137,159,21 lbl15n #c81bff center :: Level 5
S 5371,143 #000
L 0,5371,1262,1 #c81bff
T 448,5398,359,21 lbl15 #c81bff center :: Level Up!
T 409,5434,444,51 cap16 #c81bff center :: Level up system is a distinctive part of the brand and each symbol of level encourage gamer's challenge.
S 5514,436 #000
V 448,5560,366,343 V:312506_5002ef01460147aaabb9c48719c40692/480p/mp4/file.mp4 W:312506_5002ef01460147aaabb9c48719c40692f000.jpg
S 5950,774 #000
I 374,5970,514,734 W:312506_7f6f7012c0014f38a36d1a1a76bce383~mv2.jpg
S 6723,1111 #000
I 20,6745,269,331 W:312506_f172e23e9b834d27b3ef9a4741825d89~mv2.png contain
I 258,6745,269,331 W:312506_6c8eeb62e56b4566bc4983e2847cec71~mv2.png contain
I 496,6745,269,331 W:312506_9fb6f688a8b64a7b8f0964433a2c5c94~mv2.png contain
I 735,6745,269,331 W:312506_8a2d4289d4424feb87a4303d15a1b100~mv2.png contain
I 973,6745,269,331 W:312506_d05ad97fcbfa42ae91665c2cd50ca214~mv2.png contain
I 20,7128,1222,693 W:312506_5202dc1bca3c49f8b5e6ba37e4d4526f~mv2.jpg fx=grow
S 7835,619 #000
I 403,7865,455,539 W:312506_1a650985e70e4f659bd379d7b3821055~mv2.jpg
S 8454,2139 #000
I 20,8454,1222,682 W:312506_2b38e063242444a4bfc53c5241deffe0~mv2.jpg fx=grow
I 58,9180,335,642 W:312506_d804e233cc5e4284aaf8191040b74478~mv2.png contain
I 335,9291,270,405 W:312506_42028e9c235a4bcb89f6342d325a0c59~mv2.jpg
I 628,9291,270,405 W:312506_529869e842d7456299412ba0fea38377~mv2.jpg
I 916,9291,270,405 W:312506_5a7a2df8cf674d3db1edb72eac30b12f~mv2.jpg
I 20,9852,480,691 W:312506_f55c94c0075b4880a67c781d3c701a21~mv2.jpg
I 518,9852,723,513 W:312506_f1cf6e5c993843738fc73b30bf326fcc~mv2.jpg
I 873,10306,356,238 W:312506_cdeec344c80f4dbe8d5b72b904080fec~mv2.png contain
''')

PAGES['rood-collective'] = dict(
    name='Rood Collective', page_bg='#000',
    hero={'bg': '#000'},
    details=std('2D Motion\nEditorial\nEvent Managing', '2022 - 2024'),
    title=('Rood Collective', 'Lorem ipsum dolor sit amet.'),
    intro="Rood Collective is a multimedia production team that exhibits and supports diverse creative media. Composed of young emerging creatives, it creates dynamic spaces for collaboration, support, and promotion. From pre-production to distribution, it provides comprehensive assistance and a safe community for artists.\n\nThe project's design features rough and experimental visual elements, reflecting the Collective's connection to the old spirit of creation, beyond commercial and digital influences.",
    tagline='Lorem ipsum dolor sit amet.',
    next=('itv-competition', 'ITV Competition', 'Animation'),
    body=r'''
S 1176,1044 #000 lc=#9257a7
L 379,1176,1,1044
L 892,1176,1,1044
I 379,1647,513,573 W:312506_135993e78abb420585fbceda0076e8b9~mv2.jpg fx=col
S 2220,1345 #000
L 0,2220,1262,1 #9257a7
I 50,2270,1161,627 W:312506_bf620d88a61745068988742b67835a88~mv2.jpg fx=grow
T 802,2875,377,19 cap12 #fff right :: #ROOD TAKEOVER. FARNHAM. 31 . 3. 2023
V 50,2909,575,643 V:312506_8593f381d24c43508998b67f0e296694 W:312506_8593f381d24c43508998b67f0e296694f000.jpg
V 637,2909,575,643 V:312506_3ff15aab43804b1c939ca1e53207da94 W:312506_3ff15aab43804b1c939ca1e53207da94f000.jpg
T 76,3505,509,38 cap12 #fff left :: #SCYTHE MUSIC VIDEO PRODUCTION. 25 . 1. 2024\nRAP BY TAE SASIN
T 669,3505,509,38 cap12 #fff right :: #ROOD X DALSTON DEN. DALSTON. 19 . 10. 2023\nLIVE PERFORMANCE BY SEN KWOK
S 3565,1930 #000
I 50,3565,1161,569 W:312506_92a2f399cc2f43328aed5237f3bbaa70~mv2.jpg fx=grow
V 211,4146,408,645 V:312506_79efa43b581f46c3a58e4b68adc86838 W:312506_79efa43b581f46c3a58e4b68adc86838f000.jpg
V 645,4146,409,645 V:312506_f5c63c3e23b24ef0ac3dd8b1e86901a4 W:312506_f5c63c3e23b24ef0ac3dd8b1e86901a4f000.jpg
T 545,4797,509,38 cap12 #fff right :: #ROOD TAKEOVER. ALDERSHOT. 03 . 3. 2023\nCITY WALL POSTER
I 50,4840,575,640 W:312506_b8574aa74a0e4410bba440418be190ed~mv2.jpg
I 637,4840,575,640 W:312506_674571e244a845279cd3c97cb7e782cb~mv2.jpg
S 5495,648 #000
V 215,5571,391,482 V:312506_3bb601a6b2714e8287b89b420a6e8736 W:312506_3bb601a6b2714e8287b89b420a6e8736f000.jpg
V 659,5571,391,482 V:312506_23cbaae1c36f46f3b696e974b53dc83a W:312506_23cbaae1c36f46f3b696e974b53dc83af000.jpg
S 6143,1224 #000
I 103,6195,431,472 W:312506_ad90c7482eb34734b20f8df0fd02a2fc~mv2.jpg
I 408,6143,803,558 W:312506_7dae5790449f435d84ea31335b272f73~mv2.png contain
I 245,6718,788,509 W:312506_c630560c59c24330a2698d3391bd3a6d~mv2.jpg
S 7367,618 #000
I 426,7386,409,581 W:312506_fdf9c22e8139454c936cca20b8a21ecf~mv2.jpg
S 7986,549 #000
I 266,8010,730,508 W:312506_bb057ed93b744b3da122c1f543659096~mv2.png contain
S 8534,1432 #000
I 266,8534,730,508 W:312506_4dd44713c4fa4a3298849b66b1202db6~mv2.png contain
I 260,9013,730,508 W:312506_8c53e342012c41ef8b57a6989de28e5d~mv2.png contain
I 62,9578,425,273 W:312506_5cdcff58b13f4c7fa9baeb3982c12f6f~mv2.png contain
I 419,9578,425,273 W:312506_6680f0000af7469ca1dd2041e3868a6c~mv2.png contain
I 776,9578,425,273 W:312506_874ac2efafc54ba181d4805bf896f25c~mv2.png contain
L 0,9965,1262,1 #2b8a5c
''')

PAGES['rok-army-summer'] = dict(
    name='ROK Army & Summer', page_bg='#1b3a10',
    hero={'bg': '#1b3a10'},
    details=std('Illustration', '2022'),
    title=('ROK Army & Summer', 'Lorem ipsum dolor sit amet.'),
    intro="The ROK Army & Summer Illustration Project was created for the Republic of Korea Army’s 2022 summer safety campaign and promotional materials. While maintaining military discipline, the ROK Army used warm colours and friendly character designs to soften its image for conscripted soldiers and the public.\n\nThis project featured bright, approachable vector soldier illustrations, each with a unique name and relatable expressions and gestures. These details enhanced engagement and helped convey a more positive and accessible military image.",
    tagline='Lorem ipsum dolor sit amet.',
    next=('samsung-gamer-training', 'Samsung Gamer Training', 'Identity\n2D Motion'),
    body=r'''
S 1176,1024 #1b3a10 lc=#3ba584
L 379,1176,1,1024
L 892,1176,1,1024
I 379,1627,513,573 W:312506_27c33e63bf264892bbffbac650a956b2~mv2.jpg fx=col
S 2200,774 #1b3a10
L 0,2200,1262,1 #3ba584
I 20,2251,1222,698 W:312506_41583dbaea5a408ca3b542c936c08766~mv2.jpg fx=grow
S 2974,760 #1b3a10
I 20,2974,1222,735 W:312506_452f42656b5a4083be38132eb2d551c0~mv2.jpg
S 3734,598 #1b3a10
I 20,3734,599,598 W:312506_6532234e5af144e2958d7c40fe90fb8b~mv2.jpg
I 643,3734,599,598 W:312506_6b28fb6e9fe94ed5adc853553f1e3a99~mv2.jpg
S 4333,550 #1b3a10
I 20,4358,1222,525 W:312506_c373c735fa7c4e9c85f4d8e0429ce7ae~mv2.png
S 4883,393 #1b3a10
I 20,4908,1222,367 W:312506_529a63a4389e40c6b47e0102abf98fcc~mv2.jpg
S 5276,349 #1b3a10
T 387,5323,488,24 army15 #3ba584 center :: Typography & Colour
T 390,5372,482,205 cap16 #3ba584 center :: The typography utilises the Strong Soldier font, officially designated by the Republic of Korea Army. All illustrations were designed based on the official colours of the Republic of Korea Army uniform, including dark olive green, forest green, chocolate, and charcoal.\n \nAdditionally, in response to the Army’s request, carefully selected high-chroma pastel tones were incorporated to effectively convey a bright, positive, and welcoming military image.
S 5625,2445 #1b3a10
I 20,5650,1222,598 W:312506_003108efaf8849ca9ebd8fc8b13986c2~mv2.jpg fx=grow
I 20,6273,1222,574 W:312506_8a4ba025319848d8b6623aa605942d50~mv2.jpg
I 20,6872,1222,574 W:312506_23c87ee2e2aa46afbfa9e3dbe5f11d75~mv2.jpg
I 20,7470,1222,574 W:312506_806304d39901492794c802fbd0c2b9f4~mv2.jpg
''')

PAGES['itv-competition'] = dict(
    name='ITV Competition', page_bg='#fff',
    hero={'bg': '#fff'},
    details=std('Animation', '2022'),
    title=('ITV Competition', 'Lorem ipsum dolor sit amet.'),
    intro="This project is live brief from ITV, created as simple break bumper inserted midway through each ITV morning program. The primary goal was to evoke feelings of hope, lightness, and joy, akin to winning the lottery, while simultaneously reflecting the visual identity elements of ITV's morning shows.\n\nTo convey hope for a better life and express joy and exhilaration through clear visual imagery, I designed the animation using bright, vibrant, hig - saturation colours and bold, impactful fonts, capturing the dynamic visual identity of ITV's morning broadcasts.",
    tagline='Lorem ipsum dolor sit amet.',
    next=('g12-studios', 'G12 Studios', 'Identity\nUI.UX'),
    body=r'''
S 1176,1044 #fff lc=#009fe3
L 379,1176,1,1044
L 892,1176,1,1044
V 380,1647,512,573 V:312506_cf3102381e7c4eee9fb3c6ccedd186c5 W:312506_cf3102381e7c4eee9fb3c6ccedd186c5f000.jpg fx=col
S 2220,2777 #fff
L 0,2220,1262,1 #009fe3
V 20,2271,1222,600 V:312506_d7f0950483474cf6ad777f95084e4eef W:312506_d7f0950483474cf6ad777f95084e4eeff000.jpg fx=grow
I 20,2895,599,672 W:312506_cd9e82bec4ef40dcbfb4f2810ea77b38~mv2.jpg
V 643,2895,599,672 V:312506_d626ac22b6a44023a9617aed03b23251 W:312506_d626ac22b6a44023a9617aed03b23251f000.jpg
I 20,3592,1222,773 W:312506_9f8f66e516ef4e0bb59b21a9c69ccf67~mv2.jpg fx=grow
I 20,4389,1222,608 W:312506_7ed5fece1f3a42d0b7f5bc6fbcddbeae~mv2.jpg
S 4997,714 #fff
I 168,5111,227,151 W:312506_86e732c8f84b453e9039c04fb830d27b~mv2.png
I 402,5111,227,151 W:312506_1f36520d763544ea8270d99aa3c414ef~mv2.png
I 635,5111,227,151 W:312506_b9a3fff0583644e39e589e7650e77aae~mv2.png
I 868,5111,227,151 W:312506_4c08273da9d1449ab3262f5ca022a529~mv2.png
T 166,5267,231,21 lbl15n #009fe3 center :: 01 / 00:00:00 - 00:00:15
T 399,5267,231,21 lbl15n #009fe3 center :: 02 / 00:00:15 - 00:01:10
T 633,5267,231,21 lbl15n #009fe3 center :: 03 / 00:01:10 - 00:01:20
T 864,5267,231,21 lbl15n #009fe3 center :: 04 / 00:01:20 - 00:02:00
I 515,5306,227,151 W:312506_b6e8322032df402788c025edc9f4d782~mv2.png
T 513,5462,231,21 lbl15n #009fe3 center :: 05 / 00:02:00 - 00:03:30
I 169,5501,227,151 W:312506_86e732c8f84b453e9039c04fb830d27b~mv2.png
I 402,5501,227,151 W:312506_1f36520d763544ea8270d99aa3c414ef~mv2.png
I 636,5501,227,151 W:312506_b9a3fff0583644e39e589e7650e77aae~mv2.png
I 869,5501,227,151 W:312506_4c08273da9d1449ab3262f5ca022a529~mv2.png
T 166,5657,231,21 lbl15n #009fe3 center :: 06 / 00:03:30 - 00:05:00
T 400,5657,231,21 lbl15n #009fe3 center :: 07 / 00:05:00 - 00:07:00
T 633,5657,231,21 lbl15n #009fe3 center :: 08 / 00:07:00 - 00:10:10
T 865,5657,231,21 lbl15n #009fe3 center :: 09 / 00:10:10 - 00:13:00
S 5711,215 #fff
T 452,5744,359,21 lbl15 #009fe3 center :: STORY BOARD
T 333,5785,595,77 cap16 #009fe3 center :: Based on the client's audio file, I depicted a lottery winner's journey from doubt to certainty using a car trip metaphor. As the car navigates hills, the rising emotions are mirrored. At the voice's peak, dramatic colour changes and uplifting animations capture the joy.
S 5925,1371 #fff
I 20,5976,1222,623 W:312506_3041a113deef478d998fbd860713d6ad~mv2.png
I 20,6624,1222,648 W:312506_17dcd73021834efdaa2a4765f84dff9d~mv2.png
''')

PAGES['g12-studios'] = dict(
    name='G12 Studios', dark=True, page_bg='#2f2f2f',
    hero={'bg': '#000'},
    details=std('Identity\nUI.UX', '2025'),
    title=('G12 Studios', 'Lorem ipsum dolor sit amet.'),
    intro="G12 is a London-based production company representing emerging artists from across the globe. With a culturally rich and innovative approach, they create powerful visual storytelling and budget-friendly concepts for rising musicians and growing brands.\n\nI designed a website that captures G12’s bold visual identity and narrative-driven ethos. Focusing on clean UI, strong typography, and subtle scroll interactions, the site highlights their creative vision while offering an intuitive user experience. This project ensured G12’s mission is clearly communicated through an engaging digital presence.",
    tagline='Lorem ipsum dolor sit amet.',
    next=('posters', 'Posters', 'Posters'),
    body=r'''
S 1176,698 #2f2f2f
I 237,1202,398,648 W:312506_cf02198717124794a8491f716b5cbc0a~mv2.gif
I 639,1202,398,648 W:312506_346018a6f8304332a51b3e50d3d1e38c~mv2.gif
S 1874,712 #2f2f2f
I 51,1931,1160,501 W:312506_e2200a610b5b4c32a9a8f16599feb0a9~mv2.gif
A 533,2457,195,51 https://www.g12studios.com :: View website
''')

PAGES['posters'] = dict(
    name='Posters', page_bg='#f0f0f0',
    hero={'bg': '#f0f0f0'},
    details=std('Posters', '2024'),
    title=('Posters', 'Lorem ipsum dolor sit amet.'),
    intro="The poster projects were carried out as part of freelance work and requests from film students, encompassing various genres, including independent films and event posters. These projects required distilling the expansive narratives of films into a single, concise visual language that would intrigue viewers while providing enough context to spark curiosity about the story. To achieve this, I utilized a mix of digital and physical mediums, carefully crafting designs that effectively conveyed the essence of each project.",
    tagline='Lorem ipsum dolor sit amet.',
    next=('noat', 'NOAT', NOAT5),
    body=r'''
S 1142,1024 #f0f0f0 lc=#2b8a5c
L 379,1142,1,1024
L 892,1142,1,1024
I 379,1593,513,573 W:312506_3d17ea7b9df7403c897bf6b7fae3a6e8~mv2.jpg fx=col
S 2166,798 #f0f0f0
L 0,2166,1262,1 #2b8a5c
I 129,2291,445,630 W:312506_f18bab13a4af472e9cc343b5f6b59aef~mv2.jpg
I 688,2297,441,624 W:312506_ed5a37b47c8043ff88dcf509379018ca~mv2.jpg
S 2964,698 #f0f0f0
I 129,3000,445,630 W:312506_37f1c0ab7d4948b6ae56dfb13569d9f1~mv2.jpg
I 688,3000,441,624 W:312506_ed7c36db9a83433694bc92925fde6a8f~mv2.jpg
S 3662,698 #f0f0f0
I 129,3698,445,630 W:312506_d4c25206a72948dd9b48b4c5ba725643~mv2.jpg
I 688,3698,441,624 W:312506_f45a13e6f8ff4d9681d40e76938ca407~mv2.jpg
S 4361,698 #f0f0f0
I 129,4396,445,630 W:312506_747617cdd14d460781ee53c8c7a250b2~mv2.jpg
I 688,4396,441,624 W:312506_3e261d59bcc64116af179fc35bed921c~mv2.jpg
S 5059,698 #f0f0f0
I 408,5100,445,630 W:312506_48320dff3ec6442f8975349df60306af~mv2.jpg
S 5757,598 #f0f0f0
I 50,5810,347,491 W:312506_82a8f158e7ec4cfeb02559ccbf66447a~mv2.jpg
I 466,5810,347,491 W:312506_04fb5f25286e4024a0a91294fb428279~mv2.jpg
I 865,5810,347,491 W:312506_899b8a61aee140f7946718ecde7b2a63~mv2.jpg
S 6355,698 #f0f0f0
I 408,6400,445,630 W:312506_358556f468f94b3dbf737067b5077163~mv2.jpg
S 7054,598 #f0f0f0
I 50,7100,347,491 W:312506_97ffef3843434c11a70c09e04ba811d9~mv2.jpg
I 466,7100,347,491 W:312506_68c48cd77cde4d208585e98f50610163~mv2.jpg
I 865,7100,347,491 W:312506_4da10f5af3bd4af8a45cb9e697978062~mv2.jpg
L 0,7651,1262,1 #2b8a5c
''')

# ---------- home list (Wix "Home" repeater, in priority order) ----------
HOME = [
    dict(slug='noat', type=NOAT5.replace('Visual Identity\nVerbal Identity', 'Visual & Verbal Identity'), year='Q4 2025 - Q4 2026', img='W:312506_1c3a83faf7144037bea51acb51493b49~mv2.jpg'),
    dict(slug='threshold-network', type=VI4, year='Q4 2025'),
    dict(slug='imone-korean-bbq', type='Full Brand Identity\nVideo Editing\nLogo Design\nMenu Design', year='Q1 2024', img='W:312506_02ca66decd37448e84a7621c2a2d2787~mv2.jpg'),
    dict(slug='rok-army-summer', type='Illustration', year='Q2 2022', img='W:312506_84b54bd9d8fc4ff6b158df92ba892328~mv2.jpg'),
    dict(slug='samsung-gamer-training', type='Visual Identity\n2D Motion', year='Q3 2023', vid='V:312506_01bbbba690214d3caf68476270c2d85d', img='W:312506_01bbbba690214d3caf68476270c2d85df000.jpg'),
    dict(slug='rood-collective', label='Rood', type='Editorial\n2D Motion\nEvent Managing', year='Q4 2023 - Q4 2024', img='W:312506_fdf9c22e8139454c936cca20b8a21ecf~mv2.jpg'),
    dict(slug='itv-competition', type='2D Motion', year='Q2 2022', vid='V:312506_d626ac22b6a44023a9617aed03b23251', img='W:312506_d626ac22b6a44023a9617aed03b23251f000.jpg'),
    dict(slug='g12-studios', label='G12 Studio', type='UI.UX / 2D Motion', year='Q3 2025', img='W:312506_621ff9d5b117402ab3e8e807a18bfc6d~mv2.gif'),
    dict(slug='posters', type='Posters', year='Q3 2022 - Q1 2024', img='W:312506_3d17ea7b9df7403c897bf6b7fae3a6e8~mv2.jpg'),
]

# ---------- Work page list ----------
WORK = [
    dict(slug='imone-korean-bbq', type='Identity / Editorial', year='2024', img='W:312506_686861944a544395af98c05dbfadc121~mv2.jpg'),
    dict(slug='rok-army-summer', type='Illustration', year='2022', img='W:312506_f4024fcb6c4d4cf6aa013f6ab512ce97~mv2.jpg'),
    dict(slug='samsung-gamer-training', type='Identity / 2D Motion', year='2023', img='W:312506_93c7b229e8ca486bb7f87a2db6615eac~mv2.jpg'),
    dict(slug='rood-collective', label='Rood', type='Editorial / 2D Motion /\nEvent Managing', year='2023 - 2024', img='W:312506_c630560c59c24330a2698d3391bd3a6d~mv2.jpg'),
    dict(slug='itv-competition', type='Animation', year='2022', img='W:312506_9f8f66e516ef4e0bb59b21a9c69ccf67~mv2.jpg'),
    dict(slug='g12-studios', label='G12 Studio', type='UI.UX / 2D Motion', year='2025', img='W:312506_621ff9d5b117402ab3e8e807a18bfc6d~mv2.gif'),
    dict(slug='posters', type='Posters', year='2022 - 2024', img='W:312506_3d17ea7b9df7403c897bf6b7fae3a6e8~mv2.jpg'),
]

FACES = ['W:312506_11d35b828f844a1ab20c451c6fa51ca5~mv2.png', 'W:312506_704a09b36eca4ba79f89ecddec30fc5e~mv2.png',
         'W:312506_13aa6d721a4643f3940c311018528bd0~mv2.png', 'W:312506_c8988b1fe4644d2ea24eee7afebfa3fc~mv2.png',
         'W:312506_11d35b828f844a1ab20c451c6fa51ca5~mv2.png', 'W:312506_704a09b36eca4ba79f89ecddec30fc5e~mv2.png',
         'W:312506_11d35b828f844a1ab20c451c6fa51ca5~mv2.png']

ABOUT = dict(
    tags='Illustrator by Habit · Techno Loyalist · Off-the-Map Traveler ·\nEspresso Dependent · Indie Crate Digger · Weekend Airsoft Operative · Carrier of an Emergency Sketchbook',
    photo='W:312506_9f196e6cb48445f0af69aef73ad1d5de~mv2.jpg',
    bio="Hi, I’m Seokhyun (SK), a London-based graphic designer specialising in branding, UX/UI and motion, with experience spanning consumer brands and digital agencies.\n\nI have always been a listener first. Every project starts with someone’s story, and my job is to give whatever I am making, be it a logo, a screen or a poster, a character of its own.\n\nOutside the day job, I design for and help plan music and art events with a London art collective, and make the assets that go with them. It is unpaid and done purely for the love of it, and it is where my love of designing for live culture began.\n\nI never work without a soundtrack, so hunting for indie music in every spare moment has become a habit. And at weekends you will find me wandering the vintage furniture shops of Stoke Newington with no intention whatsoever of buying anything.",
    contacts=[('Email', '<a href="mailto:kyunseo2000@gmail.com">kyunseo2000@gmail.com</a>'),
              ('Instagram', '<a href="https://www.instagram.com/kyunseoooo/" target="_blank" rel="noopener">@kyunseoooo</a>'),
              ('Phone', '+44 7442644347')],
    faces=['W:312506_1a53220c42df41d7bee53b99e8a5595d~mv2.png', 'W:312506_b651c7fdb90d425e90788ae28fb0c5bf~mv2.png',
           'W:312506_99de40bfb93e4e569f29fe4a43150895~mv2.png', 'W:312506_c8988b1fe4644d2ea24eee7afebfa3fc~mv2.png',
           'W:312506_1a53220c42df41d7bee53b99e8a5595d~mv2.png', 'W:312506_b651c7fdb90d425e90788ae28fb0c5bf~mv2.png',
           'W:312506_1a53220c42df41d7bee53b99e8a5595d~mv2.png'],
)
