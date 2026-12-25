Canonical page: https://okdata.online/answers/banned-words-check-post-copy/

# How do I check Chinese post copy for banned words before it goes on RedNote or Douyin?

> Send each Chinese caption or product text to the banned-word check and get back the banned and sensitive words in it, in order. A Dec 11 test on three skincare captions, with batch code and cost.

**Short answer: **Send each piece of Chinese copy as text to the okdata banned-word check, up to 2,000 characters, for $0.028 a call. It returns whether anything was flagged and the banned and sensitive words, in the order they appear. In a December 11 test, 全网最好用，三天彻底根治痘痘 ("the best on the internet, cures acne completely in three days") was flagged for 最好 (best), 彻底 (completely) and 根治 (cure) plus the sensitive 全网 (whole internet); a plain rewrite came back clean. It matches words, so a claim like 三天祛痘 ("clears acne in three days") still needs a human read.

Copy that reads fine in English can break the rules once it is translated for China. The Advertising Law bars superlatives such as "best" and "number one" in ads, health and beauty claims are watched closely, and Xiaohongshu (RedNote) and Douyin throttle or remove posts that use words on their lists. A brand or agency localizing dozens of captions and product listings a week cannot rely on someone remembering every term. The banned-word check takes one piece of Chinese copy per call and returns the words that would get it flagged.

## A test: three skincare captions

On December 11 we sent three Chinese captions to the [banned-word check](/apis/all/texts/check/):

| Caption | Banned words | Sensitive words |
|---|---|---|
| A seller's caption: "the best I've ever used, clears acne in three days, money back if it doesn't work, lowest price online" | 最好 (best), 无效退款 (refund if it fails), 最低 (lowest) | 全网 (whole internet) |
| 这款面霜是全网最好用的，三天彻底根治痘痘 ("the best cream on the internet, cures acne completely in three days") | 最好, 彻底 (completely), 根治 (cure) | 全网 |
| A rewrite: "used it for two weeks, light texture, no stinging on sensitive skin, a bit fewer spots, fair price" | none | none |

The first caption's 三天祛痘 ("clears acne in three days") was not flagged. The check matches words: 根治 and 彻底 are on the list, while 三天 and 祛痘 are ordinary words that only make a claim together. Efficacy, number and time promises still need a person to read them after the check.

## What comes back

```json
{
  "text": "这款面霜是全网最好用的，三天彻底根治痘痘",
  "flagged": true,
  "banned_words": ["最好", "彻底", "根治"],
  "sensitive_words": ["全网"],
  "categories": ["禁用词", "敏感词"]
}
```

- `flagged`: whether anything matched;
- `banned_words`: words the platforms do not allow, such as superlatives and promises, in the order they appear;
- `sensitive_words`: words that are not banned outright but can get a post throttled, depending on context;
- `categories`: which kinds matched (禁用词 is banned, 敏感词 is sensitive).

`text` takes up to 2,000 characters, enough for a whole post. Only the text is checked, not words inside images or videos.

## Batch code

Put your Chinese drafts in `drafts.csv` (one column, `text`), check each and write the results next to it:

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
        "text": text,
        "must_fix": "yes" if item["banned_words"] else "",
        "banned": ", ".join(item["banned_words"]),
        "sensitive": ", ".join(item["sensitive_words"]),
    })

with open("checked.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

Fix the banned words first, decide on the sensitive ones in context, then check again until `flagged` is false. Check the final Chinese text, not your English source: the words that matter are the ones the translator chose.

## Cost

| Run | Calls | Cost |
|---|---|---|
| One caption | 1 | $0.028 |
| 30 captions a day for a month | 900 | $25.20 |
| A second check on the half that needed fixing | 450 | $12.60 |

## Other ways

For the odd post, a native speaker who knows the platform rules can read it before it goes out. The API pays off when many people write copy, volumes are high and you want a record of every check. To see what kind of posts take off on Xiaohongshu before you write, see [how to find RedNote posts that went viral from small accounts](/answers/xiaohongshu-low-follower-viral-notes/).

## Endpoints used

- [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/) `all.texts.check`: $0.028 per call

## More about All platforms

- [All platforms API](https://okdata.online/apis/all/)
- [Is there an API for Baidu's hot search list, with heat values?](https://okdata.online/answers/baidu-hot-search-api/)

## Sources

Where people asked this (read 2026-12-11): 

- https://www.woshipm.com/marketing/5729172.html

Updated 2026-12-11
