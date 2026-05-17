# TAPD OpenAPI 数据读取

通过 TAPD OpenAPI 读取项目管理数据（需求、缺陷、迭代、任务等），支持筛选条件过滤查询。

## 认证方式

使用 **Bearer Token** 认证，Token 从 TAPD 个人设置中获取。

```bash
curl -H "Authorization: Bearer <YOUR_TOKEN>" \
  "https://api.tapd.cn/stories?workspace_id=<PROJECT_ID>&limit=200"
```

## Base URL

```
https://api.tapd.cn
```

## 常用接口

### 需求 (Stories)

```bash
# 获取需求列表
GET /stories?workspace_id={id}&limit=200&page=1

# 获取需求数量
GET /stories/count?workspace_id={id}

# 获取单个需求
GET /stories/{story_id}
```

### 缺陷 (Bugs)

```bash
# 获取缺陷列表
GET /bugs?workspace_id={id}&limit=200&page=1

# 获取缺陷数量
GET /bugs/count?workspace_id={id}

# 获取单个缺陷
GET /bugs/{bug_id}
```

### 迭代 (Iterations)

```bash
# 获取迭代列表
GET /iterations?workspace_id={id}&limit=200&page=1

# 获取单个迭代
GET /iterations/{iteration_id}
```

### 任务 (Tasks)

```bash
# 获取任务列表
GET /tasks?workspace_id={id}&limit=200&page=1

# 获取单个任务
GET /tasks/{task_id}
```

### 测试用例 (Test Cases)

```bash
# 获取测试用例列表
GET /test_cases?workspace_id={id}&limit=200&page=1
```

### 项目信息

```bash
# 获取项目列表
GET /workspaces

# 获取项目详情
GET /workspaces/{workspace_id}
```

## 筛选参数

### 需求筛选参数

| 参数 | 说明 | 示例值 |
|------|------|--------|
| `status` | 状态 | `status_1`(新建), `status_4`(进行中), `status_5`(已完成), `status_6`(已关闭), `status_11`(待开发), `testing`(测试中) |
| `priority` | 优先级 | `1`(High), `3`(Middle), `5`(Low) |
| `iteration_id` | 迭代 ID | 迭代ID |
| `created` | 创建时间范围 | `2026-01-01~2026-03-31` |
| `modified` | 修改时间范围 | `2026-01-01~2026-03-31` |
| `owner` | 处理人 | 用户名 |
| `creator` | 创建人 | 用户名 |
| `type` | 需求类型 | `平台型需求` |
| `label` | 标签 | 标签名 |
| `developer` | 开发人员 | 用户名 |

### 缺陷筛选参数

| 参数 | 说明 | 示例值 |
|------|------|--------|
| `status` | 状态 | `open`, `resolved`, `closed`, `rejected` |
| `severity` | 严重程度 | `normal`, `serious`, `fatal`, `enhancement` |
| `priority` | 优先级 | `low`, `medium`, `high` |
| `iteration_id` | 迭代 ID | 迭代ID |
| `created` | 创建时间范围 | `2026-01-01~2026-03-31` |
| `reporter` | 报告人 | 用户名 |
| `fixer` | 修复人 | 用户名 |

### 组合筛选示例

```bash
# 查询 2026年Q1 已完成的中优先级需求
curl -H "Authorization: Bearer TOKEN" \
  "https://api.tapd.cn/stories?workspace_id=PROJECT_ID&status=status_6&priority=3&created=2026-01-01~2026-03-31&limit=200"

# 查询未关闭的高严重程度缺陷
curl -H "Authorization: Bearer TOKEN" \
  "https://api.tapd.cn/bugs?workspace_id=PROJECT_ID&severity=serious&status=open&limit=200"

# 按迭代筛选需求
curl -H "Authorization: Bearer TOKEN" \
  "https://api.tapd.cn/stories?workspace_id=PROJECT_ID&iteration_id=ITERATION_ID&limit=200"
```

## 分页参数

| 参数 | 说明 | 默认值 | 最大值 |
|------|------|--------|--------|
| `limit` | 每页数量 | 20 | 200 |
| `page` | 页码 | 1 | - |

## 速率限制

免费套餐限制：
- **每小时 12,000 次请求**
- 响应头 `X-RateLimit-Limit` 显示总配额
- 响应头 `X-RateLimit-Remaining` 显示剩余次数

## 响应格式

```json
{
  "status": 1,
  "data": [
    {
      "Story": {
        "id": "1162861985001000001",
        "name": "需求名称",
        "description": "需求描述（HTML格式）",
        "status": "status_6",
        "priority": "3",
        "priority_label": "Middle",
        "creator": "创建人",
        "developer": "开发人",
        "created": "2026-05-16 21:33:33",
        "modified": "2026-05-16 21:33:42",
        "iteration_id": "迭代ID",
        "workspace_id": "项目ID",
        "custom_field_one": "自定义字段1",
        "custom_field_two": "自定义字段2"
      }
    }
  ],
  "info": "success"
}
```

## 状态值映射

### 需求状态

| 状态码 | 中文名称 |
|--------|----------|
| status_1 | 新建 |
| status_2 | 已拒绝 |
| status_3 | 已变更 |
| status_4 | 进行中 |
| status_5 | 已完成 |
| status_6 | 已关闭 |
| status_7 | 待评审 |
| status_8 | 待评审 |
| status_9 | 评审中 |
| status_10 | 待测试 |
| status_11 | 待开发 |
| testing | 测试中 |

### 缺陷状态

| 状态码 | 中文名称 |
|--------|----------|
| open | 打开 |
| in_progress | 进行中 |
| resolved | 已解决 |
| closed | 已关闭 |
| rejected | 已拒绝 |
| postponed | 延期处理 |

## 使用流程

1. **获取凭证**：从 TAPD 个人设置中获取 API Token
2. **确定项目 ID**：从 TAPD 项目 URL 中获取（如 `https://www.tapd.cn/12345678/` 中的 `12345678`）
3. **调用 API**：使用 curl 或编程语言调用相应接口
4. **处理分页**：大数据量需分页获取，每页最大 200 条
5. **过滤数据**：API 支持基础筛选，复杂过滤可在客户端实现

## Python 客户端使用

### 安装依赖

```bash
pip install requests
```

### 快速开始

```python
import sys
sys.path.insert(0, "/path/to/tapd-api")
from tapd_client import TapdClient

# 创建客户端（需设置环境变量 TAPD_TOKEN 和 TAPD_WORKSPACE_ID）
client = TapdClient()

# 或直接传入参数
client = TapdClient(token="your_token", workspace_id="your_workspace_id")
```

### 获取需求

```python
# 获取所有需求
stories = client.get_stories()

# 带筛选条件获取
stories = client.get_stories({
    "status": "status_6",
    "priority": "3",
    "created": "2026-01-01~2026-03-31"
})

# 获取需求数量
count = client.get_stories_count({"created": "2026-01-01~2026-03-31"})

# 按关键词搜索需求
keyword_stories = client.search_stories_by_keyword("优化")
```

### 获取缺陷

```python
# 获取所有缺陷
bugs = client.get_bugs()

# 带筛选条件获取
bugs = client.get_bugs({
    "severity": "serious",
    "status": "open"
})

# 按关键词搜索缺陷
bugs = client.search_bugs_by_keyword("登录失败")
```

### 获取迭代

```python
# 获取所有迭代
iterations = client.get_iterations()

# 获取单个迭代
iteration = client.get_iteration_by_id("iteration_id")
```

### 获取任务

```python
# 获取所有任务
tasks = client.get_tasks()

# 获取单个任务
task = client.get_task_by_id("task_id")
```

### 速率限制

```python
rate_limit = client.get_rate_limit()
print(f"剩余请求次数: {rate_limit['remaining']}/{rate_limit['limit']}")
```

### 导出数据

```python
# 导出到 JSON 文件
client.export_to_json(stories, "stories.json")
```

### 状态转换

```python
# 获取状态中文名称
status_name = client.get_status_name("status_6", "story")  # 返回 "已关闭"

# 获取优先级中文名称
priority_name = client.get_priority_name("3")  # 返回 "Middle"
```

## Shell 脚本使用

```bash
# 加载工具函数
source /path/to/tapd_utils.sh

# 设置环境变量
export TAPD_TOKEN="your_token"
export TAPD_WORKSPACE_ID="your_workspace_id"

# 获取需求列表
tapd_get_stories "limit=10&status=status_6"

# 获取缺陷数量
tapd_get_bugs_count "severity=serious"

# 检查速率限制
tapd_check_rate_limit

# 分页获取所有数据并保存到文件
tapd_fetch_all "/stories" "created=2026-01-01~2026-03-31" "q1_stories.json"
```

## 实际示例

### 示例 1：查询包含关键词的所有需求

```python
client = TapdClient()

# 获取所有需求
all_stories = client.get_stories({"created": "2026-01-01~2026-03-31"})

# 客户端过滤包含关键词的需求
keyword = "优化"  # 替换为你的关键词
matched_stories = [
    s for s in all_stories
    if keyword in s.get("name", "") or 
       keyword in s.get("custom_field_one", "") or
       keyword in s.get("description", "")
]

print(f"找到 {len(matched_stories)} 条需求")
```

### 示例 2：统计各状态需求数量

```python
from collections import Counter

stories = client.get_stories({"created": "2026-01-01~2026-03-31"})
status_counter = Counter(s.get("status") for s in stories)

for status, count in status_counter.items():
    status_name = client.get_status_name(status)
    print(f"{status_name}: {count}")
```

### 示例 3：生成 HTML 报告

```python
stories = client.search_stories_by_keyword("优化")

html = "<html><body><h1>需求报告</h1><ul>"
for s in stories:
    html += f"<li>{s['name']} - {client.get_status_name(s['status'])}</li>"
html += "</ul></body></html>"

with open("report.html", "w", encoding="utf-8") as f:
    f.write(html)
```

## 注意事项

1. Token 具有时效性，过期需重新获取
2. 免费套餐每小时限制 12,000 次请求
3. `description` 字段为 HTML 格式，需解析提取纯文本
4. 自定义字段名称需在 TAPD 后台查看对应关系
5. 时间范围格式为 `YYYY-MM-DD~YYYY-MM-DD`
6. 关键词搜索需在客户端实现，API 不支持全文搜索
7. 大数据量建议分页获取，避免内存溢出
