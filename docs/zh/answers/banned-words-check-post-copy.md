网页版：https://okdata.online/zh/answers/banned-words-check-post-copy/

# 小红书、抖音文案发之前，怎么批量查违禁词？

> 把文案逐条传进违禁词检测，返回命中的禁用词和敏感词，按出现顺序列出。12 月 11 日实测三段面霜文案：「最好」「彻底」「根治」「无效退款」被标出，「三天祛痘」没有。附批量检测代码和费用。

**简短回答：**把每条文案作为 text 传给 okdata 的文案违禁词检测，一次最多 2000 字，每次 $0.028，返回是否命中、禁用词和敏感词（按出现顺序）。12 月 11 日实测：「全网最好用，三天彻底根治痘痘」标出了禁用词「最好」「彻底」「根治」和敏感词「全网」；改写成「连用两周，痘痘少了一些」后不再命中。注意它查的是词，「三天祛痘」这种功效承诺没有被标出，还要人看一遍。

一条笔记写了「全网最低价」「用过最好的」，轻则限流，重则被判违规；投放的商品文案踩到广告法里的极限词，还可能被罚。团队每天出几十条文案，靠人记词表很容易漏。违禁词检测接口一次查一条文案，返回命中了哪些词、属于哪一类，可以放在发布前的流程里批量跑。

## 实测：三段面霜文案

12 月 11 日，把三段文案分别传进[文案违禁词检测](/zh/apis/all/texts/check/)：

| 文案 | 禁用词 | 敏感词 |
|---|---|---|
| 姐妹们这款面霜真的是我用过最好用的！三天祛痘，敏感肌也能用，无效退款，全网最低价，赶紧冲！ | 最好、无效退款、最低 | 全网 |
| 这款面霜是全网最好用的，三天彻底根治痘痘 | 最好、彻底、根治 | 全网 |
| 姐妹们这款面霜我连用了两周，质地清爽不黏腻，敏感肌用着没有刺痛，痘痘少了一些，价格也还可以。 | 无 | 无 |

第一段里的「三天祛痘」没有被标出来。检测是按词匹配的：「根治」「彻底」在词表里，「三天」「祛痘」单看都是普通词，合在一起才是功效承诺。化妆品的功效、数字和时间承诺，检测之后还要人再看一遍。

## 返回什么

```json
{
  "text": "这款面霜是全网最好用的，三天彻底根治痘痘",
  "flagged": true,
  "banned_words": ["最好", "彻底", "根治"],
  "sensitive_words": ["全网"],
  "categories": ["禁用词", "敏感词"]
}
```

- `flagged`：有没有命中；
- `banned_words`：禁用词，平台明确不让用的极限词、承诺类说法，按在文案里出现的顺序列出；
- `sensitive_words`：敏感词，不一定违规，但可能被限流，要看上下文；
- `categories`：这次命中了哪几类。

`text` 最多 2000 字，一篇笔记正文一般一次就能查完。只查文字，图片和视频里的字不在检测范围内。

## 批量检测的代码

把待发文案放进 `drafts.csv`（一列 `text`），逐条检测，结果写回一张表：

```python
import os, csv, requests

with open("drafts.csv", encoding="utf-8-sig") as f:
    drafts = [row["text"] for row in csv.DictReader(f)]

rows = []
for text in drafts:
    r = requests.get(
        "https://api.okdata.online/v1/all/texts/check",
        headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
        params={"text": text},
        timeout=60,
    )
    item = r.json()["data"]["item"]
    rows.append({
        "文案": text,
        "要改": "是" if item["banned_words"] else "",
        "禁用词": "、".join(item["banned_words"]),
        "敏感词": "、".join(item["sensitive_words"]),
    })

with open("checked.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

有禁用词的先改，有敏感词的看语境决定，改完再检测一遍，确认 `flagged` 为 false 再发。

## 费用

| 跑法 | 调用次数 | 费用 |
|---|---|---|
| 1 条文案 | 1 | $0.028 |
| 每天 30 条，跑一个月 | 900 | $25.20 |
| 改完复查一遍，按一半的文案要复查算 | 450 | $12.60 |

## 其他办法

偶尔写一两条，对着平台公布的社区规范和广告法常见极限词自己查一遍就行。团队量大、多人写稿、要留检测记录时，把接口接进发布流程更省事。想先看看同类笔记里哪些写法容易火，可以看[小红书低粉爆文怎么找](/zh/answers/xiaohongshu-low-follower-viral-notes/)。

## 用到的接口

- [文案违禁词检测](https://okdata.online/zh/apis/all/texts/check/) `all.texts.check`：$0.028/次

## 更多全网内容

- [全网 API](https://okdata.online/zh/apis/all/)
- [百度热搜榜有 API 吗？能拿到热度值吗？](https://okdata.online/zh/answers/baidu-hot-search-api/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-11）：

- https://www.woshipm.com/marketing/5729172.html

更新于 2026-12-11
