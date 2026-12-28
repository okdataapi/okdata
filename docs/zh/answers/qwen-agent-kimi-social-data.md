网页版：https://okdata.online/zh/answers/qwen-agent-kimi-social-data/

# Qwen-Agent（通义千问）或 Kimi 怎么接入小红书、抖音数据？

> Qwen-Agent 能用静态请求头挂载远程 MCP 服务；Kimi 等 OpenAI 兼容模型走 function calling。两种方式接入小红书、抖音数据的代码和费用。

**简短回答：**Qwen-Agent 可以把 okdata 的 https://api.okdata.online/mcp 当作 streamable-HTTP 类型的 MCP 服务挂上，key 放在固定的 Authorization 请求头里，千问就拿到了 find、describe、call、collect_items、read_more、account 六个工具。Kimi、GLM 等兼容 OpenAI 接口的模型，用 function calling 调同样的接口。小红书搜索每次 $0.045，抖音搜索每次 $0.022，抖音达人资料每次 $0.0025。

杭州一个团队用千问做调研助手，看中的是它读得懂中文网络用语，服务也离用户近。助手需要在对话中途查小红书笔记、看抖音达人。Qwen-Agent 能挂载远程 MCP 服务，它的 issue 里最近也有人确认：远程服务只支持静态请求头，不支持 OAuth。okdata 用的正好是固定的 Bearer key，所以配置就是一个字典。

## Qwen-Agent：挂上 MCP 服务

```python
import os
from qwen_agent.agents import Assistant

tools = [{
    "mcpServers": {
        "okdata": {
            "type": "streamable-http",
            "url": "https://api.okdata.online/mcp",
            "headers": {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
        }
    }
}]
bot = Assistant(llm={"model": "qwen-max-latest", "model_server": "dashscope"}, function_list=tools)

messages = [{"role": "user", "content": "找几篇讲敏感肌防晒的小红书热门笔记，说出点赞最多的三位作者。"}]
for responses in bot.run(messages=messages):
    pass
print(responses[-1]["content"])
```

智能体会先调用免费的 find 和 describe，再用 call 去调[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)、[抖音视频搜索](/zh/apis/douyin/videos/search/)或[抖音账号信息](/zh/apis/douyin/users/get/)。如果 Qwen-Agent 导入 streamable-HTTP 客户端时报错，升级一下：老版本和 MCP Python SDK 2.x 不兼容。

## Kimi、GLM 等兼容 OpenAI 接口的模型

月之暗面的 Kimi API 地址是 `https://api.moonshot.cn/v1`，兼容 OpenAI 格式，国内大多数模型 API 也是。把每个接口描述成一个 function 工具，模型要用时你去发 HTTP 请求，完整循环见[用 function calling 调社媒数据接口](/zh/answers/python-agent-function-calling-social-data/)。接之前先测一下 key：

```bash
curl -s -G "https://api.okdata.online/v1/douyin/get/user" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://www.douyin.com/user/MS4wLjABAAAA..." -d fields=name,followers,posts,likes
```

## 一次对话花多少

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 小红书搜索 2 页 | 2 | $0.09 |
| 抖音搜索 2 页 | 2 | $0.044 |
| 10 个抖音达人资料 | 10 | $0.025 |
| 以上合计 | 14 | $0.159 |

## 注意事项

- key 放环境变量。Qwen-Agent 的配置经常写在 notebook 里，notebook 又经常被分享。
- 用中文关键词搜，笔记和视频文案几乎都是中文。
- 抖音达人用 sec_uid 标识，就是主页链接里那串很长的 `MS4wLjABAAAA...`，不是 App 里显示的抖音号。账号信息接口可以直接收主页链接。
- 小红书不公开浏览量，浏览数始终为空。
- 返回内容是平台用户写的。call 工具的说明里已经提醒模型只当数据看，你的系统提示词里最好也写一句。

## 其他选择

Kimi 自带联网搜索工具，查新闻很方便，但看不到抖音、小红书里面的内容。阿里云百炼也提供一些托管的 MCP 服务，可以看看它是否支持添加带请求头的自定义远程服务。各客户端需要的连接信息都在 [MCP 页面](/zh/mcp/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/QwenLM/Qwen-Agent/issues/954
- https://github.com/QwenLM/Qwen-Agent/issues/949

更新于 2026-12-11
