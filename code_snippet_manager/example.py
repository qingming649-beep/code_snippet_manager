#!/usr/bin/env python3
from manager import SnippetManager


def main():
    print("=== 代码片段管理器使用示例 ===\n")
    
    manager = SnippetManager()
    
    print("1. 添加示例代码片段...")
    snippet1 = manager.add_snippet(
        title="Python 快速排序",
        language="Python",
        tags=["算法", "排序", "Python"],
        code="""def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

print(quicksort([3,6,8,10,1,2,1]))
"""
    )
    print(f"   已添加片段，ID: {snippet1.id}")

    snippet2 = manager.add_snippet(
        title="JavaScript 防抖函数",
        language="JavaScript",
        tags=["前端", "工具函数", "JavaScript"],
        code="""function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}
"""
    )
    print(f"   已添加片段，ID: {snippet2.id}")

    snippet3 = manager.add_snippet(
        title="Python 读写文件",
        language="Python",
        tags=["Python", "文件操作", "IO"],
        code="""# 读取文件
with open('file.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# 写入文件
with open('output.txt', 'w', encoding='utf-8') as f:
    f.write('Hello, World!')
"""
    )
    print(f"   已添加片段，ID: {snippet3.id}\n")

    print("2. 获取所有片段...")
    all_snippets = manager.get_all_snippets()
    for s in all_snippets:
        print(f"   ID: {s.id}, 标题: {s.title}, 语言: {s.language}")

    print("\n3. 按标题搜索 'Python'...")
    python_snippets = manager.search_by_title("Python")
    for s in python_snippets:
        print(f"   找到: {s.title}")

    print("\n4. 按语言筛选 'JavaScript'...")
    js_snippets = manager.filter_by_language("JavaScript")
    for s in js_snippets:
        print(f"   找到: {s.title}")

    print("\n5. 按标签筛选 '算法'...")
    algo_snippets = manager.filter_by_tags(["算法"])
    for s in algo_snippets:
        print(f"   找到: {s.title}")

    print("\n6. 查看所有语言...")
    languages = manager.get_all_languages()
    print(f"   语言: {', '.join(languages)}")

    print("\n7. 查看所有标签...")
    tags = manager.get_all_tags()
    print(f"   标签: {', '.join(tags)}")

    print("\n=== 示例完成！现在可以运行 python main.py 体验完整的命令行界面 ===")


if __name__ == "__main__":
    main()
