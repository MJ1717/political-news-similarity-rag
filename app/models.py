from typing import Optional

from pydantic import BaseModel, field_validator


ALLOWED_TOPICS = {
    "US politics",
    "Elections",
    "Congress",
    "Foreign policy",
    "Immigration",
    "Courts and law",
    "Campaigns",
    "Government policy",
}


class ArticleRecord(BaseModel):
    """Schema for one prepared political news article record."""
    id: str
    title: str
    source: str
    date: str
    url: str
    original_text: Optional[str] = None
    summary: str
    topic: str

    @field_validator("id", "title", "source", "date", "url", "summary", "topic")
    @classmethod
    def must_not_be_empty(cls, value: str) -> str:
        """Strip whitespace and reject empty required string fields."""
        value = value.strip()
        if not value:
            raise ValueError("field must not be empty")
        return value

    @field_validator("topic")
    @classmethod
    def validate_topic(cls, value: str) -> str:
        """Ensure topic belongs to the project's fixed allowed topic set."""
        if value not in ALLOWED_TOPICS:
            raise ValueError(f"topic must be one of: {sorted(ALLOWED_TOPICS)}")
        return value
