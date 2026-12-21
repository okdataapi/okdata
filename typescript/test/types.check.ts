// Compile-time checks of the generated types (tsc runs this file; vitest does not).
import { OkData, type Account, type Batch, type DouyinSearchVideosParams, type DouyinVideosSearchParams, type Item, type Page, type Post } from '../src/index.js';

const ok = new OkData({ apiKey: 'okd_x' });

export async function checks(): Promise<void> {
  const page: Page<Post> = await ok.douyin.search.videos({ query: '露营', sort: 'latest' });
  const one: Item<Post> = await ok.x.get.post({ url: 'https://x.com/a/status/1' });
  const single: Item<Account> = await ok.x.get.user({ username: 'openai' });
  const batch: Batch<Account> = await ok.x.get.user({ ids: ['1', '2'] });
  const viaCall: Page<Post> = await ok.call('douyin.search.videos', { query: 'x' });
  for await (const p of ok.pages('douyin.search.videos', { query: 'x' }, { maxSpend: '0.1' })) p.items.map((x: Post) => x.id);
  for await (const item of ok.items('douyin.list.video_comments', { id: '1' }, { maxItems: 5 })) void item.text;
  void [page, one, single, batch, viaCall];

  // Previous ids keep working as aliases, with the same types.
  const old: Page<Post> = await ok.douyin.videos.search({ query: 'x' });
  const oldCall: Page<Post> = await ok.call('douyin.videos.search', { query: 'x' });
  const oldParams: DouyinSearchVideosParams = { query: 'x' } satisfies DouyinVideosSearchParams;
  const oldBatch: Batch<Account> = await ok.x.users.get({ ids: ['1', '2'] });
  // A method with methods under it.
  const web: Item<unknown> = await ok.google.search({ query: 'x' });
  const advertisers = await ok.google.search.advertisers({ query: 'x' });
  void [old, oldCall, oldParams, oldBatch, web, advertisers];
  // maxPrice is deprecated and ignored, but code written for an older SDK still compiles.
  await ok.douyin.search.videos({ query: 'x', maxPrice: '0.05' });
  await ok.douyin.videos.search({ query: 'x', maxPrice: 0.05 });

  // The README's examples.
  for (const row of page.items) console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
  for await (const p of ok.pages('douyin.list.video_comments', { id: '7301234567890123456' }, { maxPages: 5, maxSpend: '0.01' })) console.log(p.items.length, p.cost);
  const items = ok.items('x.search.posts', { query: 'claude code' }, { maxItems: 200, maxSpend: '0.05' });
  for await (const post of items) console.log(post.text);
  console.log(items.spent, items.stopReason, await ok.call('weibo.list.trends', {}));

  // @ts-expect-error query is required
  await ok.douyin.search.videos({});
  // @ts-expect-error sort takes only the catalog's values
  await ok.douyin.search.videos({ query: 'x', sort: 'loudest' });
  // @ts-expect-error id and url: exactly one
  await ok.x.get.post({ id: '1', url: 'https://x.com/a/status/1' });
  // @ts-expect-error id or url is needed
  await ok.x.get.post({});
}
