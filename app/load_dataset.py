import json
from pathlib import Path

from models import ArticleRecord


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "raw" / "articles.json"


def load_raw_json(path: Path):
    """Load and return JSON content from the provided file path."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_dataset(items: list[dict]):
    """Validate raw article dictionaries and collect valid records and errors.

    Returns a tuple of:
    - valid_articles: list of validated ArticleRecord objects
    - errors: list of error dictionaries with index, id, and message
    """
    valid_articles = []
    errors = []
    seen_ids = set()

    for index, item in enumerate(items, start=1):
        try:
            article = ArticleRecord(**item)

            if article.id in seen_ids:
                raise ValueError(f"duplicate id: {article.id}")

            seen_ids.add(article.id)
            valid_articles.append(article)
        except Exception as exc:
            errors.append(
                {
                    "index": index,
                    "id": item.get("id"),
                    "error": str(exc),
                }
            )

    return valid_articles, errors


def main() -> None:
    """Run dataset loading and validation, then print a short report."""
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    raw_items = load_raw_json(DATASET_PATH)

    if not isinstance(raw_items, list):
        raise ValueError("articles.json must contain a JSON array")

    valid_articles, errors = validate_dataset(raw_items)

    print(f"Dataset path: {DATASET_PATH}")
    print(f"Total records: {len(raw_items)}")
    print(f"Valid records: {len(valid_articles)}")
    print(f"Invalid records: {len(errors)}")

    if valid_articles:
        sample = valid_articles[0]
        print("\nFirst valid record:")
        print(f"- id: {sample.id}")
        print(f"- title: {sample.title}")
        print(f"- topic: {sample.topic}")

    if errors:
        print("\nValidation errors:")
        for error in errors[:10]:
            print(error)


if __name__ == "__main__":
    main()
