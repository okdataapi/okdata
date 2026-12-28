Canonical page: https://okdata.online/answers/pay-for-data-api-alipay-wechat-pay/

# Can I pay for a social media data API with Alipay or WeChat Pay?

> Paying for Douyin and Xiaohongshu data without a foreign credit card: Alipay, WeChat Pay or card top-ups, prices in US dollars, what a balance buys, and the trial credit.

**Short answer: **Yes. okdata uses a prepaid balance that you top up with Alipay, WeChat Pay or a bank card, so no foreign credit card is needed. Prices are in US dollars, from $0.00033 a call (about ¥0.0024); a Douyin search is $0.022 and a Xiaohongshu search $0.045. The balance does not expire, and a new account usually starts with $0.20 to test first.

For teams in China, the hardest step in using a foreign API is often the checkout. Developers on V2EX swap workarounds when they [cannot top up an AI API without a foreign card](https://www.v2ex.com/t/932306), and app users file requests to [support Alipay and WeChat Pay](https://github.com/CherryHQ/cherry-studio/issues/23660). A marketing team buying Douyin and Xiaohongshu data should not need a corporate Visa to start.

## How paying works here

- **Prepaid balance.** You top up first; each call takes its price from the balance. There is no subscription to cancel.
- **Three ways to pay.** Alipay, WeChat Pay or a bank card.
- **US dollar prices.** Every price is in USD, with rough yuan figures on Chinese pages for orientation. The cheapest call is $0.00033, about ¥0.0024.
- **No expiry, no subscription.** Unused balance stays on the account; top-ups start at $15.
- **Trial.** New accounts usually get $0.20.

For an invoice, a company transfer or other paperwork your finance team needs, write to hello@okdata.online before topping up.

## What a balance buys

| Job | Endpoint | Calls | Cost |
|---|---|---|---|
| 500 Douyin keyword searches | [Douyin video search](/apis/douyin/videos/search/) | 500 | $11.00 |
| 500 Xiaohongshu keyword searches | [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) | 500 | $22.50 |
| A month of daily brand checks, 5 keywords on both | both | 300 | $10.05 |

## Check the balance after a top-up

```bash
curl -s "https://api.okdata.online/v1/account" -H "Authorization: Bearer $OKDATA_API_KEY" | jq '.data.balance, .data.currency'

# each call also reports what it cost and what is left
curl -s -G "https://api.okdata.online/v1/douyin/search/videos" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' | jq '.meta.billing'
```

When the balance cannot cover a call, the call is refused with `insufficient_balance` and nothing is charged; top up and send it again.

## Alternatives

If your company already has a foreign card and an account with an official platform API, such as X's pay-per-use credits, that route works too for the platforms it covers. Domestic data dashboards usually sell yearly plans paid by bank transfer, which suits teams that want reports rather than raw data. For pay-as-you-go raw data in one place, every price is on the [pricing page](/pricing/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How do I get transcripts of Douyin and RedNote videos? (2026)](https://okdata.online/answers/douyin-xiaohongshu-video-to-text/)
- [Is there one API for Douyin, Xiaohongshu and WeChat Channels data?](https://okdata.online/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/CherryHQ/cherry-studio/issues/23660
- https://www.v2ex.com/t/932306

Updated 2026-11-12
