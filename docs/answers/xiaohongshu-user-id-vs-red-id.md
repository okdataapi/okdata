Canonical page: https://okdata.online/answers/xiaohongshu-user-id-vs-red-id/

# Xiaohongshu user ID vs 小红书号: which one does an API need?

> APIs want the 24-character user ID from a RedNote profile link; the 小红书号 is a handle the owner can change. If a handle is all you have, user search turns it into the ID: tested on 27 December 2026.

**Short answer: **With okdata, a Xiaohongshu (RedNote) account is looked up by its user ID: the 24-character hex string after /user/profile/ in a profile link, fixed from sign-up. The 小红书号 (Xiaohongshu number) on the profile is a handle the owner can change, so it is not a lookup key; if it is all you have, send it as the query to Xiaohongshu user search ($0.035) and take the id of the match, then pull followers, likes and saves, and note count with the account profile ($0.022).

APIs want the user ID, not the 小红书号. Take 薯队长, Xiaohongshu's own official account, as we ran it on 27 December 2026: the 小红书号 printed under its name is `63057689462`, and its user ID is `52d8c541b4c4d60e6c867480`, which you only see in the web link `xiaohongshu.com/user/profile/52d8c541b4c4d60e6c867480`. The 小红书号 is the handle people quote to each other, and the owner can edit it. The user ID is assigned at sign-up and never changes, which is why Xiaohongshu's own web API and every data tool key on it. If the creator list from your agency in China only has 小红书号, convert them first; method 3 below does it in one call per creator.

## Side by side

| | User ID | 小红书号 |
|---|---|---|
| Looks like | `52d8c541b4c4d60e6c867480` (24 hex characters) | `63057689462`, or a custom handle |
| Where you see it | Profile web link after `/user/profile/` | On the profile under the name |
| Can it change | No | Yes, the owner can edit it |
| In okdata data | `id` on an account, `author.id` on a note | `username` in user search results |
| Accepted as a lookup key | Yes | No: turn it into a user ID with user search first |

A nickname (昵称) is a third thing: free text, not unique, and also editable. A search for 薯队长 on 27 December returned 20 accounts; 12 had 薯队长 in their nickname and 3 were verified. Never key a sheet on nicknames.

## Getting the user ID

1. **From a profile link or share link.** Call [Xiaohongshu account profile](/apis/xiaohongshu/users/get/) with `url=` set to the profile web link or the xhslink.com link from the app's share button. `id` in the answer is the user ID, along with followers, following, likes and saves, and note count. Do not count on the 小红书号 here: when we ran it on 薯队长's profile link, `username` came back empty.
2. **From one of their notes.** [Note detail](/apis/xiaohongshu/notes/get/) returns `author.id`, the author's user ID.
3. **From only a 小红书号.** Send it as `query` to [Xiaohongshu user search](/apis/xiaohongshu/users/search/). Searching `63057689462` returned exactly one account, 薯队长, with `id` `52d8c541b4c4d60e6c867480` and `username` equal to the number we searched. We tested an all-digit handle; we have not tried custom handles yet, so when you convert a list, check that the returned `username` matches the handle you sent.

With the user ID, [account notes](/apis/xiaohongshu/users/notes/list/) lists everything the account has posted, newest first. On PGY, Xiaohongshu's creator marketplace, the creator ID is the same 24-character user ID.

## What the run on 27 December returned

| Call | Input | Result |
|---|---|---|
| Xiaohongshu user search | `query=薯队长` | 20 accounts, the first one the verified 薯队长: `id` `52d8c541b4c4d60e6c867480`, `username` `63057689462`, 8,490,000 followers |
| Xiaohongshu user search | `query=63057689462` | 1 account, the same `id` |
| Xiaohongshu account profile | 薯队长's profile link | 8,490,181 followers, 1,986 following, 15,126,083 likes and saves, 3,064 notes; `username` empty |

Search results round follower counts above 10,000; take exact figures from the account profile. The three calls cost $0.092 together.

| Step | Calls | Cost |
|---|---|---|
| 小红书号 to user ID (user search) | 1 | $0.035 |
| User ID or profile link to account data | 1 | $0.022 |
| Then the latest 20 notes | 1 | $0.035 |
| 40 creators listed by 小红书号 only, converted and profiled | 80 | $2.28 |

## Example

```bash
# 小红书号 to user ID
curl -G "https://api.okdata.online/v1/xiaohongshu/search/users" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=63057689462'

# User ID to account data (a profile link works too)
curl -G "https://api.okdata.online/v1/xiaohongshu/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=52d8c541b4c4d60e6c867480' \
  --data-urlencode 'fields=id,name,followers,following,likes,posts'
```

Store `id`. Keep the 小红书号 next to it for people to read; if the owner changes it, lookups by `id` still work.

## Limits

- The account-notes list returns the notes but leaves out the author's nickname and handle: take the nickname from the account profile and the 小红书号 from user search.
- Banned or deleted accounts return `not_found`, which is still charged as one call.
- What the profile's 获赞与收藏 figure counts is explained in [Xiaohongshu likes and collects](/answers/xiaohongshu-likes-and-collects/); followers and note counts for a list of creators in [creator profile followers](/answers/xiaohongshu-creator-profile-followers/).

## FAQ

**Can I pass a 小红书号 straight to the API?** No. Search for it with Xiaohongshu user search and use the `id` of the match. With 薯队长's number `63057689462`, the search returned that one account and nothing else.

**Does the user ID ever change?** No. The owner can change both the 小红书号 and the nickname, but the user ID stays the same from sign-up, so use it as the key in sheets and databases.

**Why do follower counts differ between search and the profile?** User search rounds counts above 10,000: it showed 8,490,000 for 薯队长. The account profile gives the exact figure, 8,490,181 eleven seconds later.

## Endpoints used

- [Xiaohongshu account search](https://okdata.online/apis/xiaohongshu/users/search/) `xiaohongshu.users.search`: $0.035 per call · about 20 accounts per page
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Xiaohongshu (RedNote) note data in bulk?](https://okdata.online/answers/xiaohongshu-batch-notes-data/)
- [How do I export every note from a Xiaohongshu creator's profile?](https://okdata.online/answers/xiaohongshu-export-creator-notes/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [How do I find Xiaohongshu KOLs in a niche and get their follower counts?](https://okdata.online/answers/xiaohongshu-find-kol-creators/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

- [XHS-Downloader README: profile and note link formats (/user/profile/作者ID/作品ID)](https://github.com/JoeanAmier/XHS-Downloader) (read 2026-11-12)

Where people asked this (read 2026-11-17): 

- https://github.com/xpzouying/xiaohongshu-mcp/pull/729

Updated 2026-12-27
