"""
TAPD API Python 工具库
使用前设置环境变量:
    export TAPD_TOKEN="your_token"
    export TAPD_WORKSPACE_ID="your_workspace_id"
"""

import os
import json
import requests
from typing import Optional, Dict, List, Any
from datetime import datetime

# 配置
TAPD_BASE_URL = "https://api.tapd.cn"
TAPD_TOKEN = os.environ.get("TAPD_TOKEN", "")
TAPD_WORKSPACE_ID = os.environ.get("TAPD_WORKSPACE_ID", "")

# 状态映射
STORY_STATUS_MAP = {
    "status_1": "新建",
    "status_2": "已拒绝",
    "status_3": "已变更",
    "status_4": "进行中",
    "status_5": "已完成",
    "status_6": "已关闭",
    "status_7": "待评审",
    "status_8": "待评审",
    "status_9": "评审中",
    "status_10": "待测试",
    "status_11": "待开发",
    "testing": "测试中",
}

BUG_STATUS_MAP = {
    "open": "打开",
    "in_progress": "进行中",
    "resolved": "已解决",
    "closed": "已关闭",
    "rejected": "已拒绝",
    "postponed": "延期处理",
}

PRIORITY_MAP = {
    "1": "High",
    "3": "Middle",
    "5": "Low",
    "high": "High",
    "medium": "Middle",
    "low": "Low",
}


class TapdClient:
    """TAPD API 客户端"""
    
    def __init__(self, token: str = None, workspace_id: str = None):
        self.token = token or TAPD_TOKEN
        self.workspace_id = workspace_id or TAPD_WORKSPACE_ID
        self.base_url = TAPD_BASE_URL
        self.headers = {"Authorization": f"Bearer {self.token}"}
    
    def _request(self, endpoint: str, params: Dict = None) -> Dict:
        """发送请求"""
        url = f"{self.base_url}{endpoint}"
        if params is None:
            params = {}
        params["workspace_id"] = self.workspace_id
        
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()
    
    def _paginated_request(self, endpoint: str, params: Dict = None) -> List[Dict]:
        """分页获取所有数据"""
        if params is None:
            params = {}
        
        all_items = []
        page = 1
        
        while True:
            params["limit"] = 200
            params["page"] = page
            
            response = self._request(endpoint, params)
            
            if response.get("status") != 1 or not response.get("data"):
                break
            
            items = response["data"]
            all_items.extend(items)
            
            if len(items) < 200:
                break
            
            page += 1
        
        return all_items
    
    # ==================== 需求相关 ====================
    
    def get_stories(self, filters: Dict = None) -> List[Dict]:
        """
        获取需求列表
        
        Args:
            filters: 筛选条件，如:
                - status: 状态
                - priority: 优先级
                - iteration_id: 迭代ID
                - created: 创建时间范围 (格式: 2026-01-01~2026-03-31)
                - modified: 修改时间范围
                - owner: 处理人
                - creator: 创建人
                - developer: 开发人
                - type: 需求类型
                - label: 标签
        
        Returns:
            需求列表
        """
        items = self._paginated_request("/stories", filters)
        return [item["Story"] for item in items]
    
    def get_stories_count(self, filters: Dict = None) -> int:
        """获取需求数量"""
        response = self._request("/stories/count", filters)
        return response.get("data", {}).get("count", 0)
    
    def get_story_by_id(self, story_id: str) -> Dict:
        """获取单个需求"""
        response = self._request(f"/stories/{story_id}")
        return response.get("data", {}).get("Story", {})
    
    # ==================== 缺陷相关 ====================
    
    def get_bugs(self, filters: Dict = None) -> List[Dict]:
        """
        获取缺陷列表
        
        Args:
            filters: 筛选条件，如:
                - status: 状态 (open, resolved, closed, rejected)
                - severity: 严重程度 (normal, serious, fatal, enhancement)
                - priority: 优先级 (low, medium, high)
                - iteration_id: 迭代ID
                - created: 创建时间范围
                - reporter: 报告人
                - fixer: 修复人
        
        Returns:
            缺陷列表
        """
        items = self._paginated_request("/bugs", filters)
        return [item["Bug"] for item in items]
    
    def get_bugs_count(self, filters: Dict = None) -> int:
        """获取缺陷数量"""
        response = self._request("/bugs/count", filters)
        return response.get("data", {}).get("count", 0)
    
    def get_bug_by_id(self, bug_id: str) -> Dict:
        """获取单个缺陷"""
        response = self._request(f"/bugs/{bug_id}")
        return response.get("data", {}).get("Bug", {})
    
    # ==================== 迭代相关 ====================
    
    def get_iterations(self, filters: Dict = None) -> List[Dict]:
        """获取迭代列表"""
        items = self._paginated_request("/iterations", filters)
        return [item["Iteration"] for item in items]
    
    def get_iteration_by_id(self, iteration_id: str) -> Dict:
        """获取单个迭代"""
        response = self._request(f"/iterations/{iteration_id}")
        return response.get("data", {}).get("Iteration", {})
    
    # ==================== 任务相关 ====================
    
    def get_tasks(self, filters: Dict = None) -> List[Dict]:
        """获取任务列表"""
        items = self._paginated_request("/tasks", filters)
        return [item["Task"] for item in items]
    
    def get_task_by_id(self, task_id: str) -> Dict:
        """获取单个任务"""
        response = self._request(f"/tasks/{task_id}")
        return response.get("data", {}).get("Task", {})
    
    # ==================== 测试用例相关 ====================
    
    def get_test_cases(self, filters: Dict = None) -> List[Dict]:
        """获取测试用例列表"""
        items = self._paginated_request("/test_cases", filters)
        return [item["TestCase"] for item in items]
    
    # ==================== 项目相关 ====================
    
    def get_workspaces(self) -> List[Dict]:
        """获取项目列表"""
        response = self._request("/workspaces")
        return response.get("data", [])
    
    def get_workspace_info(self) -> Dict:
        """获取当前项目信息"""
        response = self._request(f"/workspaces/{self.workspace_id}")
        return response.get("data", {})
    
    # ==================== 工具方法 ====================
    
    def get_rate_limit(self) -> Dict:
        """获取速率限制信息"""
        url = f"{self.base_url}/stories"
        params = {"workspace_id": self.workspace_id, "limit": 1}
        
        response = requests.get(url, headers=self.headers, params=params)
        
        return {
            "limit": int(response.headers.get("X-RateLimit-Limit", 0)),
            "remaining": int(response.headers.get("X-RateLimit-Remaining", 0)),
        }
    
    def search_stories_by_keyword(self, keyword: str, fields: List[str] = None) -> List[Dict]:
        """
        按关键词搜索需求（客户端过滤）
        
        Args:
            keyword: 搜索关键词
            fields: 搜索字段列表，默认为 ["name", "description", "custom_field_one", ...]
        
        Returns:
            匹配的需求列表
        """
        if fields is None:
            fields = ["name", "description", "custom_field_one", "custom_field_two", 
                     "custom_field_three", "custom_field_four"]
        
        all_stories = self.get_stories()
        matched = []
        
        for story in all_stories:
            for field in fields:
                value = str(story.get(field, ""))
                if keyword in value:
                    matched.append(story)
                    break
        
        return matched
    
    def search_bugs_by_keyword(self, keyword: str, fields: List[str] = None) -> List[Dict]:
        """
        按关键词搜索缺陷（客户端过滤）
        
        Args:
            keyword: 搜索关键词
            fields: 搜索字段列表
        
        Returns:
            匹配的缺陷列表
        """
        if fields is None:
            fields = ["title", "description", "custom_field_one", "custom_field_two"]
        
        all_bugs = self.get_bugs()
        matched = []
        
        for bug in all_bugs:
            for field in fields:
                value = str(bug.get(field, ""))
                if keyword in value:
                    matched.append(bug)
                    break
        
        return matched
    
    def export_to_json(self, data: List[Dict], filename: str):
        """导出数据到 JSON 文件"""
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Data exported to {filename}")
    
    def get_status_name(self, status_code: str, item_type: str = "story") -> str:
        """获取状态中文名称"""
        if item_type == "story":
            return STORY_STATUS_MAP.get(status_code, status_code)
        elif item_type == "bug":
            return BUG_STATUS_MAP.get(status_code, status_code)
        return status_code
    
    def get_priority_name(self, priority_code: str) -> str:
        """获取优先级中文名称"""
        return PRIORITY_MAP.get(priority_code, priority_code)


# 便捷函数
def create_client(token: str = None, workspace_id: str = None) -> TapdClient:
    """创建 TAPD 客户端实例"""
    return TapdClient(token, workspace_id)


# 使用示例
if __name__ == "__main__":
    # 创建客户端
    client = TapdClient()
    
    # 检查速率限制
    rate_limit = client.get_rate_limit()
    print(f"速率限制: {rate_limit['remaining']}/{rate_limit['limit']}")
    
    # 获取需求数量
    count = client.get_stories_count()
    print(f"总需求数: {count}")
    
    # 获取 2026年Q1 的需求
    q1_stories = client.get_stories({"created": "2026-01-01~2026-03-31"})
    print(f"2026年Q1需求数: {len(q1_stories)}")
    
    # 搜索包含关键词的需求（示例：搜索"优化"）
    keyword_stories = client.search_stories_by_keyword("优化")
    print(f"相关需求数: {len(keyword_stories)}")
    
    # 导出数据
    client.export_to_json(keyword_stories, "stories.json")
