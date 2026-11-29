import json
from pathlib import Path

root = Path(r"c:\Users\Admin\Desktop\ravvad-makkah-enterprise-fixed\ravvad-pure-html-css-js")
public = root / "public"

def write_json(path: Path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

categories = [
    {"slug": "abayas", "name": "Abayas", "tagline": "Refined layering for everyday movement.", "cover": "https://images.unsplash.com/photo-1529139574466-a303027c1d8b?auto=format&fit=crop&w=1200&q=80"},
    {"slug": "kaftans", "name": "Kaftans", "tagline": "Fluid silhouettes with an effortless finish.", "cover": "https://images.unsplash.com/photo-1496747611176-843222e1e57c?auto=format&fit=crop&w=1200&q=80"},
    {"slug": "thobes", "name": "Thobes", "tagline": "Clean tailoring for city days and evenings.", "cover": "https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=1200&q=80"},
    {"slug": "linen", "name": "Linen Sets", "tagline": "Lightweight essentials for warm days.", "cover": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=1200&q=80"},
    {"slug": "accessories", "name": "Accessories", "tagline": "Soft finishing details that complete the look.", "cover": "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=1200&q=80"},
]

products = [
    {
        "id": "rvd-101",
        "sku": "RVD-AB-101",
        "name": "Makkah Soft Abaya",
        "category": "abayas",
        "tags": ["bestseller", "everyday"],
        "price": 6200,
        "compareAt": 7800,
        "currency": "USD",
        "rating": 4.8,
        "reviewCount": 116,
        "stock": 30,
        "isNew": True,
        "isFlashSale": False,
        "colors": [{"name": "Stone", "hex": "#d7d0c6"}, {"name": "Ink", "hex": "#1e2329"}],
        "sizes": ["XS", "S", "M", "L", "XL"],
        "images": ["https://images.unsplash.com/photo-1529139574466-a303027c1d8b?auto=format&fit=crop&w=1200&q=80"],
        "description": "A softly structured abaya with clean lines, a relaxed drape, and a polished finish for daily elegance.",
        "specs": {"material": "Linen viscose blend", "fit": "Relaxed", "origin": "Saudi Arabia"},
        "related": ["rvd-102", "rvd-105"],
    },
    {
        "id": "rvd-102",
        "sku": "RVD-AB-102",
        "name": "Noura Everyday Abaya",
        "category": "abayas",
        "tags": ["minimal", "classic"],
        "price": 5800,
        "compareAt": 7100,
        "currency": "USD",
        "rating": 4.7,
        "reviewCount": 93,
        "stock": 22,
        "isNew": False,
        "isFlashSale": False,
        "colors": [{"name": "Sand", "hex": "#d9c7b5"}, {"name": "Black", "hex": "#171717"}],
        "sizes": ["S", "M", "L", "XL"],
        "images": ["https://images.unsplash.com/photo-1496747611176-843222e1e57c?auto=format&fit=crop&w=1200&q=80"],
        "description": "Thoughtful layering for city movement with a clean neckline and effortless falling silhouette.",
        "specs": {"material": "Crepe cotton blend", "fit": "Straight", "origin": "Makkah"},
        "related": ["rvd-101", "rvd-106"],
    },
    {
        "id": "rvd-103",
        "sku": "RVD-KF-101",
        "name": "Safa Flow Kaftan",
        "category": "kaftans",
        "tags": ["event", "premium"],
        "price": 6800,
        "compareAt": 8600,
        "currency": "USD",
        "rating": 4.9,
        "reviewCount": 77,
        "stock": 18,
        "isNew": True,
        "isFlashSale": False,
        "colors": [{"name": "Pearl", "hex": "#f3efe9"}, {"name": "Cocoa", "hex": "#6a4a3d"}],
        "sizes": ["XS", "S", "M", "L", "XL"],
        "images": ["https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=1200&q=80"],
        "description": "An elegant kaftan with a fluid drape and a soft finish designed for elevated movement.",
        "specs": {"material": "Silk-touch viscose", "fit": "Flowing", "origin": "Dubai"},
        "related": ["rvd-104", "rvd-110"],
    },
    {
        "id": "rvd-104",
        "sku": "RVD-KF-102",
        "name": "Lina Evening Kaftan",
        "category": "kaftans",
        "tags": ["new", "glow"],
        "price": 7300,
        "compareAt": 9100,
        "currency": "USD",
        "rating": 4.8,
        "reviewCount": 65,
        "stock": 20,
        "isNew": True,
        "isFlashSale": False,
        "colors": [{"name": "Champagne", "hex": "#ead7c2"}, {"name": "Moss", "hex": "#5d6958"}],
        "sizes": ["S", "M", "L", "XL"],
        "images": ["https://images.unsplash.com/photo-1487412720507-e7ab37603c6f?auto=format&fit=crop&w=1200&q=80"],
        "description": "A graceful evening kaftan with subtle movement and a softly tailored neckline.",
        "specs": {"material": "Modal satin blend", "fit": "Relaxed drape", "origin": "Jordan"},
        "related": ["rvd-103", "rvd-109"],
    },
    {
        "id": "rvd-105",
        "sku": "RVD-TH-101",
        "name": "Areeb City Thobe",
        "category": "thobes",
        "tags": ["classic", "bestseller"],
        "price": 7600,
        "compareAt": 9300,
        "currency": "USD",
        "rating": 4.9,
        "reviewCount": 142,
        "stock": 28,
        "isNew": False,
        "isFlashSale": False,
        "colors": [{"name": "Sand", "hex": "#d6c2a8"}, {"name": "Charcoal", "hex": "#2b2d31"}],
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "images": ["https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=1200&q=80"],
        "description": "Tailored for everyday comfort with a clean finish, breathable fabric, and quiet confidence.",
        "specs": {"material": "Cotton twill", "fit": "Tailored", "origin": "Saudi Arabia"},
        "related": ["rvd-101", "rvd-107"],
    },
    {
        "id": "rvd-107",
        "sku": "RVD-LN-101",
        "name": "Noor Linen Set",
        "category": "linen",
        "tags": ["summer", "easy"],
        "price": 5400,
        "compareAt": 6900,
        "currency": "USD",
        "rating": 4.8,
        "reviewCount": 98,
        "stock": 35,
        "isNew": True,
        "isFlashSale": False,
        "colors": [{"name": "Ivory", "hex": "#f5f0e8"}, {"name": "Oat", "hex": "#d2b792"}],
        "sizes": ["XS", "S", "M", "L", "XL"],
        "images": ["https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=1200&q=80"],
        "description": "A breathable linen pairing with a relaxed shape for warm afternoons and easy city days.",
        "specs": {"material": "European linen", "fit": "Relaxed", "origin": "Spain"},
        "related": ["rvd-105", "rvd-111"],
    },
    {
        "id": "rvd-109",
        "sku": "RVD-AC-101",
        "name": "Qamar Silk Scarf",
        "category": "accessories",
        "tags": ["accessory", "gift"],
        "price": 2100,
        "compareAt": 2800,
        "currency": "USD",
        "rating": 4.7,
        "reviewCount": 61,
        "stock": 51,
        "isNew": False,
        "isFlashSale": False,
        "colors": [{"name": "Rose", "hex": "#c28b8b"}, {"name": "Cedar", "hex": "#8d6f62"}],
        "sizes": ["One Size"],
        "images": ["https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=1200&q=80"],
        "description": "A light silk scarf to soften layered outfits and complete a refined look.",
        "specs": {"material": "Silk blend", "fit": "One size", "origin": "Italy"},
        "related": ["rvd-103", "rvd-116"],
    },
    {
        "id": "rvd-110",
        "sku": "RVD-AC-102",
        "name": "Sultana Leather Tote",
        "category": "accessories",
        "tags": ["everyday", "premium"],
        "price": 3900,
        "compareAt": 5200,
        "currency": "USD",
        "rating": 4.8,
        "reviewCount": 82,
        "stock": 24,
        "isNew": True,
        "isFlashSale": False,
        "colors": [{"name": "Camel", "hex": "#b98a5d"}, {"name": "Black", "hex": "#18191a"}],
        "sizes": ["One Size"],
        "images": ["https://images.unsplash.com/photo-1521572267360-ee0c2909d518?auto=format&fit=crop&w=1200&q=80"],
        "description": "A compact everyday tote with polished detailing and enough room for essentials on the move.",
        "specs": {"material": "Italian leather", "fit": "One size", "origin": "Turkey"},
        "related": ["rvd-103", "rvd-109"],
    },
    {
        "id": "rvd-116",
        "sku": "RVD-AB-104",
        "name": "Zafra Minimal Abaya",
        "category": "abayas",
        "tags": ["everyday", "clean"],
        "price": 6000,
        "compareAt": 7600,
        "currency": "USD",
        "rating": 4.7,
        "reviewCount": 84,
        "stock": 33,
        "isNew": False,
        "isFlashSale": False,
        "colors": [{"name": "Almond", "hex": "#d7c0a8"}, {"name": "Graphite", "hex": "#2a2f34"}],
        "sizes": ["S", "M", "L", "XL"],
        "images": ["https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?auto=format&fit=crop&w=1200&q=80"],
        "description": "A minimal abaya with balanced line work and a clean tailored front for everyday elegance.",
        "specs": {"material": "Cotton satin blend", "fit": "Minimal", "origin": "Jeddah"},
        "related": ["rvd-101", "rvd-111"],
    }
]

write_json(public / "data" / "categories.json", categories)
write_json(public / "data" / "products.json", products)

about_html = '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <meta name="theme-color" content="#050505" />
    <meta name="robots" content="index,follow" />
    <title>About Ravvad — Premium modest essentials from Makkah</title>
    <meta
      name="description"
      content="Ravvad creates refined modest essentials inspired by everyday elegance and modern city life in Makkah, Saudi Arabia."
    />
    <meta property="og:site_name" content="Ravvad" />
    <meta property="og:title" content="About Ravvad — Premium modest essentials from Makkah" />
    <meta property="og:description" content="Ravvad creates refined modest essentials inspired by everyday elegance and modern city life in Makkah, Saudi Arabia." />
    <meta property="og:type" content="website" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="About Ravvad — Premium modest essentials from Makkah" />
    <meta name="twitter:description" content="Ravvad creates refined modest essentials inspired by everyday elegance and modern city life in Makkah, Saudi Arabia." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="css/reset.css" />
    <link rel="stylesheet" href="css/tokens.css" />
    <link rel="stylesheet" href="css/base.css" />
    <link rel="stylesheet" href="css/layout.css" />
    <link rel="stylesheet" href="css/components.css" />
    <link rel="stylesheet" href="css/pages.css" />
    <link rel="stylesheet" href="css/custom.css" />
  </head>
  <body data-page="about">
    <div id="site-shell-top"></div>
    <main id="main" class="container page">
      <header class="page__head">
        <span class="tag">About</span>
        <h1>Thoughtful essentials for everyday life.</h1>
        <p>Ravvad is a modestwear label inspired by the rhythm of daily life in Makkah, Saudi Arabia.</p>
      </header>
      <section class="panel">
        <h2>Our concept</h2>
        <p>Ravvad was created to offer clothing that feels polished, comfortable, and modern without excess. We focus on refined silhouettes, premium fabrics, and pieces designed for movement, work, travel, and everyday ease.</p>
      </section>
      <section class="panel">
        <h2>What we care about</h2>
        <p>We care about clean design, natural comfort, and materials that hold up well across seasons. Every piece is built to feel considered and elevated without becoming over-designed or overly formal.</p>
      </section>
      <section class="panel">
        <h2>Operational standards</h2>
        <p>We are building a clear, dependable storefront with transparent product information, better product detail, and a consistent customer experience. Where claims are made about origin, material, or sourcing, they are kept realistic and easy to verify.</p>
      </section>
      <section class="panel">
        <h2>Contact</h2>
        <p>Use our <a href="contact.html">contact form</a> to ask questions, discuss product details, or reach out for support.</p>
      </section>
      <p style="margin-top: var(--space-5)"><a class="btn" href="products.html">Shop products</a></p>
    </main>
    <div id="site-shell-bottom"></div>
    <script type="module" src="js/app.js"></script>
  </body>
</html>
'''
(public / "about.html").write_text(about_html, encoding="utf-8")

search_html = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<meta name="theme-color" content="#050505"/>
<meta name="robots" content="index,follow"/>
<title>Search — Ravvad</title>
<meta name="description" content="Search the Ravvad collection for abayas, kaftans, linen sets, and elevated essentials."/>
<meta property="og:site_name" content="Ravvad"/>
<meta property="og:title" content="Search — Ravvad"/>
<meta property="og:description" content="Search the Ravvad collection for abayas, kaftans, linen sets, and elevated essentials."/>
<meta property="og:type" content="website"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="Search — Ravvad"/>
<meta name="twitter:description" content="Search the Ravvad collection for abayas, kaftans, linen sets, and elevated essentials."/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="css/reset.css"/>
<link rel="stylesheet" href="css/tokens.css"/>
<link rel="stylesheet" href="css/base.css"/>
<link rel="stylesheet" href="css/layout.css"/>
<link rel="stylesheet" href="css/components.css"/>
<link rel="stylesheet" href="css/pages.css"/>
<link rel="stylesheet" href="css/custom.css"/>
</head>
<body data-page="search">
<div id="site-shell-top"></div>
<main id="main" class="container page">
  <header class="page__head"><h1>Search</h1></header>
  <div class="field"><label for="q">Query</label>
    <input id="q" type="search" placeholder="abaya, scarf, linen set…" autocomplete="off"/></div>
  <p class="results-count" id="count" style="margin-top:var(--space-3)"></p>
  <div id="results" style="margin-top:var(--space-5)"></div>
</main>
<div id="site-shell-bottom"></div>
<script type="module" src="js/app.js"></script>
</body></html>
'''
(public / "search.html").write_text(search_html, encoding="utf-8")

print("catalog and copy fixed")
