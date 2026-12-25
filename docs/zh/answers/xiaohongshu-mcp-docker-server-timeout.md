网页版：https://okdata.online/zh/answers/xiaohongshu-mcp-docker-server-timeout/

# 小红书 MCP 部署到云服务器上总是超时，能不能不开浏览器？

> 自建小红书 MCP 在 Docker 里频繁超时、掉登录？换成托管 MCP 或 HTTP 接口，服务器和 Serverless 函数都能直接拿小红书数据，不装 Chrome、不要 Cookie。

**简短回答：**能。容器里不必再跑 Chrome，让智能体连托管的 MCP 服务就行：okdata 的 https://api.okdata.online/mcp 只要请求头带上 API key，就以 JSON 返回小红书数据，服务器上不需要浏览器、不需要显示环境，也不需要登录。搜一页笔记 $0.045，读一篇完整笔记 $0.045；请求到了平台的调用，出错也照常计费。

能，办法是把浏览器从链路里拿掉。自建的小红书 MCP 会在容器里跑一个完整的 Chrome，并登录你的账号，上云之后的问题基本都出在这儿：搜索卡到 60 秒超时、容器闲置一会儿自己退出、登录失效要重新扫码，机房 IP 在小红书眼里也比家里的宽带可疑。项目的 issue 里这几类问题都有人反复提。换成托管服务以后，你的机器只发一个 HTTPS 请求、拿回一段 JSON，1 核 1G 的小服务器、GitHub Actions 里的定时任务、Serverless 函数都跑得动。

## 两种接法

- **智能体本身支持 MCP。** 把 `https://api.okdata.online/mcp` 加成远程服务，请求头带 `Authorization: Bearer`。智能体会拿到 `find`、`describe`、`call`、`collect_items`、`read_more`、`account` 六个工具，除了小红书，其他平台也一并能用。各客户端的配置见 [MCP 页](/zh/mcp/)。
- **只是定时任务，没有智能体。** 直接调 HTTP 接口：[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)和[笔记详情](/zh/apis/xiaohongshu/notes/get/)。下面这段脚本可以直接丢进 cron。

```python
import os, time, uuid, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def search(query, sort="latest", tries=3):
    key = str(uuid.uuid4())  # 重试时用同一个 key，已经成功的不会再扣一次
    for _ in range(tries):
        r = requests.get(API + "/v1/xiaohongshu/search/notes",
                         headers={**H, "Idempotency-Key": key},
                         params={"query": query, "sort": sort,
                                 "fields": "id,url,title,metrics.likes,published_at"},
                         timeout=90)
        body = r.json()
        if body["code"] == "ok":
            return body["data"]["items"]
        if body["retry"] in ("yes", "same_key"):
            time.sleep(body.get("retry_after_seconds") or 5)
            continue
        raise RuntimeError(f"{body['code']}: {body['message']}")
    raise RuntimeError("重试多次仍失败")

for note in search("露营装备"):
    print(note["metrics"]["likes"], note["title"], note["url"])
```

## 定时跑一个月要多少钱

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 20 个关键词，每天各搜第一页 | 每天 20 次 | 每天 $0.90 |
| 同样的任务跑 30 天 | 600 | $27.00 |
| 再加每天精读 10 篇新笔记，跑 30 天 | 300 | $13.50 |

服务器本身不用升级，它只是在等 HTTP 返回，原来那台机器就够。

## 容易踩的坑

- 客户端超时设到 60 秒以上。大多数调用很快，但平台偶尔慢一点，别在你这边先断开。
- 我们这边超时会返回 `timeout`。请求已经到了平台的话，这次照常计一次费，返回里 `charged` 为 true，并给出 `amount`。用同一个 `Idempotency-Key` 重发：已经存好结果的直接返回，不再扣费；否则就是一次新的调用，请求到了平台会再计一次。所有错误码见[错误码页](/zh/docs/errors/)。
- 多个关键词并发跑时留意 `X-RateLimit-Remaining`；被限流时返回的 `rate_limited` 会告诉你等几秒。
- 小红书不显示浏览量，`metrics.views` 永远是 null。

## 什么时候还该留着自建 MCP

如果智能体要以你的账号发笔记、回评论，基于浏览器的自建服务仍然是对的工具，而且放在家用宽带的机器上通常比机房虚拟机稳。可以让它只管“写”，“读”交给 API key。偶尔手动查几条的话，直接刷小红书 App 仍是最省钱的办法。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/xpzouying/xiaohongshu-mcp/issues/515
- https://github.com/xpzouying/xiaohongshu-mcp/issues/836
- https://github.com/xpzouying/xiaohongshu-mcp/issues/874

更新于 2026-12-11
