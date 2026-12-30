# Advikasha weekly product blogs

Goal: 10 useful articles for one product family each week, published on https://advikasha.com/blog, so that shoppers and trade buyers find Advikasha in search. Approved by Ashutosh on 25 December 2026: one family a week, 10 articles each, published live without asking again, until the queue is finished.

## Set up
1. Site: clone branch `live-site` of ashutoshsinha0071-lgtm/advikasha-global-foods-llp to /home/claude/advikasha-global-foods-llp (add_repo with push access first).
2. Tools: clone branch `blog-tools` of the same repo to /home/claude/advikasha-blog-tools.
3. Python needs Pillow and Playwright, with /usr/bin/google-chrome. Install what is missing.

## Each week
1. `queue.json`: take the family with status `next`. If its articles are already on the live site, only fix the queue.
2. Read what exists, so nothing repeats: `/blog/item-*.html` for that family's items, `/guides/`, `/markets/`, `/gcc/`, `families/*.py`, and draft/guide-* branches. An article must answer a search question that no page answers yet.
3. Choose 10 search questions. Mix about 6 for shoppers (compare, how to use, recipes, storage, quality checks, nutrition, origin story, festival use) and 4 for trade buyers (wholesale guide, import guide, starting a brand or private label, product ideas or specification). Use the season: 2027 dates are in the trends article.
4. Research with web search. Prefer APEDA, PIB, Spices Board, FSSAI, NIFTEM, ICAR, NIN, USDA, Codex and university sources. Link every source used. If sources disagree, say so in the article. Leave out what you cannot support.
5. Write `families/<id>.py`. Copy the structure of `families/makhana.py`:
   - `META`: id, date (today), heading, sub, jump, anchor `b-<id>-guides`, product_page, cat (url, text), slide2 (title, text), optional extra_links.
   - Each article: slug, title (max 66 characters), h1, desc (110-160), lead, tag, photos (3), short (words on the cover, max 28 characters), banners (3), body, faq (3 or more), side (tag, heading, text), q, related (3), sources, info. The last loop adds q to side.
   - body: 350-600 words of HTML with `{INFO}` once where the infographic goes, usually one table with `T()`, lists with `U()`, and links to product pages and sister articles.
   - photos: a number is a catalogue item photo. "@name" is a file in crops/, made with `crop.py` from img/banners. Look at a banner before you crop it. Use a photo only for the product it shows.
   - banners: (folder in img/banners, number). Item folders have 02 and 03. General folders have 01, 02 and 03.
   - info kinds: rows (4-7), grid (4 or 6), steps (6-7, with photo), checklist (8-12), timeline (3-4, with photo), table (head and rows), blends. Alternate dark True and False. Always give alt.
   - related: a slug, "item:<number>" or "guide:<slug>".
6. Humanizer pass: load humanizer:humanizer and apply it to the text.
7. Run `graphics.py <id>`, `build.py <id>`, `check.py <id>` (must end PROBLEMS 0; judge each word warning), `shots.py <id>`. Look at out/sheet-info.jpg, out/sheet-cover.jpg and the page screenshots. Fix cut text, wrong photos and empty areas.
8. Check facts once more: every number against its source, every calculation by running it.
9. Publish: in the site clone, `git fetch origin live-site`, confirm nothing changed since cloning (if it did, pull and build again). Commit as "Advikasha" <ashutosh@advikasha.com>, then `git -c push.negotiate=true push origin HEAD:live-site`. Netlify deploys in about a minute. Push once only.
10. Confirm that /blog and two of the new articles load on the live site.
11. In queue.json set this family to `live` with the date, and the next one to `next`. Commit and push the tools to `blog-tools`.

## Rules
- No prices in any currency. No MOQ except "5 kg per item for domestic trade, in bags of 5, 10, 20 or 25 kg".
- No medical, disease, weight-loss or "superfood" claims. Give nutrition figures with their source.
- No herbs, herbal tea or tea content. Ashutosh removed it from the site.
- No competitor or brand names. No certificates or capabilities unless /quality or /about already states them.
- Plain English for Indian and export readers, short sentences, no em or en dashes in running text, no hype.
- Give allergy, choking and food-safety warnings where they apply (nuts, sesame, small hard foods for children).
- Almonds are hidden from visitors in the USA. Do not pitch almonds to US importers.
- Coffee and gummies: use only what the site already says about the range. Do not invent flavours, doses or specifications.
- Do not change the design, the header, other pages or other families' articles.
- Never paste text or pictures from other websites.
- If a check fails and cannot be fixed, or facts are too thin for 10 good articles, publish the good ones, say so, and leave the family as `next`.

## Notes from earlier runs
- 30 Dec 2026, dry fruits: 59 web calls used. Each page an agent opens counts as one call, so plan about 15 searches and 40 pages.
- USDA PDF tables come out scrambled. The same data (Standard Reference 28) is in the npm package `fda-nutrient-database`, file data/ABBREV.txt.
- The shell cannot reach advikasha.com, and opening the pages with a web-fetch agent needed a permission that nobody was there to give. The Netlify connector still shows whether the production deploy of the commit is `ready`. Tell Ashutosh if the pages themselves were not opened.
- build.py renames a hidden comment marker in products/makhana.html. Undo it with `git checkout products/makhana.html` before the commit.
- Crops named df-*.jpg are dry fruit photos cut from the site's own banners.
- Do not link to /blog/item-1-almonds inside a paragraph. The page is hidden in the USA and the link is cut out there.
