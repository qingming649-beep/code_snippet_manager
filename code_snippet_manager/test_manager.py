#!/usr/bin/env python3
import os
from models import CodeSnippet
from manager import SnippetManager
from storage import Storage


def test_snippet_manager():
    print("=" * 60)
    print("代码片段管理器 - 功能测试")
    print("=" * 60)
    print("⚠️  注意：本测试使用临时文件，不会读写正式 snippets.json")
    
    # 创建临时文件用于测试
    temp_file_path = os.path.join(os.path.dirname(__file__), "test_snippets_temp.json")
    # 确保临时文件不存在
    if os.path.exists(temp_file_path):
        os.unlink(temp_file_path)
    
    try:
        print(f"\n[1/6] 初始化存储...")
        storage = Storage(temp_file_path)
        manager = SnippetManager(storage)
        print("✓ 初始化成功 (使用临时文件)")
        
        # 测试新增
        print(f"\n[2/6] 新增代码片段...")
        snippet1 = manager.add_snippet(
            title="Python 快速排序",
            language="Python",
            tags=["算法", "排序", "Python"],
            code="def quicksort(arr):\n    pass"
        )
        assert snippet1.id == 1, f"预期 ID 为 1，实际为 {snippet1.id}"
        
        snippet2 = manager.add_snippet(
            title="JavaScript 防抖函数",
            language="JavaScript",
            tags=["前端", "工具函数", "JavaScript"],
            code="function debounce(func, wait) {\n}"
        )
        assert snippet2.id == 2, f"预期 ID 为 2，实际为 {snippet2.id}"
        
        snippet3 = manager.add_snippet(
            title="Python 读写文件",
            language="Python",
            tags=["Python", "文件操作", "IO"],
            code="with open('file.txt', 'r') as f:\n    pass"
        )
        assert snippet3.id == 3, f"预期 ID 为 3，实际为 {snippet3.id}"
        
        print("✓ 新增通过 (ID 1, 2, 3)")
        
        # 测试获取所有
        print(f"\n[3/6] 查看所有片段...")
        all_snippets = manager.get_all_snippets()
        assert len(all_snippets) == 3, f"预期 3 个片段，实际为 {len(all_snippets)}"
        print(f"✓ 查看通过 (共 {len(all_snippets)} 个)")
        
        # 测试按标题搜索
        print(f"\n[4/6] 按标题搜索和筛选...")
        print("  - 按标题搜索 'Python'...")
        python_snippets = manager.search_by_title("Python")
        assert len(python_snippets) == 2, f"预期找到 2 个 Python 片段，实际为 {len(python_snippets)}"
        print("    ✓ 通过")
        
        print("  - 按语言筛选 'JavaScript'...")
        js_snippets = manager.filter_by_language("JavaScript")
        assert len(js_snippets) == 1, f"预期找到 1 个 JavaScript 片段，实际为 {len(js_snippets)}"
        assert js_snippets[0].id == 2, f"预期 ID 为 2，实际为 {js_snippets[0].id}"
        print("    ✓ 通过")
        
        print("  - 按标签筛选...")
        algo_snippets = manager.filter_by_tags(["算法"])
        assert len(algo_snippets) == 1, f"预期找到 1 个含'算法'标签的片段，实际为 {len(algo_snippets)}"
        assert algo_snippets[0].id == 1, f"预期 ID 为 1，实际为 {algo_snippets[0].id}"
        
        multi_tag_snippets = manager.filter_by_tags(["IO", "排序"])
        assert len(multi_tag_snippets) == 2, f"预期找到 2 个含任一标签的片段，实际为 {len(multi_tag_snippets)}"
        print("    ✓ 通过")
        
        # 测试查看详情
        print(f"\n[5/6] 查看片段详情...")
        detail = manager.get_snippet_by_id(2)
        assert detail is not None, "预期能找到 ID 为 2 的片段"
        assert detail.title == "JavaScript 防抖函数", f"标题不匹配"
        print("✓ 查看详情通过")
        
        # 测试删除
        print(f"\n[6/6] 删除片段...")
        delete_success = manager.delete_snippet(2)
        assert delete_success, "删除应该成功"
        
        after_delete = manager.get_all_snippets()
        assert len(after_delete) == 2, f"删除后预期剩余 2 个片段，实际为 {len(after_delete)}"
        
        deleted = manager.get_snippet_by_id(2)
        assert deleted is None, "删除后应该找不到 ID 为 2 的片段"
        print("✓ 删除通过")
        
        print("\n" + "=" * 60)
        print("✓ 所有测试通过！")
        print("=" * 60)
        
    finally:
        # 清理临时文件
        if os.path.exists(temp_file_path):
            os.unlink(temp_file_path)
            print(f"\n已清理临时测试文件")


if __name__ == "__main__":
    test_snippet_manager()
