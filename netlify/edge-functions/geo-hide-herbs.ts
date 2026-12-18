// advikasha.com: hide the Dried Herbs & Flowers range, herbal tea blends (and
// the Advikasha Rituals herbal page, which shows the same herbs) and the
// herbal custom-blend banner for visitors from India.
// Everyone else gets the site unchanged. Self-contained, no dependencies.
import type { Config, Context } from "@netlify/edge-functions";

const HIDDEN_COUNTRIES = new Set(["IN"]);

// Rotating-banner slides (matched by data-title) not shown in India.
const HIDDEN_SLIDES = new Set(["Develop a blend around your brief"]);
const HERB_ITEMS = "(?:6[4-9]|7[0-5])";

// Whole pages not available in India -> where the visitor is sent instead.
const BLOCKED_PAGES: Array<[RegExp, string]> = [
  [/^\/products\/herbs-flowers(?:\.html)?\/?$/i, "/products"],
  [new RegExp(`^/blog/item-${HERB_ITEMS}-[^/]+?(?:\\.html)?/?$`, "i"), "/blog"],
  [/^\/rituals(?:\.html)?\/?$/i, "/products"],
  [/^\/markets\/usa\/herbal-tea-ingredients(?:\.html)?\/?$/i, "/markets/usa"],
];

// Links that point into the hidden range. The nearest <li>/<tr> around such a
// link is removed (or the link itself when it has no list/table parent).
const HIDDEN_HREF = new RegExp(
  "^(?:/products/herbs-flowers(?:\\.html)?(?:[/?#].*)?" +
    "|/products(?:\\.html)?#herbs-flowers" +
    `|/products(?:\\.html)?#item-${HERB_ITEMS}` +
    `|/blog/item-${HERB_ITEMS}-[^/]*` +
    "|/rituals(?:\\.html)?(?:[?#].*)?" +
    "|/markets/usa/herbal-tea-ingredients(?:\\.html)?" +
    "|#b-herbs-flowers)$",
);

// Visible copy that lists the herbs range or counts it in the totals.
const TEXT_REPLACEMENTS: Array<[string, string]> = [
  ["All 83 products →", "All 71 products →"],
  ["See all 83 products", "See all 71 products"],
  ["Explore 83 trade products", "Explore 71 trade products"],
  ["one for each of the 83 products in our catalogue", "one for each of the 71 products in our catalogue"],
  ["All 83 buyer's guides →", "All 71 buyer's guides →"],
  ["<span>All ingredients</span><em>116</em>", "<span>All ingredients</span><em>104</em>"],
  [", dehydrated vegetables, dried herbs and flowers, and seeds and grains — 83 products in all", ", dehydrated vegetables, and seeds and grains — 71 products in all"],
  [", dehydrated vegetables, dried herbs and flowers, seeds and grains", ", dehydrated vegetables, seeds and grains"],
  [", spices and masala, herbs and tea flowers, seeds", ", spices and masala, seeds"],
  ["Bulk dry fruits, makhana, spices &amp; herbs", "Bulk dry fruits, makhana &amp; spices"],
  ["Bulk Dry Fruits, Spices, Makhana &amp; Herbs: 83 Products", "Bulk Dry Fruits, Spices &amp; Makhana: 71 Products"],
  ["Dry Fruits, Makhana, Spices &amp; Herbs Supplier", "Dry Fruits, Makhana &amp; Spices Supplier"],
  ["Spices, dry fruits, makhana, psyllium and herbs, quoted", "Spices, dry fruits, makhana and psyllium, quoted"],
  ["Herbs, seeds, sweeteners and dehydrated ingredients", "Seeds, sweeteners and dehydrated ingredients"],
  ["Dry fruits, makhana, spices, herbs and seeds for", "Dry fruits, makhana, spices and seeds for"],
  ["Dry fruits, spices, herbs and seeds for", "Dry fruits, spices and seeds for"],
  ["makhana, psyllium husk, dried herbs and private-label", "makhana, psyllium husk and private-label"],
  // Herbal tea blends
  ["dry fruits, makhana, spices, herbal tea, stuffed dates and gummies", "dry fruits, makhana, spices, stuffed dates and gummies"],
  ["Masala blends, flavoured makhana, roasted chana and herbal tea blends can be", "Masala blends, flavoured makhana and roasted chana can be"],
  ["Dry fruits, makhana, sattu, spices, herbal tea and gummies packed", "Dry fruits, makhana, sattu, spices and gummies packed"],
  ["masala blends, flavoured makhana, roasted chana and herbal tea blends, can be", "masala blends, flavoured makhana and roasted chana, can be"],
  ["Discover stuffed dates, herbal ingredients and familiar pantry staples.", "Discover stuffed dates and familiar pantry staples."],
];

const VOID = new Set(["area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"]);
const TAG_RE = /<(\/?)([a-zA-Z][a-zA-Z0-9-]*)((?:[^>"']|"[^"]*"|'[^']*')*)>/g;

function attr(attrs: string, name: string): string | null {
  const m = new RegExp(`\\s${name}\\s*=\\s*(?:"([^"]*)"|'([^']*)'|([^\\s>]+))`, "i").exec(attrs);
  return m ? (m[1] ?? m[2] ?? m[3] ?? "").replace(/&amp;/g, "&") : null;
}

function hideByAttrs(tag: string, attrs: string, html: string, end: number): boolean {
  if (tag === "div" && /(?:^|\s)ab-slide(?:\s|$)/.test(attr(attrs, "class") ?? "") &&
      HIDDEN_SLIDES.has(attr(attrs, "data-title") ?? "")) return true;
  if (attr(attrs, "data-cat") === "herbs-flowers") return true;
  if (attr(attrs, "data-fcat") === "herbs-flowers") return true;
  const id = attr(attrs, "id");
  if (id === "herbs-flowers" || id === "b-herbs-flowers") return true;
  if (tag === "option" && attr(attrs, "value") === "herbs-flowers") return true;
  if (tag === "details" && html.startsWith("<summary>Dried Herbs", end)) return true;
  return false;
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

/** Remove every element that shows the herbs range. */
export function stripHerbs(html: string): string {
  const starts = new Map<number, string>(); // start offset -> tag name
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
    if (hideByAttrs(tag, attrs, html, TAG_RE.lastIndex)) starts.set(start, tag);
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
    if (tag === "script" || tag === "style") { // skip raw text content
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
    if (s < pos) { pos = Math.max(pos, e); continue; } // nested in a removed element
    out += html.slice(pos, s);
    pos = e;
  }
  return out + html.slice(pos);
}

/** After slides are removed, keep slide labels, dots and the counter in step. */
export function renumberRotators(html: string): string {
  const re = /<section class="ab-rotator"/g;
  let out = "";
  let pos = 0;
  let m: RegExpExecArray | null;
  while ((m = re.exec(html))) {
    const end = findElementEnd(html, m.index, "section");
    let block = html.slice(m.index, end);
    const total = (block.match(/class="ab-slide"/g) ?? []).length;
    let i = 0;
    block = block.replace(/aria-roledescription="slide" aria-label="\d+ of \d+"/g,
      () => `aria-roledescription="slide" aria-label="${++i} of ${total}"`);
    let d = 0;
    block = block.replace(/<button class="ab-dot"[^>]*>.*?<\/button>/g,
      (dot) => (++d > total ? "" : dot));
    const pad = (n: number) => String(n).padStart(2, "0");
    block = block.replace(/(<span class="ab-count"[^>]*>)\d+ \/ \d+/,
      (_s, open) => `${open}01 / ${pad(total)}`);
    out += html.slice(pos, m.index) + block;
    pos = end;
    re.lastIndex = end;
  }
  return out + html.slice(pos);
}

export function filterHtml(html: string): string {
  let out = renumberRotators(stripHerbs(html));
  for (const [from, to] of TEXT_REPLACEMENTS) out = out.split(from).join(to);
  // Home page category grid has 3 cards instead of 4 once herbs are removed.
  const css = "@media (min-width:1021px){.sl-cat-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}";
  return out.replace("</head>", `<style>${css}</style></head>`);
}

const HIDDEN_SEARCH_URL = new RegExp(
  `^(?:/products(?:/herbs-flowers.*|#herbs-flowers|#item-${HERB_ITEMS})|/blog/item-${HERB_ITEMS}-.*|/rituals.*|/markets/usa/herbal-tea-ingredients.*)$`,
);

export function filterSearch(json: string): string {
  const data = JSON.parse(json) as Array<{ u?: string; c?: string }>;
  return JSON.stringify(
    data.filter((e) => e.c !== "Dried Herbs & Flowers" && !HIDDEN_SEARCH_URL.test(e.u ?? "")),
  );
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
