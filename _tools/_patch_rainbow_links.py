import re

# 给这些页补指向 rainbow-bridge-poem 的正文上下文链接（幂等）
patches = [
    # cat-memorial-ideas - Choosing between them 段
    ("guides/cat-memorial-ideas/index.html",
     "<h2>Choosing between them</h2>",
     '<p>Need words to go with the memorial? The <a href="/guides/rainbow-bridge-poem/">Rainbow Bridge poem</a> is the verse many cat owners turn to when a card feels too small for the loss.</p>'),
    # cat-sympathy-gifts - What to write on the note 段
    ("guides/cat-sympathy-gifts/index.html",
     "<h2>What to write on the note</h2>",
     '<p>Some people include a line from the <a href="/guides/rainbow-bridge-poem/">Rainbow Bridge poem</a> instead of writing their own — it says what most of us struggle to put into words.</p>'),
    # dog-sympathy-gifts - What to write on the note 段
    ("guides/dog-sympathy-gifts/index.html",
     "<h2>What to write on the note</h2>",
     '<p>A line from the <a href="/guides/rainbow-bridge-poem/">Rainbow Bridge poem</a> is a gentle option when your own words feel inadequate.</p>'),
    # what-to-do-with-pet-ashes - 1. Keep them at home in an urn 段
    ("guides/what-to-do-with-pet-ashes/index.html",
     "<h2>1. Keep them at home in an urn</h2>",
     '<p>Whatever you decide, some families print the <a href="/guides/rainbow-bridge-poem/">Rainbow Bridge poem</a> and place it where the ashes rest — a small ritual that helps.</p>'),
    # pet-sympathy-gift-etiquette - Is a pet sympathy gift appropriate 段
    ("guides/pet-sympathy-gift-etiquette/index.html",
     "<h2>Is a pet sympathy gift appropriate at all?</h2>",
     '<p>A printed card with the <a href="/guides/rainbow-bridge-poem/">Rainbow Bridge poem</a> is one of the safest choices — words that comfort without presuming to know how the person feels.</p>'),
    # are-custom-pet-portraits-worth-it - What you are really paying for 段
    ("guides/are-custom-pet-portraits-worth-it/index.html",
     "<h2>What you are really paying for</h2>",
     '<p>If the loss is very recent, a simple card with the <a href="/guides/rainbow-bridge-poem/">Rainbow Bridge poem</a> may bring more comfort than a portrait commissioned too soon.</p>'),
    # what-to-say - FAQ 或正文已有链接，跳过
]

for f, anchor, insert in patches:
    h = open(f, encoding="utf-8").read()
    if 'href="/guides/rainbow-bridge-poem/"' in h:
        print("SKIP (link exists):", f); continue
    assert anchor in h, f"ANCHOR MISSING: {f} :: {anchor}"
    h = h.replace(anchor, anchor + "\n" + insert, 1)
    open(f, "w", encoding="utf-8").write(h)
    print("OK:", f)
