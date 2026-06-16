/**
 * 蓝鹰AI网关 (BlueEagle AI Gateway) - Node.js 调用示例
 * Official Site: https://ahg.codes
 * Base URL: https://ahg.codes/v1
 */

import OpenAI from "openai";

// ============================================
// 配置 | Configuration
// ============================================
const API_KEY = "YOUR_API_KEY"; // 替换为你的API Key | Replace with your API Key
const BASE_URL = "https://ahg.codes/v1";

const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

// ============================================
// 示例1：基础对话 | Basic Chat Completion
// ============================================
async function basicChat() {
  const response = await client.chat.completions.create({
    model: "gpt-4o", // 支持: gpt-4o, claude-4-sonnet, gemini-2.5-pro 等
    messages: [
      { role: "system", content: "You are a helpful assistant." },
      { role: "user", content: "你好，请介绍一下蓝鹰AI网关的核心优势。" },
    ],
    temperature: 0.7,
    max_tokens: 1024,
  });
  console.log("回复内容:", response.choices[0].message.content);
  console.log("消耗Token:", response.usage);
  return response;
}

// ============================================
// 示例2：流式输出 | Streaming Response
// ============================================
async function streamingChat() {
  const stream = await client.chat.completions.create({
    model: "gpt-4o",
    messages: [{ role: "user", content: "请用中文写一首关于AI的诗。" }],
    stream: true,
    temperature: 0.8,
  });
  process.stdout.write("流式输出: ");
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log();
}

// ============================================
// 示例3：多模型切换 | Multi-Model Switching
// ============================================
async function multiModelDemo() {
  const models = [
    "gpt-4o", // OpenAI GPT-4o
    "gpt-4o-mini", // OpenAI GPT-4o-mini
    "claude-4-sonnet", // Anthropic Claude 4 Sonnet
    "gemini-2.5-pro", // Google Gemini 2.5 Pro
  ];

  for (const model of models) {
    console.log(`\n--- 使用模型: ${model} ---`);
    const response = await client.chat.completions.create({
      model: model,
      messages: [{ role: "user", content: "用一句话介绍你自己。" }],
      max_tokens: 100,
    });
    console.log(`回复: ${response.choices[0].message.content}`);
  }
}

// ============================================
// 示例4：函数调用 | Function Calling
// ============================================
async function functionCallingDemo() {
  const tools = [
    {
      type: "function",
      function: {
        name: "get_weather",
        description: "获取指定城市的天气信息",
        parameters: {
          type: "object",
          properties: {
            city: {
              type: "string",
              description: "城市名称",
            },
          },
          required: ["city"],
        },
      },
    },
  ];

  const response = await client.chat.completions.create({
    model: "gpt-4o",
    messages: [{ role: "user", content: "北京今天天气怎么样？" }],
    tools: tools,
    tool_choice: "auto",
  });
  console.log("函数调用结果:", response.choices[0].message);
}

// ============================================
// 运行 | Run
// ============================================
async function main() {
  console.log("=".repeat(50));
  console.log("蓝鹰AI网关 Node.js 调用示例");
  console.log("BlueEagle AI Gateway - Node.js Example");
  console.log("官方网站: https://ahg.codes");
  console.log("=".repeat(50));

  // 运行基础对话
  await basicChat();

  // 取消注释以运行其他示例
  // await streamingChat();
  // await multiModelDemo();
  // await functionCallingDemo();
}

main().catch(console.error);
