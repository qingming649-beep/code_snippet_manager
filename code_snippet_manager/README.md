# 代码片段管理器

一个简单易用的本地代码片段管理工具，使用 Python 实现。

## 功能特性

- 新增代码片段
- 按标题搜索
- 按语言筛选
- 按标签筛选
- 查看片段详情
- 删除片段
- 数据保存到本地 JSON 文件

## 项目结构

```
code_snippet_manager/
├── __init__.py       # 包初始化文件
├── models.py         # 数据模型（CodeSnippet 类）
├── storage.py        # 存储层（JSON 文件读写）
├── manager.py        # 业务逻辑层（搜索、筛选等）
├── cli.py            # 命令行界面
├── main.py           # 正式入口（命令行界面）
├── example.py        # 使用演示（会写入 snippets.json）
├── test_manager.py   # 单元测试（使用临时文件，不污染正式数据）
└── snippets.json     # 正式数据文件（运行后自动创建）
```

## 文件说明

| 文件 | 用途 | 备注 |
|------|------|------|
| `main.py` | 正式入口 | 启动命令行界面，使用 `snippets.json` |
| `example.py` | 使用演示 | 演示功能，会写入正式数据文件 |
| `test_manager.py` | 单元测试 | 验证核心功能，**仅使用临时文件，绝不会读写正式 snippets.json** |

## 快速开始

### 安装

无需安装额外依赖，直接使用 Python 3.7+ 即可。

### 新用户建议顺序

```bash
# 1. 先运行测试，确认功能正常（使用临时文件，不影响正式数据）
python test_manager.py

# 2. 再运行正式入口，开始使用
python main.py

# 3. 如需查看演示效果，运行 example.py（会写入正式 snippets.json）
python example.py
```

### 各命令说明

| 命令 | 说明 |
|------|------|
| `python test_manager.py` | 运行单元测试，验证功能，**使用临时文件** |
| `python main.py` | 启动命令行界面，正式使用，**使用 snippets.json** |
| `python example.py` | 运行演示，添加示例数据，**会写入 snippets.json** |

⚠️  注意：`example.py` 会向 `snippets.json` 写入数据，如需干净的环境请先删除 `snippets.json` 再运行。

## 模块化设计

项目采用清晰的分层架构，方便后续扩展：

1. **models.py** - 数据模型层，定义 CodeSnippet 数据类
2. **storage.py** - 存储层，负责与 JSON 文件交互
3. **manager.py** - 业务逻辑层，实现核心功能
4. **cli.py** - 表现层，处理用户交互

这种结构方便后续添加：
- 语法高亮（可以在 CLI 或 Web 页面添加）
- 导入导出功能（在 storage.py 或新增模块实现）
- Web 界面（使用 Flask/Django 等框架）

## 使用说明

运行 `python main.py` 后，按照菜单提示操作即可：

1. 新增代码片段 - 输入标题、语言、标签和代码
2. 查看所有代码片段 - 显示所有片段列表
3. 按标题搜索 - 输入关键词搜索
4. 按语言筛选 - 按编程语言筛选
5. 按标签筛选 - 按标签筛选
6. 查看片段详情 - 输入 ID 查看完整信息
7. 删除片段 - 输入 ID 删除片段
8. 查看所有语言 - 显示已使用的语言
9. 查看所有标签 - 显示已使用的标签
0. 退出 - 退出程序

## 数据格式

数据保存在 `snippets.json` 文件中，格式如下：

```json
{
  "snippets": [
    {
      "id": 1,
      "title": "标题",
      "language": "语言",
      "tags": ["标签1", "标签2"],
      "code": "代码内容",
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00"
    }
  ],
  "next_id": 2
}
```
