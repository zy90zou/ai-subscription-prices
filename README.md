# AI Subscription Prices & Limit Tracker (2026)

An open, source-checked tracker of consumer AI subscription tiers, hidden usage multipliers, and billing policy changes across **OpenAI (ChatGPT)**, **Anthropic (Claude)**, **Google (Gemini)**, **Cursor**, and **Perplexity**.

- **Last verified:** 2026-12-03
- **Machine-readable data:** [`prices.json`](./prices.json)
- **Change history:** [`CHANGELOG.md`](./CHANGELOG.md)
- **Full field notes & bilingual breakdowns:** [aisubmart.com/en/](https://aisubmart.com/en/) · [中文站 (AI订阅指南)](https://aisubmart.com/)

> Prices and allowances reflect official vendor pricing pages on the verified date. Always confirm against the vendor's checkout screen before paying.

---

## 1. Current Individual Plans

| Vendor | Tier | Monthly / Annual | Key Allowance & Catch | Deep Dive |
| --- | --- | --- | --- | --- |
| **OpenAI** | ChatGPT Plus | $20 / — | 5-hour rolling caps; GPT-6.1 Sol; no API bundled | [Guide](https://aisubmart.com/en/post-chatgpt-plus-guide) |
| **OpenAI** | ChatGPT Pro 100 | $100 / — | No 5-hour wall; **excludes Ultrafast** | [Pro 3 tiers](https://aisubmart.com/en/post-chatgpt-pro-three-tiers) |
| **OpenAI** | ChatGPT Pro 200 | $200 / — | Shared Work + Codex pool; selective Ultrafast (**8x burn**) | [Ultrafast 8x](https://aisubmart.com/en/post-chatgpt-ultrafast-8x-burn-rate) |
| **OpenAI** | ChatGPT Pro 500 | $500 / — | Highest Work + Codex ceiling; full flagship Ultrafast | [Ultrafast 8x](https://aisubmart.com/en/post-chatgpt-ultrafast-8x-burn-rate) |
| **Anthropic** | Claude Pro | $20 / $200 | 1x baseline (5h + weekly); Claude Code included | [Claude Pro](https://aisubmart.com/en/post-claude-pro-guide) |
| **Anthropic** | Claude Max | $100 / — | 5x Pro usage + $100 API credits | [Max vs Pro](https://aisubmart.com/en/post-max-vs-pro-hundred) |
| **Anthropic** | Claude Ultra | $200 / — | 10x weekly Pro + $200 API credits; 5h cap lifted for verified accounts | [Ultra rename](https://aisubmart.com/en/post-claude-ultra-renamed) |
| **Google** | AI Plus | $4.99 / — | 2x free limits; Pro models removed | [Plus downgrade](https://aisubmart.com/en/post-google-ai-plus-downgrade) |
| **Google** | AI Pro | $19.99 / $199.99 | 4x limits, 5 TB storage, Argon access in IDE | [Google 4 plans](https://aisubmart.com/en/post-google-ai-plans-guide) |
| **Google** | AI Ultra | $99.99–$199.99 / — | 5x–20x Pro limits; YouTube Premium family perk | [Ultra perk](https://aisubmart.com/en/post-ai-ultra-youtube-premium-family) |
| **Cursor** | Plus / Premium | $8 / $30 ($80 / $300 yr) | $20 Pro retired; Premium = 4x + cloud agents & Bugbot | [Four tiers](https://aisubmart.com/en/post-cursor-four-tier-pricing-api-bill) |
| **Cursor** | Super / Ultra | $100 / $200 | 15x / 50x native pool; **third-party models may bill API rates** | [API billing](https://aisubmart.com/en/post-cursor-four-tier-pricing-api-bill) |
| **Perplexity** | Education Pro / Pro | $10 / $20 ($200 yr) | SheerID $10; Pro includes weekly built-in Computer quota | [Pro review](https://aisubmart.com/en/post-perplexity-pro-what-you-pay) |
| **Perplexity** | Max | $200 / $2,000 | 10,000 Computer credits (~$100 value) + Model Council | [Max $200 math](https://aisubmart.com/en/post-perplexity-max-computer-credits) |

---

## 2. Hidden Rules Worth Knowing Before Paying

- **ChatGPT Ultrafast = 8x quota burn** (6x on select credit paths). Leaving it enabled by default can drain a monthly Work + Codex pool in two days ([breakdown](https://aisubmart.com/en/post-chatgpt-ultrafast-8x-burn-rate)).
- **Cursor retired $20 Pro**: switching to external third-party models inside the IDE can trigger separate pay-as-you-go API charges ([breakdown](https://aisubmart.com/en/post-cursor-four-tier-pricing-api-bill)).
- **Claude Ultra 5-hour removal requires automatic account verification**: check `Settings → Usage` for the absence of the "Current session" bar ([breakdown](https://aisubmart.com/en/post-claude-ultra-renamed)).
- **Phone verification ceilings**: both Claude and OpenAI allow at most 3 accounts per phone number, and OpenAI counts deleted accounts ([breakdown](https://aisubmart.com/en/post-claude-phone-three-accounts)).
- **Claude KYC / Verification Portal**: if an account triggers Persona KYC or Verification Portal, close Claude tabs/apps before switching IP ([walkthrough](https://aisubmart.com/en/post-claude-kyc-verification-solution)).

---

## 3. 中文快速入口

- [ChatGPT Plus / Claude Pro / Gemini 三大会员横向对比](https://aisubmart.com/post-ai-membership-comparison)
- [开一次 Ultrafast 扣 8 倍额度：Pro 200 和 Pro 500 怎么两天见底](https://aisubmart.com/post-chatgpt-ultrafast-8x-burn-rate)
- [Cursor 砍掉 $20 Pro 换新四档：为什么选了 $30 还要另付 API 账单](https://aisubmart.com/post-cursor-four-tier-pricing-api-bill)
- [Perplexity Max $200 拆账：10,000 Computer 积分值不值](https://aisubmart.com/post-perplexity-max-computer-credits)
- [Claude 弹出 KYC 身份或门户认证怎么过](https://aisubmart.com/post-claude-kyc-verification-solution)

---

## 4. Contributing & Updates

Spotted a pricing or quota change? Open an issue or PR with a link to the official vendor pricing or help page.
