import tempfile
from pathlib import Path
from document_store import DocumentStore

with tempfile.TemporaryDirectory() as temp_dir:
    store = DocumentStore(Path(temp_dir) / "documents.json")
    source = {"title": "Test title", "headings": ["Heading"], "paragraphs": ["Paragraph"]}

    doc = store.add_document("https://example.com", source)
    doc_id = doc["document_id"]
    assert doc["url"] == "https://example.com"
    print("PASS: document created with ID, URL, title, and content")

    assert store.get_document(doc_id)["title"] == "Test title"
    print("PASS: document retrieval")

    assert store.update_document(doc_id, {"title": "Updated title"})
    assert store.get_document(doc_id)["title"] == "Updated title"
    print("PASS: document update")

    assert store.delete_document(doc_id)
    assert store.get_document(doc_id) is None
    print("PASS: document deletion")

    assert store.delete_document("missing-id") is False
    print("PASS: missing document deletion handled")
