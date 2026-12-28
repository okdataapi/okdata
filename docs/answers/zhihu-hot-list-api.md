Canonical page: https://okdata.online/answers/zhihu-hot-list-api/

# Is there a Zhihu hot list API I can poll on a schedule?

> Get Zhihu's hot list (China's biggest Q&A site) without a Zhihu account: about 30 questions with rank, heat and link. A real run from 29 November 2026, price, and how to pull the answers.

**Short answer: **Yes. okdata's Zhihu hot list returns the roughly 30 questions on the board right now, with rank, heat and question link, for $0.0025 a call and no Zhihu login. Polling hourly costs $0.06 a day. To read what people answer, pass the question ID to the answers endpoint.

Zhihu (知乎) is China's largest question-and-answer site, roughly what Quora would be if it were also a news desk. Its hot list (热榜) shows which questions millions of people are reading right now, which makes it a good daily signal of what educated urban Chinese readers are arguing about. Zhihu has no public API for it, the site expects a login, and scrapers get rate-limited fast.

## What you get

Call [Zhihu hot list](/apis/zhihu/trends/list/) with no parameters and the whole board comes back in one answer:

- `rank`: position on the board
- `name`: the question, in Chinese
- `heat`: the heat score Zhihu shows, as an integer
- `url`: the question link; the digits after `/question/` are the question ID

Data comes from a shared snapshot at most 10 minutes old. To see the shape before writing code, open the [live Zhihu hot list](/tools/hot-search/zhihu/).

## A real run

On 29 November 2026 one call returned 30 questions for $0.002. Number one, about why wage talks between Volkswagen and its union collapsed after two hours, had a heat of 11,250,000; number two had 6,320,000 and number 30 had 780,000. Third place was a years-old question (ID 40153529) asking why KFC keeps trying to drop its Original Recipe chicken. Old questions climbing back onto the board are common on Zhihu, so dedupe by question ID, not by title.

## Going from the list to the answers

| Need | Endpoint | Price |
|---|---|---|
| The board now | [Zhihu hot list](/apis/zhihu/trends/list/) | $0.0025 |
| Question details: followers, views | [Zhihu question](/apis/zhihu/questions/get/) | $0.0025 |
| Answers under a question | [Zhihu question answers](/apis/zhihu/questions/answers/list/) | $0.0025 |

Take the ID from `url`, fetch the top answers, and hand them to an LLM for an English summary of where Chinese opinion sits on a topic.

## Archiving it

A cron job calling once an hour and writing each board with a timestamp gives you, after a few days, how long a question stayed up and when it peaked. For Weibo, Baidu and Douyin boards in the same format, see [China's hot lists from one API](/answers/china-hot-lists-one-api/). New accounts get free credit.

## Endpoints used

- [Zhihu hot list](https://okdata.online/apis/zhihu/trends/list/) `zhihu.trends.list`: $0.0025 per call · about 30 board entries per page
- [Zhihu question detail](https://okdata.online/apis/zhihu/questions/get/) `zhihu.questions.get`: $0.0025 per call
- [Zhihu question answers](https://okdata.online/apis/zhihu/questions/answers/list/) `zhihu.questions.answers.list`: $0.0025 per call · about 20 posts per page

## More about Zhihu

- [Zhihu API](https://okdata.online/apis/zhihu/)
- [How do I export the answers to a Zhihu question, and can I get all of them?](https://okdata.online/answers/zhihu-question-answers-export/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Zhihu hot list: today’s list](https://okdata.online/tools/hot-search/zhihu/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/zhihu/trends/list/

Updated 2026-11-29
