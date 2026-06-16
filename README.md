<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### 全球顶尖大模型统一API网关 — 一个接口，接入所有AI

**One API to Rule Them All — Access Every Leading AI Model Through a Single Gateway**

[![Official Site](https://img.shields.io/badge/🌐_官方网站-ahg.codes-blue?style=for-the-badge&logo=global-network)](https://ahg.codes)
[![Pricing](https://img.shields.io/badge/💰_消耗倍率-0.09x-green?style=for-the-badge&logo=dollar-sign)](https://ahg.codes)
[![Recharge](https://img.shields.io/badge/💳_充值比例-1%3A1-orange?style=for-the-badge&logo=credit-card)](https://ahg.codes)
[![Pool](https://img.shields.io/badge/✅_号池类型-100%25原生官方-success?style=for-the-badge&logo=shield-check)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/🎁_免费测试-注册即送-purple?style=for-the-badge&logo=gift)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/🔌_接口规范-OpenAI兼容-9cf?style=for-the-badge&logo=openai)](https://ahg.codes)

**🔥 Slogan：**
> **中文**：九分价格，百分品质 — 蓝鹰AI网关，让每一次AI调用都物超所值
>
> **English**：9% of the Cost, 100% of the Power — BlueEagle AI Gateway, Premium AI at a Fraction of the Price

</div>

---

## 📖 项目简介 | About

**蓝鹰AI网关（BlueEagle AI Gateway）** 是一个面向全球开发者的高质量AI大模型API中转服务。通过统一的OpenAI兼容接口，一站式接入OpenAI GPT全系列、Anthropic Claude全系列、Google Gemini全系列等全球顶尖大模型。

**BlueEagle AI Gateway** is a premium AI model API gateway for developers worldwide. Access OpenAI GPT, Anthropic Claude, Google Gemini, and more through a single, unified OpenAI-compatible API endpoint.

### 为什么选择蓝鹰？| Why BlueEagle?

| 指标 | 蓝鹰AI网关 | 其他中转站 |
|------|-----------|-----------|
| 消耗倍率 | **0.09x（仅9%）** | 0.3x ~ 1.0x |
| 充值比例 | **1:1（1元=1美元）** | 1:5 ~ 1:10 |
| 号池质量 | **100%原生官方号池** | 共享/混合/二次中转 |
| 故障切换 | **毫秒级自动切换** | 手动或无切换 |
| 额度有效期 | **永久有效，不清零** | 30天~90天 |
| 免费测试 | **注册即送** | 部分支持 |

---

## ✨ 核心优势 | Core Advantages

### 💰 极致性价比 — 0.09x 超低倍率
- 消耗倍率仅为官方定价的 **9%**，相当于打 **1折**
- 同样的预算，获得 **11倍** 以上的调用次数
- 充值比例 **1:1**：充1元人民币 = 1美元官方额度
- 按量计费，用多少付多少，**额度永久有效、不清零**

### 🔒 100% 原生官方号池
- 全部使用原生官方API账号，**无掺假、无共享、无二次中转**
- 独享原生模型能力，响应速度与官方一致
- 多账号智能负载均衡，确保高可用性

### ⚡ 毫秒级自动故障切换
- 多节点部署，智能健康检测
- 账号异常时毫秒级自动切换，**对用户完全透明**
- 99.9%+ 服务可用性保障

### 🔌 零代码迁移
- 完全兼容OpenAI接口规范
- 只需修改 `base_url`，**无需修改任何业务代码**
- 支持所有主流编程语言和框架

### 🎁 免费测试
- 注册即送测试额度，**零成本体验全部功能**
- 无需绑定信用卡，开箱即用

---

## 📋 支持模型列表 | Supported Models

| 模型系列 | 支持模型 | 状态 |
|---------|---------|------|
| **OpenAI GPT** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, o1, o1-mini, o3-mini | ✅ 已支持 |
| **Anthropic Claude** | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus | ✅ 已支持 |
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro | ✅ 已支持 |
| **Antigravity** | Antigravity 全系列 | ✅ 已支持 |
| **DeepSeek** | DeepSeek V3, DeepSeek R1 | 🔜 即将支持 |
| **通义千问** | Qwen-Max, Qwen-Plus | 🔜 即将支持 |
| **Meta Llama** | Llama 3, Llama 3.1 | 🔜 即将支持 |

> 📌 模型持续更新中，访问 [ahg.codes](https://ahg.codes) 获取最新模型列表

---

## 🚀 快速开始 | Quick Start

### 前置条件 | Prerequisites
1. 访问 [ahg.codes](https://ahg.codes) 注册账号
2. 获取你的 API Key（注册即送免费额度）
3. 将 `base_url` 设置为 `https://ahg.codes/v1`

### Base URL
```
https://ahg.codes/v1
```

---

### 📌 cURL 示例

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {
        "role": "user",
        "content": "Hello, BlueEagle AI Gateway!"
      }
    ],
    "temperature": 0.7
  }'
```

---

### 📌 Python 示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello, BlueEagle AI Gateway!"}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
```

> 💡 只需将 `base_url` 改为 `https://ahg.codes/v1`，原有代码无需任何其他修改

---

### 📌 Node.js 示例

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: "YOUR_API_KEY",
  baseURL: "https://ahg.codes/v1"
});

async function main() {
  const response = await client.chat.completions.create({
    model: "gpt-4o",
    messages: [
      { role: "system", content: "You are a helpful assistant." },
      { role: "user", content: "Hello, BlueEagle AI Gateway!" }
    ],
    temperature: 0.7
  });

  console.log(response.choices[0].message.content);
}

main();
```

---

## 💰 充值与计费说明 | Pricing & Billing

### 计费规则 | Billing Rules

| 项目 | 说明 |
|------|------|
| 充值比例 | **1元人民币 = 1美元官方额度** |
| 消耗倍率 | **0.09x**（官方定价的9%） |
| 计费方式 | 按量计费，用多少扣多少 |
| 额度有效期 | **永久有效，不清零** |
| 最低充值 | 访问官网查看最新门槛 |

### 费用示例 | Cost Example

以 **GPT-4o** 为例（官方定价：$5.00 / 1M input tokens）：

| 调用量 | 官方费用 | 蓝鹰费用 | 节省 |
|--------|---------|---------|------|
| 100万 input tokens | $5.00 | **¥0.45** | **节省91%** |
| 1000万 input tokens | $50.00 | **¥4.50** | **节省91%** |
| 1亿 input tokens | $500.00 | **¥45.00** | **节省91%** |

> 💡 充值10元人民币 = 10美元额度，按0.09x倍率计算，实际可调用约 **$111** 等值的官方API

---

## ⚔️ 竞品对比 | Competitive Comparison

| 对比维度 | 🔥 蓝鹰AI网关 | 中转站A | 中转站B | 官方直连 |
|---------|-------------|--------|--------|---------|
| **消耗倍率** | **0.09x** | 0.5x | 0.3x | 1.0x |
| **充值比例** | **1:1** | 1:7 | 1:5 | 1:1 |
| **综合成本** | **极低 ⭐⭐⭐⭐⭐** | 高 | 中 | 极高 |
| **号池类型** | **100%原生官方** | 混合 | 共享 | 原生 |
| **故障切换** | **毫秒级自动** | 无 | 手动 | 无 |
| **OpenAI兼容** | ✅ 完全兼容 | ⚠️ 部分兼容 | ⚠️ 部分兼容 | ✅ |
| **额度有效期** | **永久** | 30天 | 90天 | 按月计费 |
| **免费测试** | ✅ 注册即送 | ❌ | ⚠️ 有限 | ✅ 有免费额度 |
| **支持模型数** | **20+** | 10+ | 15+ | 各自独有 |

---

## 📂 项目文件结构 | Project Structure

```
BlueEagle-AI-Gateway/
├── README.md                  # 项目说明文档（本文件）
├── LICENSE                    # MIT 开源协议
├── examples/
│   ├── python_example.py      # Python 调用示例
│   ├── nodejs_example.js      # Node.js 调用示例
│   └── curl_example.sh        # cURL 调用示例
```

---

## 📞 联系与支持 | Contact & Support

| 渠道 | 链接 |
|------|------|
| 🌐 **官方网站** | [ahg.codes](https://ahg.codes) |
| 📧 **邮箱** | 通过官网联系 |
| 💬 **在线客服** | 官网在线支持 |

---

## ⚠️ 免责声明 | Disclaimer

本项目仓库仅用于**蓝鹰AI网关（BlueEagle AI Gateway）** 的服务介绍与使用说明。所有AI模型的版权归原作者及其所属公司所有。蓝鹰AI网关仅提供API中转服务，不存储、不修改用户的任何对话内容。

使用本服务时，请遵守相关AI模型的使用条款及当地法律法规。

This repository is for informational purposes only, describing the BlueEagle AI Gateway service. All AI models referenced are property of their respective owners. BlueEagle AI Gateway provides API relay services only and does not store or modify any user conversation content.

Users must comply with the terms of service of respective AI models and applicable local laws and regulations.

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star！⭐**

**If you find this project helpful, please give it a Star! ⭐**

[开始使用 →](https://ahg.codes)

</div>
