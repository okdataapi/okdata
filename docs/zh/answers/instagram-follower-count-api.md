网页版：https://okdata.online/zh/answers/instagram-follower-count-api/

# 怎么用 API 查一个 Instagram 账号的粉丝数？

> 只凭用户名就能查任意公开 Instagram 账号的粉丝数、关注数和帖子数，个人账号也行。Business Discovery 能查到哪些、每个账号多少钱，附 Python 代码。

**简短回答：**用 okdata 的 Instagram 账号信息接口，传用户名，返回粉丝数、关注数、帖子数、简介、认证状态以及是否私密，每个账号 $0.005，查 1,000 个账号共 $5.00。个人账号、商业账号、创作者账号都能查，对方不用登录你的应用。Graph API 的 Business Discovery 也能给出 followers_count，但只限商业和创作者账号，还得有一个 Facebook 应用和你自己的专业账号。

一个护肤品牌从带标签的帖子和私信里攒了 300 个 Instagram 用户名，想先看看每个账号有多少粉丝，再决定给谁寄试用装。其中大约三分之一是个人账号。Instagram 官方的路子是 Graph API 里的 Business Discovery：它能返回别人账号的 `followers_count` 和 `media_count`，前提是对方是商业或创作者账号，而且你要用自己专业账号的 Facebook 用户令牌，带上 `instagram_basic`、`instagram_manage_insights` 和 `pages_read_engagement` 三项权限。个人账号不在范围内，Meta 的文档还写明，有年龄限制的商业账号也不返回数据。

[Instagram 账号信息](/zh/apis/instagram/users/get/)只要用户名，也就是主页链接里 instagram.com/ 后面那一段，带不带 @ 都行。

## 一次调用返回什么

| 字段 | 含义 |
|---|---|
| `followers` | 粉丝数 |
| `following` | 关注了多少账号 |
| `posts` | 主页上的帖子数 |
| `name`、`bio`、`verified`、`avatar_url`、`url` | 名称、简介、认证、头像、主页链接 |

加上 `view=full`，`ext.private` 会告诉你账号是不是私密的，`ext.website` 和 `ext.links` 是主页上留的网站和链接。`likes` 一直是 null，因为 Instagram 主页本来就不显示累计获赞数。

## 只知道名字，不知道用户名

[Instagram 账号搜索](/zh/apis/instagram/users/search/)传关键词，一次返回约 20 个账号，收费 $0.0025，有用户名、名称、头像、认证和是否私密，没有粉丝数，也没有下一页。先用它找准用户名，再去查账号信息。

## 用 Python 做一张粉丝表

```python
import csv, datetime, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def profile(handle):
    body = requests.get(API + "/v1/instagram/get/user", headers=H, timeout=60,
                        params={"username": handle, "view": "full"}).json()
    if body["code"] == "not_found":  # 改名或注销了：照常计费，跳过即可
        return None
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["item"]

today = datetime.date.today().isoformat()
with open("handles.txt") as f, open("followers.csv", "a", newline="", encoding="utf-8") as out:
    w = csv.writer(out)
    for handle in (line.strip().lstrip("@") for line in f if line.strip()):
        p = profile(handle)
        if p is None:
            w.writerow([today, handle, "", "", "", "not_found"])
            continue
        w.writerow([today, p["username"], p["followers"], p["following"], p["posts"],
                    "private" if p["ext"]["private"] else "public"])
```

下个月再跑一次，每个账号就有了两条带日期的记录。想看涨粉，只能这样自己存快照。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 查一个账号 | 1 | $0.005 |
| 300 个用户名查一遍 | 300 | $1.50 |
| 100 个账号每周查一次，持续一个月 | 400 | $2.00 |
| 1,000 个账号 | 1000 | $5.00 |

用户名已经不存在、调用出错，只要请求到了平台，都照常计费；参数错误这类被拦下的不扣费。

## 局限

- 要传用户名，不是显示的昵称。对方改了用户名，旧的会返回 `not_found`。
- 拿到的是查询那一刻主页上显示的数字。没有历史粉丝数，也拿不到粉丝名单。
- 粉丝多不代表互动好。要看近期帖子的点赞和播放，用 [Instagram 账号帖子](/zh/apis/instagram/users/posts/list/)，每页 12 条，$0.005。私密账号拿不到帖子。

## 什么时候用 Business Discovery 更合适

如果名单里全是商业或创作者账号，你也已经有 Facebook 应用和专业账号，Business Discovery 按次不收费，还能顺带拿到对方近期帖子的点赞数和评论数。名单里有个人账号、商业和个人混在一起，或者不想维护一个 Facebook 应用，就用账号信息接口。名单还没建起来的话，可以看[按细分领域找 Instagram 博主](/zh/answers/find-instagram-creators-by-niche/)和[达人发现方案](/zh/solutions/creator-discovery/)。

## 用到的接口

- [Instagram 账号信息](https://okdata.online/zh/apis/instagram/users/get/) `instagram.users.get`：$0.005/次
- [Instagram 账号搜索](https://okdata.online/zh/apis/instagram/users/search/) `instagram.users.search`：$0.0025/次 · 每页约 20 个账号

## 更多Instagram内容

- [Instagram API](https://okdata.online/zh/apis/instagram/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [有没有给 Claude 或 Cursor 用的 Instagram MCP 服务，能看主页、Reels、评论和话题？](https://okdata.online/zh/answers/instagram-mcp-server-claude/)
- [怎么找到某个细分领域的 Instagram 博主，并按粉丝数排序？](https://okdata.online/zh/answers/find-instagram-creators-by-niche/)
- [通过 API 拿 1000 条 Instagram 帖子、评论或主页资料要多少钱？](https://okdata.online/zh/answers/instagram-api-cost-per-1000/)
- [Instagram Graph API 有哪些限制？能读别人账号的帖子和评论吗？](https://okdata.online/zh/answers/instagram-graph-api-limits/)
- [不是自己管理的 Instagram 账号，怎么用 API 拿到帖子下的评论？](https://okdata.online/zh/answers/instagram-comments-api-other-accounts/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号搜索接口](https://okdata.online/zh/roles/accounts-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-15）：

- https://stackoverflow.com/questions/63709996
- https://stackoverflow.com/questions/39822860

更新于 2026-11-15
