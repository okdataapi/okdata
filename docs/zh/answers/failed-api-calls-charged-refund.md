网页版：https://okdata.online/zh/answers/failed-api-calls-charged-refund/

# 数据接口调用失败或者没搜到结果，要扣钱吗？

> 社媒数据接口哪些结果要花钱：各种错误、内容已删除、超时、小红书搜索没有结果、按条计费的公众号搜索，以及哪些调用不扣费。

**简短回答：**在 okdata 上，要看调用有没有请求到平台。请求到了，结果为空、内容已删除、平台故障或超时，都照常计一次费，小红书搜索是 $0.045；参数错误、余额不足、频率限制这类还没请求平台就被拦下的不扣费，为这次调用冻结的金额会立刻回到余额。新关键词先只查一页，再决定要不要翻页。

用过积分制工具的团队大概都有这种体验：任务跑到一半失败了，积分照样扣掉。开发者为这个专门提过 issue，比如[希望搜索请求失败时不要损失积分](https://github.com/enginow-in/cortex/issues/209)。下面把哪些扣费、哪些不扣费逐条列清楚。

## 逐种情况

| 发生了什么 | 返回码 | 扣费 | 要不要重试 |
|---|---|---|---|
| key 错误或缺失 | `unauthorized` | 否 | 改好再试 |
| 参数不对 | `invalid_params` | 否 | 改好再试 |
| 余额不够这次调用 | `insufficient_balance` | 否 | 充值后再试 |
| 内容已删除、账号不公开 | `not_found` | 是，按一次调用 | 不要重试 |
| 请求太多 | `rate_limited` | 否 | 等 `retry_after_seconds` 后重试 |
| 平台故障 | `fetch_failed`、`busy` | 请求到了平台就扣，按一次调用 | 退避后重试 |
| 我们这边出错 | `internal_error` | 否 | 稍后重试 |
| 没有及时返回 | `timeout` | 请求到了平台就扣，按一次调用 | 用同一个 `Idempotency-Key` 重试 |
| 搜索没有结果 | `ok`，`items` 为空 | 是，按次价格 | 换关键词 |

背后的机制：调用发出前，先从余额里冻结这次最多可能花的钱。成功按实际价格扣。请求到了平台却没拿到结果的，按接口价格扣一次，按条计费的接口算一条；我们这边内部重试几次，也只扣这一次。还没请求平台就被拦下的，冻结的钱全部释放，当场回到余额。失败之后你自己重发，是一次新的调用，请求到了平台会再计一次费。

## 没拿到想要的数据，也会花钱的情况

- **结果为空。** 一次什么都没搜到的[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)，仍然是完成的搜索：$0.045。新关键词先查一页，再决定翻不翻。
- **按条计费的搜索没有匹配。** [公众号搜索](/zh/apis/wechat_mp/accounts/search/)按返回的账号数计费，至少按 1 个算：没有匹配也是 $0.064。
- **内容已删除。** 查一条已删除的[抖音视频](/zh/apis/douyin/videos/get/)返回 `not_found`，照常收 $0.0025。
- **平台出错或超时。** `fetch_failed`、`busy`、`timeout`，只要请求已经到了平台，就按接口价格计一次费，返回体里 `charged` 为 true，并给出 `amount`。

## 留一份清楚的记录

```python
import os, requests

H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
body = requests.get("https://api.okdata.online/v1/douyin/get/video", headers=H,
                    params={"url": "https://v.douyin.com/xxxxxx/"}, timeout=60).json()

if body["code"] == "ok":
    print("扣费", body["meta"]["billing"]["amount"], "余额", body["meta"]["billing"]["balance_after"])
else:
    print(body["code"], "charged:", body["charged"], "request_id:", body["request_id"])
```

遇到超时，用 `GET https://api.okdata.online/v1/calls/{request_id}` 查这次调用最后怎么结算的。

## 余额的退款

被拦下的调用不会从余额里扣钱，冻结的金额当场退回，不用申请。按[服务条款](/zh/terms/)，充值一经完成不予退款：未用完的余额不退，但也不会过期，所以按预计用量充值就好。所有返回码的说明见[错误码](/zh/docs/errors/)，价格见[价格页](/zh/pricing/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [腾讯元宝能读抖音、小红书的数据吗？](https://okdata.online/zh/answers/yuanbao-douyin-xiaohongshu-data/)
- [怎么写一个能抓抖音评论、小红书笔记的 Claude Code Skill？](https://okdata.online/zh/answers/agent-skill-social-media-data/)
- [数据接口有按次、按条、按积分、按流量计费的，怎么放在一起比价？](https://okdata.online/zh/answers/compare-data-api-pricing-units/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/enginow-in/cortex/issues/209

更新于 2026-11-12
