// advikasha.com: hide Almonds (item 1) for visitors from the United States.
// The US is the world's main almond supplier, so offering almonds to US
// importers is not credible. Everyone else gets the site unchanged.
// Self-contained, no dependencies. Mirrors the approach of geo-hide-herbs.ts.
import type { Config, Context } from "@netlify/edge-functions";

const HIDDEN_COUNTRIES = new Set(["US"]);

// Whole pages not shown in the US -> where the visitor is sent instead.
const BLOCKED_PAGES: Array<[RegExp, string]> = [
  [/^\/blog\/item-1-almonds(?:\.html)?\/?$/i, "/products/dry-fruits-nuts"],
];

// Links into the hidden item. The nearest <li>/<tr> around such a link is
// removed (or the link itself when it has no list/table parent).
const HIDDEN_HREF = /^(?:\/blog\/item-1-almonds(?:\.html)?\/?|\/products(?:\.html)?#item-1)$/;

// Product counts shown in copy, one fewer once almonds are hidden.
const TEXT_REPLACEMENTS: Array<[string, string]> = [
  ["All 83 products →", "All 82 products →"],
  ["See all 83 products", "See all 82 products"],
  ["Explore 83 trade products", "Explore 82 trade products"],
  ["one for each of the 83 products in our catalogue", "one for each of the 82 products in our catalogue"],
  ["All 83 buyer's guides →", "All 82 buyer's guides →"],
  ["<span>All ingredients</span><em>116</em>", "<span>All ingredients</span><em>115</em>"],
  ["83 products in all", "82 products in all"],
  [": 83 Products", ": 82 Products"],
];

const VOID = new Set(["area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"]);
const TAG_RE = /<(\/?)([a-zA-Z][a-zA-Z0-9-]*)((?:[^>"']|"[^"]*"|'[^']*')*)>/g;

function attr(attrs: string, name: string): string | null {
  const m = new RegExp(`\\s${name}\\s*=\\s*(?:"([^"]*)"|'([^']*)'|([^\\s>]+))`, "i").exec(attrs);
  return m ? (m[1] ?? m[2] ?? m[3] ?? "").replace(/&amp;/g, "&") : null;
}

function findElementEnd(html: string, start: number, tag: string): number {
  const re = new RegExp(`<(/?)${tag}(?=[\\s>/])(?:[^>"']|"[^"]*"|'[^']*')*>`, "gi");
  re.lastIndex = start;
  let depth = 0;
  let m: RegExpExecArray | null;
  while ((m = re.exec(html))) {
    if (m[1]) {
      depth--;
      if (depth === 0) return re.lastIndex;
    } else depth++;
  }
  const gt = html.indexOf(">", start);
  return gt === -1 ? html.length : gt + 1;
}

/** Remove every element that shows the hidden item. */
export function stripItems(html: string): string {
  const starts = new Map<number, string>();
  const stack: Array<{ tag: string; start: number }> = [];
  TAG_RE.lastIndex = 0;
  let m: RegExpExecArray | null;
  while ((m = TAG_RE.exec(html))) {
    const [, close, rawTag, attrs] = m;
    const tag = rawTag.toLowerCase();
    const start = m.index;
    if (close) {
      for (let i = stack.length - 1; i >= 0; i--) {
        if (stack[i].tag === tag) { stack.length = i; break; }
      }
      continue;
    }
    if (attr(attrs, "id") === "item-1") starts.set(start, tag);
    else if (tag === "a") {
      const href = attr(attrs, "href");
      if (href && HIDDEN_HREF.test(href)) {
        let target: { tag: string; start: number } = { tag, start };
        for (let i = stack.length - 1; i >= 0; i--) {
          if (stack[i].tag === "li" || stack[i].tag === "tr") { target = stack[i]; break; }
        }
        starts.set(target.start, target.tag);
      }
    }
    if (tag === "script" || tag === "style") {
      const endIdx = html.toLowerCase().indexOf(`</${tag}`, TAG_RE.lastIndex);
      TAG_RE.lastIndex = endIdx === -1 ? html.length : endIdx;
      continue;
    }
    if (!VOID.has(tag) && !attrs.trimEnd().endsWith("/")) stack.push({ tag, start });
  }
  if (starts.size === 0) return html;
  const ranges = [...starts.entries()]
    .map(([s, t]) => [s, findElementEnd(html, s, t)] as [number, number])
    .sort((a, b) => a[0] - b[0]);
  let out = "";
  let pos = 0;
  for (const [s, e] of ranges) {
    if (s < pos) { pos = Math.max(pos, e); continue; }
    out += html.slice(pos, s);
    pos = e;
  }
  return out + html.slice(pos);
}

export function filterHtml(html: string): string {
  let out = stripItems(html);
  for (const [from, to] of TEXT_REPLACEMENTS) out = out.split(from).join(to);
  return out;
}

export function filterSearch(json: string): string {
  const data = JSON.parse(json) as Array<{ u?: string }>;
  return JSON.stringify(data.filter((e) => !/^\/(?:products#item-1|blog\/item-1-almonds)$/.test(e.u ?? "")));
}

export function blockedRedirect(pathname: string): string | null {
  for (const [re, to] of BLOCKED_PAGES) if (re.test(pathname)) return to;
  return null;
}

export default async (request: Request, context: Context) => {
  const country = context.geo?.country?.code?.toUpperCase();
  if (!country || !HIDDEN_COUNTRIES.has(country)) return; // site unchanged

  const url = new URL(request.url);
  const to = blockedRedirect(url.pathname);
  if (to) {
    return new Response(null, {
      status: 302,
      headers: { location: to, "cache-control": "private, no-store", "x-geo-filter": country },
    });
  }

  const res = await context.next();
  const type = res.headers.get("content-type") ?? "";
  const isSearch = url.pathname === "/search.json";
  if (!res.ok || !(type.includes("text/html") || isSearch)) return res;

  const body = await res.text();
  const filtered = isSearch ? filterSearch(body) : filterHtml(body);
  const headers = new Headers(res.headers);
  headers.delete("content-length");
  headers.delete("etag");
  headers.set("cache-control", "private, max-age=0, must-revalidate");
  headers.set("x-geo-filter", country);
  return new Response(filtered, { status: res.status, statusText: res.statusText, headers });
};

export const config: Config = {
  path: "/*",
  onError: "bypass",
  excludedPath: [
    "/img/*", "/fonts/*", "/downloads/*",
    "/*.css", "/*.js", "/*.png", "/*.jpg", "/*.jpeg", "/*.webp", "/*.svg",
    "/*.ico", "/*.xml", "/*.txt", "/*.pdf", "/*.woff2",
  ],
};
