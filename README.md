# 2026 AI 会员订阅价格表与额度机制追踪（AI Subscription Prices）

**简体中文** | [English](./README.en.md) · [机器可读数据 `prices.json`](./prices.json) · [变动日志 `CHANGELOG.md`](./CHANGELOG.md)

> 长期追踪 **ChatGPT（Plus / Pro 100 / 200 / 500）**、**Claude（Pro / Max / Ultra）**、**Gemini（AI Plus / Pro / Ultra）**、**Cursor**、**GitHub Copilot**、**Perplexity**、**Runway / 可灵 / Midjourney**、**Windsurf / Devin / Replit** 等主流 AI 会员的官方定价、隐藏扣率与额度变动。
>
> - **最新核对日期**：2026-12-04
> - **完整实测文章（中英双语 100+ 篇）**：[AI订阅指南（aisubmart.com）](https://aisubmart.com/)
> - **每日实时价目表（代充 / 独享成品号）**：[查看今日价目表](https://aisubmart.com/price)
> - **Claude 弹 KYC / 门户验证自助解决**：[查看韩国 KCB 过验方案](https://aisubmart.com/post-claude-kyc-verification-solution)

---

## 一、2026 主流 AI 会员官方价目总表

| 厂商 / 平台 | 档位 | 月费 / 年付 | 核心额度与最容易踩的坑 | 实测拆账 |
| --- | --- | --- | --- | --- |
| **OpenAI** | ChatGPT Plus | $20 / 无 | 5 小时滚动限流；GPT-6.1 Sol；不含 API | [开通与选档](https://aisubmart.com/post-chatgpt-plus-guide) |
| **OpenAI** | ChatGPT Pro 100 | $100 / 无 | 取消 5 小时窗；**不含 Ultrafast** | [Pro 三档对比](https://aisubmart.com/post-chatgpt-pro-three-tiers) |
| **OpenAI** | ChatGPT Pro 200 | $200 / 无 | Work + Codex 共池；Codex 局部 Ultrafast（**8 倍扣额**） | [8 倍扣额拆账](https://aisubmart.com/post-chatgpt-ultrafast-8x-burn-rate) |
| **OpenAI** | ChatGPT Pro 500 | $500 / 无 | 最高 Work + Codex 总量；旗舰完整 Ultrafast | [8 倍扣额拆账](https://aisubmart.com/post-chatgpt-ultrafast-8x-burn-rate) |
| **Anthropic** | Claude Pro | $20 / $200 | 1x 基准（5h + 周上限）；含 Claude Code | [Claude Pro 实测](https://aisubmart.com/post-claude-pro-guide) |
| **Anthropic** | Claude Max | $100 / 无 | 5x Pro 用量 + $100 API 积分 | [Max vs Pro](https://aisubmart.com/post-max-vs-pro-hundred) |
| **Anthropic** | Claude Ultra | $200 / 无 | 10x 周总量 + $200 API 积分；自动验证账号取消 5h 窗 | [Ultra 改名拆解](https://aisubmart.com/post-claude-ultra-renamed) |
| **Google** | AI Plus | $4.99 / 无 | 2x 免费额度；已移除 Pro 模型 | [Plus 降级实测](https://aisubmart.com/post-google-ai-plus-downgrade) |
| **Google** | AI Pro | $19.99 / $199.99 | 4x 额度、5 TB 存储、IDE 内可用 Gemini 4 Argon | [Google 四档对照](https://aisubmart.com/post-google-ai-plans-guide) |
| **Google** | AI Ultra | $99.99–$199.99 | 5x–20x Pro 额度；含 YouTube Premium 家庭组权益 | [Ultra 家庭组实测](https://aisubmart.com/post-ai-ultra-youtube-premium-family) |
| **Cursor** | Plus / Premium | $8 / $30（年付 $80 / $300） | 旧 $20 Pro 已取消；Premium 为 4x + 云端 Agent / Bugbot | [新四档与 API 账单](https://aisubmart.com/post-cursor-four-tier-pricing-api-bill) |
| **Cursor** | Super / Ultra | $100 / $200 | 15x / 50x 原生池；**第三方模型可能另按 API 扣费** | [新四档与 API 账单](https://aisubmart.com/post-cursor-four-tier-pricing-api-bill) |
| **GitHub** | Copilot Pro / Pro+ / Max | $10 / $39 / $100 | 改按 AI Credits（1 分=$0.01）：1,500 / 7,000 / 20,000 分；补全无限 | [Copilot 积分拆账](https://aisubmart.com/post-github-copilot-ai-credits-shift) |
| **Perplexity** | Education Pro / Pro | $10 / $20（年付 $200） | 高校 SheerID 认证 $10；Pro 含每周内置 Computer 额度 | [Pro 实测](https://aisubmart.com/post-perplexity-pro-what-you-pay) |
| **Perplexity** | Max | $200 / $2,000 | 含 10,000 Computer 积分（约 $100 面值）+ Model Council | [Max $200 值不值](https://aisubmart.com/post-perplexity-max-computer-credits) |
| **AI 视频** | Runway Max / 可灵 Pro / MJ Pro | $95 / $32.56 / $60 | Sora 已停服；Runway 取消无限档（仅 Max 可滚存 1 月） | [三家视频会员对比](https://aisubmart.com/post-runway-kling-midjourney-video-math) |
| **编程代理** | Windsurf / Devin / Replit | 均 $20 起步 | 日周配额 vs ACU 超额 vs 等额 $20 积分（含托管） | [三家代理计费对比](https://aisubmart.com/post-windsurf-devin-replit-agent-pricing) |

---

## 二、付费前最容易忽略的 7 条隐藏规则

1. **ChatGPT Ultrafast = 8 倍扣额度**（部分积分路径 6 倍）：全程开着写两天代码，就能把 Pro 200 一个月的池子提前抽干（[详解](https://aisubmart.com/post-chatgpt-ultrafast-8x-burn-rate)）。
2. **Cursor 砍掉 $20 Pro，且外部模型另收 API 费**：在 IDE 里切到特定 Claude / GPT / Gemini 外部配置会绕开原生池按量扣费（[详解](https://aisubmart.com/post-cursor-four-tier-pricing-api-bill)）。
3. **GitHub Copilot 全面改按 AI Credits**：1 积分 = $0.01，行内补全仍无限，聊天/Agent 按 token 扣；建议先在后台把超额上限锁死为 $0（[详解](https://aisubmart.com/post-github-copilot-ai-credits-shift)）。
4. **Claude Ultra 取消 5 小时窗需要账号自动验证**：进 `Settings → Usage` 看有没有「Current session」条，没有才算真正解锁（[详解](https://aisubmart.com/post-claude-ultra-renamed)）。
5. **手机验证名额上限**：Claude 和 OpenAI 都是 1 个手机号最多绑 3 个账号，OpenAI 删号不退名额（[详解](https://aisubmart.com/post-claude-phone-three-accounts)）。
6. **Claude 弹出 KYC / 门户验证切忌开着页面切 IP**：必须先彻底关闭 Claude 网页端和桌面客户端，再切韩国 IP，否则成功率至少降一半（[完整 5 步方案](https://aisubmart.com/post-claude-kyc-verification-solution)）。
7. **谷歌反重力（Antigravity）12 月 3 日正式开放港澳，但三层区服对齐收紧**：香港/澳门可免代理直连（Plus 约 HK$38、Pro 约 HK$158 解锁 Gemini 4 Neon/Carbon、Ultra 约 HK$799），账号区服/IP/账单地址不一致更易触发风控；Anthropic 全线仍限制港澳，反重力内的 Claude 模型依旧不可用（[港澳实测与对照](https://aisubmart.com/post-gemini-claude-hong-kong-macau-availability)）。

---

## 三、最新实测与变动文章（每日自动同步）

<!-- AUTO-LATEST-ZH:START -->
- `2026-12-04` · [12 月 3 日谷歌反重力（Antigravity）正式开放港澳：Gemini 4 可直连，Claude 仍受限](https://aisubmart.com/post-gemini-claude-hong-kong-macau-availability)
- `2026-12-03` · [¥60 买 ChatGPT Plus 成品号靠谱吗？到手必做的 3 件事和质保边界](https://aisubmart.com/post-budget-chatgpt-plus-ready-account-guide)
- `2026-12-03` · [Windsurf、Devin、Replit Agent 三套计费账：写代码的钱怎么花最稳](https://aisubmart.com/post-windsurf-devin-replit-agent-pricing)
- `2026-12-03` · [Sora 停服、Runway 取消无限档：AI 视频订阅的钱现在该给谁](https://aisubmart.com/post-runway-kling-midjourney-video-math)
- `2026-12-03` · [GitHub Copilot 砍掉高级请求次数改按积分扣：Pro $10 到 Max $100 怎么选](https://aisubmart.com/post-github-copilot-ai-credits-shift)
- `2026-12-02` · [开一次 Ultrafast 扣 8 倍额度：Pro 200 和 Pro 500 怎么两天见底](https://aisubmart.com/post-chatgpt-ultrafast-8x-burn-rate)
- `2026-12-02` · [Perplexity Max $200 拆账：10,000 Computer 积分，还是 $20 Pro 就够](https://aisubmart.com/post-perplexity-max-computer-credits)
- `2026-12-02` · [Cursor 砍掉 $20 Pro 换新四档：为什么选了 $30 还要另付 API 账单](https://aisubmart.com/post-cursor-four-tier-pricing-api-bill)
- `2026-12-02` · [Claude 弹出 KYC 身份或门户认证卡住了？韩国 KCB 双通道自助过验方案](https://aisubmart.com/post-claude-kyc-verification-solution)
- `2026-11-30` · [规划器挑 Claude，执行器挑 Gemini，免费档没这个开关](https://aisubmart.com/post-antigravity-orchestrator-paid-only)
<!-- AUTO-LATEST-ZH:END -->

> 以上列表由 GitHub Actions 每日自动同步自 [aisubmart.com/feed.xml](https://aisubmart.com/feed.xml)，机器可读版见 [`latest-posts.json`](./latest-posts.json)。

---

## 四、国内用户开通与避坑入口

- **不想自己折腾外币卡？先看账再下单**：[直充、代充、成品号与合租对比](https://aisubmart.com/post-account-vs-topup-vs-direct)
- **ChatGPT Plus 绑卡被拒排查**：[6 步逐项排查清单](https://aisubmart.com/post-chatgpt-plus-payment-declined)
- **三大会员怎么选不花冤枉钱**：[ChatGPT Plus vs Claude Pro vs Gemini](https://aisubmart.com/post-ai-membership-comparison)
- **今日实时价目表（自有账号代充 / 独享成品号）**：[https://aisubmart.com/price](https://aisubmart.com/price)

---

## 五、纠错与更新

所有价格与规则均对照各厂商官方定价页与帮助中心核对。如发现官方最新调价或额度变动，欢迎直接提 Issue / PR。
