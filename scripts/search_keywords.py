"""Index scientific catalogue keywords without displaying metadata paragraphs."""
import json
import re
from pathlib import Path
from mkdocs.plugins import event_priority


@event_priority(-100)
def on_post_build(config):
    path = Path(config.site_dir) / "search/search_index.json"
    index = json.loads(path.read_text())
    records = json.loads((Path(config.docs_dir) / "data/catalog-records.json").read_text())["records"]
    by_location = {doc["location"]: doc for doc in index["docs"]}
    for record in records:
        if not record["link"].startswith("records/"):
            continue
        location = "catalog/" + record["link"].replace(".md", "/")
        doc = by_location[location]
        keywords = " · ".join(record["keywords"])
        doc["text"] += " " + keywords
        # Record H1s are TeX; show the plain Unicode catalogue title in search results.
        doc["title"] = record["title"]
        # Titles name the construction; the CKP/HLM source label is a search tag,
        # so a query such as "CKP-702" still ranks its record first.
        if re.fullmatch(r"(?:CKP|HLM)-\d+", record["id"]):
            doc["tags"] = [record["id"]]
    for doc in index["docs"]:
        # Search snippets are plain text: drop inline/display math delimiters.
        for delimiter in ("\\(", "\\)", "\\[", "\\]"):
            doc["text"] = doc["text"].replace(delimiter, "")
            doc["title"] = doc["title"].replace(delimiter, "")
    path.write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")))
