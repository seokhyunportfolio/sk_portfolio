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
NOAT5 = 'Data-informed Design\nVisual & Verbal Identity\nPackaging & Retail Design\nUX/UI Design\nArt Direction & Photography'

def std(what, timeline, company=LOREM):
    return [[('Role', LOREM), ('Industry', LOREM), ('What I did', what)],
            [('Company', company), ('Timeline', timeline), ('Design', 'Seokhyun Yoon')]]

PAGES = {}

# All project pages are laid out in Figma px of the 1728-wide "Website export" frames.
# hero: dict(bg, spec) — spec lines like the body, inside a 1200-tall hero.

PAGES['noat'] = dict(
    name='NOAT', page_bg='#f7f7f7',
    hero={'bg': '#8a8a8a', 'spec': 'M -202,0,2132,1200 assets/noat/hero.mp4'},
    details=[[('Role', 'In-house Graphic Designer'), ('Industry', 'Consumer Goods'), ('What I did', NOAT5)],
             [('Company', 'NOAT'), ('Timeline', 'Q4 2025 - Q4 2026'), ('Design', 'Evian Varu (Lead)\nSeokhyun Yoon')]],
    title=('NOAT', 'Nicotine without the noise.'),
    intro="Most nicotine pouches come in round, brightly coloured cans. NOAT doesn't.\nBorn in Sweden, NOAT introduced a more understated alternative: twenty pouches in a slim, white paper case, designed to blend into everyday life like a personal accessory rather than a conventional nicotine product.\n\nIts minimalist identity established a distinctive premium position in Sweden, but created a challenge in other markets, where consumers needed more clarity around flavour, heritage and product experience.\n\nWorking alongside Lead Designer Evian, I supported NOAT's brand development across the US, UK and Sweden, creating marketing assets, developing POS and OOH materials, managing direct communication with production suppliers, and supporting promotional and social media campaigns.\n\nWorking closely with regional sales teams, I translated local customer insights into market-specific graphics and messaging, adapting the brand's communication without compromising its identity. All while navigating some of the strictest advertising regulations in the category.",
    tagline='Blend in to stand out.',
    next=('threshold-network', 'Threshold Network', VI4),
    body=r'''
S 2180 #f7f7f7
P 32,80,893,708 noat/01-hand-pack.jpg
V 1161.1,80,534.9,900 assets/noat/02-pack.mp4 assets/noat/02-pack-poster.jpg rate=1.15
V 32,1173.9,719,852.1 assets/noat/04-social.mp4 assets/noat/04-social-poster.jpg
P 1029.3,1100,666.7,1000 noat/03-billboard.jpg
S 1060 #f7f7f7
P 460.5,80,807,900 noat/05-laptop.jpg
S 1177 #f7f7f7
T 32,80,168,21 fl #2f2f2f :: Photography
T 250,80,840,45 fb #2f2f2f :: I contributed to the creative direction and on-set photography, shaping compositions and atmosphere around the principle of Blend in to stand out. Rather than placing the pouch centre stage, the imagery positioned it subtly within everyday environments, featuring real people in authentic settings. All photography adhered to advertising compliance, avoiding any depiction of people using the pouch orally.
CAR 32,214,1664,896 gap=32 ch=800 cells=600,600,600,600,720,600,600,1132.8 names=noat/photo-1.jpg,noat/photo-1b.jpg,noat/photo-2.jpg,noat/photo-3.jpg,noat/photo-4.jpg,noat/photo-5.jpg,noat/photo-6.jpg,noat/photo-7.jpg
S 1195 #f7f7f7
T 32,80,168,21 fl #2f2f2f :: Verbal Identity
T 250,80,805,105 fb #2f2f2f :: NOAT is quiet, transparent, clear and neutral. It doesn't push; it presents. Strict nicotine advertising regulations meant all messaging had to target adults and avoid health claims. Working with the marketing team, I tailored messaging to each market: product benefits in Sweden, and flavour, heritage and experience in the US and UK, where the format was less familiar. I also adapted graphic placements to reach the right audience, recognising that buyers and end users weren't always the same.
MCAR 316.3,265,1095.4,850 :: Market: UK::Flavour and strength remained key, supported by messaging around NOAT's brand ethos and environmental values. Fast delivery was also highlighted to support online-only sales.::noat/mk-uk-1.jpg,noat/mk-uk-2.jpg,noat/mk-uk-3.jpg,noat/mk-uk-4.jpg || Market: US::Flavour and nicotine strength appealed to existing pouch users, smokers and non-users alike. Messaging highlighted these USPs alongside Swedish heritage, using accessible, experience-led language rather than technical terms.::noat/mk-us-1.jpg,noat/mk-us-2.jpg,noat/mk-us-3.jpg,noat/mk-us-4.jpg || Market: Sweden::Messaging focused on product USPs, including microplastics, oral experience and longevity. Strict advertising rules required factual, product-led communication rather than promotional prompts such as Try this.::noat/mk-se-1.jpg,noat/mk-se-2.jpg,noat/mk-se-3.jpg,noat/mk-se-4.jpg
S 1060 #f7f7f7
P 142.7,80,1442.6,900 noat/truck.jpg
S 3604 #f7f7f7
P 0,80,1728,1152 noat/uk-subway.jpg
T 32,1352,386,21 fl #2f2f2f :: In the UK, sales are exclusively online.
T 32,1385,386,63 fb #2f2f2f :: With no physical retail presence, sales were driven through e-commerce, Meta ads and e-retail platforms. I created tailored visual assets to support each channel.
P 796,1352,900,900 noat/orders-9pm.jpg
P 32,2372,1664,1152 noat/kino-2.jpg
S 3692 #f7f7f7
T 32,80,120,21 fl #2f2f2f :: Out of Home
T 202,80,630,45 fb #2f2f2f :: The refreshed identity met the public through a series of OOH posters: a white pack, a single pouch and a light grey field, with just enough words to tell people what they were looking at.
P 32,199,1664,1152 noat/ooh-1.jpg
P 110,1471,738,1121 noat/ooh-2.jpg
P 880,1471,738,1121 noat/ooh-3.jpg
P 264,2712,1200,900 noat/ooh-4.jpg
S 3556 #f7f7f7
T 263,80,170,21 fl #2f2f2f :: Vending Machine
T 483,80,630,147 fb #2f2f2f :: Developed as part of a social media campaign to increase brand awareness, the custom vending machine was designed for placement in popular podcast studios and creative agency offices, rather than direct-to-consumer use.\n\nWorking alongside the Lead Designer, I created a 3D concept in Blender, inspired by the NOAT pouch packaging. We then collaborated with a specialist supplier to bring the concept to life, producing a fully customised vending machine for the brand.
P 264,284,506,900 noat/vm-front.jpg
M 958,284,506,900 assets/noat/vm-product.mp4
P 264,1304,507,900 noat/vm-side.jpg
P 958,1304,506,900 noat/vm-silhouette.jpg
P 540,2324,648,1152 noat/vm-ortho.jpg
''')

PAGES['threshold-network'] = dict(
    name='Threshold Network', page_bg='#f7f7f7',
    hero={'bg': '#8a8a8a', 'spec': 'M -215,-262,2158,1498 assets/threshold/hero.mp4'},
    details=[[('Role', 'Lead Designer'), ('Industry', 'Fintech,\nDecentralised Finance (DeFi)'), ('What I did', VI4)],
             [('Agency', 'OFF+BRAND'), ('Timeline', 'Q4 2025'), ('Design', 'Seokhyun Yoon (Lead)\nCassandre Levrard\nDavide P'),
              ('3D', 'Jason Kerley\nBartek Radziejewski'), ('Development', 'Youness')]],
    title=('Threshold Network', 'Most vaults have one key.\nThreshold has many.'),
    intro="Threshold Network is a decentralised protocol that brings Bitcoin onto other blockchains through tBTC, allowing users to lend, borrow and earn without selling their Bitcoin. Its security relies on multiple independent operators sharing control, with a threshold of agreement required to unlock the vault.\n\nDespite being built for institutional-level security, its website told a different story. Grainy textures, angled illustrations and neon icons made it feel more like a crypto community board than a trusted financial platform. Its strongest asset, security, was also getting lost in a visually dense and noisy interface.\n\nCollaborating with OFF+BRAND, I led the design direction alongside a team of designers, redesigning Threshold's website to balance financial credibility with its crypto-native identity. I refined the illustrations into precise line work and built the visual system around the circle, symbolising independent operators working together to secure Bitcoin. The result was a calmer, more confident digital experience built on clarity and structure.",
    link='https://threshold.network',
    tagline='makes Bitcoin usable in\nevery market that matters.',
    next=('imone-korean-bbq', 'Imone Korean BBQ', 'Brand Identity'),
    body=r'''
S 1100 #f7f7f7
M 32,80,1664,1020 assets/threshold/screen.mp4
S 1007 #f7f7f7
T 176,80,608,21 fl #2f2f2f :: The previous user interface design for Threshold Network
P 176,127,1376,800 threshold/01-previous-ui.jpg
S 1060 #f7f7f7
T 32,80,386,21 fl #2f2f2f :: Illustration Evolution
T 32,113,386,115 fb18 #2f2f2f :: We moved away from the grainy, 45-degree illustration style towards fine lines and controlled geometry. Precise forms signal accuracy and trust, essentials for institutional adoption, while keeping the brand's technical DNA.
P 468,80,1228,900 threshold/n-illustration.jpg
S 2257 #f7f7f7
P 32,80,647,627 threshold/n-coins.jpg
M 1057,80,640,730 assets/threshold/coin.mp4
T 1057,932,639,21 fl #2f2f2f :: Coins in Motion
T 1057,965,610,92 fb18 #2f2f2f :: At the heart of the site, coins flip from Bitcoin orange to tBTC black, turning the product's promise into a single moment. I created the 2D vector artwork for both coins and art-directed their motion, which 3D artists Jason Kerley and Bartek Radziejewski brought to life.
M 279,1177,1170,1000 assets/threshold/mobile.mp4
S 1615 #f7f7f7
T 32,80,157,21 fl #2f2f2f :: Proof in Numbers
T 239,80,511,69 fb18 #2f2f2f :: Rather than explaining security in paragraphs, we let the figures speak. Large, clean numerals and a single highlighted card put the network's track record front and centre.
M 32,191,1664,464 assets/threshold/proof.mp4
P 32,735,1061,800 threshold/n-hierarchy.jpg
T 1310,735,386,21 fl #2f2f2f :: Clear Hierarchy
T 1310,768,386,207 fb18 #2f2f2f :: A white opening, alternating light and dark sections and a single purple accent replace the all-over dark gradient. Repeated icon grids became a timeline, an accordion and diagrams, so complex information unfolds step by step.\nA new Institutional entry point in the navigation speaks directly to the audience the brand needed to win.
S 2027 #f7f7f7
T 32,80,386,21 fl #2f2f2f :: BTC Transformation
T 32,113,386,115 fb18 #2f2f2f :: To show Bitcoin becoming something more useful, we borrowed from a bitmap aesthetic. Pixel-built marks and a circuit-like diagram in monospaced type trace how tBTC flows into lending, derivatives, stablecoins and payments.
P 639,80,1057,900 threshold/n-btc.jpg
P 32,1030,1664,917 threshold/n-diagram.jpg
''')

PAGES['imone-korean-bbq'] = dict(
    name='Imone Korean BBQ', dark=True, page_bg='#2f2f2f',
    hero={'bg': '#242424', 'spec': 'M 616,225,494,714 assets/imone/hero.jpg contain'},
    details=[[('Role', 'Freelance Brand Designer'), ('Industry', 'Food & Beverage'), ('What I did', 'Full Brand Identity\nVideo Editing\nLogo Design\nMenu Design')],
             [('Timeline', 'Q1 2024'), ('Design', 'Seokhyun Yoon')]],
    title=('Imone Korean BBQ', 'A family legacy, reimagined'),
    intro="Launched in August 2024 in New Malden, Imone Korean BBQ is a brand identity project for a new-generation Korean restaurant.\n\nWorking closely with the client, I helped shape the visual direction, developing a cohesive identity across editorial design and merchandise.\n\nFounded by the next generation of the family behind the original Imone restaurant, the brand sought to honour its established heritage and loyal community rather than start afresh. The challenge was to preserve the warmth, sense of togetherness and everyday enjoyment associated with the original restaurant, while introducing a more contemporary perspective.\n\nThe resulting identity brings together traditional Korean symbolism and contemporary minimalism, creating a distinctive visual language that celebrates Korean culinary heritage through a modern approach to dining.",
    tagline='Modern Korean dining.',
    next=('rok-army-summer', 'ROK Army & Summer', 'Illustration\n2D Motion'),
    body=r'''
S 1022.6 #2f2f2f
M 32,80,1664,862.6 312506_4b582ea88121458a890f03be33f613f7 fx=grow
S 940 #2f2f2f
TX 538.8,80,650.4,21 M 16 20.8 -0.16 #f7f7f7 center :: LOGO
TX 538.8,125,650.4,63 R 16 20.8 -0.16 #f7f7f7 center :: The name "이모네 (IMONE)" means "Aunt's House" in Korean.\nThe logo design blends traditional warmth with modern dining preferences striking a balance between tradition and modern simplicity.
M 32,252,1664,608 312506_063c50b463a64695a439c05583b819db contain
TX 1213.9,563.4,81,21 M 16 20.8 -0.16 #bf1721 center :: Final Logos
S 1692 #2f2f2f
M 654.5,123.4,419,379.3 312506_31bf292df06a451cb221d251fd065bb9 contain
TX 535.4,659.4,658.6,21 M 16 20.8 -0.16 #f7f7f7 center :: GRAPHIC MOTIVE
TX 535.4,704.4,658.6,63 R 16 20.8 -0.16 #f7f7f7 center :: The stamp above the logo is a key element of the brand's Korean identity, designed for expansion and commercial use. It features a pictorial representation of a traditional Korean roof and a rice bowl.
M 304,1008.4,476.5,483.4 312506_f38f61acdc8c40879f4b4f214c8770f5
M 940.7,1009.7,483.4,483.4 312506_56eb9674a5d341879078820b75480ed1
S 717.5 #2f2f2f
M 27.4,35.6,820.2,683.3 312506_6cce4b8b8b134df6a63a814356ad8237
M 880.4,35.6,820.2,683.3 312506_749a4146fc1c40aa934166307459dcef
S 1033.8 #2f2f2f
M 27.4,27.4,1673.2,1006.4 312506_c68679aa64e84bc3a69dac8ab993f552 fx=grow
S 1120.1 #2f2f2f
M 27.4,27.4,820.2,1092.7 312506_a76e0caa333349e685ee1f30c367abeb
M 880.4,27.4,820.2,1092.7 312506_90ed5de4c7484ea693a647741d49d6de
S 2754.9 #2f2f2f
M 27.4,27.4,820.2,870.8 312506_e93c8517a8af460db4a3262e0ec0bdf1
M 880.4,27.4,820.2,870.8 312506_ae759829bf414e43885ec63b656f2adc
M 27.4,932.5,820.2,870.8 312506_ce5f97fb9c7846c5a7e965126b251616
M 880.4,932.5,820.2,870.8 312506_686861944a544395af98c05dbfadc121
M 27.4,1830.7,1673.2,901 312506_34cf27e469d547379561782b050e6cb5 fx=grow
S 3082.2 #2f2f2f
M 498.4,102.7,729.8,602.5 312506_0e2f21555d04441faa74222b13838963
M 209.5,820.2,461.4,508 312506_8e7e0fabec8449ae9ffef8ce280d1408 contain
M 646.3,820.2,461.4,508 312506_b9f37badfd514e9ea391f525d61d8d77 contain
M 1083.1,820.2,461.4,508 312506_7d4081d62c1f4fe993cd6531ac62a4d5 contain
M 406.7,1448.7,940.7,627.1 312506_0c93ba61d22b41d290395289110aa20d
M -36,1950,1257.9,837.3 312506_0e01bbed51b040b09d8b85bd7823025d contain
M 533,1950,1257.9,837.3 312506_6393a37822124c598b77dcbb22d40a64 contain
M -36,2308,1257.9,837.3 312506_6393a37822124c598b77dcbb22d40a64 contain
M 533,2308,1257.9,837.3 312506_0e01bbed51b040b09d8b85bd7823025d contain
''')

PAGES['rok-army-summer'] = dict(
    name='ROK Army & Summer', page_bg='#f7f7f7',
    hero={'bg': '#1b3a10', 'spec': 'M 0,0,1728,1200 assets/rok/hero.mp4'},
    details=[[('Role', 'Freelance Graphic Designer'), ('Industry', 'Military'), ('What I did', 'Illustration\n2D Motion')],
             [('Company', 'Republic of Korean Army'), ('Timeline', 'Q2 2022'), ('Design', 'Seokhyun Yoon (Lead)'),
              ('Copywriting', 'Jong-moon Kim\nYeo-chan Lee\nSeokhyun Yoon')]],
    title=('ROK Army & Summer', 'A Safer, brighter summer.'),
    intro="The ROK Army & Summer Illustration Project was created for the Republic of Korea Army’s 2022 summer safety campaign and promotional materials. While maintaining military discipline, the ROK Army used warm colours and friendly character designs to soften its image for conscripted soldiers and the public.\n\nThis project featured bright, approachable vector soldier illustrations, each with a unique name and relatable expressions and gestures. These details enhanced engagement and helped convey a more positive and accessible military image.",
    tagline='Safety comes first.',
    next=('samsung-gamer-training', 'Samsung Gamer Training', 'Identity\n2D Motion'),
    body=r'''
S 1059.8 #f7f7f7
M 27.4,69.8,1673.2,955.7 312506_41583dbaea5a408ca3b542c936c08766 fx=grow
S 1040.6 #f7f7f7
M 27.4,0,1673.2,1006.4 312506_452f42656b5a4083be38132eb2d551c0
S 818.8 #f7f7f7
M 27.4,0,820.2,818.8 312506_6532234e5af144e2958d7c40fe90fb8b
M 880.4,0,820.2,818.8 312506_6b28fb6e9fe94ed5adc853553f1e3a99
S 753.1 #f7f7f7
M 27.4,34.2,1673.2,718.9 312506_c373c735fa7c4e9c85f4d8e0429ce7ae
S 504.5 #f7f7f7
M 27,1,1673.2,502.5 312506_529a63a4389e40c6b47e0102abf98fcc
S 344 #f7f7f7
TX 529.9,75.1,668.2,21 M 16 20.8 -0.16 #2f2f2f center :: Typography & Colour
TX 534,142.3,660,126 R 16 20.8 -0.16 #2f2f2f center :: The typography utilises the Strong Soldier font, officially designated by the Republic of Korea Army. All illustrations were designed based on the official colours of the Republic of Korea Army uniform, including dark olive green, forest green, chocolate, and charcoal.\n \nAdditionally, in response to the Army’s request, carefully selected high-chroma pastel tones were incorporated to effectively convey a bright, positive, and welcoming military image.
S 3576.7 #f7f7f7
M 27,80,1673.2,818.8 312506_003108efaf8849ca9ebd8fc8b13986c2 fx=grow
M 27,978.8,1673.2,786 312506_8a4ba025319848d8b6623aa605942d50
M 27,1844.8,1673.2,786 312506_23c87ee2e2aa46afbfa9e3dbe5f11d75
M 27,2710.7,1673.2,786 312506_806304d39901492794c802fbd0c2b9f4
''')

PAGES['samsung-gamer-training'] = dict(
    name='Samsung Gamer Training', dark=True, page_bg='#2f2f2f',
    hero={'bg': '#000000', 'spec': 'M 458.7,141,810.6,810.6 312506_f36e869faab04256860c6b0f5b8533e4 poster=W:312506_f36e869faab04256860c6b0f5b8533e4f000.jpg'},
    details=[[('Role', 'Graphic Designer'), ('Industry', 'Technology & Gaming'), ('What I did', 'Visual Identity\nMotion Design')],
             [('Company', 'Ogilvy UK'), ('Timeline', 'Q3 2023'), ('Design', 'James Austin (Lead)\nSeokhyun Yoon')]],
    title=('Samsung Gamer Training', 'Level up your game.'),
    intro="Samsung Gamer Training (SGT) is a brand identity project developed as part of a university live brief in collaboration with a creative agency. The project focused on creating a distinctive visual identity for an event showcasing Samsung's cutting-edge Odyssey gaming hardware.\n\nPositioned as a Samsung sub-brand, SGT builds on the company's sleek and refined design language while introducing a more dynamic visual approach tailored to Gen Z gamers and the competitive gaming community.",
    tagline='Embrace your game.',
    next=('rood-collective', 'Rood Collective', 'Visual Identity\nEditorial Design\n2D Motion\nEvent Managing'),
    body=r'''
S 994.1 #2f2f2f
M 68.5,69.8,1588.3,855.8 312506_921954f80b114b0294999cb7ff055589 fx=grow
S 621.6 #2f2f2f
M 475.1,69.8,775,482 312506_f36e869faab04256860c6b0f5b8533e4
S 401.2 #2f2f2f
TX 799.6,34.2,127.3,21 M 16 20.8 -0.16 #f7f7f7 center :: LOGO
TX 484.7,84.9,757.2,126 R 16 20.8 -0.16 #f7f7f7 center :: SGT’s logo and visual identity break away from Samsung’s traditional corporate feel, embracing a bold, tech-forward personality that resonates with gamers. The design draws inspiration from sci-fi interfaces, futuristic gaming HUDs, and Samsung’s cutting-edge gaming hardware.\n \nThe animated logo amplifies this concept further—fragmented circuit-like elements emerge, grow, and fuse together to reveal the final logotype, mirroring the gamer’s progress & journey to mastery.
S 955.7 #2f2f2f
M 162.9,158.8,360.1,646.3 312506_6e2b374aa4c248c8a4f751421cdd491c
M 623,238.3,482,482 312506_1b37f896fac34d128bb30d2de6503fb3
M 1204.9,150.6,360.1,646.3 312506_a8cdb11758304ea898799debec658ed6
S 1232.3 #2f2f2f
M 31.5,21.9,820.2,1188.5 312506_93c7b229e8ca486bb7f87a2db6615eac
M 877.7,21.9,817.5,1188.5 312506_9aabbf5785354a739e1eb497cced78e1
S 955.7 #2f2f2f
M 26,0,1670.5,836.6 312506_c6d5f9be99d64a77b0f1dce6ee68a9bd
S 676.4 #2f2f2f
M 68.5,38.3,291.6,286.2 312506_39a62715832c4b4b95f0352ff8e534a8 contain
M 380.6,38.3,299.9,295.8 312506_22b89b65a4f94d0b85ab16a8659a2ae0 contain
M 709.3,38.3,299.9,295.8 312506_d080b76d17c94dd38ffddea904a4b820 contain
M 1025.6,38.3,304,297.1 312506_924cb725759e414ea7fc03fd91f0d9d3 contain
M 1351.4,38.3,304,297.1 312506_e2c53932ea004590bb0f04099b6ba7db contain
TX 105.4,356,217.7,21 M 16 20.8 -0.16 #f7f7f7 center :: Level 1
TX 421.7,356,217.7,21 M 16 20.8 -0.16 #f7f7f7 center :: Level 2
TX 750.4,356,217.7,21 M 16 20.8 -0.16 #f7f7f7 center :: Level 3
TX 1068,356,217.7,21 M 16 20.8 -0.16 #f7f7f7 center :: Level 4
TX 1395.3,356,217.7,21 M 16 20.8 -0.16 #f7f7f7 center :: Level 5
S 195.8 #2f2f2f
TX 613.4,37,491.6,21 M 16 20.8 -0.16 #f7f7f7 center :: Level Up!
TX 560,86.3,608,42 R 16 20.8 -0.16 #f7f7f7 center :: Level up system is a distinctive part of the brand and each symbol of level encourage gamer's challenge.
S 597 #2f2f2f
M 613.4,63,501.1,469.6 312506_5002ef01460147aaabb9c48719c40692
S 1059.8 #2f2f2f
M 512.1,27.4,703.8,1005 312506_7f6f7012c0014f38a36d1a1a76bce383
S 1521.2 #2f2f2f
M 27.4,30.1,368.3,453.2 312506_f172e23e9b834d27b3ef9a4741825d89 contain
M 353.3,30.1,368.3,453.2 312506_6c8eeb62e56b4566bc4983e2847cec71 contain
M 679.1,30.1,368.3,453.2 312506_9fb6f688a8b64a7b8f0964433a2c5c94 contain
M 1006.4,30.1,368.3,453.2 312506_8a2d4289d4424feb87a4303d15a1b100 contain
M 1332.3,30.1,368.3,453.2 312506_d05ad97fcbfa42ae91665c2cd50ca214 contain
M 27.4,554.5,1673.2,948.9 312506_5202dc1bca3c49f8b5e6ba37e4d4526f fx=grow
S 847.6 #2f2f2f
M 551.8,41.1,623,738 312506_1a650985e70e4f659bd379d7b3821055
S 2928.8 #2f2f2f
M 27.4,0,1673.2,933.8 312506_2b38e063242444a4bfc53c5241deffe0
M 91,992.5,432,859.7 312506_d804e233cc5e4284aaf8191040b74478
M 483,1146.5,369,552 312506_42028e9c235a4bcb89f6342d325a0c59 r=18
M 884,1146.5,370,552 312506_529869e842d7456299412ba0fea38377 r=18
M 1278,1146.5,370,552 312506_5a7a2df8cf674d3db1edb72eac30b12f r=18
M 27.4,1914.2,657.2,946.2 312506_f55c94c0075b4880a67c781d3c701a21
M 709.3,1914.2,990,702.4 312506_f1cf6e5c993843738fc73b30bf326fcc
''')

PAGES['rood-collective'] = dict(
    name='Rood Collective', dark=True, page_bg='#2f2f2f',
    hero={'bg': '#2f2f2f', 'spec': 'M -247,0,2223,1200 312506_bf620d88a61745068988742b67835a88'},
    details=[[('Role', 'Freelance Graphic Designer'), ('Industry', 'Arts & Culture'), ('What I did', 'Visual Identity\nEditorial Design\n2D Motion\nEvent Managing')],
             [('Company', 'ROOD'), ('Timeline', 'Q4 2023 - Q4 2024'), ('Design', 'Seokhyun Yoon\nDiego Castillo'),
              ('Curation', 'Shang Salah'), ('Production', 'Danaia Konstantinova\nClyde Cepeda')]],
    title=('ROOD Art Collective', 'A creative home for artists.'),
    intro="ROOD Collective is a multimedia production team supporting and showcasing emerging creatives across diverse disciplines. It provides a collaborative space for artists to connect, create and grow, offering support from pre-production to distribution.\n\nOver two years as a freelance designer, I worked closely with artists, contributing to artist recruitment, graphic design and spatial concepts for music events and art exhibitions. The visual identity embraced rough, experimental elements, reflecting ROOD's connection to the raw spirit of creation, beyond commercial and digital influences.",
    title_short='ROOD',
    tagline='Discovering\nemerging talent.',
    next=('itv-competition', 'ITV Competition', 'Illustration\n2D Motion'),
    body=r'''
S 1076.4 #2f2f2f
M 56.7,80,787.3,880.4 312506_8593f381d24c43508998b67f0e296694
TX 92.3,896.1,697,36 R 14 18.2 -0.28 #ffffff left :: #SCYTHE MUSIC VIDEO PRODUCTION. 25 . 1. 2024\nRAP BY TAE SASIN
M 884.2,80,787.3,880.4 312506_3ff15aab43804b1c939ca1e53207da94
TX 928,896.1,697,36 R 14 18.2 -0.28 #ffffff right :: #ROOD X DALSTON DEN. DALSTON. 19 . 10. 2023\nLIVE PERFORMANCE BY SEN KWOK
S 2881 #2f2f2f
M 68.5,0,1589.7,779.1 312506_92a2f399cc2f43328aed5237f3bbaa70
M 288.9,871.6,558.7,883.2 312506_79efa43b581f46c3a58e4b68adc86838
M 883.2,871.6,560,883.2 312506_f5c63c3e23b24ef0ac3dd8b1e86901a4
TX 746,1774.6,697,36 R 14 18.2 -0.28 #ffffff right :: #ROOD TAKEOVER. ALDERSHOT. 03 . 3. 2023\nCITY WALL POSTER
M 68.5,1902.6,787.3,876.3 312506_b8574aa74a0e4410bba440418be190ed
M 872.2,1902.6,787.3,876.3 312506_674571e244a845279cd3c97cb7e782cb
S 887.3 #2f2f2f
M 294.4,104.1,535.4,660 312506_3bb601a6b2714e8287b89b420a6e8736
M 902.3,104.1,535.4,660 312506_23cbaae1c36f46f3b696e974b53dc83a
S 1676 #2f2f2f
M 141,71.2,590.2,646.3 312506_ad90c7482eb34734b20f8df0fd02a2fc
M 558.7,0,1099.5,764 312506_7dae5790449f435d84ea31335b272f73 contain
M 335.5,787.3,1079,697 312506_c630560c59c24330a2698d3391bd3a6d
S 846.2 #2f2f2f
M 583.3,26,560,795.5 312506_fdf9c22e8139454c936cca20b8a21ecf
S 751.7 #2f2f2f
M 364.2,32.9,999.6,695.6 312506_bb057ed93b744b3da122c1f543659096 contain
S 1960.8 #2f2f2f
M 364.2,0,999.6,695.6 312506_4dd44713c4fa4a3298849b66b1202db6 contain
M 356,655.9,999.6,695.6 312506_8c53e342012c41ef8b57a6989de28e5d contain
M 84.9,1429.5,581.9,373.8 312506_5cdcff58b13f4c7fa9baeb3982c12f6f contain
M 573.7,1429.5,581.9,373.8 312506_6680f0000af7469ca1dd2041e3868a6c contain
M 1062.5,1429.5,581.9,373.8 312506_874ac2efafc54ba181d4805bf896f25c contain
''')

PAGES['itv-competition'] = dict(
    name='ITV Competition', page_bg='#f7f7f7',
    hero={'bg': '#ffffff', 'spec': 'M -38,0,1896,1200 312506_9f8f66e516ef4e0bb59b21a9c69ccf67'},
    details=[[('Role', 'Motion Designer'), ('Industry', 'Entertainment'), ('What I did', 'Illustration\n2D Motion')],
             [('Timeline', 'Q3 2022'), ('Design', 'Seokhyun Yoon')]],
    title=('ITV Competition', 'A little moment of big dreams.'),
    intro="Created in response to an ITV live brief, this project explores a short break bumper for insertion between ITV morning programmes. The aim was to capture the excitement of winning the lottery through a sense of hope, lightness and joy, while reflecting the visual identity of ITV's morning shows.\n\nI used vibrant, high-saturation colours and bold typography to create an energetic animation that evokes the thrill of possibility and the promise of a brighter future.",
    tagline="The joy of what's possible.",
    next=('g12-studios', 'G12 Studios', 'Visual Identity\nUI Design\nMotion Design'),
    body=r'''
S 2779 #ffffff
M 27.4,69.8,1673.2,821.5 312506_d7f0950483474cf6ad777f95084e4eef fx=grow
M 27.4,924.3,820.2,920.1 312506_cd9e82bec4ef40dcbfb4f2810ea77b38
M 880.4,924.3,820.2,920.1 312506_d626ac22b6a44023a9617aed03b23251
M 27.4,1877,1673.2,832.5 312506_7ed5fece1f3a42d0b7f5bc6fbcddbeae
S 977.7 #ffffff
M 230,156.1,310.8,206.8 312506_86e732c8f84b453e9039c04fb830d27b
M 550.4,156.1,310.8,206.8 312506_1f36520d763544ea8270d99aa3c414ef
M 869.5,156.1,310.8,206.8 312506_b9a3fff0583644e39e589e7650e77aae
M 1188.5,156.1,310.8,206.8 312506_4c08273da9d1449ab3262f5ca022a529
TX 227.3,369.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 01 / 00:00:00 - 00:00:15
TX 546.3,369.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 02 / 00:00:15 - 00:01:10
TX 866.7,369.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 03 / 00:01:10 - 00:01:20
TX 1183,369.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 04 / 00:01:20 - 00:02:00
M 705.2,423.1,310.8,206.8 312506_b6e8322032df402788c025edc9f4d782
TX 702.4,636.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 05 / 00:02:00 - 00:03:30
M 231.4,690.1,310.8,206.8 312506_86e732c8f84b453e9039c04fb830d27b
M 550.4,690.1,310.8,206.8 312506_1f36520d763544ea8270d99aa3c414ef
M 870.9,690.1,310.8,206.8 312506_b9a3fff0583644e39e589e7650e77aae
M 1189.9,690.1,310.8,206.8 312506_4c08273da9d1449ab3262f5ca022a529
TX 227.3,903.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 06 / 00:03:30 - 00:05:00
TX 547.7,903.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 07 / 00:05:00 - 00:07:00
TX 866.7,903.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 08 / 00:07:00 - 00:10:10
TX 1184.4,903.7,316.3,21 M 16 20.8 -0.16 #2f2f2f center :: 09 / 00:10:10 - 00:13:00
S 294.4 #ffffff
TX 618.9,45.2,491.6,21 M 16 20.8 -0.16 #2f2f2f center :: STORY BOARD
TX 456,101.3,814.7,63 R 16 20.8 -0.16 #2f2f2f center :: Based on the client's audio file, I depicted a lottery winner's journey from doubt to certainty using a car trip metaphor. As the car navigates hills, the rising emotions are mirrored. At the voice's peak, dramatic colour changes and uplifting animations capture the joy.
S 1877.3 #ffffff
M 27.4,69.8,1673.2,853 312506_3041a113deef478d998fbd860713d6ad
M 27.4,957.1,1673.2,887.3 312506_17dcd73021834efdaa2a4765f84dff9d
''')

PAGES['g12-studios'] = dict(
    name='G12 Studios', dark=True, page_bg='#2f2f2f', np_ink='#2f2f2f',
    hero={'bg': '#2f2f2f', 'spec': 'M -192,0,2113,1189 assets/g12/hero.mp4'},
    details=[[('Role', 'Freelance Graphic Designer'), ('Industry', 'Film Production'), ('What I did', 'Visual Identity\nUI Design\nMotion Design')],
             [('Timeline', 'Q3 2025'), ('Design', 'Seokhyun Yoon')]],
    title=('G12 Studio', 'Independent production\nstudio shaping visual stories'),
    intro="G12 is a London-based production company representing emerging talent from around the world. With a culturally diverse and forward-thinking approach, they deliver compelling visual storytelling and accessible creative concepts for emerging musicians and ambitious brands.\n\nI designed a website that reflects G12’s bold visual identity and storytelling-driven ethos. Combining clean UI, expressive typography and subtle scroll interactions, the site showcases their creative vision while maintaining an intuitive user experience. The result is a digital presence that communicates G12’s identity and mission with clarity and impact.",
    tagline='Creative production\nfor emerging talent\nand ambitious brands.',
    next=('posters', 'Posters', 'Posters'),
    body=r'''
S 955.7 #2f2f2f
M 407,105,360,740 312506_cf02198717124794a8491f716b5cbc0a r=57
M 958,107,359,736 312506_346018a6f8304332a51b3e50d3d1e38c r=57
S 867 #2f2f2f
M 69.8,78.1,1588.3,686 312506_e2200a610b5b4c32a9a8f16599feb0a9
''')

PAGES['posters'] = dict(
    name='Posters', page_bg='#f7f7f7', np_ink='#2f2f2f',
    hero={'bg': '#f0f0f0', 'spec': 'M 0,0,1728,1200 assets/posters/hero.jpg'},
    details=[[('Role', 'Freelance Poster Designer'), ('Industry', 'Arts & Culture'), ('What I did', 'Editorial')],
             [('Timeline', 'Q3 2022 - Q1 2024'), ('Design', 'Seokhyun Yoon')]],
    title=('Posters', ''),
    intro="The poster projects were carried out as part of freelance work and requests from film students, encompassing various genres, including independent films and event posters. These projects required distilling the expansive narratives of films into a single, concise visual language that would intrigue viewers while providing enough context to spark curiosity about the story.\n\nTo achieve this, I utilized a mix of digital and physical mediums, carefully crafting designs that effectively conveyed the essence of each project.",
    tagline='',
    next=('noat', 'NOAT', NOAT5),
    body=r'''
S 1092.7 #f7f7f7
M 176.6,171.2,609.3,862.6 312506_f18bab13a4af472e9cc343b5f6b59aef
M 942.1,179.4,603.8,854.4 312506_ed5a37b47c8043ff88dcf509379018ca
S 955.7 #f7f7f7
M 176.6,49.3,609.3,862.6 312506_37f1c0ab7d4948b6ae56dfb13569d9f1
M 942.1,49.3,603.8,854.4 312506_ed7c36db9a83433694bc92925fde6a8f
S 955.7 #f7f7f7
M 176.6,49.3,609.3,862.6 312506_d4c25206a72948dd9b48b4c5ba725643
M 942.1,49.3,603.8,854.4 312506_f45a13e6f8ff4d9681d40e76938ca407
S 955.7 #f7f7f7
M 176.6,47.9,609.3,862.6 312506_747617cdd14d460781ee53c8c7a250b2
M 942.1,47.9,603.8,854.4 312506_3e261d59bcc64116af179fc35bed921c
S 955.7 #f7f7f7
M 558.7,56.1,609.3,862.6 312506_48320dff3ec6442f8975349df60306af
S 818.8 #f7f7f7
M 68.5,72.6,475.1,672.3 312506_82a8f158e7ec4cfeb02559ccbf66447a
M 638.1,72.6,475.1,672.3 312506_04fb5f25286e4024a0a91294fb428279
M 1184.4,72.6,475.1,672.3 312506_899b8a61aee140f7946718ecde7b2a63
S 955.7 #f7f7f7
M 558.7,61.6,609.3,862.6 312506_358556f468f94b3dbf737067b5077163
S 818.8 #f7f7f7
M 68.5,63,475.1,672.3 312506_97ffef3843434c11a70c09e04ba811d9
M 638.1,63,475.1,672.3 312506_68c48cd77cde4d208585e98f50610163
M 1184.4,63,475.1,672.3 312506_4da10f5af3bd4af8a45cb9e697978062
''')

# ---------- home list (Wix "Home" repeater, in priority order) ----------
HOME = [
    dict(slug='noat', type=NOAT5.replace('Visual Identity\nVerbal Identity', 'Visual & Verbal Identity'), year='Q4 2025 - Q4 2026', img='assets/home/noat-thumb.jpg'),
    dict(slug='threshold-network', type=VI4, year='Q4 2025', img='assets/home/threshold-laptop.jpg'),
    dict(slug='imone-korean-bbq', type='Full Brand Identity\nVideo Editing\nLogo Design\nMenu Design', year='Q1 2024', img='W:312506_02ca66decd37448e84a7621c2a2d2787~mv2.jpg'),
    dict(slug='rok-army-summer', type='Illustration', year='Q2 2022', img='W:312506_84b54bd9d8fc4ff6b158df92ba892328~mv2.jpg'),
    dict(slug='samsung-gamer-training', type='Visual Identity\n2D Motion', year='Q3 2023', vid='V:312506_01bbbba690214d3caf68476270c2d85d', img='W:312506_01bbbba690214d3caf68476270c2d85df000.jpg'),
    dict(slug='rood-collective', label='Rood', type='Visual Identity\nEditorial Design\n2D Motion\nEvent Managing', year='Q4 2023 - Q4 2024', img='W:312506_fdf9c22e8139454c936cca20b8a21ecf~mv2.jpg'),
    dict(slug='itv-competition', type='2D Motion', year='Q3 2022', vid='V:312506_d626ac22b6a44023a9617aed03b23251', img='W:312506_d626ac22b6a44023a9617aed03b23251f000.jpg'),
    dict(slug='g12-studios', label='G12 Studio', type='Visual Identity\nUI Design\n2D Motion', year='Q3 2025', img='assets/g12/mobile.gif', blk=True),
    dict(slug='posters', type='Posters', year='Q3 2022 - Q1 2024', img='W:312506_3d17ea7b9df7403c897bf6b7fae3a6e8~mv2.jpg'),
]

# ---------- Work page list ----------
# Work lists the same projects as Home, in the same order and wording.
# Work keeps its own thumbnails; projects without one use Home's.
WORK_THUMBS = {
    'imone-korean-bbq': 'W:312506_686861944a544395af98c05dbfadc121~mv2.jpg',
    'rok-army-summer': 'W:312506_f4024fcb6c4d4cf6aa013f6ab512ce97~mv2.jpg',
    'samsung-gamer-training': 'W:312506_93c7b229e8ca486bb7f87a2db6615eac~mv2.jpg',
    'rood-collective': 'W:312506_c630560c59c24330a2698d3391bd3a6d~mv2.jpg',
    'itv-competition': 'W:312506_9f8f66e516ef4e0bb59b21a9c69ccf67~mv2.jpg',
    'noat': 'assets/home/noat-blueberry.jpg',
    'g12-studios': 'assets/g12/mobile.gif',
    'posters': 'W:312506_3d17ea7b9df7403c897bf6b7fae3a6e8~mv2.jpg',
}
WORK = [dict({k: v for k, v in h.items() if k != 'vid'}, img=WORK_THUMBS[h['slug']]) if h['slug'] in WORK_THUMBS else dict(h)
        for h in HOME]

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

# Web 1.1 (Figma) layouts replace the project bodies above
import web11 as _w11
_w11.apply(PAGES)
