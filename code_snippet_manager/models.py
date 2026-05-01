from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class CodeSnippet:
    title: str
    language: str
    tags: List[str]
    code: str
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    id: Optional[int] = None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "language": self.language,
            "tags": self.tags,
            "code": self.code,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "CodeSnippet":
        return cls(
            id=data.get("id"),
            title=data["title"],
            language=data["language"],
            tags=data["tags"],
            code=data["code"],
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.fromisoformat(data["updated_at"]),
        )

    def update_updated_at(self):
        self.updated_at = datetime.now()
