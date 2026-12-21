import { readFileSync } from 'node:fs';
import { catalog, errorDocs, pathOf } from './published.js';
import { describe, expect, it } from 'vitest';
import { ALIASES, CATALOG_REVISION, ENDPOINTS, ERROR_CODES, ERRORS, OkData, PRICE_BOOK, VERSION } from '../src/index.js';

const methodAt = (ok: OkData, id: string): unknown =>
  id.split('.').reduce<unknown>((node, part) => (node as Record<string, unknown> | undefined)?.[part], ok);

/** The id the API lists an endpoint by (in a published catalog.json that is already its id). */
const publicId = (e: { id: string; publicId?: string }): string => e.publicId ?? e.id;

describe('generated from the catalog', () => {
  it('covers every endpoint by its public id, with its path and price', () => {
    expect(CATALOG_REVISION).toBe(catalog.revision);
    expect(PRICE_BOOK).toBe(catalog.priceBook);
    expect(Object.keys(ENDPOINTS)).toEqual(catalog.endpoints.map(publicId));
    for (const e of catalog.endpoints) {
      const info = ENDPOINTS[publicId(e) as keyof typeof ENDPOINTS];
      expect(info.path).toBe(pathOf(e));
      expect([info.price, info.maxCharge, info.list, info.post]).toEqual([e.price, e.maxCharge, e.list, e.post]);
    }
  });

  it('keeps every previous id as an alias of its public id', () => {
    const expected = Object.fromEntries(catalog.endpoints.flatMap((e) => (e.previousIds ?? []).map((old) => [old, publicId(e)])));
    expect(ALIASES).toEqual(expected);
  });

  it('has a typed method for every public id and every alias', () => {
    const ok = new OkData({ apiKey: 'okd_x', baseUrl: 'http://127.0.0.1:9' });
    const ids = catalog.endpoints.flatMap((e) => [publicId(e), ...(e.previousIds ?? [])]);
    expect(ids.filter((id) => typeof methodAt(ok, id) !== 'function')).toEqual([]);
  });

  it('carries the error table', () => {
    expect([...ERROR_CODES]).toEqual(errorDocs.map((d) => d.code));
    // The catalog's ErrorCode type still names codes it no longer documents (max_price_exceeded).
    for (const d of errorDocs) expect(ERRORS[d.code as (typeof ERROR_CODES)[number]]).toEqual({ http: d.http, charged: d.charged, retry: d.retry });
  });

  it('has the version of package.json', () => {
    const pkg = JSON.parse(readFileSync(new URL('../package.json', import.meta.url), 'utf8')) as { version: string };
    expect(VERSION).toBe(pkg.version);
  });
});
