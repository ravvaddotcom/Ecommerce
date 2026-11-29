from pathlib import Path

replacements = {
    "â€”": "—",
    "â€“": "–",
    "â€™": "’",
    "â€˜": "‘",
    "â€œ": "“",
    "â€": "”",
    "â€¢": "•",
    "â†’": "→",
    "â†": "←",
    "â€¦": "…",
    "Â·": "·",
    "Â°": "°",
    "Â—": "—",
    "Â–": "–",
    "Â…": "…",
    "Ã©": "é",
    "Ã±": "ñ",
    "Ã¼": "ü",
    "Ã—": "×",
    "Â€": "€",
    "Â£": "£",
    "Â¢": "¢",
    "Â™": "™",
    "â€": "“",
    "â‚¬": "€",
    "Â" : "Â",
}

root = Path(r"c:\Users\Admin\Desktop\ravvad-makkah-enterprise-fixed\ravvad-pure-html-css-js\public")
count = 0
for path in sorted(root.rglob("*.html")):
    text = path.read_text(encoding="utf-8")
    updated = text
    for bad, good in replacements.items():
        updated = updated.replace(bad, good)
    if updated != text:
        path.write_text(updated, encoding="utf-8")
        count += 1

print(f"fixed mojibake in {count} HTML files")
