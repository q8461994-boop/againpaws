import re

path = "guides/cat-memorial-ideas/index.html"
html = open(path, encoding="utf-8").read()

# 1) 首段后插一张真实猫客户评价图（英短）
anchor = "Here are twelve ideas, from window tributes to keepsakes made from photos, at every budget.</p>"
assert anchor in html, "intro anchor missing"
img1 = ('<img src="/images/reviews/customer-review-british-cat.webp" '
        'alt="Real customer memorial keepsake made from a British Shorthair cat photo" '
        'loading="lazy" width="800" height="600">')
html = html.replace(anchor, anchor + "\n" + img1, 1)

# 2) Garden 段后插 garden stone 产品图
anchor2 = "<h2>Garden and outdoor memorials</h2>"
assert anchor2 in html
img2 = ('<img src="/images/products/pet-memorial-garden-stone/forever.webp" '
        'alt="Personalized pet memorial garden stone for a cat" '
        'loading="lazy" width="800" height="600">')
html = html.replace(anchor2, anchor2 + "\n" + img2, 1)

# 3) Window suncatcher 段首插图（Window and indoor memorials）
anchor3 = "<h2>Window and indoor memorials</h2>"
assert anchor3 in html
img3 = ('<img src="/images/products/custom-pet-window-suncatcher/in-window.webp" '
        'alt="Custom cat memorial suncatcher hanging in a sunny window" '
        'loading="lazy" width="800" height="600">')
html = html.replace(anchor3, anchor3 + "\n" + img3, 1)

open(path, "w", encoding="utf-8").write(html)
print("imgs now:", html.count("<img"))
print("alt ok:", html.count('alt='))
