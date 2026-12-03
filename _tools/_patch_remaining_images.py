import re, os

# 每页：主图(h1后lead段后) + 次图(第一个h2后)
plan = {
    "guides/dog-sympathy-gifts/index.html": [
        ("/images/reviews/customer-review-corgi.webp", "Real customer dog memorial keepsake made from a Corgi photo"),
        ("/images/products/custom-pet-wind-chime/natural-silver-photo.webp", "Personalized pet memorial wind chime with pet photo"),
    ],
    "guides/cat-sympathy-gifts/index.html": [
        ("/images/reviews/customer-review-ragdoll.webp", "Real customer cat memorial keepsake made from a Ragdoll photo"),
        ("/images/products/custom-pet-window-suncatcher/pet-portrait.webp", "Custom cat portrait suncatcher for a window"),
    ],
    "guides/what-to-do-with-pet-ashes/index.html": [
        ("/images/products/pet-cremation-urn/black-lifestyle.webp", "Pet cremation urn in a home memorial setting"),
        ("/images/products/pet-memorial-offering-set/set-layout.webp", "Pet memorial offering set for a farewell ritual"),
    ],
    "guides/rainbow-bridge-poem/index.html": [
        ("/images/products/pet-memorial-offering-set/rainbow-bridge.webp", "Rainbow Bridge memorial offering set"),
        ("/images/reviews/customer-review-white-lab.webp", "Real customer memorial keepsake made from a dog photo"),
    ],
    "guides/unique-pet-memorial-gifts/index.html": [
        ("/images/reviews/customer-review-white-lab.webp", "One-of-a-kind handmade pet memorial keepsake from a customer photo"),
        ("/images/product-2.webp", "Custom handmade pet keepsake made from a photo"),
    ],
}

for f, imgs in plan.items():
    h = open(f, encoding="utf-8").read()
    if h.count("<img") >= 2:
        print("SKIP (has imgs):", f); continue
    # 主图插在 h1 后第一个 </p> 之后
    m = re.search(r"<h1[^>]*>.*?</h1>", h, re.S)
    assert m, f"no h1: {f}"
    p_end = h.find("</p>", m.end())
    assert p_end != -1, f"no p after h1: {f}"
    pos = p_end + 4
    src, alt = imgs[0]
    assert os.path.exists("." + src), f"missing file: {src}"
    img1 = f'<img src="{src}" alt="{alt}" loading="lazy" width="800" height="600">'
    h = h[:pos] + "\n" + img1 + h[pos:]
    # 次图插在第一个 <h2 之后（main 内）
    m2 = re.search(r"<h2[^>]*>", h[pos:])
    assert m2, f"no h2: {f}"
    pos2 = pos + m2.end()
    src2, alt2 = imgs[1]
    assert os.path.exists("." + src2), f"missing file: {src2}"
    img2 = f'<img src="{src2}" alt="{alt2}" loading="lazy" width="800" height="600">'
    h = h[:pos2] + "\n" + img2 + h[pos2:]
    open(f, "w", encoding="utf-8").write(h)
    print("OK:", os.path.basename(os.path.dirname(f)), "imgs=", h.count("<img"))
