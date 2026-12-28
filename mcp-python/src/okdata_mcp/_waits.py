"""How long the bridge waits for a `call` to the slowest endpoints, by public id and the ids they had before:
the endpoint's wait_seconds in the catalog (the API's own limit for one such call plus the trip). Every other
tool and capability waits CALL_TIMEOUT. tests/test_waits.py keeps this equal to the SDK's generated catalog."""
from __future__ import annotations

from typing import Dict, Tuple

_BY_WAIT: Dict[int, Tuple[str, ...]] = {
    160: (
        "aliexpress.products.get",
        "company.app_filings.list",
        "company.list.app_filings",
        "coupang.products.search_korea",
        "coupang.search.korea_products",
        "dianping.search.shops",
        "dianping.shops.search",
        "douyin.notes.text.get",
        "xiaohongshu.notes.text.get",
    ),
    165: (
        "xiaohongshu.ai_answers.get",
        "xiaohongshu.get.ai_answer",
    ),
    190: (
        "amazon.keywords.intersections.list",
        "amazon.list.keyword_intersections",
        "douyin_shop.products.search",
        "wechat.accounts.search",
        "wechat.search.accounts",
    ),
    225: (
        "ai_search.baidu.answers.get",
        "ai_search.deepseek.answers.get",
        "ai_search.doubao.products.list",
        "ai_search.kimi.answers.get",
        "ai_search.qwen.answers.get",
        "ai_search.qwen.products.list",
        "ai_search.yuanbao.answers.get",
    ),
    330: (
        "ai_search.chatgpt.answers.get",
        "ai_search.copilot.answers.get",
        "ai_search.doubao.answers.get",
        "ai_search.gemini.answers.get",
        "ai_search.get.chatgpt_answer",
        "ai_search.get.copilot_answer",
        "ai_search.get.gemini_answer",
        "ai_search.get.google_ai_mode_answer",
        "ai_search.get.google_ai_overview",
        "ai_search.get.perplexity_answer",
        "ai_search.google_ai_mode.answers.get",
        "ai_search.google_ai_overview.answers.get",
        "ai_search.perplexity.answers.get",
        "bilibili.videos.asr.get",
        "douyin.get.video_transcript",
        "douyin.videos.screen_text.get",
        "douyin.videos.transcript.get",
        "kuaishou.get.video_transcript",
        "kuaishou.videos.transcript.get",
        "tiktok.videos.asr.get",
        "toutiao.videos.transcript.get",
        "wechat_channels.get.video_transcript",
        "wechat_channels.videos.transcript.get",
        "weibo.videos.transcript.get",
        "x.get.post_transcript",
        "x.posts.transcript.get",
        "xiaohongshu.get.video_transcript",
        "xiaohongshu.videos.screen_text.get",
        "xiaohongshu.videos.transcript.get",
        "xigua.videos.transcript.get",
    ),
}

WAIT_SECONDS: Dict[str, int] = {i: wait for wait, ids in _BY_WAIT.items() for i in ids}
"""Seconds to wait for a `call` to this capability, when it is one of the slow ones."""
