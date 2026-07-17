import os
import glob
import re

html_files = glob.glob('*.html')

favicon_regex = re.compile(
    r'<link rel="icon" href="img/favicon\.ico".*?>\s*'
    r'<link rel="icon" href="img/favicon-32x32\.png".*?>\s*'
    r'<link rel="icon" href="img/favicon-16x16\.png".*?>\s*'
    r'<link rel="apple-touch-icon" href="img/apple-touch-icon\.png">',
    re.IGNORECASE | re.DOTALL
)

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace logo png with svg and increase height to 40
    content = content.replace(
        '<img src="img/logo-icon.png" alt="Brand Logo" height="36" class="brand-logo-icon">',
        '<img src="img/logo-icon.svg" alt="Brand Logo" height="42" class="brand-logo-icon">'
    )
    content = content.replace(
        '<img src="img/logo-icon.png" alt="AlexCopy Logo" height="36" class="brand-logo-icon">',
        '<img src="img/logo-icon.svg" alt="Brand Logo" height="42" class="brand-logo-icon">'
    )

    # Replace favicons
    svg_favicon = '<link rel="icon" href="img/logo-icon.svg" type="image/svg+xml">\n  <link rel="apple-touch-icon" href="img/apple-touch-icon.png">'
    content = favicon_regex.sub(svg_favicon, content)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {filepath}")

# Update CSS
css_file = 'css/global.css'
with open(css_file, 'r', encoding='utf-8') as f:
    css_content = f.read()

css_content = css_content.replace('height: 36px;', 'height: 42px;')

with open(css_file, 'w', encoding='utf-8') as f:
    f.write(css_content)
print("Updated css/global.css")
