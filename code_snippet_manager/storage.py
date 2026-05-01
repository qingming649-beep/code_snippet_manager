import json
import os
from typing import List, Optional
from models import CodeSnippet


class Storage:
    def __init__(self, file_path: str = "snippets.json"):
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            self._init_empty_file()
        else:
            # 检查文件是否有效
            try:
                self._load_data()
            except (json.JSONDecodeError, KeyError):
                # 文件损坏或格式错误，重新初始化
                self._init_empty_file()

    def _init_empty_file(self):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump({"snippets": [], "next_id": 1}, f, ensure_ascii=False, indent=2)

    def _load_data(self) -> dict:
        with open(self.file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            # 验证数据格式
            if "snippets" not in data or "next_id" not in data:
                raise KeyError("Invalid data format")
            return data

    def _save_data(self, data: dict):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def get_all_snippets(self) -> List[CodeSnippet]:
        data = self._load_data()
        return [CodeSnippet.from_dict(s) for s in data["snippets"]]

    def get_snippet_by_id(self, snippet_id: int) -> Optional[CodeSnippet]:
        data = self._load_data()
        for snippet in data["snippets"]:
            if snippet["id"] == snippet_id:
                return CodeSnippet.from_dict(snippet)
        return None

    def add_snippet(self, snippet: CodeSnippet) -> CodeSnippet:
        data = self._load_data()
        snippet.id = data["next_id"]
        data["next_id"] += 1
        data["snippets"].append(snippet.to_dict())
        self._save_data(data)
        return snippet

    def update_snippet(self, snippet: CodeSnippet) -> bool:
        data = self._load_data()
        for i, s in enumerate(data["snippets"]):
            if s["id"] == snippet.id:
                data["snippets"][i] = snippet.to_dict()
                self._save_data(data)
                return True
        return False

    def delete_snippet(self, snippet_id: int) -> bool:
        data = self._load_data()
        original_length = len(data["snippets"])
        data["snippets"] = [s for s in data["snippets"] if s["id"] != snippet_id]
        if len(data["snippets"]) != original_length:
            self._save_data(data)
            return True
        return False
