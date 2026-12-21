import json
import uuid
from pathlib import Path


class DocumentStore:
    """Small JSON-backed document store for NovaSearch."""
    def __init__(self, file_path="data/documents.json"):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self._save({})

    def _load(self):
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, dict):
                raise ValueError("Document database must contain a JSON object")
            return data
        except json.JSONDecodeError as exc:
            raise ValueError(f"Document database contains invalid JSON: {exc}") from exc

    def _save(self, documents):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(documents, file, ensure_ascii=False, indent=2)

    def add_document(self, url, extracted):
        if not isinstance(url, str) or not url.strip():
            raise ValueError("url must be a non-empty string")
        if not isinstance(extracted, dict):
            raise ValueError("extracted content must be a dictionary")
        document_id = str(uuid.uuid4())
        document = {
            "document_id": document_id,
            "url": url.strip(),
            "title": extracted.get("title", ""),
            "content": {
                "headings": list(extracted.get("headings", [])),
                "paragraphs": list(extracted.get("paragraphs", []))
            }
        }
        documents = self._load()
        documents[document_id] = document
        self._save(documents)
        return document

    def get_document(self, document_id):
        return self._load().get(document_id)

    def get_all_documents(self):
        return list(self._load().values())

    def update_document(self, document_id, updates):
        documents = self._load()
        if document_id not in documents:
            return False
        allowed = {"url", "title", "content"}
        for key, value in updates.items():
            if key in allowed:
                documents[document_id][key] = value
        self._save(documents)
        return True

    def delete_document(self, document_id):
        documents = self._load()
        if document_id not in documents:
            return False
        del documents[document_id]
        self._save(documents)
        return True
