import { readFileSync } from 'node:fs';
import { catalog, errorDocs, pathOf } from './published.js';
import { describe, expect, it } from 'vitest';
import { ALIASES, CATALOG_REVISION, ENDPOINTS, ERROR_CODES, ERRORS, OkData, PRICE_BOOK, VERSION } from '../src/index.js';

const methodAt = (ok: OkData, id: string): unknown =>
  id.split('.').reduce<unknown>((node, part) => (node as Record<string, unknown> | undefined)?.[part], ok);

/** The id the API lists an endpoint by (in a published catalog.json that is already its id). */
const publicId = (e: { id: string; publicId?: string }): string => e.publicId ?? e.id;
/** The id its docs page lives at: the catalog's own id (in a published catalog.json, the first previous id). */
const pageId = (e: { id: string; publicId?: string; previousIds?: string[] }): string =>
  e.publicId !== undefined ? e.id : (e.previousIds?.[0] ?? e.id);

// Each check compares the generated code with the catalog it was made from (the import above), not with
// today's catalog, so the checks stay green while the catalog grows between generates.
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

  it("names in each method's doc the view its endpoint answers with when none is given, from the catalog", () => {
    const lines = readFileSync(new URL('../src/generated/endpoints.ts', import.meta.url), 'utf8').split('\n').map((l) => l.trim());
    const seeAt = new Map(lines.flatMap((l, i) => (l.startsWith('* @see ') ? [[l.slice(7), i] as const] : [])));
    const views = new Set<unknown>();
    for (const e of catalog.endpoints) {
      const view = e.params.find((p) => p.name === 'view')?.default;
      views.add(view);
      const at = seeAt.get(`https://okdata.online/apis/${pageId(e).split('.').join('/')}/`);
      expect(at, e.id).toBeDefined();
      expect(lines[at! - 1], e.id).toBe(`* Default view: ${String(view)} (when view is left out).`);
    }
    expect([...views].sort()).toEqual(['full', 'standard']);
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
