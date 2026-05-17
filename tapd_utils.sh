#!/bin/bash
# TAPD API 工具函数库
# 使用前设置环境变量: export TAPD_TOKEN="your_token" TAPD_WORKSPACE_ID="your_workspace_id"

TAPD_BASE_URL="https://api.tapd.cn"

# 通用请求函数
tapd_request() {
    local endpoint="$1"
    local params="$2"
    local url="${TAPD_BASE_URL}${endpoint}?workspace_id=${TAPD_WORKSPACE_ID}&${params}"
    
    curl -s -H "Authorization: Bearer ${TAPD_TOKEN}" "$url"
}

# 获取需求列表
tapd_get_stories() {
    local params="${1:-limit=200}"
    tapd_request "/stories" "$params"
}

# 获取需求数量
tapd_get_stories_count() {
    local params="${1:-}"
    tapd_request "/stories/count" "$params"
}

# 获取缺陷列表
tapd_get_bugs() {
    local params="${1:-limit=200}"
    tapd_request "/bugs" "$params"
}

# 获取缺陷数量
tapd_get_bugs_count() {
    local params="${1:-}"
    tapd_request "/bugs/count" "$params"
}

# 获取迭代列表
tapd_get_iterations() {
    local params="${1:-limit=200}"
    tapd_request "/iterations" "$params"
}

# 获取任务列表
tapd_get_tasks() {
    local params="${1:-limit=200}"
    tapd_request "/tasks" "$params"
}

# 获取测试用例列表
tapd_get_test_cases() {
    local params="${1:-limit=200}"
    tapd_request "/test_cases" "$params"
}

# 检查速率限制
tapd_check_rate_limit() {
    local response_headers=$(curl -s -I -H "Authorization: Bearer ${TAPD_TOKEN}" \
        "${TAPD_BASE_URL}/stories?workspace_id=${TAPD_WORKSPACE_ID}&limit=1")
    
    local limit=$(echo "$response_headers" | grep -i "X-RateLimit-Limit" | awk '{print $2}' | tr -d '\r')
    local remaining=$(echo "$response_headers" | grep -i "X-RateLimit-Remaining" | awk '{print $2}' | tr -d '\r')
    
    echo "速率限制: ${remaining}/${limit} (剩余/总配额)"
}

# 分页获取所有数据
tapd_fetch_all() {
    local endpoint="$1"
    local filter_params="$2"
    local output_file="$3"
    
    echo "[" > "$output_file"
    local first=true
    local page=1
    
    while true; do
        local params="limit=200&page=${page}&${filter_params}"
        local response=$(tapd_request "$endpoint" "$params")
        
        local count=$(echo "$response" | python3 -c "import sys,json; d=json.load(sys.stdin); print(len(d.get('data', [])))")
        
        if [ "$count" -eq 0 ]; then
            break
        fi
        
        if [ "$first" = true ]; then
            first=false
        else
            echo "," >> "$output_file"
        fi
        
        echo "$response" | python3 -c "
import sys, json
data = json.load(sys.stdin)
for item in data.get('data', []):
    key = list(item.keys())[0]
    print(json.dumps(item[key], ensure_ascii=False))
" >> "$output_file"
        
        echo "Page $page: fetched $count items"
        
        if [ "$count" -lt 200 ]; then
            break
        fi
        
        page=$((page + 1))
    done
    
    echo "]" >> "$output_file"
    echo "Data saved to $output_file"
}
