"""Static checks of the generated types: mypy --strict reads this file (pytest does not run it).
Each `type: ignore[...]` must be needed, or mypy reports it as unused (strict mode)."""
from __future__ import annotations

from okdata import Account, Advertiser, AsyncOkData, Batch, Item, OkData, Page, Post, Serp


def sync_types(ok: OkData) -> None:
    page: Page[Post] = ok.douyin.search.videos(query="露营", sort="latest")
    one: Item[Post] = ok.x.get.post(url="https://x.com/a/status/1")
    single: Item[Account] = ok.x.get.user(username="openai")
    batch: Batch[Account] = ok.x.get.user(ids=["1", "2"])
    likes = page.items[0]["metrics"]["likes"]
    print(page, one, single, batch, likes)
    ok.douyin.search.videos()  # type: ignore[call-arg]
    ok.douyin.search.videos(query="x", sort="loudest")  # type: ignore[arg-type]
    ok.douyin.search.videos(query="x", view="huge")  # type: ignore[arg-type]
    ok.douyin.search.videos(query="x", max_price="0.05")  # deprecated and ignored, still accepted
    # Previous ids are the same methods, with the same types.
    old: Page[Post] = ok.douyin.videos.search(query="x")
    old_batch: Batch[Account] = ok.x.users.get(ids=["1", "2"])
    ok.douyin.videos.search(query="x", sort="loudest")  # type: ignore[arg-type]
    # A method with methods under it.
    serp: Item[Serp] = ok.google.search(query="x")
    advertisers: Page[Advertiser] = ok.google.search.advertisers(query="x")
    print(old, old_batch, serp, advertisers)


async def async_types(ok: AsyncOkData) -> None:
    page: Page[Post] = await ok.douyin.search.videos(query="露营")
    batch: Batch[Account] = await ok.x.get.user(ids=["1"])
    old: Page[Post] = await ok.douyin.videos.search(query="露营")
    serp: Item[Serp] = await ok.google.search(query="x")
    print(page, batch, old, serp)
