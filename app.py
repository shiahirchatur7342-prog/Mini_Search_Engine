from flask import Flask, render_template, request, redirect, url_for
from crawler import fetch_page
from extractor import extract_content
from document_store import DocumentStore
from urllib.parse import urlparse
import socket
import ipaddress

app = Flask(__name__)

store = DocumentStore()

websites = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "facebook": "https://www.facebook.com",
    "github": "https://www.github.com",
    "wikipedia": "https://www.wikipedia.org"
}


def is_safe_url(url):
    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return False

        if not parsed.hostname:
            return False

        addresses = socket.getaddrinfo(
            parsed.hostname, None, type=socket.SOCK_STREAM
        )

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global:
                return False

        return True

    except (ValueError, OSError):
        return False


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    search = ""

    if request.method == "POST":
        search = request.form.get("search", "").lower().strip()
        result = websites.get(search)

    return render_template(
        "index.html",
        result=result,
        search=search
    )


@app.route("/crawl", methods=["GET", "POST"])
def crawl():

    message = ""

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if not is_safe_url(url):
            message = "Invalid or unsafe website URL."

        else:
            html = fetch_page(url)

            if html is not None:

                extracted = extract_content(html)
                document = store.add_document(url, extracted)

                message = (
                    "Website Crawled Successfully! "
                    f"Document ID: {document['document_id']}"
                )

            else:
                message = "Crawling Failed!"

    return render_template("crawl.html", message=message)


@app.route("/documents")
def documents():

    all_documents = store.get_all_documents()

    return render_template(
        "documents.html",
        documents=all_documents,
        message=""
    )


@app.route("/delete/<document_id>", methods=["POST"])
def delete_document(document_id):

    deleted = store.delete_document(document_id)

    if deleted:
        message = "Document Deleted Successfully!"
    else:
        message = "Document Not Found!"

    return render_template(
        "documents.html",
        documents=store.get_all_documents(),
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)