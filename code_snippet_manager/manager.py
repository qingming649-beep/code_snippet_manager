from typing import List, Optional
from models import CodeSnippet
from storage import Storage


class SnippetManager:
    def __init__(self, storage: Optional[Storage] = None):
        self.storage = storage or Storage()

    def add_snippet(self, title: str, language: str, tags: List[str], code: str) -> CodeSnippet:
        snippet = CodeSnippet(
            title=title,
            language=language,
            tags=tags,
            code=code,
        )
        return self.storage.add_snippet(snippet)

    def get_all_snippets(self) -> List[CodeSnippet]:
        return self.storage.get_all_snippets()

    def get_snippet_by_id(self, snippet_id: int) -> Optional[CodeSnippet]:
        return self.storage.get_snippet_by_id(snippet_id)

    def search_by_title(self, keyword: str) -> List[CodeSnippet]:
        snippets = self.get_all_snippets()
        keyword_lower = keyword.lower()
        return [s for s in snippets if keyword_lower in s.title.lower()]

    def filter_by_language(self, language: str) -> List[CodeSnippet]:
        snippets = self.get_all_snippets()
        language_lower = language.lower()
        return [s for s in snippets if s.language.lower() == language_lower]

    def filter_by_tags(self, tags: List[str]) -> List[CodeSnippet]:
        snippets = self.get_all_snippets()
        tags_lower = [tag.lower() for tag in tags]
        return [
            s for s in snippets
            if any(tag.lower() in tags_lower for tag in s.tags)
        ]

    def filter_by_tags_and_language(self, tags: Optional[List[str]] = None, language: Optional[str] = None) -> List[CodeSnippet]:
        snippets = self.get_all_snippets()
        
        if language:
            snippets = [s for s in snippets if s.language.lower() == language.lower()]
        
        if tags:
            tags_lower = [tag.lower() for tag in tags]
            snippets = [
                s for s in snippets
                if any(tag.lower() in tags_lower for tag in s.tags)
            ]
        
        return snippets

    def delete_snippet(self, snippet_id: int) -> bool:
        return self.storage.delete_snippet(snippet_id)

    def get_all_languages(self) -> List[str]:
        snippets = self.get_all_snippets()
        languages = list({s.language for s in snippets})
        return sorted(languages)

    def get_all_tags(self) -> List[str]:
        snippets = self.get_all_snippets()
        tags = set()
        for s in snippets:
            tags.update(s.tags)
        return sorted(list(tags))
