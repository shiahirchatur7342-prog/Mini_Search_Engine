import tempfile
from pathlib import Path
from unittest.mock import patch
from crawler import fetch_page
from extractor import extract_content
from document_store import DocumentStore

HTML = """<html><head><title>Integrated NovaSearch</title></head>
<body><h1>Integration Heading</h1><p>Integration paragraph.</p></body></html>"""

class FakeResponse:
    status_code = 200
    text = HTML

with tempfile.TemporaryDirectory() as temp_dir:
    store = DocumentStore(Path(temp_dir) / "documents.json")
    with patch("crawler.requests.get", return_value=FakeResponse()):
        html = fetch_page("https://example.com")
    assert html == HTML
    extracted = extract_content(html)
    document = store.add_document("https://example.com", extracted)
    saved = store.get_document(document["document_id"])
    assert saved["title"] == "Integrated NovaSearch"
    assert saved["content"]["headings"] == ["Integration Heading"]
    assert saved["content"]["paragraphs"] == ["Integration paragraph."]
    print("PASS: crawler -> extractor -> document store integration")
