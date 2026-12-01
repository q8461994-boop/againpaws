import re

# (源文件, 锚点文本/唯一片段, 要插入的链接HTML)
patches = [
    # 1. pet-memorial-gift-ideas -> rainbow bridge poem（7. Custom jewelry 段落前提到 rainbow bridge? 用 Bonus 段）
    ("guides/pet-memorial-gift-ideas/index.html",
     "<h2>Bonus: handmade memorial keepsakes from our studio</h2>",
     '<p>For many families the <a href="/guides/rainbow-bridge-poem/">Rainbow Bridge poem</a> puts words to the loss in a way nothing else does — some have it printed on the keepsake itself.</p>'),

    # 2. cat-memorial-ideas -> unique-pet-memorial-gifts（Choosing between them 段）
    ("guides/cat-memorial-ideas/index.html",
     "<h2>Choosing between them</h2>",
     '<p>Want something no other cat could ever receive? Our <a href="/guides/unique-pet-memorial-gifts/">unique pet memorial gifts guide</a> covers nine one-of-a-kind ideas built around a specific pet.</p>'),

    # 3. dog-memorial-ideas -> unique-pet-memorial-gifts
    ("guides/dog-memorial-ideas/index.html",
     "<h2>Choosing between them</h2>",
     '<p>If a mass-produced marker feels too generic, our <a href="/guides/unique-pet-memorial-gifts/">unique pet memorial gifts guide</a> has nine ideas that could never belong to another dog.</p>'),

    # 4. what-to-say -> cat-sympathy-gifts（When words aren't enough 段）
    ("guides/what-to-say-when-someones-pet-dies/index.html",
     "<h2>When words aren't enough: the memorial gift</h2>",
     '<p>If the pet they lost was a cat, our <a href="/guides/cat-sympathy-gifts/">cat sympathy gifts guide</a> covers what to send, by budget and timing — including what to write on the note.</p>'),

    # 5. what-to-say -> dog-sympathy-gifts
    ("guides/what-to-say-when-someones-pet-dies/index.html",
     "<h2>When words aren't enough: the memorial gift</h2>",
     '<p>For a dog, the <a href="/guides/dog-sympathy-gifts/">dog sympathy gifts guide</a> walks through thoughtful options and the one question to ask before ordering.</p>'),

    # 6. pet-sympathy-gift-etiquette -> dog-sympathy-gifts
    ("guides/pet-sympathy-gift-etiquette/index.html",
     "<h2>Is a pet sympathy gift appropriate at all?</h2>",
     '<p>Still unsure? Start with our <a href="/guides/dog-sympathy-gifts/">dog sympathy gifts guide</a> — it covers what lands well and what to avoid, with real examples by budget.</p>'),

    # 7. rainbow-bridge-poem -> what-to-do-with-pet-ashes（Ways people use 段）
    ("guides/rainbow-bridge-poem/index.html",
     "<h2>Ways people use the Rainbow Bridge poem</h2>",
     '<p>Some include a printed copy with the ashes at a burial or scattering ceremony. If you are weighing the practical side, our guide to <a href="/guides/what-to-do-with-pet-ashes/">what to do with pet ashes</a> covers nine options, including the legal details.</p>'),

    # 8. cat-sympathy-gifts -> what-to-say（What to write on the note 段）
    ("guides/cat-sympathy-gifts/index.html",
     "<h2>What to write on the note</h2>",
     '<p>Short on words? Our <a href="/guides/what-to-say-when-someones-pet-dies/">what to say when someone\'s pet dies</a> guide has ready-to-use messages for a card or text — plus the things never to say.</p>'),

    # 9. dog-sympathy-gifts -> what-to-say
    ("guides/dog-sympathy-gifts/index.html",
     "<h2>What to write on the note</h2>",
     '<p>Need the right words? Our <a href="/guides/what-to-say-when-someones-pet-dies/">what to say when someone\'s pet dies</a> guide has ready-to-use messages for a card or text — plus the things never to say.</p>'),

    # 10. what-to-do-with-pet-ashes -> cat-memorial-ideas & dog-memorial-ideas
    ("guides/what-to-do-with-pet-ashes/index.html",
     "<h2>First, know what you are holding</h2>",
     '<p>Looking for memorial ideas beyond the ashes themselves? Our <a href="/guides/cat-memorial-ideas/">cat memorial ideas</a> and <a href="/guides/dog-memorial-ideas/">dog memorial ideas</a> guides cover stones, suncatchers and keepsakes that give the loss a physical home.</p>'),

    # 11. unique-pet-memorial-gifts -> rainbow bridge + ashes
    ("guides/unique-pet-memorial-gifts/index.html",
     "<h2>What actually makes a pet memorial gift unique</h2>",
     '<p>Personal meaning matters more than novelty — a <a href="/guides/rainbow-bridge-poem/">Rainbow Bridge poem</a> printed on a keepsake or a small portion of ashes in memorial jewelry can be more one-of-a-kind than anything store-bought.</p>'),

    # 12. are-custom-pet-portraits-worth-it -> pet-memorial-gift-ideas
    ("guides/are-custom-pet-portraits-worth-it/index.html",
     "<h2>When it is not worth it</h2>",
     '<p>Still deciding? Our <a href="/guides/pet-memorial-gift-ideas/">pet memorial gift ideas guide</a> compares portraits with stones, suncatchers and other keepsakes by cost and meaning.</p>'),
]

for f, anchor, insert in patches:
    h = open(f, encoding="utf-8").read()
    # 幂等：已插入则跳过
    link = re.search(r'href="([^"]+)"', insert).group(1)
    if link in h:
        print("SKIP (link exists):", f, link)
        continue
    assert anchor in h, f"ANCHOR MISSING: {f} :: {anchor}"
    h = h.replace(anchor, anchor + "\n" + insert, 1)
    open(f, "w", encoding="utf-8").write(h)
    print("OK:", f, "->", link)
