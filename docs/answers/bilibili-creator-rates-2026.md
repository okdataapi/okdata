Canonical page: https://okdata.online/answers/bilibili-creator-rates-2026/

# How much do Bilibili creators charge? Huahuo rate cards in 7 categories (December 2026)

> List prices on Huahuo, Bilibili's sponsorship marketplace, for 280 ranked creators in 7 categories: integrated and custom videos, cost per 1,000 views.

**Short answer: **On Huahuo, Bilibili's official sponsorship marketplace, as okdata read it in December 2026, the 30 best-value creators it ranks in each of 7 categories (100,000 to 1 million followers) listed a median ¥2,000 (games) to ¥8,000 (cars) for an integrated video, about ¥6 to ¥46 per 1,000 median views. Its 10 top picks per category listed 7 to 15 times more: ¥20,000 (games) to ¥120,000 (tech). A ranking page of up to 50 creators costs $0.016.

A brand that wants a sponsored video on Bilibili usually gets one quote from an agency and nothing to hold it against. Bilibili's creators publish their list prices on Huahuo (花火), the platform's official sponsorship marketplace, and Huahuo also ranks them. These are the list prices of 280 ranked creators in 7 categories, read on 12 December 2026.

## What was measured

Huahuo ranks creators three ways in each of Bilibili's sections: top picks (头部必选, the biggest names, 10 per section), best value (超值优选, high median views and engagement for the price, 30 per section) and rising stars (成长黑马, fast follower growth). We read the first two for games (游戏), tech (科技), fashion (时尚), food (美食), lifestyle (生活), knowledge (知识) and cars (汽车).

The best-value creators had 101,474 to 1,006,050 followers. The top picks had a median of 1.0 to 2.6 million, depending on the section. For each creator Huahuo lists followers, median views, engagement rate and a rate card in yuan. Two formats matter most: an integrated video (植入视频, a segment inside the creator's own video) and a custom video (定制视频, a whole video made around the brand).

## What a sponsored video costs: best-value creators

| Section | Integrated video, median | Middle half | Custom video, median | ¥ per 1,000 median views | Engagement rate |
|---|---|---|---|---|---|
| Games (游戏) | ¥2,000 | ¥1,500–4,250 | ¥5,000 | ¥6.1 | 10.2% |
| Lifestyle (生活) | ¥4,000 | ¥1,500–5,000 | ¥7,500 | ¥6.1 | 8.6% |
| Fashion (时尚) | ¥5,500 | ¥4,500–18,000 | ¥10,000 | ¥44.1 | 16.7% |
| Food (美食) | ¥6,500 | ¥4,625–14,750 | ¥10,000 | ¥13.1 | 5.9% |
| Knowledge (知识) | ¥6,600 | ¥4,000–15,000 | ¥12,500 | ¥10.6 | 5.7% |
| Tech (科技) | ¥7,800 | ¥2,950–30,250 | ¥50,000 | ¥31.9 | 6.8% |
| Cars (汽车) | ¥8,000 | ¥4,250–29,400 | ¥26,250 | ¥45.7 | 5.2% |

Cost per 1,000 views is the median across creators of their integrated-video price divided by their median views. Engagement rate is Huahuo's own median for each creator.

## The top picks

| Section | Followers, median | Integrated video, median | Custom video, median | ¥ per 1,000 median views | Times the best-value median |
|---|---|---|---|---|---|
| Games | 1.87 million | ¥20,000 | ¥50,000 | ¥12.0 | 10 |
| Fashion | 1.02 million | ¥39,000 | ¥52,500 | ¥73.4 | 7 |
| Lifestyle | 1.66 million | ¥55,000 | ¥90,000 | ¥17.8 | 14 |
| Cars | 1.02 million | ¥60,000 | ¥292,500 | ¥105.7 | 7.5 |
| Food | 2.64 million | ¥80,000 | ¥100,000 | ¥19.8 | 12 |
| Knowledge | 2.26 million | ¥91,500 | ¥133,000 | ¥44.9 | 14 |
| Tech | 2.31 million | ¥120,000 | ¥400,000 | ¥143.3 | 15 |

## What stands out

- **Games and lifestyle are the cheapest per view.** Their best-value creators listed a median ¥2,000 and ¥4,000 for an integrated video, and the typical creator in both sections came to about ¥6 per 1,000 views.
- **Tech prices climb fastest with size.** The best-value median is ¥7,800; the top picks' is ¥120,000, and their custom videos ¥400,000. Per 1,000 views that is ¥32 at the value end and ¥143 at the top.
- **Cars and fashion stay dear even at the value end**, ¥46 and ¥44 per 1,000 views. Fashion videos get fewer views (a median of about 78,000) but the highest engagement of the seven, 16.7%.
- **A custom video costs about twice an integrated one.** For the 140 best-value creators who list both, the median ratio is 1.9.
- **Posts cost far less than videos.** Among the best-value creators who list them, a feed post (直发动态) had a median of ¥600 (79 creators) and a repost (转发动态) ¥300 (76).
- **Not everyone takes integrated videos.** 31 of the 210 list no price for one; in fashion only 13 of 30 do.

The best-value ranking picks creators who get many views for their price, so its table is the cheap end of Bilibili by design. For a sense of scale, Douyin creators with 100,000 to 1 million followers, a sample not picked for value, listed ¥51 to ¥486 per 1,000 plays in November; see [Douyin and Xiaohongshu rates](/answers/douyin-xiaohongshu-influencer-rates-2026/). A Bilibili view and a Douyin play are counted differently, so compare creators within one platform first.

## Pull the same numbers for your section

Each ranking is one call: [Huahuo creator rankings](/apis/bilibili/huahuo/creators/rankings/) with `board` set to `top`, `value` or `rising` and `category` set to a Bilibili section name in Chinese, $0.016 for up to 50 creators. The two tables above took 14 calls, $0.224.

```python
import os, statistics, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

body = requests.get(API + "/v1/bilibili/huahuo/creators/rankings", headers=H, timeout=60,
                    params={"board": "value", "category": "美食"}).json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']}")
creators = body["data"]["items"]

def integrated(c):
    return next((r["price"] for r in c.get("rates") or [] if r["type"] == "integrated_video"), None)

per_1k = [integrated(c) / c["median_views"] * 1000 for c in creators if integrated(c) and c.get("median_views")]
print(len(creators), "creators; median ¥ per 1,000 views:", round(statistics.median(per_1k), 1))
```

To price creators for a keyword rather than a section, [Huahuo creator search](/apis/bilibili/huahuo/creators/search/) takes a query, follower and price ranges, $0.028 for about 20 creators. Before booking, [Huahuo creator profile](/apis/bilibili/huahuo/creators/get/) adds averages and the split of followers by gender, age and phone brand, $0.016 a creator. For a worked example from outside China, see [Bilibili data in English](/answers/bilibili-data-outside-china-english/).

## Limits

- These are list prices. The final price is agreed and paid inside Huahuo, where its own terms apply.
- The rankings are Huahuo's own picks, not a random sample. Best value is chosen for views against price, and top picks are only 10 creators per section.
- Median views and engagement describe a creator's usual videos as Huahuo counts them. A sponsored video can do better or worse.
- Rate cards change. Keep the date you read them next to the numbers.

## Endpoints used

- [Bilibili Huahuo creator rankings](https://okdata.online/apis/bilibili/huahuo/creators/rankings/) `bilibili.huahuo.creators.rankings`: $0.016 per call · about 50 creators per page
- [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/) `bilibili.huahuo.creators.search`: $0.028 per call · about 20 creators per page
- [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/) `bilibili.huahuo.creators.get`: $0.016 per call

## More about Bilibili

- [Bilibili API](https://okdata.online/apis/bilibili/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Is there an API for Chinese influencer (KOL) data and rates?](https://okdata.online/answers/chinese-kol-data-rates-api/)
- [How can a team outside China get Bilibili data in English?](https://okdata.online/answers/bilibili-data-outside-china-english/)
- [How do I find Bilibili creators (UP主) in a niche for sponsorships?](https://okdata.online/answers/bilibili-find-up-creators-for-sponsorship/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Bilibili hot searches: today’s list](https://okdata.online/tools/hot-search/bilibili/)

## Sources

- [bilibili 花火 (official site)](https://huahuo.bilibili.com/) (read 2026-12-12)

Updated 2026-12-12
