Canonical page: https://okdata.online/answers/wechat-channels-finder-id/

# What is a WeChat Channels account ID (v2_…@finder), and why doesn't the sph ID work?

> A WeChat Channels account has a public sph… ID for WeChat's own links and an internal v2_…@finder ID that data APIs use. What each looks like, why they do not convert, and how to get the right one.

**Short answer: **The v2_…@finder string is the account's internal username, which WeChat's Channels data calls use; the sph… ID the app shows is a public ID for WeChat's own features, such as opening a profile from a mini program, and there is no public way to convert one into the other. okdata's WeChat Channels account search finds the v2_…@finder ID from the account name for $0.022, and every video carries it as author.id.

A WeChat Channels (视频号) account has two identifiers, and they serve different sides of WeChat. The one people can see is the 视频号ID: open WeChat, go to Me, Channels, the menu at the top right, then your Channels name, and it is listed there as a short string starting with `sph`, such as `sphQ3x9KdLm2Tz`. WeChat's mini program API takes it as `finderUserName` to open a profile. The other is internal: `v2_` followed by a long run of hexadecimal characters and ending in `@finder`, about 86 characters in all. That is the account's username inside WeChat's Channels service, and it is what profile, video list and live replay data are keyed on. Paste the sph ID into a data tool and it finds nothing, because the two live in different systems and WeChat publishes no mapping between them.

## Telling them apart

| | 视频号ID | Account username |
|---|---|---|
| Looks like | `sphQ3x9KdLm2Tz` | `v2_0600002310…a8f1@finder` (about 86 characters) |
| Where you see it | Channels profile settings in WeChat | Data responses, share link lookups |
| Who takes it | WeChat's own features (mini program links) | Channels data APIs, okdata |
| In okdata data | not returned | `id` on an account, `author.id` on a video |

Two more strings look similar and are neither: a video share link such as `weixin.qq.com/sph/AH3sCoIPhH` is a link to one video, and a video ID is a long number such as `15051893554318805499`.

## Getting the v2_…@finder ID

1. **By name.** [WeChat Channels account search](/apis/wechat_channels/users/search/) goes through WeChat Search and usually returns the one account whose name matches best, with its `id`, name, avatar and who verified it. Check the name and the verifying organisation before you store the ID.
2. **From a video.** [Video detail](/apis/wechat_channels/videos/get/) takes a share link or video ID and returns `author.id`.

With the ID, [account profile](/apis/wechat_channels/users/get/) gives the name, signature, IP region, video count and linked Official Account, and [account videos](/apis/wechat_channels/users/videos/list/) lists videos newest first, about 15 a page.

| Step | Calls | Cost |
|---|---|---|
| Name to v2_…@finder ID | 1 | $0.022 |
| Profile | 1 | $0.022 |
| First page of videos | 1 | $0.045 |
| 30 competitor accounts, all three | 90 | $2.67 |

## Example

```bash
curl -G "https://api.okdata.online/v1/wechat_channels/search/users" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=央视新闻' \
  --data-urlencode 'fields=id,name,ext.verified_by'
```

Then pass the returned `id`, `@finder` and all, as `id` to the profile or video list endpoints. URL-encode it; the `@` must survive.

## Limits

- Followers and total likes are often null: WeChat hides them for many accounts, and `meta.unavailable` marks them `platform`.
- An account's `url` is the Channels home page, because WeChat gives Channels profiles no web page.
- Search finds accounts by name, not by sph ID. If you only have an sph ID, open the profile in WeChat, share one of its videos, and look the video up instead.

## Endpoints used

- [WeChat Channels account search](https://okdata.online/apis/wechat_channels/users/search/) `wechat_channels.users.search`: $0.022 per call · about 1 accounts per page
- [WeChat Channels account profile](https://okdata.online/apis/wechat_channels/users/get/) `wechat_channels.users.get`: $0.022 per call
- [WeChat Channels account videos](https://okdata.online/apis/wechat_channels/users/videos/list/) `wechat_channels.users.videos.list`: $0.045 per call · about 15 videos per page
- [WeChat Channels video detail](https://okdata.online/apis/wechat_channels/videos/get/) `wechat_channels.videos.get`: $0.022 per call

## More about WeChat Channels

- [WeChat Channels API](https://okdata.online/apis/wechat_channels/)
- [How to export WeChat Channels video comments and replies](https://okdata.online/guides/wechat-channels-video-comments/)
- [WeChat Channels API in Python: videos and comments (2026)](https://okdata.online/guides/wechat-channels-api-python/)
- [How to get every video a WeChat Channels account has posted](https://okdata.online/guides/wechat-channels-user-videos/)
- [How do I export every video from a WeChat Channels account?](https://okdata.online/answers/wechat-channels-export-account-videos/)
- [Is there one API for Douyin, Xiaohongshu and WeChat Channels data?](https://okdata.online/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [Why do WeChat Channels likes stop at 100,000+, and how do you compare viral videos?](https://okdata.online/answers/wechat-channels-likes-100k-cap/)
- [How do I export comments from WeChat Channels videos?](https://okdata.online/answers/wechat-channels-export-comments/)
- [How do I search WeChat Channels videos by keyword and get their views, likes and comment counts?](https://okdata.online/answers/wechat-channels-video-search-likes-comments/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Account search API](https://okdata.online/roles/accounts-search/)

## Sources

- [wx.openChannelsUserProfile (微信开放文档): finderUserName is the Channels ID, e.g. sphcqO59YEPCvoe, and where to find it in WeChat](https://developers.weixin.qq.com/miniprogram/dev/api/open-api/channels/wx.openChannelsUserProfile.html) (read 2026-11-12)
- [Request to copy a Channels ID (finderUserName) for opening it from a mini program (wx_channels_download issue #351)](https://github.com/ltaoo/wx_channels_download/issues/351) (read 2026-11-12)

Where people asked this (read 2026-11-12): 

- https://github.com/ltaoo/wx_channels_download/issues/351
- https://github.com/NervJS/taro/issues/16214

Updated 2026-11-12
