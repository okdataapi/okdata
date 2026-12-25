Canonical page: https://okdata.online/answers/xiaohongshu-note-from-share-link/

# How do I turn a Xiaohongshu share link (xhslink.com) into note data?

> xhslink.com (or xhslink.cn) is the RedNote share short link. It redirects to the note on xiaohongshu.com; landing on the home page means a mistyped or dead link. Pass it in for the note ID and counts.

**Short answer: **xhslink.com, along with xhslink.cn, is the short link the Xiaohongshu (RedNote) app puts in share text. It has no content of its own and redirects to the note or profile on xiaohongshu.com; if it only lands on the home page, the link was copied wrong or no longer works. To get data, pass it as url to the okdata Xiaohongshu note detail endpoint: short links are resolved for you, and you get the note ID, title, full text, images, likes, saves and comment count back for $0.045.

Creators send you their campaign notes as share links from the app: a block of text with a title, an emoji and an `http://xhslink.com/...` link somewhere inside. You want each one as a row with the note ID and today's numbers. Short links redirect through Xiaohongshu, and downloaders often fail on them, especially the newer `xhslink.com/o/...` mobile links or when cookies are not passed along on the redirect. Note detail accepts the short link and returns the note ID along with its numbers.

## What xhslink.com is

xhslink.com is the short-link domain that the Xiaohongshu app (RedNote in English) puts in share text; some links use xhslink.cn instead. The path usually starts with `/a/`, `/m/` or `/o/`, and the letters and digits after it are a share code, not the note ID. Share a note or a profile from the app and you get a few lines of text with the title and an `http://xhslink.com/...` link; opening the link redirects to the full `xiaohongshu.com` page of that note or profile. The domain has no content of its own. What matters is the 24-character ID after `/discovery/item/` or `/explore/` in the address you land on, which every Xiaohongshu tool works with. An `xsec_token` parameter usually follows it.

In a desktop browser, a working short link opens the note on the Xiaohongshu website. The site may ask you to log in before it shows everything, but the note ID in the address bar is still the one you need.

## It only opens the RedNote home page?

If the short link lands on `www.xiaohongshu.com` instead of a note, Xiaohongshu did not recognise it. We compared links on December 10: every working short link, opened from a desktop or a phone, went straight to `/discovery/item/<note ID>?…&xsec_token=…`, including an xhslink.cn link shared in late October. Change the last letter of one of them, drop its last character, lowercase it, or leave a bit of the Chinese share text stuck to the end, and it only reaches the home page. So check two things:

1. **Is the link complete and unchanged?** Copying from share text most often loses the last character or two, or picks up the Chinese words and punctuation that follow. The share code after `/o/` is case-sensitive and has to stay exactly as it was. When you extract links in code, match only letters, digits and URL symbols so the Chinese text and punctuation after the link stay out, as the pattern in the example below does.
2. **Does the note still exist?** A deleted note, a note made private, or a share link that no longer works also ends on the home page.

A link like that never reaches the note, so there is no note ID to read, and neither tools nor the API can recover it; trying again later gives the same result. Ask the sender to share it again, or for the full note link (`xiaohongshu.com/explore/` plus the 24-character ID).

## One call per link

[Xiaohongshu note detail](/apis/xiaohongshu/notes/get/) accepts `url`, which can be:

- an xhslink.com short link, any path;
- a `xiaohongshu.com/explore/<id>` or `/discovery/item/<id>` page link, with or without its query string.

The short link is resolved on our side. The response has the note `id` (keep it; later calls can use it directly), title, full text, image URLs, publish time, likes, saves, comments and shares, hashtags and the author.

A run on December 10: one call with the `xhslink.com/o/` short link of an image note posted the day before returned the 24-character note ID, `type: image`, the publish time, 14 likes, 3 saves and 1 comment; `metrics.views` was null.

## Cost

| Links | Calls | Cost |
|---|---|---|
| 1 | 1 | $0.045 |
| 40 campaign notes | 40 | $1.80 |
| 40 notes, checked weekly for 8 weeks | 320 | $14.40 |

## From share text to data

```python
import os, re, requests

share = "【某品牌新品】超好用！ http://xhslink.com/a/AbCdEf 复制本条信息，打开小红书App查看"
link = re.search(r"https?://[A-Za-z0-9./?=&%_+-]+", share).group(0)

r = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/get/note",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": link, "fields": "id,title,published_at,metrics"},
    timeout=60,
)
print(r.json()["data"]["item"])
```

A xiaohongshu.com link that is not a note page comes back as `invalid_params` with a sentence saying why.

## Pitfalls

- Send `id` or `url`, not both.
- A share link to a creator's profile is not a note. Send profile links to [account profile](/apis/xiaohongshu/users/get/) instead, which also accepts xhslink.com links.
- Notes that were deleted or made private return `not_found`. That is often the first sign a creator pulled a sponsored post.
- View counts are not public on Xiaohongshu; `metrics.views` is null.

## Alternatives

If you need the files (images or video) on your disk, XHS-Downloader and similar tools do that well with your own browser session. If you only have a handful of links, opening them in the app and noting the counts is fine. For tracking many campaign notes over weeks, see [competitor monitoring](/solutions/competitor-monitoring/), which uses the same call on a schedule.

## Endpoints used

- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [How do I find RedNote posts that went viral from small accounts?](https://okdata.online/answers/xiaohongshu-low-follower-viral-notes/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I export every note from a Xiaohongshu creator's profile?](https://okdata.online/answers/xiaohongshu-export-creator-notes/)
- [How do I collect likes, saves and comments for all my Xiaohongshu campaign notes?](https://okdata.online/answers/xiaohongshu-note-metrics-after-campaign/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-12-10): 

- https://github.com/JoeanAmier/XHS-Downloader/issues/449
- https://github.com/JoeanAmier/XHS-Downloader/issues/495
- https://github.com/JoeanAmier/XHS-Downloader/issues/174
- https://github.com/Gniy7Ga/dsh-reverie/issues/1

Updated 2026-12-10
