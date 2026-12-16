# Venice AI MCP Quickstart (`@veniceai/mcp-server`)

Ready-to-paste **Model Context Protocol (MCP)** configurations and zero-dependency API smoke tests for connecting **Venice AI** (zero-data-retention private models, uncensored open-source LLMs, Flux image generation, and AI video studio) to **Claude Desktop**, **Cursor IDE**, **Windsurf**, and **Cline**.

- **Full Web Guide:** https://titanguard132.github.io/venice-ai-private-guide/venice-mcp-server-setup.html
- **Promo & Referral Rules (2026):** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-promo-referral-code-2026.html

## 1. Quick MCP Configuration (`Claude Desktop`, `Cursor`, `Cline`)

Copy [`configs/claude_desktop_config.json`](configs/claude_desktop_config.json) or [`configs/cursor_mcp.json`](configs/cursor_mcp.json):

```json
{
  "mcpServers": {
    "venice": {
      "command": "npx",
      "args": ["-y", "@veniceai/mcp-server"],
      "env": {
        "VENICE_API_KEY": "YOUR_VENICE_API_KEY_HERE"
      }
    }
  }
}
```

## 2. Verify Your Venice API Key (Python or Node.js)

```bash
# Python 3.10+ (zero external dependencies)
export VENICE_API_KEY="your_key"
python scripts/verify_venice_api.py

# Node 18+ (zero external dependencies)
node scripts/smoke_test.mjs
```

## 3. Getting an API Key + $10 Free API & Studio Credits (Disclosed Referral)

If you don't have a Venice Pro account yet and want **$10 in free bonus API/Studio credits** after upgrading to Pro ($18/mo):

- **Official Give $10, Get $10 Link:** https://venice.ai/chat?ref=jLW2QD (Code: `jLW2QD`)
- **Important Attribution Note:** Clicking `?ref=jLW2QD` redirects cleanly to `/chat/agent` without showing a guest banner—stay in the **same browser session/tab** while creating your account and upgrading to Pro so the $10 bonus credits attach reliably.

*(Disclosure: personal referral link — both sides receive $10 in Venice usage credits after Pro upgrade at $0 extra cost to you. All scripts and configs above also work with any standard Venice API key.)*