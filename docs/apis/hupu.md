# Hupu (虎扑) API

> China's sports and men's lifestyle forum: a board's threads, thread details with views and recommendations, and the replies with their lights (亮).

Canonical page: https://okdata.online/apis/hupu/

3 endpoints, $0.035 to $0.06 per call. Region: Mainland China. No Hupu (虎扑) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Hupu board threads](https://okdata.online/apis/hupu/boards/threads/list/) | `hupu.list.board_threads` | Post[] | $0.06 per call · about 50 posts per page |
| [Hupu thread details](https://okdata.online/apis/hupu/threads/get/) | `hupu.get.thread` | Post | $0.035 per call |
| [Hupu thread replies](https://okdata.online/apis/hupu/threads/replies/list/) | `hupu.list.thread_replies` | Comment[] | $0.06 per call · about 20 comments per page |

## Good for

- Trend research: `hupu.list.board_threads`
- Word of mouth: `hupu.list.board_threads`, `hupu.get.thread`, `hupu.list.thread_replies`
- Content research: `hupu.get.thread`
