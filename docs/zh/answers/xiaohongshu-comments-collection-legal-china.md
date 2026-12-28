网页版：https://okdata.online/zh/answers/xiaohongshu-comments-collection-legal-china/

# 按《个人信息保护法》，采集小红书评论合法吗？

> 一般信息，不构成法律意见：《个人信息保护法》怎么看待小红书、抖音上的公开评论，关于个人自行公开信息的规定，以及怎样少采一点。

**简短回答：**《个人信息保护法》允许处理个人自行公开的信息，但要在合理范围内，个人明确拒绝的除外，对个人权益有重大影响的还要取得同意。以下只是一般信息，具体项目请找律师确认。做汇总研究，风险较低的做法是只留评论内容、不留身份：okdata 的小红书评论每页 $0.06，用 fields 参数就可以不要作者字段。

只要有人打算研究小红书用户怎么评价某个产品、某座城市或某项政策，这个问题就会冒出来。V2EX 上就有人原话问过：[爬取小红书评论是否合法](https://www.v2ex.com/t/1138599)。下面是关于法律条文的一般信息，不是法律意见。

## 法律怎么规定

主要依据是《个人信息保护法》（[网信办发布的全文](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)）：

- **第四条。** 个人信息是与已识别或者可识别的自然人有关的各种信息，匿名化处理后的信息不算。一条带昵称、头像和 IP 属地的评论，是可能识别到具体个人的。
- **第十三条第六项、第二十七条。** 可以在合理的范围内处理个人自行公开或者其他已经合法公开的个人信息，个人明确拒绝的除外；对个人权益有重大影响的，应当取得个人同意。
- **第三条。** 在境外处理境内自然人个人信息、用于分析评估境内自然人行为的，也适用本法，海外研究者要特别注意。
- **第十九条、第五十一条。** 保存期限以实现目的所必要的最短时间为限，并采取措施保障安全。

《个人信息保护法》之外，平台也曾以不正当竞争起诉数据采集方，各平台的用户协议也都限制自动化采集。

## 风险更低的研究做法

1. 只采研究问题需要的字段。研究观点，评论内容、点赞数和时间基本就够了。
2. 不给具体评论者建画像，也不跨平台关联他们的账号。
3. 结果以汇总形式呈现，引用评论时改写措辞，避免被人搜回到具体个人。
4. 给原始数据定好删除日期，并控制访问权限。

```python
import os, requests

URL = "https://api.okdata.online/v1/xiaohongshu/list/note_comments"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

body = requests.get(URL, headers=H, timeout=60, params={
    "id": "6650a1b2000000001e00abcd",
    "fields": "text,likes,published_at",   # 完全不要作者相关字段
}).json()
comments = body["data"]["items"]
```

同样的过滤也适用于[抖音视频评论](/zh/apis/douyin/videos/comments/list/)，每页 $0.0025。[小红书笔记评论](/zh/apis/xiaohongshu/notes/comments/list/) 1000 条是 $6.00。

## okdata 的位置

它提供的是公开数据，你不用登录小红书，也不用交出 Cookie 或账号。但它不会替你判断你的用途是否在合理范围内：处理这些数据的是你，上面这些问题需要你和法务一起回答，学术研究还要过伦理审查。如果研究本身就需要征得同意，问卷或访谈可能更合适。从评论里归纳主题、又不留身份信息的做法，可以参考[口碑研究](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.06/次 · 每页约 10 条评论
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [WorkBuddy 里怎么接抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [怎么让豆包读到抖音、小红书的数据？](https://okdata.online/zh/answers/doubao-douyin-xiaohongshu-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.v2ex.com/t/1138599

更新于 2026-11-12
