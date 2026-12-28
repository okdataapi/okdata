// The bridge waits a slow endpoint's waitSeconds (at most 330 s), every other call 180 s, and its table of
// slow endpoints is the SDK's generated catalog's, public ids and the ids they had before alike.
import { describe, expect, it } from 'vitest';
import { ALIASES, ENDPOINTS } from '../../typescript/src/generated/endpoints.js';
import { CALL_TIMEOUT_MS, MAX_CALL_TIMEOUT_MS, callTimeoutMs } from '../src/bridge.js';
import { WAIT_SECONDS } from '../src/waits.js';

describe('how long a call is waited for', () => {
  it('waits a slow endpoint as long as the catalog says, and anything else the usual 180 s', () => {
    expect(callTimeoutMs('call', { capability: 'ai_search.doubao.answers.get', params: { query: 'q' } })).toBe(330_000);
    expect(callTimeoutMs('call', { capability: ' ai_search.deepseek.answers.get ' })).toBe(225_000);
    // A wait shorter than the usual one keeps the usual one.
    expect(callTimeoutMs('call', { capability: 'aliexpress.products.get' })).toBe(CALL_TIMEOUT_MS);
    expect(callTimeoutMs('call', { capability: 'douyin.search.videos' })).toBe(CALL_TIMEOUT_MS);
    expect(callTimeoutMs('call', { capability: 42 })).toBe(CALL_TIMEOUT_MS);
    expect(callTimeoutMs('find', { capability: 'ai_search.doubao.answers.get' })).toBe(CALL_TIMEOUT_MS);
    expect(callTimeoutMs('call', undefined)).toBe(CALL_TIMEOUT_MS);
    expect(Math.max(...WAIT_SECONDS.values()) * 1000).toBeLessThanOrEqual(MAX_CALL_TIMEOUT_MS);
  });

  it('knows every slow endpoint of the SDK catalog, by its public id and its old ones', () => {
    const wanted = new Map<string, number>();
    for (const [id, info] of Object.entries(ENDPOINTS)) if (info.waitSeconds) wanted.set(id, info.waitSeconds);
    for (const [old, id] of Object.entries(ALIASES as Record<string, string>)) {
      const wait = wanted.get(id);
      if (wait) wanted.set(old, wait);
    }
    expect(Object.fromEntries([...WAIT_SECONDS].sort())).toEqual(Object.fromEntries([...wanted].sort()));
  });
});
