# Aryan Maan portfolio: guide for editing with AI

Read this before changing anything. It is written so any AI assistant (Claude, ChatGPT, Cursor, etc.) can pick up the site without the original chat.

## 1. What and where

| Thing | Value |
|---|---|
| Live site | https://aryanmaan.vercel.app |
| Code | GitHub repo `aryan603/aryanmaan`, branch `main` |
| Hosting | Vercel (free). Every commit to `main` auto-deploys in about 30 seconds. No build step |
| Stack | Plain static HTML + one CSS file + one small JS file. No framework, no npm build |
| Owner | Aryan Maan, final-year B.Tech (Electrical), NSUT Delhi, batch of 2027. Targeting APM / product intern / product analyst roles |
| Contact shown on site | aryan.maan.ug23@nsut.ac.in · +91 99907 35388 · linkedin.com/in/aryan-maan-a79bbb26a · leetcode.com/u/aryanmaan023 |

### How to publish a change
- **With git:** clone the repo, edit, commit, push to `main`. Vercel deploys automatically.
- **Without git (the way it has been done so far):**
  1. Open `https://github.com/aryan603/aryanmaan/upload/main/<folder>`. Use no folder for root files, or e.g. `assets/img`, `work` or `resume`.
  2. Drag in the changed files. Same file names overwrite the old ones.
  3. Click **Commit changes**.
  4. Upload one folder at a time.
- To check, open the live URL with a hard refresh (Ctrl+Shift+R).

## 2. Files

```
index.html                 the whole home page (all sections)
work/digihaat.html         case study pages (same template)
work/zomato-gold.html
work/spraykart.html
work/banas-dairy.html
assets/style.css           all styles + design tokens (one file, shared by every page)
assets/main.js             splash, rotating hero word, googly eyes, scroll reveal, TOC highlight, year
assets/fonts/              Mona Sans + Plus Jakarta Sans (self-hosted .woff2)
assets/img/                photos: aryan.jpg (portrait), aryan-avatar.jpg (topbar), dribble/celebration/court.jpg (basketball), moksha.jpg, nss.jpg
assets/thumbs/             case-study card images (generated, see section 6)
resume/Aryan_Maan_Resume.pdf   the PDF behind every "Download resume" button
_dev/resume/Aryan_Maan_Resume.tex   LaTeX source of the resume (not deployed)
_dev/thumbs/build.py       script that regenerates the thumbnails (not deployed)
.vercelignore              keeps _dev/ and this file off the live site
```

## 3. Home page sections (index.html, top to bottom)

| id | What it is | How to edit |
|---|---|---|
| `splash` | Name animation on first visit (once per session) | Text in `.splash .nm` |
| `topbar` | Fixed top-left ID card (avatar + "Aryan Maan — Aspiring Product Manager") | `.idcard` |
| `top` | Sky hero: headline "Fixing the moment users ___", three stickers, note bottom-left, DigiHaat feature card bottom-right | Rotating words are in `assets/main.js` (array with 'drop off','give up','churn','bounce') |
| `about` | Portrait polaroid, "I turn user pain into product fixes", bio, two buttons, 4 sticky-note stats | Stats are `.note-card` divs |
| `experience` | Coloured rows: Spraykart, Moksha, NSUT Sports | Copy a `<a class="row r-pink">` block. Colours: `r-pink r-blue r-purple r-green r-yellow`. **Banas Dairy is a project, not experience.** Keep it out of this section |
| `work` | "Problems I've taken apart": 4 window cards (`.win`) in 2 groups (Product teardowns, Product discovery on real data) | Each card links to `work/<name>.html` and shows `assets/thumbs/<name>.jpg` |
| `how` | "How I build a product fix": 5 numbered process rows with tags | Edit the `.row` text and `.tag` spans |
| `wins` | 3 achievement cards (`.ach`): Bain BrAINWARS, SIH 2025, NPTEL | |
| `beyond` | "I also run the show": 3 photo polaroids (Moksha, Sports captain, NSS) + 2 large basketball photos (`.media`) | Photo cards use `<div class="art photo"><img ...>`, 4:3 images |
| `faq` | "Quick answers for recruiters": `<details>` accordion | One `<details><summary>Q</summary><p>A</p></details>` per question |
| `contact` | Footer meadow: social icons (LinkedIn, phone, email, LeetCode), headline "Let's fix the next drop-off", buttons Email / phone / Download resume, bottom nav | |

The dock (5 coloured app icons at the bottom) links to `#about`, `#experience`, `#work`, `#wins` and `#contact`.

### Case study pages (`work/*.html`)
- **Shared parts:** each page has the same topbar and dock, then a `.cs-top` sky header. The header holds a sticker, an h1, a lead line and `.cs-facts`, which is 4 fact boxes.
- **Body:** a `.cs-body` article with a left table of contents (`.toc`) and sections. A section can contain `h3`, `.kpis`, `.persona`, `.quote` or `table` blocks.
- **Footer:** a "next case study" row, then `.cs-foot`.
- **New case study:** copy an existing page, then add a `.win` card in `#work` and a thumbnail.

## 4. Design system (keep it)

The look is deliberately modelled on manitagarwal.com. Keep these rules:

- **Fonts:**
  - Headlines use `.display`: Mona Sans, weight 850, UPPERCASE, letter-spacing -0.045em, line-height .86.
  - Body text is Plus Jakarta Sans.
- **Colours:** tokens are in `:root` at the top of `style.css`.

  | Token | Value |
  |---|---|
  | Page background | `--bg #f5f3ea`, cream with a faint grid |
  | Text | `--ink #252525`, `--ink-2 #525252` |
  | Lime highlight | `--lime #e0fd72` |
  | Footer yellow | `--footer #f3ea9a` |
  | Pastel rows | `--row-pink`, `--row-blue`, `--row-purple`, `--row-green`, `--row-yellow` |

- **Hero:** blue sky gradient with static clouds and a green hill.
- **Signature pieces:**
  - Stickers (small rotated white labels with a coloured dot)
  - Polaroid photos and window cards with traffic-light dots
  - The googly eyes in the hero
  - The rotating word in the hero headline
  - The "Drop-off" marker on thumbnails
- **Already-applied polish rules** (from an "unslop" design pass, Nov 2026). Do not undo these:
  - Small labels are sentence case, not uppercase with wide tracking. Only big `.display` headlines are uppercase.
  - No scattered doodles, random dots or extra googly eyes. Only the hero has eyes.
  - No looping motion: clouds don't drift and stickers don't bob. Motion is limited to hover, the one-time reveal, the rotating word and the eyes.
  - The FAQ is a single straight column of white cards, and the open card turns lime.
  - Each thumbnail has its own accent colour, set in `ACC` in `_dev/thumbs/build.py`: Zomato Gold uses Zomato red `#e23744`, DigiHaat green `#0e9f6e`, Spraykart violet `#5b45e0`, Banas Dairy blue `#2563eb`. Red is only for the Zomato project; give any new project its own non-red colour.
- **Mobile:** breakpoints are at 700px and 900px, at the bottom of `style.css`. Doodles and floats are hidden on mobile. Always check the layout at 390px width.

## 5. Content facts (source of truth, do not invent numbers)

| Project | Facts |
|---|---|
| Spraykart (Business Analyst Intern, May–Jul 2026, D2C fragrance) | 676 orders, 2,261 cart sessions, 34 SKUs, 12-tab Excel model. 73% cart abandonment (75.9% mobile vs 62.7% desktop). 30% cited shipping time. Live FAQ-vs-policy mismatch. COD 65% of orders, 10.1% RTO vs 0% prepaid. Benchmarked Scentira, Bella Vita Organic |
| DigiHaat / ONDC (product case study, **received an offer**) | 10-user live audit in Dwarka, 1,500+ reviews. 9/10 abandoned when ₹51.75 became ₹147.28 at payment. 8/10 refused without COD. 8/10 hit a 7-day grocery date. 10/10 missed the Food tab (10th in nav). 4 flaws. RICE: Delivery PIN + 20-min auto-refund 14.2, Food + 3-speed grocery home 9.0, 1-tap human support 6.3, Upfront bill + Pass + verified COD 3.6. Clickable before/after prototype. 90-day targets: completion ~70% → 92%+, refunds 5–7 days → <20 min, support 48 hrs → ~2 min. Deck: https://drive.google.com/file/d/13yrIeOnQvIdLyv5JlwpskAeIkYl41IU4 |
| Zomato Gold (team project) | 71-user survey, 10 interviews, 3 personas, 10-step journey map with emotion curve, 3 break-points (choice overload, wait equals free, day 90). D90 retention 18% → 38% target. ₹399 Gold Unlimited (RICE 12.0), Priority Lane 5.4, VIP Support 4.5, AI Picks 2.0. Apps per member 1.0 → 2.3. Deck: https://drive.google.com/file/d/1QNgYRCQwbiGWBx0_F4gzTawbKXq-08ZY |
| Banas Dairy (**project** in the Cambridge Judge Business School research apprenticeship, Jan–Apr 2026) | 56 stores, ₹28.17 Cr, 8,018 SKUs, 1.06M+ transactions from 11 files (Python/Pandas), Excel dashboard. 30x revenue gap top-10 vs bottom-10. Top 10 = 49% of revenue. FMCG 7.1% vs Staples 40.5%. 3-pillar plan, 3.5–4x ROI on ₹45–55L |

**Leadership:**
- Logistics Team Head, Moksha (NSUT fest, 3,000+ attendees)
- University Sports Captain, NSUT (50+ participants). Basketball champions, inter-branch and inter-year, 2024 and 2026.
- NSS Operational Executive (volunteers, transport, school career counselling, polling-booth duty, 10+ hrs/day)

**Wins:**
- Bain BrAINWARS 2026 Round 2 (among 1,700+ teams)
- Smart India Hackathon 2025 national shortlist (SafeTrail, among 4,000 teams from 86,000+ registrants)
- Udhgosh 2023 (IIT Kanpur) quarterfinal
- NPTEL Innovation, Business & Entrepreneurship: top 2% (78/100)
- NPTEL Design Thinking: 87/100
- DBMS: A+

**Education:**
- NSUT B.Tech Electrical, 2023–27, CGPA 6.67
- Class XII 82.6% (2022) and Class X 81.6% (2020), both at Kendriya Vidyalaya Andrews Ganj

**Never add other people's work as Aryan's.** For example, "Rapido After Dark" is Manit Agarwal's case study. A Rapido case study can only be added if Aryan does his own.

## 6. Recurring tasks

**Change text:** edit `index.html` or the case-study page directly, then upload.

**Add or replace a photo:**
1. Resize to about 960×720 (4:3) for polaroids or 16:10 for `.media`, as a JPG under ~250 KB.
2. Put it in `assets/img/`.
3. Point the `<img src>` at it and write a real `alt` text.

**Update the resume:**
1. Edit `_dev/resume/Aryan_Maan_Resume.tex`.
2. Compile with `pdflatex Aryan_Maan_Resume.tex` (it needs a TeX distribution with the `charter`, `titlesec`, `enumitem` and `tabularx` packages; Overleaf works).
3. It must stay **one page**, single column, with no tables or images, so ATS software can read it. Body text stays at 10pt.
4. Copy the PDF to `resume/Aryan_Maan_Resume.pdf` and upload.
5. Re-upload the same PDF on Naukri, Apna and LinkedIn by hand.

**Regenerate the case-study thumbnails** (after numbers change or for a new project):
```
pip install playwright pillow && playwright install chromium
python3 _dev/thumbs/build.py      # writes assets/thumbs/*.jpg
```
- Each thumbnail is HTML defined in `build.py` (the `T[...]` entries): one chart of real numbers, a neutral ink colour, the project's accent colour (from `ACC`) and a "Drop-off" pin.
- Size: 1280×800.

**Add a case study:**
1. Copy `work/spraykart.html` to `work/<new>.html` and edit it.
2. Add a `T['<new>']` entry to `build.py` and run it.
3. Add a `.win` card in `#work`.
4. Update the "next case study" links so they still form a loop.

## 7. Prompt to paste into a new AI chat

> I have a static portfolio site at https://aryanmaan.vercel.app (GitHub repo aryan603/aryanmaan, auto-deployed by Vercel from main). Read CLAUDE.md in the repo first and follow its design rules and content facts. Here is what I want to change: ...
> Give me the full updated files (not snippets) and tell me which folder each one goes in, so I can upload them at github.com/aryan603/aryanmaan/upload/main/<folder>.
