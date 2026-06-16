import datetime
import json
from pathlib import Path

import openpyxl


WORKBOOK_PATH = Path("sources-workbook.xlsx")
OUTPUT_PATH = Path("assets/sources-data.js")


def clean(value):
    if value is None:
        return ""
    if isinstance(value, datetime.datetime):
        return value.date().isoformat()
    if isinstance(value, datetime.date):
        return value.isoformat()
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    if isinstance(value, int):
        return str(value)
    return str(value).strip()


def number(value):
    text = clean(value).replace(",", "")
    try:
        return int(float(text)) if text else 0
    except ValueError:
        return 0


def worksheet_rows(workbook, sheet_name):
    worksheet = workbook[sheet_name]
    values = list(worksheet.iter_rows(values_only=True))
    headers = [clean(header) for header in values[0]]
    return [
        dict(zip(headers, row))
        for row in values[1:]
        if any(cell is not None and clean(cell) for cell in row)
    ]


def build_sources(workbook):
    sources = []
    for row in worksheet_rows(workbook, "sollomy_sources"):
        source = {
            "id": clean(row.get("source_id")),
            "agency": clean(row.get("agency")),
            "jurisdiction": clean(row.get("jurisdiction")),
            "orgType": clean(row.get("org_type")),
            "domain": clean(row.get("domain")),
            "baseUrl": clean(row.get("base_url")),
            "documents": number(row.get("documents_scraped")),
            "pdfs": number(row.get("pdf_docs")),
        }
        if source["agency"] and source["baseUrl"]:
            sources.append(source)
    return sources


def build_documents(workbook):
    documents = []
    for row in worksheet_rows(workbook, "sollomy_documents"):
        document = {
            "id": clean(row.get("doc_id")),
            "sourceId": clean(row.get("source_id")),
            "agency": clean(row.get("agency")),
            "docType": clean(row.get("doc_type")),
            "sourceUrl": clean(row.get("source_url")),
            "languages": clean(row.get("official_langs")),
            "firstSeen": clean(row.get("first_seen")),
            "lastSeen": clean(row.get("last_seen")),
        }
        if document["agency"] and document["sourceUrl"]:
            documents.append(document)
    return documents


def main():
    workbook = openpyxl.load_workbook(WORKBOOK_PATH, data_only=True)
    payload = {
        "sources": build_sources(workbook),
        "documents": build_documents(workbook),
    }
    OUTPUT_PATH.write_text(
        "window.SOLLOMY_SOURCES_DATA = "
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        + ";\n",
        encoding="utf-8",
    )
    print(
        f"Generated {OUTPUT_PATH} with "
        f"{len(payload['sources'])} sources and {len(payload['documents'])} documents."
    )


if __name__ == "__main__":
    main()
