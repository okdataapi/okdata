Canonical page: https://okdata.online/answers/xiaohongshu-note-type-video-image/

# How do I tell video notes from image notes on Xiaohongshu?

> Xiaohongshu links look the same for video and image notes. Read the type field, or filter search by type=video or type=image, and know what each kind returns: images for one, a cover for the other.

**Short answer: **Not from the link: both kinds open at the same /explore/<id> address. Read the type field instead, which okdata returns as video or image on every note, or filter Xiaohongshu note search with type=video or type=image for $0.045 a page. Note detail ($0.045) gives all images of an image note and only the cover of a video note.

Xiaohongshu has two kinds of notes. An image note (图文) is a carousel of pictures with a title and text; Xiaohongshu's own data calls it a "normal" note. A video note is one video with a title and text. In the app the difference is obvious, but in data it is easy to miss: both open at `xiaohongshu.com/explore/<24-character id>`, both have the same like, save and comment counts, and both come with images, because a video note has a cover. Code that downloads "all images of a note" quietly saves a single cover for every video note, and an analysis that compares image and video performance is wrong if the two were never split. The fix is to read the note type, which every note carries.

## Where the type is

| Where | Image note | Video note |
|---|---|---|
| Link | `/explore/<id>` | `/explore/<id>` (no difference) |
| `type` in okdata data | `image` | `video` |
| `images` | every image, at the largest size served | the cover only |
| Video file URL | n/a | not returned |
| Likes, saves, comments, shares | yes | yes |
| `metrics.views` | null | null |

## Three ways to split them

1. **Filter the search.** [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) takes `type=video` or `type=image` (default `all`), the same choice the app's search filter offers between 视频 and 图文. Use it when you want only one kind for a keyword.
2. **Read `type` on a note.** [Note detail](/apis/xiaohongshu/notes/get/) returns `type` for a single ID or link.
3. **Read `type` in a creator's list.** [Account notes](/apis/xiaohongshu/users/notes/list/) returns `type` for each note, so you can work out a creator's mix, say 70% image notes, before you brief them.

| Task | Calls | Cost |
|---|---|---|
| One page of video notes for a keyword | 1 | $0.045 |
| 5 pages of each type for the same keyword | 10 | $0.45 |
| A creator's last 20 notes with their types | 1 | $0.035 |

## Example: compare image and video notes on one keyword

```python
import os, statistics, requests

URL = "https://api.okdata.online/v1/xiaohongshu/search/notes"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

for kind in ["image", "video"]:
    body = requests.get(URL, headers=H, timeout=60,
                        params={"query": "防晒霜 推荐", "type": kind, "sort": "popular",
                                "fields": "id,type,metrics.likes,metrics.favorites"}).json()
    notes = body["data"]["items"]
    saves = [n["metrics"]["favorites"] or 0 for n in notes]
    print(kind, len(notes), "notes, median saves:", statistics.median(saves) if saves else None)
```

## Limits

- No video file URL. A video note gives its cover in `images`; the video itself is not returned.
- `type` describes the note, not the creator. To find creators who mostly post one kind, PGY's creator search has its own `type` filter; see [PGY image and video note prices](/answers/pgy-creator-price-image-video/).
- Counts are the same fields for both kinds, so compare saves and comments; there is no play count. Downloading every image of image notes is covered in [Xiaohongshu note images](/answers/xiaohongshu-note-images-api/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [On Xiaohongshu (RedNote), are saves or likes the better sign that people want to buy?](https://okdata.online/answers/xiaohongshu-saves-vs-likes-purchase-intent/)
- [How do I get all the original images from a Xiaohongshu note?](https://okdata.online/answers/xiaohongshu-note-images-api/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

- [Spider_XHS: download code branches on the note type 'video' (issue #3)](https://github.com/cv-cat/Spider_XHS/issues/3) (read 2026-11-12)
- [XHS-Downloader README: separate switches for image (图文/图集) and video works](https://github.com/JoeanAmier/XHS-Downloader) (read 2026-11-12)

Where people asked this (read 2026-11-12): 

- https://github.com/cv-cat/Spider_XHS/issues/3
- https://github.com/JoeanAmier/XHS-Downloader/issues/441

Updated 2026-11-12
