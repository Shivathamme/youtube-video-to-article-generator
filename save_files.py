"""
save_files.py
-------------
WHAT THIS FILE DOES:
    - Takes the webpage response from Gemini
    - Splits it into HTML, CSS, JavaScript
    - Saves each as separate file
    - Zips everything into website.zip

FROM YOUR ORIGINAL CODE (Screenshot 5):
    Line 231-238: saving index.html, style.css, script.js
    Line 240-243: creating website.zip
"""

import os
import zipfile


def save_website_files(response: str, output_dir: str = "output"):
    """
    Input  : response from Gemini (contains --html--, --css--, --js-- sections)
    Output : saves index.html, style.css, script.js, website.zip

    FROM YOUR CODE Lines 231-243 (Screenshot 5)
    """

    # Create output folder if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # File paths
    html_path = os.path.join(output_dir, 'index.html')
    css_path  = os.path.join(output_dir, 'style.css')
    js_path   = os.path.join(output_dir, 'script.js')
    zip_path  = os.path.join(output_dir, 'website.zip')

    # Save index.html (Screenshot 5, Line 231-232)
    with open(html_path, 'w', encoding='utf-8') as file:
        file.write(response.split('--html--')[1])

    # Save style.css (Screenshot 5, Line 234-235)
    with open(css_path, 'w', encoding='utf-8') as file:
        file.write(response.split('--css--')[1])

    # Save script.js (Screenshot 5, Line 237-238)
    with open(js_path, 'w', encoding='utf-8') as file:
        file.write(response.split('--js--')[1])

    # Zip all files (Screenshot 5, Lines 240-243)
    with zipfile.ZipFile(zip_path, 'w') as zip:
        zip.write(html_path, 'index.html')
        zip.write(css_path,  'style.css')
        zip.write(js_path,   'script.js')

    print(f"✅ Files saved in '{output_dir}' folder:")
    print(f"   → index.html")
    print(f"   → style.css")
    print(f"   → script.js")
    print(f"   → website.zip")

    return zip_path
