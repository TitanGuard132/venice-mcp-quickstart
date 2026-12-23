# Venice AI MCP Quickstart (`@veniceai/mcp-server`)

### Transparent Win-Win: Direct Signup vs. Verified Referral Link (`BP-eH2`)

| Path | Cost to You | Bonus Credits You Get | Supports This Free Open-Source Repo? |
| :--- | :--- | :--- | :--- |
| **Direct Signup (`venice.ai`)** | $18/mo (same) | **$0** bonus credits | No ($0) |
| **Via Verified Link ([`venice.ai/chat?ref=BP-eH2`](https://venice.ai/chat?ref=BP-eH2))** | **$18/mo ($0 extra)** | **+$10 Free API & Studio Credits** upon Pro upgrade | **Yes (+$10 credits to maintainer)** |

```text
[1. Click ?ref=BP-eH2] ──▶ [2. Stay in Same Tab after /chat/agent redirect] ──▶ [3. Upgrade to Pro] ──▶ +$10 Credits for BOTH Sides
```

Ready-to-paste **Model Context Protocol (MCP)** configurations and zero-dependency API smoke tests for connecting **Venice AI** (zero-data-retention private models, uncensored open-source LLMs, Flux image generation, and AI video studio) to **Claude Desktop**, **Cursor IDE**, **Windsurf**, and **Cline**.

- **Full Web Guide:** https://titanguard132.github.io/venice-ai-private-guide/venice-mcp-server-setup.html
- **Promo & Referral Rules (2026):** https://titanguard132.github.io/venice-ai-private-guide/venice-ai-promo-referral-code-2026.html

---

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

---

## 2. Verify Your Venice API Key (Python or Node.js)

```bash
# Python 3.10+ (zero external dependencies)
export VENICE_API_KEY="your_key"
python scripts/verify_venice_api.py

# Node 18+ (zero external dependencies)
node scripts/smoke_test.mjs
```

---

## 3. Getting an API Key + $10 Free API & Studio Credits (Disclosed Referral)

If you don't have a Venice Pro account yet and want **$10 in free bonus API/Studio credits** after upgrading to Pro ($18/mo):

- **Official Give $10, Get $10 Link:** https://venice.ai/chat?ref=BP-eH2 (Code: `BP-eH2`)
- **Important Attribution Note:** Clicking `?ref=BP-eH2` redirects cleanly to `/chat/agent` without showing a guest banner — stay in the **same browser tab** (and pause ad-blockers briefly) while creating your account and upgrading to Pro so the $10 bonus credits attach reliably.

*(Disclosure: personal referral link — both sides receive $10 in Venice usage credits after Pro upgrade at $0 extra cost to you. All scripts and configs above also work with any standard Venice API key.)*

---

## 4. Optional Companion Track-1 MCP Server: Zero-429 Web Research & Scraping via Webshare Remote MCP (`https://mcp.webshare.io/`)

Pair Venice AI's zero-data-retention inference with **Webshare's official hosted remote MCP server (`https://mcp.webshare.io/`)** so your coding agents can manage rotating proxies, audit bandwidth/error stats, and scrape without IP blocks (zero local server install, OAuth 2.0 read-only defaults):

```bash
claude mcp add --transport http webshare https://mcp.webshare.io/
```

- **Ready-to-Use Dual-MCP Template Repo (Claude Code, Cursor, Windsurf & Cline + 10 Agent Workflows):** https://github.com/TitanGuard132/webshare-mcp-ai-agent-starter
- **Claim 10 FREE Permanent Proxies (1 GB/mo, Zero Credit Card Required):** https://www.webshare.io/?referral_code=dwphcnxprp56 *(Code: `dwphcnxprp56` — transparent `$0` extra cost win-win referral link that supports maintaining these free open-source MCP starter kits; pause ad-blockers briefly on signup.)*
