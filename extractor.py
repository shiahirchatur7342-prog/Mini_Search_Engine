from bs4 import BeautifulSoup


def extract_content(html):
    """Extract page title, headings, and paragraphs from HTML."""
    if not isinstance(html, str) or not html.strip():
        raise ValueError("html must be a non-empty string")

    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("title")
    title = title_tag.get_text(" ", strip=True) if title_tag else ""

    headings = [tag.get_text(" ", strip=True) for tag in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]) ]
    paragraphs = [tag.get_text(" ", strip=True) for tag in soup.find_all("p")]

    return {"title": title, "headings": [x for x in headings if x], "paragraphs": [x for x in paragraphs if x]}
