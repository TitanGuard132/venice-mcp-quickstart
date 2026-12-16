// Node 18+ zero-dependency smoke test for Venice AI OpenAI-compatible API
const baseUrl = (process.env.VENICE_BASE_URL || "https://api.venice.ai/api/v1").replace(/\/$/, "");
const apiKey = (process.env.VENICE_API_KEY || "").trim();

if (!apiKey) {
  console.error("ERROR: Set VENICE_API_KEY before running smoke_test.mjs");
  process.exit(1);
}

const res = await fetch(`${baseUrl}/models`, {
  headers: { Authorization: `Bearer ${apiKey}` },
});

if (!res.ok) {
  console.error(`HTTP ${res.status} ${res.statusText}`);
  process.exit(2);
}

const data = await res.json();
console.log(`OK: Connected to ${baseUrl} (${(data.data || []).length} models)`);