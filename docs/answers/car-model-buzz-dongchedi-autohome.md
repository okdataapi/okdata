Canonical page: https://okdata.online/answers/car-model-buzz-dongchedi-autohome/

# How do I track what Chinese car buyers watch and read about a model?

> Search Dongchedi videos, Autohome articles and Baidu's Baijiahao news by model name and get plays, views, likes, comments and links back. A Dec 11 test on the Tesla Model Y, with code and cost.

**Short answer: **Search the model name on the okdata Dongchedi post search, Autohome article search and Baijiahao post search: about 10 results a page at $0.028 a call, each with title, author, publish time, plays or views, likes, comments and the link. On December 11, Tesla Model Y gave 8 Dongchedi videos with about 2.69 million plays but only 134 likes, 10 Autohome articles with about 1 million views and 959 comments, and 4 of the top 10 Baijiahao results were news reports of owner complaints about the Model Y L's rear suspension.

China is the world's largest car market, and its buyers research on their own platforms: Dongchedi (懂车帝), ByteDance's car app, is built around short videos; Autohome (汽车之家) is the long-running site for car news and articles; and news reports, including owner complaints, spread through Baijiahao (百家号), Baidu's publishing platform. If you track a model there from abroad, for an automaker, a supplier or an investment thesis, you need these sources in one table rather than three apps in a language you may not read. Each platform has a search endpoint that takes the model name and returns the same fields.

## A test: Tesla Model Y

On December 11 we searched 特斯拉Model Y (Tesla Model Y) once on each platform:

| Platform | Results | Totals | Top result |
|---|---|---|---|
| Dongchedi | 8 videos | about 2.69 million plays, 134 likes, 70 comments | 1.58 million plays, 103 likes, 55 comments |
| Autohome | 10 articles | about 1.01 million views, 493 likes, 959 comments | a Model Y L launch explainer, 300,000 views and 445 comments |
| Baijiahao | 10 posts | title, link, author and publish time | 4 were September news reports of owner complaints about the Model Y L's rear suspension |

How to read it:

- **Dongchedi plays are high and likes are rare.** One video had 418,000 plays, 7 likes and no comments. Compare reach by plays and comments, and do not hold Dongchedi likes against TikTok or Douyin numbers.
- **Autohome is where the discussion is.** Launch and price articles draw the comments: the Model Y L explainer alone had 445, which is where buyers' questions and doubts show up.
- **Baijiahao is the early warning.** Chinese news outlets publish there, so when owner complaints reach the press they show up as a cluster of reports, as the suspension story did. Sort by newest to see the last few days: on December 11 the newest ten for Tesla Model Y ran from December 3 to 9 and covered US price rises and Tesla's driver-assistance package opening in China.

On Yiche (易车), the nine accounts that came up for 特斯拉 were small (341 followers at most), so treat Yiche as a supplement: search it for a model now and then, or follow accounts you already know.

## Endpoints

- [Dongchedi post search](/apis/dongchedi/posts/search/) finds articles and videos for a model, brand or topic, or videos only; [Dongchedi post](/apis/dongchedi/posts/get/) reads one in full; [Dongchedi account's posts](/apis/dongchedi/users/posts/list/) gives an account's latest posts, up to 100 a page.
- [Autohome article search](/apis/autohome/articles/search/) returns 10 articles a page with views, likes and comments.
- [Baijiahao post search](/apis/baijiahao/posts/search/) returns 10 news items and posts a page, by relevance or newest first.
- Yiche: [post search](/apis/yiche/posts/search/) finds articles or videos for a keyword, 5 a page with the full text; there are also [account search](/apis/yiche/users/search/), article and video details and an account's posts.

The full lists are on the [Dongchedi](/apis/dongchedi/), [Autohome](/apis/autohome/), [Yiche](/apis/yiche/) and [Baijiahao](/apis/baijiahao/) pages. No platform account or cookie is needed.

## Code: three platforms in one CSV

```python
import os, csv, requests

MODELS = ["特斯拉Model Y", "小米YU7", "比亚迪海狮06"]   # Tesla Model Y, Xiaomi YU7, BYD Sealion 06
SEARCHES = {
    "dongchedi": "/v1/dongchedi/posts/search",
    "autohome": "/v1/autohome/articles/search",
    "baijiahao": "/v1/baijiahao/posts/search",
}

rows = []
for model in MODELS:
    for platform, path in SEARCHES.items():
        r = requests.get(
            "https://api.okdata.online" + path,
            headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
            params={"query": model},
            timeout=60,
        )
        for x in r.json()["data"]["items"]:
            m = x.get("metrics") or {}
            rows.append({
                "model": model, "platform": platform, "title": x.get("title"),
                "published": x.get("published_at"), "author": (x.get("author") or {}).get("name"),
                "plays_or_views": m.get("views"), "likes": m.get("likes"), "comments": m.get("comments"),
                "url": x.get("url"),
            })

with open("car_buzz.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

Search with the Chinese model name: that is what the posts use. Run it weekly, drop links you have seen, and read what is new or suddenly drawing comments. Titles are in Chinese; a translation step after the CSV is enough to skim them.

## Cost

| Run | Calls | Cost |
|---|---|---|
| One model, one page on each platform | 3 | $0.084 |
| 10 models, once a week | 30 | $0.84 |
| Plus full details of the week's 10 busiest Dongchedi videos | 10 | $0.28 |

## Other ways

For one or two models, searching the Dongchedi and Autohome apps now and then is enough. The API is for following your own and rival models every week and catching complaint coverage early. To see how Chinese AI assistants recommend cars and brands, see [whether DeepSeek or Doubao mention your brand](/answers/brand-in-ai-answers/).

## Endpoints used

- [Dongchedi post search](https://okdata.online/apis/dongchedi/posts/search/) `dongchedi.posts.search`: $0.028 per call · about 10 posts per page
- [Autohome article search](https://okdata.online/apis/autohome/articles/search/) `autohome.articles.search`: $0.028 per call · about 10 articles per page
- [Baijiahao post search](https://okdata.online/apis/baijiahao/posts/search/) `baijiahao.posts.search`: $0.028 per call · about 10 posts per page
- [Dongchedi post](https://okdata.online/apis/dongchedi/posts/get/) `dongchedi.posts.get`: $0.028 per call
- [Dongchedi account's posts](https://okdata.online/apis/dongchedi/users/posts/list/) `dongchedi.users.posts.list`: $0.028 per call · about 100 posts per page
- [Yiche post search](https://okdata.online/apis/yiche/posts/search/) `yiche.posts.search`: $0.15 per call · about 5 posts per page
- [Yiche account search](https://okdata.online/apis/yiche/users/search/) `yiche.users.search`: $0.028 per call · about 20 accounts per page

## More about Dongchedi (懂车帝)

- [Dongchedi (懂车帝) API](https://okdata.online/apis/dongchedi/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Account search API](https://okdata.online/roles/accounts-search/)

## Sources

Where people asked this (read 2026-12-11): 

- https://juejin.cn/post/7534535266225160238

Updated 2026-12-11
