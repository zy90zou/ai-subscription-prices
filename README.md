# 2026 AI 会员订阅价格表与额度机制追踪（AI Subscription Prices）

**简体中文** | [English](./README.en.md) · [机器可读数据 `prices.json`](./prices.json) · [变动日志 `CHANGELOG.md`](./CHANGELOG.md)

> 长期追踪 **ChatGPT（Plus / Pro 100 / 200 / 500）**、**Claude（Pro / Max / Ultra）**、**Google AI / Gemini / 反重力（Antigravity）**、**Grok / SuperGrok（The X Subscription）**、**Cursor**、**GitHub Copilot**、**Perplexity**、**Runway / 可灵 / Midjourney**、**Windsurf / Devin / Replit** 等主流 AI 会员的官方定价、隐藏扣率、退订退款与额度变动。
>
> - **最新核对日期**：2026-12-05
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
| **Google** | AI Pro（含反重力港澳） | $19.99 / $199.99（港币 ~HK$158） | 4x 额度、5 TB 存储、港澳直连反重力解锁 Gemini 4 Neon/Carbon | [Google 四档](https://aisubmart.com/post-google-ai-plans-guide) · [港澳实测](https://aisubmart.com/post-gemini-claude-hong-kong-macau-availability) |
| **Google** | AI Ultra | $99.99–$199.99（港币 ~HK$799） | 5x–20x Pro 额度；含 YouTube Premium 家庭组权益 | [Ultra 家庭组实测](https://aisubmart.com/post-ai-ultra-youtube-premium-family) |
| **xAI (Grok)** | The X Subscription（原 SuperGrok） | $8 / $30 / $100 / $200（年付省 16.7%） | Grok + Cursor + X 合并共池（1x / 4x / 15x / 50x） | [2026 Grok 五档拆账](https://aisubmart.com/post-grok-subscription-guide) |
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
- `2026-12-14` · [NBER 1.74 亿人账单实测：AI 订阅一年流失超半数、留存仅 20%–45%，为什么普通人不该锁年费](https://aisubmart.com/post-nber-ai-subscription-churn-retention-math)
- `2026-12-14` · [Google 12 月 10 日发布 Gemini Transcribe 1：单次转写 8 小时录音，但说话人分离只支持 15 分钟内](https://aisubmart.com/post-gemini-transcribe-1-8h-audio-limits)
- `2026-12-14` · [Gemini Notebook（原 NotebookLM）接上 Gemini 4 推理：幻觉降 93%、提速 33%，免费版和付费版差在哪](https://aisubmart.com/post-gemini-notebook-4-upgrades-paid-vs-free)
- `2026-12-14` · [Gemini 4 Live 上线 0.39 秒低延迟与主动看画面：对比 ChatGPT GPT-Live，语音和同传该给谁付钱](https://aisubmart.com/post-gemini-4-live-vs-gpt-live-voice-comparison)
- `2026-12-13` · [OpenAI 12 月 9 日首次公布单次耗电：中位数 0.33 Wh，平均值却飙到 2.9 Wh，看懂 $20 月卡为何越限越紧](https://aisubmart.com/post-openai-energy-report-why-20-plans-cap-power-users)
- `2026-12-13` · [Anthropic 12 月 10 日发 Model 7 风险更新：下一代旗舰预训练延至明年 1 月，对 Claude 订户有什么影响](https://aisubmart.com/post-anthropic-model-7-risk-report-pretraining-delay)
- `2026-12-13` · [AI 订阅超市代理与合伙人实操手册：为什么建议直接升合伙人（再低 5%）、佣金怎么算、售后谁兜底](https://aisubmart.com/post-aisubmart-agent-partner-playbook)
- `2026-12-13` · [12 月 15 日 OpenAI 正式关停自助微调：倒计时 48 小时，旧模型还能推理多久、哪四类接口会直接报错](https://aisubmart.com/post-openai-self-serve-finetuning-cutoff-dec15)
- `2026-12-12` · [OpenAI 联手 Moonshot 上线 ChatGPT 24 小时强制暂停：触发阶梯、误伤边界与团队账号连坐风险](https://aisubmart.com/post-chatgpt-24h-safety-pause-moonshot-rules)
- `2026-12-12` · [OpenAI 官方礼品卡上线：国内用户能用它绕开外卡付 ChatGPT Plus 吗，6 条硬限制一次拆清](https://aisubmart.com/post-openai-gift-cards-us-rules-wallet-limits)
<!-- AUTO-LATEST-ZH:END -->

> 以上列表由 GitHub Actions 每日自动同步自 [aisubmart.com/feed.xml](https://aisubmart.com/feed.xml)，机器可读版见 [`latest-posts.json`](./latest-posts.json)。

---

## 四、常见问题（FAQ：成品号、退款、学生认证与港澳可用性）

- **Gemini Pro 成品号和 Jio 成品号有什么区别？**  
  Jio 成品号来自印度运营商促销通道，价格最低但易触发回收或印度手机二次验证，只适合短期测试、不要往 5 TB 云盘存私人文件；长期使用优先自有号代充或正规独享号（[完整避坑与 4 项验号步骤](https://aisubmart.com/post-gemini-pro-jio-ready-account-guide)）。
- **Google AI / ChatGPT / Claude 自动续费扣错费怎么退款？**  
  取消自动续费不会自动退款，必须回到原收款渠道（官网、Google Play 或 Apple App Store）在 48 小时内单独申请退款；Google AI 退订前记得先查 `one.google.com/storage` 防止超过 15 GB 导致 Gmail 停收（[Google AI 退款实操](https://aisubmart.com/post-google-ai-refund-cancel-guide) · [通用退订路径](https://aisubmart.com/post-cancel-subscription-right)）。
- **Telegram 上的 SheerID 学生认证机器人靠谱吗？**  
  不靠谱。2026 年 SheerID 批量模板复审通常在 2–6 周内撤销优惠并连坐主号；在校生自己传学信网英文报告 5 分钟可免费过验（Perplexity Education Pro $10/月、Figma Education 免费），非学生建议走官方年付或独享月卡（[风险拆解与 4 大正规学生优惠](https://aisubmart.com/post-sheerid-student-bot-risks-guide)）。
- **2026 年底圣诞/元旦主流 AI 会员有大促折扣吗？**  
  ChatGPT Plus、Claude、Cursor 基本没有圣诞五折，全年最稳的省钱方式是常用工具走官方年付省 16.7%（第 10 个月回本），低频工具按需开月付（[6 家平台年底真实省钱账](https://aisubmart.com/post-ai-year-end-christmas-deals-2026)）。
- **港澳地区能直接用 Gemini、谷歌反重力（Antigravity）和 Claude 吗？**  
  2026 年 12 月 3 日起谷歌反重力正式开放港澳免代理直连（港币 Plus ~HK$38 / Pro ~HK$158 / Ultra ~HK$799），但 AI Studio 公开 API 与 Anthropic 全线（Claude.ai / Claude Code / 反重力内 Claude）仍限制港澳（[港澳权限全表](https://aisubmart.com/post-gemini-claude-hong-kong-macau-availability)）。

---

## 五、国内用户开通与避坑入口

- **不想自己折腾外币卡？先看账再下单**：[直充、代充、成品号与合租对比](https://aisubmart.com/post-account-vs-topup-vs-direct)
- **ChatGPT Plus 绑卡被拒 / 支付失败排查**：[6 步逐项排查清单](https://aisubmart.com/post-chatgpt-plus-payment-declined)
- **三大会员怎么选不花冤枉钱**：[ChatGPT Plus vs Claude Pro vs Gemini](https://aisubmart.com/post-ai-membership-comparison)
- **今日实时价目表（自有账号代充 / 独享成品号）**：[https://aisubmart.com/price](https://aisubmart.com/price)

---

## 六、纠错与更新

所有价格与规则均对照各厂商官方定价页与帮助中心核对。如发现官方最新调价或额度变动，欢迎直接提 Issue / PR。
