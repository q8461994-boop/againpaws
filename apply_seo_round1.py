import json, re
import xml.etree.ElementTree as ET

def make_redirect_html(target_path):
    target_url = f"https://againpaws.vip{target_path}"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Redirecting | Again Paws</title>
<meta name="robots" content="noindex, follow"/>
<link rel="canonical" href="{target_url}"/>
<meta http-equiv="refresh" content="0; url={target_path}"/>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-KKE2MPQSCL"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-KKE2MPQSCL');
</script>
</head>
<body style="font:16px/1.6 system-ui,sans-serif;padding:48px;max-width:520px"><p>This page has moved. If you are not redirected, <a href="{target_path}">continue to {target_path}</a>.</p></body>
</html>
'''

# 1. 第一步：4 个薄重复页重定向至主目标页
redirects = {
    "personalized-pet-gift-from-photo/index.html": "/pet-memorial-gifts/",
    "custom-pet-keepsake-from-photo/index.html": "/pet-memorial-gifts/",
    "needle-felted-pet-memorial-gift/index.html": "/pet-memorial-gifts/",
    "guides/custom-needle-felted-pet-replica-from-photo/index.html": "/guides/best-photos-for-felted-pet/",
}
for path, target in redirects.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(make_redirect_html(target))

# 2. 第一步：rainbow-bridge-poem 设为 noindex, follow
with open("guides/rainbow-bridge-poem/index.html", "r", encoding="utf-8") as f:
    rb = f.read()
rb = rb.replace('<meta name="robots" content="index, follow"', '<meta name="robots" content="noindex, follow"', 1)
with open("guides/rainbow-bridge-poem/index.html", "w", encoding="utf-8") as f:
    f.write(rb)

# 3. 从 sitemap.xml 移除以上 5 个 URL
remove_urls = {
    "https://againpaws.vip/personalized-pet-gift-from-photo/",
    "https://againpaws.vip/custom-pet-keepsake-from-photo/",
    "https://againpaws.vip/needle-felted-pet-memorial-gift/",
    "https://againpaws.vip/guides/custom-needle-felted-pet-replica-from-photo/",
    "https://againpaws.vip/guides/rainbow-bridge-poem/",
}
with open("sitemap.xml", "r", encoding="utf-8") as f:
    sm = f.read()
for u in remove_urls:
    sm = re.sub(rf"\s*<url>\s*<loc>{re.escape(u)}</loc>.*?</url>", "", sm, flags=re.DOTALL)
with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sm)
ET.parse("sitemap.xml")

# 4. 第三步：cat-sympathy-gifts 新增缺口 FAQ（同步更新 JSON-LD）
cat_q = "What if I don't have a photo of their cat?"
cat_a = (
    "You do not need to ask a grieving owner for a photo right away — either save a clear front-facing shot from their social media or old texts, "
    "send a photo-free gesture now, or let them provide the photo later when they are ready. Most personalised keepsakes (such as a $31–37 suncatcher, "
    "$39 wind chime, or $87+ felted portrait) only need 1–3 clear photos showing the cat's face and coat markings, and because weeks two to four are often "
    "when cat owners feel most forgotten, waiting to confirm the photo does not hurt your timing. If you would rather not wait or search their feed, "
    "send a handwritten card naming the cat alongside the $23.50 garden stone with an empty photo window — they can slip in a favourite print themselves "
    "whenever they feel up to it."
)
with open("guides/cat-sympathy-gifts/index.html", "r", encoding="utf-8") as f:
    cat_html = f.read()
idx = cat_html.find('"What should I write in a card for someone whose cat died?"')
end_arr = cat_html.find("]", idx)
cat_html = (
    cat_html[:end_arr]
    + ',\n      {"@type": "Question", "name": ' + json.dumps(cat_q)
    + ', "acceptedAnswer": {"@type": "Answer", "text": ' + json.dumps(cat_a) + '}}\n    '
    + cat_html[end_arr:]
)
idx2 = cat_html.find('<div class="foot-cta">')
cat_html = cat_html[:idx2] + f'<div class="faq-item"><h2>{cat_q}</h2><p>{cat_a}</p></div>\n\n    ' + cat_html[idx2:]
with open("guides/cat-sympathy-gifts/index.html", "w", encoding="utf-8") as f:
    f.write(cat_html)

# 5. 第三步：pet-cremation-urn 补充体重换算（正文 + JSON-LD）
old_urn_a = "With 1100 ml of interior space it suits most cats and small to medium dogs. For larger pets, message us and we will advise."
new_urn_a = (
    "An 1,100 ml urn comfortably fits any cat and dogs up to about 60–65 lbs (27–30 kg) before cremation. "
    "Because pet cremation urns follow the standard 1 cubic inch per pound guideline — and 1,100 ml equals roughly 67 cubic inches — "
    "this interior easily holds the ashes of most cats and small-to-medium dogs with room for the inner ash bag. "
    "If your dog weighed over 65 lbs, message us before ordering so we can confirm whether a larger option is needed."
)
with open("pet-cremation-urn/index.html", "r", encoding="utf-8") as f:
    urn_html = f.read().replace(old_urn_a, new_urn_a)
with open("pet-cremation-urn/index.html", "w", encoding="utf-8") as f:
    f.write(urn_html)

# 6. 第三步：how-long-does-a-custom-pet-portrait-take 补充提前下单周期（正文 + JSON-LD）
old_hl_a = "Tell us the date in your first message. We will tell you honestly whether it fits the queue before you pay anything."
new_hl_a = (
    "Place your order at least 4 to 6 weeks before your target date (and 6 to 8 weeks ahead for November–December holiday gifts). "
    "Adding up the studio's five stages — photo review and design confirmation (2–4 days), needle-felting (2–4 weeks), final review (1–3 days), "
    "and tracked worldwide shipping (3–10 days) — gives a realistic door-to-door window of 3 to 6 weeks once your quote is approved. "
    "Share your exact date in your first message, and we will confirm whether the current queue fits before you pay."
)
with open("guides/how-long-does-a-custom-pet-portrait-take/index.html", "r", encoding="utf-8") as f:
    hl_html = f.read().replace(old_hl_a, new_hl_a)
with open("guides/how-long-does-a-custom-pet-portrait-take/index.html", "w", encoding="utf-8") as f:
    f.write(hl_html)

print("全部 9 个文件修改完成。")
