from extractor import extract_content

html = """<!doctype html><html><head><title>NovaSearch Test Page</title></head>
<body><h1>Main Heading</h1><h2>Sub Heading</h2>
<p>First paragraph.</p><p>Second paragraph.</p></body></html>"""
result = extract_content(html)
assert result["title"] == "NovaSearch Test Page"
assert result["headings"] == ["Main Heading", "Sub Heading"]
assert result["paragraphs"] == ["First paragraph.", "Second paragraph."]
print("PASS: title, headings, and paragraphs extracted")

try:
    extract_content("")
except ValueError:
    print("PASS: empty HTML validation")
else:
    raise AssertionError("Empty HTML should raise ValueError")
