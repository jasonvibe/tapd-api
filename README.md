# TAPD OpenAPI Skill

通过 TAPD OpenAPI 读取项目管理数据（需求、缺陷、迭代、任务等），支持筛选条件过滤查询。

## 功能特性

- 支持需求、缺陷、迭代、任务、测试用例的数据读取
- 支持筛选条件过滤（状态、优先级、时间范围等）
- 支持分页获取大数据量
- 支持关键词搜索（客户端过滤）
- 内置状态/优先级映射
- 速率限制检查
- 数据导出 JSON

## 快速开始

### 设置环境变量

```bash
export TAPD_TOKEN="your_token"
export TAPD_WORKSPACE_ID="your_workspace_id"
```

### Python 使用

```python
from tapd_client import TapdClient

# 创建客户端
client = TapdClient()

# 获取需求
stories = client.get_stories({"created": "2026-01-01~2026-03-31"})

# 搜索需求
keyword_stories = client.search_stories_by_keyword("优化")

# 导出数据
client.export_to_json(stories, "stories.json")
```

### Shell 使用

```bash
source tapd_utils.sh

# 获取需求列表
tapd_get_stories "limit=10&status=status_6"

# 检查速率限制
tapd_check_rate_limit
```

### curl 使用

```bash
curl -H "Authorization: Bearer TOKEN" \
  "https://api.tapd.cn/stories?workspace_id=PROJECT_ID&limit=200"
```

## 文件说明

- `SKILL.md` - 详细使用文档
- `tapd_client.py` - Python 客户端库
- `tapd_utils.sh` - Shell 工具函数

## 认证方式

使用 Bearer Token 认证，Token 从 TAPD 个人设置中获取。

## 速率限制

免费套餐限制：每小时 12,000 次请求

## License

MIT
