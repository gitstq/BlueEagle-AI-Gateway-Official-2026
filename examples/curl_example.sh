#!/bin/bash
# ============================================
# 蓝鹰AI网关 (BlueEagle AI Gateway) - cURL 调用示例
# Official Site: https://ahg.codes
# Base URL: https://ahg.codes/v1
# ============================================

# 配置 | Configuration
API_KEY="YOUR_API_KEY"  # 替换为你的API Key | Replace with your API Key
BASE_URL="https://ahg.codes/v1"

echo "=========================================="
echo "蓝鹰AI网关 cURL 调用示例"
echo "BlueEagle AI Gateway - cURL Example"
echo "官方网站: https://ahg.codes"
echo "=========================================="

# ============================================
# 示例1：基础对话 | Basic Chat Completion
# ============================================
echo ""
echo "--- 示例1：基础对话 (GPT-4o) ---"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello, BlueEagle AI Gateway!"}
    ],
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"

# ============================================
# 示例2：Claude 4 Sonnet 对话
# ============================================
echo ""
echo "--- 示例2：Claude 4 Sonnet 对话 ---"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-4-sonnet",
    "messages": [
      {"role": "user", "content": "请用中文介绍蓝鹰AI网关的优势。"}
    ],
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"

# ============================================
# 示例3：Gemini 2.5 Pro 对话
# ============================================
echo ""
echo "--- 示例3：Gemini 2.5 Pro 对话 ---"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "What is the advantage of using an AI gateway?"}
    ],
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"

# ============================================
# 示例4：流式输出 | Streaming
# ============================================
echo ""
echo "--- 示例4：流式输出 ---"
curl "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "请用中文写一首关于AI的短诗。"}
    ],
    "stream": true
  }'

echo ""
echo "=========================================="
echo "调用完成！| All examples completed!"
echo "=========================================="
