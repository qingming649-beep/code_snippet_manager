import sys
from typing import List
from models import CodeSnippet
from manager import SnippetManager


class CLI:
    def __init__(self):
        self.manager = SnippetManager()

    def print_menu(self):
        print("\n" + "=" * 50)
        print("代码片段管理器")
        print("=" * 50)
        print("1. 新增代码片段")
        print("2. 查看所有代码片段")
        print("3. 按标题搜索")
        print("4. 按语言筛选")
        print("5. 按标签筛选")
        print("6. 查看片段详情")
        print("7. 删除片段")
        print("8. 查看所有语言")
        print("9. 查看所有标签")
        print("0. 退出")
        print("=" * 50)

    def print_snippet_list(self, snippets: List[CodeSnippet]):
        if not snippets:
            print("没有找到代码片段")
            return
        
        print(f"\n找到 {len(snippets)} 个代码片段：")
        print("-" * 70)
        print(f"{'ID':<5} {'标题':<20} {'语言':<10} {'标签':<20}")
        print("-" * 70)
        for s in snippets:
            tags_str = ", ".join(s.tags[:3])
            if len(s.tags) > 3:
                tags_str += "..."
            print(f"{s.id:<5} {s.title[:18]:<20} {s.language:<10} {tags_str:<20}")
        print("-" * 70)

    def print_snippet_detail(self, snippet: CodeSnippet):
        print("\n" + "=" * 70)
        print(f"ID: {snippet.id}")
        print(f"标题: {snippet.title}")
        print(f"语言: {snippet.language}")
        print(f"标签: {', '.join(snippet.tags)}")
        print(f"创建时间: {snippet.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"更新时间: {snippet.updated_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 70)
        print("代码内容:")
        print(snippet.code)
        print("=" * 70)

    def add_snippet(self):
        print("\n--- 新增代码片段 ---")
        title = input("标题: ").strip()
        if not title:
            print("标题不能为空！")
            return
        
        language = input("语言 (如 Python, JavaScript): ").strip()
        if not language:
            print("语言不能为空！")
            return
        
        tags_input = input("标签 (多个标签用逗号分隔): ").strip()
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
        
        print("代码内容 (按 Ctrl+Z 然后回车结束输入):")
        code_lines = []
        try:
            while True:
                line = input()
                code_lines.append(line)
        except EOFError:
            pass
        
        code = "\n".join(code_lines)
        
        snippet = self.manager.add_snippet(title, language, tags, code)
        print(f"\n代码片段已添加，ID: {snippet.id}")

    def view_all(self):
        snippets = self.manager.get_all_snippets()
        self.print_snippet_list(snippets)

    def search_by_title(self):
        keyword = input("\n请输入搜索关键词: ").strip()
        if not keyword:
            print("关键词不能为空！")
            return
        snippets = self.manager.search_by_title(keyword)
        self.print_snippet_list(snippets)

    def filter_by_language(self):
        language = input("\n请输入语言: ").strip()
        if not language:
            print("语言不能为空！")
            return
        snippets = self.manager.filter_by_language(language)
        self.print_snippet_list(snippets)

    def filter_by_tags(self):
        tags_input = input("\n请输入标签 (多个标签用逗号分隔): ").strip()
        if not tags_input:
            print("标签不能为空！")
            return
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
        snippets = self.manager.filter_by_tags(tags)
        self.print_snippet_list(snippets)

    def view_detail(self):
        try:
            snippet_id = int(input("\n请输入片段 ID: "))
            snippet = self.manager.get_snippet_by_id(snippet_id)
            if snippet:
                self.print_snippet_detail(snippet)
            else:
                print("未找到该片段")
        except ValueError:
            print("请输入有效的数字 ID")

    def delete_snippet(self):
        try:
            snippet_id = int(input("\n请输入要删除的片段 ID: "))
            confirm = input(f"确定要删除 ID 为 {snippet_id} 的片段吗？(y/N): ").strip().lower()
            if confirm == "y":
                if self.manager.delete_snippet(snippet_id):
                    print("删除成功")
                else:
                    print("未找到该片段")
            else:
                print("已取消删除")
        except ValueError:
            print("请输入有效的数字 ID")

    def view_all_languages(self):
        languages = self.manager.get_all_languages()
        if not languages:
            print("暂无可使用的语言")
        else:
            print("\n所有语言:")
            for lang in languages:
                print(f"  - {lang}")

    def view_all_tags(self):
        tags = self.manager.get_all_tags()
        if not tags:
            print("暂无可使用的标签")
        else:
            print("\n所有标签:")
            for tag in tags:
                print(f"  - {tag}")

    def run(self):
        while True:
            self.print_menu()
            choice = input("\n请选择操作 (0-9): ").strip()
            
            if choice == "0":
                print("再见！")
                sys.exit(0)
            elif choice == "1":
                self.add_snippet()
            elif choice == "2":
                self.view_all()
            elif choice == "3":
                self.search_by_title()
            elif choice == "4":
                self.filter_by_language()
            elif choice == "5":
                self.filter_by_tags()
            elif choice == "6":
                self.view_detail()
            elif choice == "7":
                self.delete_snippet()
            elif choice == "8":
                self.view_all_languages()
            elif choice == "9":
                self.view_all_tags()
            else:
                print("无效的选择，请重新输入")


if __name__ == "__main__":
    cli = CLI()
    cli.run()
