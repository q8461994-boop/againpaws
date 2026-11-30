import re, json

# ---------- pet-memorial-gift-ideas: add 3 images + FAQ section + FAQPage schema ----------
p = "guides/pet-memorial-gift-ideas/index.html"
h = open(p, encoding="utf-8").read()

# images
anchors = [
    ("<h1>10 Pet Memorial Gift Ideas</h1>",
     '<img src="/images/reviews/customer-review-ragdoll.webp" alt="Real customer handmade pet memorial keepsake made from a photo" loading="lazy" width="800" height="600">'),
    ("<h2>1. A custom needle-felted portrait from a photo</h2>",
     '<img src="/images/product-1.webp" alt="Handmade needle-felted pet portrait keepsake from a customer photo" loading="lazy" width="800" height="600">'),
    ("<h2>4. A memorial stone or garden marker</h2>",
     '<img src="/images/products/pet-memorial-garden-stone/companion.webp" alt="Engraved pet memorial garden stone marker" loading="lazy" width="800" height="600">'),
]
for a, img in anchors:
    assert a in h, f"anchor missing: {a}"
    h = h.replace(a, a + "\n" + img, 1)

# FAQ section before </div></div></section></main>
faq_html = '''<h2>Frequently asked</h2>
<div class="faq-item"><h2>What is the best pet memorial gift?</h2><p>The best gift is specific to the pet: a keepsake made from their actual photo, a garden stone engraved with their name, or a window suncatcher where they loved to sit. Generic sympathy gifts rarely comfort the way a personal tribute does.</p></div>
<div class="faq-item"><h2>How much do pet memorial gifts cost?</h2><p>Options exist at every budget — a framed photo with an engraved mat runs $30–60, garden stones and suncatchers $40–100, and handmade felted portraits $87–477 depending on size.</p></div>
<div class="faq-item"><h2>Can I get a memorial gift if I only have old photos?</h2><p>Yes. Makers work from phone photos all the time, including old or slightly blurry ones. Send what you have and ask honestly what is possible before paying.</p></div>
<div class="faq-item"><h2>When should you send a pet memorial gift?</h2><p>Within the first two weeks is thoughtful, but there is no deadline — grief has no schedule. A gift arriving months later can mean just as much, especially around the anniversary of the loss.</p></div>'''
end = "</div></div></section></main>"
assert end in h
h = h.replace(end, faq_html + "\n" + end, 1)

# FAQPage schema: append object to existing top-level array
blocks = re.findall(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S)
assert len(blocks) == 1
tag_open, body, tag_close = blocks[0]
data = json.loads(body)
faq_schema = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "What is the best pet memorial gift?",
         "acceptedAnswer": {"@type": "Answer", "text": "The best gift is specific to the pet: a keepsake made from their actual photo, a garden stone engraved with their name, or a window suncatcher where they loved to sit. Generic sympathy gifts rarely comfort the way a personal tribute does."}},
        {"@type": "Question", "name": "How much do pet memorial gifts cost?",
         "acceptedAnswer": {"@type": "Answer", "text": "Options exist at every budget — framed photos run $30–60, garden stones and suncatchers $40–100, and handmade felted portraits $87–477 depending on size."}},
        {"@type": "Question", "name": "Can I get a memorial gift if I only have old photos?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes. Makers work from phone photos all the time, including old or slightly blurry ones. Send what you have and ask honestly what is possible before paying."}},
        {"@type": "Question", "name": "When should you send a pet memorial gift?",
         "acceptedAnswer": {"@type": "Answer", "text": "Within the first two weeks is thoughtful, but there is no deadline — grief has no schedule. A gift arriving months later can mean just as much, especially around the anniversary of the loss."}},
    ],
}
data.append(faq_schema)
new_block = tag_open + json.dumps(data, ensure_ascii=False, indent=2) + tag_close
h = h.replace(tag_open + body + tag_close, new_block, 1)
open(p, "w", encoding="utf-8").write(h)
print("pet page: imgs", h.count("<img"), "| FAQ schema:", "FAQPage" in h)

# ---------- dog-memorial-ideas: add 3 images ----------
p2 = "guides/dog-memorial-ideas/index.html"
h2 = open(p2, encoding="utf-8").read()
anchors2 = [
    ("<h2>Yard and garden memorials</h2>",
     '<img src="/images/products/pet-memorial-garden-stone/companion.webp" alt="Engraved dog memorial garden stone for the yard" loading="lazy" width="800" height="600">'),
    ("<h2>Keepsakes made from photos</h2>",
     '<img src="/images/reviews/customer-review-corgi.webp" alt="Real customer handmade dog memorial keepsake from a Corgi photo" loading="lazy" width="800" height="600">'),
    ("<h2>For their ashes</h2>",
     '<img src="/images/products/pet-cremation-urn/black-lifestyle.webp" alt="Pet cremation urn displayed in a home memorial setting" loading="lazy" width="800" height="600">'),
]
for a, img in anchors2:
    assert a in h2, f"anchor missing: {a}"
    h2 = h2.replace(a, a + "\n" + img, 1)
open(p2, "w", encoding="utf-8").write(h2)
print("dog page: imgs", h2.count("<img"))
