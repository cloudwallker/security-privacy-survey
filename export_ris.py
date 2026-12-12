"""Export the local paper catalog in RIS format for reference managers."""
import argparse
import json
from pathlib import Path


EVIDENCE = ("title", "abstract", "fulltext")


def matches(paper, years, domain, minimum):
    if years and paper["index_year"] not in years:
        return False
    if domain and domain not in (paper["primary_domain"], *paper["related_domains"]):
        return False
    return EVIDENCE.index(paper["evidence_level"]) >= EVIDENCE.index(minimum)


def format_reference(paper):
    fields = [
        ("TY", "GEN"), ("ID", paper["paper_id"]), ("TI", paper["title"]),
        ("UR", paper["source_url"]),
        ("N1", f'Catalog index year: {paper["index_year"]}. Evidence: {paper["evidence_level"]}.'),
    ]
    domains = dict.fromkeys([paper["primary_domain"], *paper["related_domains"]])
    fields.extend(("KW", domain) for domain in domains)
    lines = [f"{tag}  - {' '.join(value.splitlines())}" for tag, value in fields]
    return "\n".join([*lines, "ER  -", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="catalog IDs in export order (default: entire catalog)")
    parser.add_argument("--output", type=Path, required=True, help="destination .ris file")
    parser.add_argument("--index-year", type=int, action="append", help="catalog year (repeat for multiple years)")
    parser.add_argument("--domain", help="exact primary or related domain label from bibliography.json")
    parser.add_argument("--min-evidence", choices=EVIDENCE, default="title", help="minimum evidence level")
    args = parser.parse_args()
    if args.domain is not None:
        args.domain = args.domain.strip()
        if not args.domain:
            parser.error("--domain cannot be blank")
    if args.output.suffix.lower() != ".ris":
        parser.error("--output must name a .ris file")
    catalog = json.loads(Path(__file__).with_name("bibliography.json").read_text(encoding="utf-8"))
    if args.ids:
        by_id = {paper["paper_id"].casefold(): paper for paper in catalog}
        keys = dict.fromkeys(item.casefold() for item in args.ids)
        missing = [item for item in keys if item not in by_id]
        if missing:
            parser.error("unknown catalog IDs: " + ", ".join(missing))
        catalog = [by_id[key] for key in keys]
    catalog = [paper for paper in catalog
               if matches(paper, args.index_year, args.domain, args.min_evidence)]
    if not catalog:
        parser.error("no papers match the selected filters")
    references = "\n".join(format_reference(paper) for paper in catalog)
    try:
        args.output.write_text(references, encoding="utf-8")
    except OSError as exc:
        parser.error(f"cannot write RIS file: {exc}")


if __name__ == "__main__":
    main()
