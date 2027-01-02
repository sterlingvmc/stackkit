#!/usr/bin/env python3
"""StackKit static site generator. Usage: SITE_URL=https://yourdomain python3 build.py
Reads data/tools.json, writes the site to ./site (clean URLs: /tools/<slug>/index.html)."""
import json, os, shutil, html, datetime
from collections import defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
# Used in canonical URLs, sitemap, robots, llms.txt and the GitHub Pages CNAME file.
SITE_URL = os.environ.get("SITE_URL", "https://stackkit.ink").rstrip("/")
BRAND = "StackKit"
TAGLINE = "The toolkit for writers growing a newsletter on Substack"
CONTACT_EMAIL = os.environ.get("CONTACT_EMAIL", "hello@stackkit.ink")
# TODO: replace with real Stripe Payment Links.
STRIPE = {
  "featured_category": "TODO_STRIPE_LINK_FEATURED_CATEGORY",
  "featured_home": "TODO_STRIPE_LINK_FEATURED_HOMEPAGE",
  "newsletter_slot": "TODO_STRIPE_LINK_NEWSLETTER_SLOT",
  "fast_track": "TODO_STRIPE_LINK_FAST_TRACK",
}
GUIDE_SLUG = "best-tools-to-grow-your-substack-2026"
GUIDE_TOOLS = {"google-analytics","canva","grammarly","hemingway-editor","notion","unsplash","sparkloop","supascribe","buffer","writestack","narrareach","stacksweller","subshack","typefully","taplio","hypefury","repurpose-io","byline-os","bitly","plausible","descript","elevenlabs","riverside","opusclip","adobe-podcast","hecto","swapstack","paved","gumroad","ko-fi"}  # keep in sync with guide() sections

# Head-to-head comparison pages (/compare/<slug>/). Every claim must be checked on the cited sources.
COMPARISONS = [
  dict(slug="datawrapper-vs-flourish-substack", a="datawrapper", b="flourish", checked="2026-10-21",
    title="Datawrapper vs Flourish for Substack: which chart tool actually embeds?",
    h1="Datawrapper vs Flourish for Substack charts",
    desc="Datawrapper vs Flourish for Substack writers: which one embeds natively in Substack posts, what the free plans include, paid pricing, and which to pick for data-driven newsletters.",
    short="Pick Datawrapper if you want interactive charts inside your Substack posts: it's the only one of the two that Substack embeds natively, and its free plan is unlimited. Pick Flourish only if you need animated or scrollytelling visuals and are happy to link out to them from a static image.",
    rows=[
      ("Embeds in Substack posts", "Yes, officially supported. Paste the chart's share link (\"Visualization only\" URL) into your draft and it loads automatically.", "Not in Substack's list of supported embeds. Writers report that pasting the link or embed code doesn't work."),
      ("Interactive for readers", "On the web and in the Substack app. Static in the email version (clicking opens the chart in a browser).", "Only if readers click through to the Flourish-hosted version."),
      ("Free plan", "Create, publish and embed charts, maps and tables without limits; PNG download. Charts carry a \"Created with Datawrapper\" credit.", "Public publishing and embedding with attribution; unpublished projects stay private."),
      ("Image export", "PNG on the free plan; PDF and SVG on Pro.", "Image and SVG export are listed under the paid Presenter plan."),
      ("Paid plans", "Pro $21/user/mo excl. VAT (removes the credit); Business $39/user/mo excl. VAT.", "Presenter via a Canva Business or Enterprise plan; Publisher and Enterprise on request."),
      ("Best at", "Clean, accurate line, bar and table charts and maps that read at a glance.", "Animated, interactive and scrollytelling visuals."),
    ],
    body=[
      ("Why embedding matters on Substack", "Substack doesn't allow custom HTML or scripts in the post editor. It supports a short list of embeds instead, and Datawrapper is on it. That single fact decides most of this comparison: a Datawrapper chart sits inside your post and readers on the web or in the app can hover, zoom and scroll it. A Flourish visual has to live somewhere else, with a picture of it in your post."),
      ("Remember the email version", "Most of your readers meet a post in their inbox, where no chart is interactive. Datawrapper embeds show up as a static image in email, and clicking opens the live chart. Whatever tool you use, design the chart so its main point is readable without hovering: a clear title that states the takeaway, labeled lines and few colors."),
      ("When Flourish is still worth it", "If your story depends on motion, such as a bar chart race, an animated map or a step-by-step scrollytelling piece, Flourish does things Datawrapper doesn't try to do. Publish it on Flourish, put a screenshot in your Substack post, and link the image to the interactive version. On the free plan, Flourish lists image export under its paid Presenter plan, so expect to take that screenshot yourself."),
      ("Our pick", "For almost every Substack writer, Datawrapper. It's free without limits, it's the native option, and its defaults produce honest, readable charts. Consider paying for Pro only if the small credit line under each chart bothers you."),
    ],
    sources=[
      ("Substack Help: How do I embed Datawrapper charts in a Substack post?", "https://support.substack.com/hc/en-us/articles/15722290158100-How-do-I-embed-Datawrapper-charts-in-a-Substack-post"),
      ("Substack Help: How do I embed media in my post? (supported embeds)", "https://support.substack.com/hc/en-us/articles/360037832971-How-do-I-embed-media-in-my-post-e-g-images-video-GIFs"),
      ("Datawrapper Academy: How to embed visualizations in Substack", "https://www.datawrapper.de/academy/how-to-embed-visualizations-in-substack"),
      ("Datawrapper pricing", "https://www.datawrapper.de/pricing"),
      ("Flourish pricing", "https://flourish.studio/pricing/"),
      ("r/Substack: Embed a Flourish visual? (writer reports)", "https://www.reddit.com/r/Substack/comments/1qkyzsn/embed_a_flourish_visualgraphic/"),
    ]),
  dict(slug="substack-insights-vs-notestack", a="substack-insights", b="notestack", checked="2026-11-28",
    title="Substack Insights vs NoteStack: which Substack Notes analytics extension to use",
    h1="Substack Insights vs NoteStack for Substack analytics",
    desc="Substack Insights vs NoteStack compared for Substack writers: Notes and post analytics, pricing (both now have free analytics; paid tiers from $19.99/mo vs $8/mo), scheduling, AI features and what each does with your data.",
    short="Both now have free analytics. We no longer recommend new installs of Substack Insights: its website has been down since Nov 24, 2026 and its domain registration has shown as expired since Nov 28 (still expired Jan 2, 2027, when the domain no longer resolved and was in a redemption period), although the extension remains in the Chrome Web Store. Pick NoteStack if Notes are your main growth channel: its free tier ranks every Note by the subscribers it brought, and Starter ($8/mo) adds the free/paid split and a scheduler.",
    rows=[
      ("What it is", "Chrome extension side panel: post and Notes analytics plus CSV export.", "Chrome extension side panel: Notes analytics, scheduler, competitor research (Spy Mode), media kit and AI tools."),
      ("Price", "Free for publications under 1,000 subscribers. Above that, its Chrome Web Store listing says Pro $19.99/month; its website said $9.99 one-time on Oct 31, has not loaded since Nov 24, and on Nov 28 showed a registrar page saying the domain registration has expired.", "Free tier with every install (Notes analytics and 11 free tools, no trial needed). Starter $8/mo or $60/yr (7-day free trial); Pro $12/mo or $99/yr."),
      ("Notes analytics", "Top Notes by weighted engagement, best day and time to post Notes (listed under the paid tier on its pricing card).", "Free: every Note ranked by the subscribers it brought, best-time heatmap, Note-type breakdown and trends. Starter adds Subscriber Sources (free vs paid subscribers per Note and post)."),
      ("Post analytics", "Top posts, top converting posts (free and paid signups), best publishing time and optimal post length.", "Focused on Notes."),
      ("Scheduling", "None (read-only).", "Yes (Starter and Pro). Its FAQ says queued Notes are handed to Substack's own scheduler, so they post with Chrome closed; Starter allows 7 new scheduled Notes a month, Pro is unlimited."),
      ("AI", "Exports a CSV with suggested prompts to paste into ChatGPT, Claude or Gemini yourself.", "Pro adds Ghostwriter (drafts Notes in your voice), AI generation and Post Coach."),
      ("Your data", "Processed in your browser using your existing session; it says it never sees your data.", "Stored in your browser. AI features and license checks call its relay server, and AI requests send your Notes text to Anthropic."),
    ],
    body=[
      ("Start with what Substack already shows you", "Before installing anything, open a recent Note and click View stats: Substack now shows the new free and paid subscribers, followers, clicks and shares each Note produced. Both extensions are most useful once you have enough Notes and posts that patterns are hard to see one at a time."),
      ("Read-only vs a full Notes suite", "Substack Insights only reads. It ranks your posts and Notes, tells you when you tend to get the most engagement, and hands you a CSV to analyze. NoteStack does that for Notes and goes further: it schedules and publishes Notes for you, researches other profiles and offers AI drafting. More features also means more access: anything that publishes on your behalf acts inside your logged-in Substack session."),
      ("About AI-drafted Notes", "Readers follow you for your voice. NoteStack is upfront that its Ghostwriter sends your past Notes to its AI provider to learn your style, and that it never posts AI drafts automatically. If you use it, treat drafts as prompts to rewrite, not posts to publish."),
      ("Our pick", "Since NoteStack made its Notes analytics free (checked Nov 26, 2026), it's the safer first install for Notes: it is actively maintained, ranks Notes by subscribers rather than likes, and costs nothing until you want Subscriber Sources or scheduling. Substack Insights still covers something NoteStack doesn't (post analytics: top converting posts, best publishing time, post length) for free under 1,000 subscribers, but its website has been unreachable since Nov 24 (on Nov 28 its domain showed a registrar notice that the registration has expired), so check it still works before you rely on it, and confirm its price above 1,000. Substack's own Notes scheduler is free if scheduling is all you need."),
    ],
    sources=[
      ("Substack Insights on the Chrome Web Store (features and pricing; its website substackinsights.com has not loaded since Nov 24, 2026)", "https://chromewebstore.google.com/detail/substack-insights-unoffic/bmeapnigmgnaccpcfgpmifahhddhhihc"),
      ("NoteStack: features and FAQ", "https://notestack.stacktreelabs.com/"),
      ("NoteStack pricing", "https://notestack.stacktreelabs.com/pricing/"),
      ("NoteStack privacy policy (what is sent to its relay and Anthropic)", "https://notestack.stacktreelabs.com/privacy/"),
    ]),
  dict(slug="buffer-vs-typefully-substack-notes", a="buffer", b="typefully", checked="2026-10-26",
    title="Buffer vs Typefully for Substack Notes: which multi-platform scheduler to use",
    h1="Buffer vs Typefully for scheduling Substack Notes",
    desc="Buffer vs Typefully for Substack writers: both free plans schedule Substack Notes. Compare free-plan limits, paid pricing, other platforms, Note analytics and which to pick if Notes are one channel among several.",
    short="Both free plans schedule Substack Notes, so you can try either at no cost. Pick Buffer if Notes are one channel among many (including Instagram, TikTok or Facebook) or you want to see which Notes brought subscribers. Pick Typefully if you write for X or LinkedIn first and want a writing-focused editor. If you only post Notes, Substack's free built-in scheduler may be all you need.",
    rows=[
      ("Substack Notes", "Yes. Connect your Substack account and Notes become a channel in your queue. You can also add your Substack as a feed to pull in published posts for sharing.", "Yes, on every plan. Connect Substack under Settings → Social Sets. Notes only: no long-form posts and no video in Notes."),
      ("Free plan", "Up to 3 channels, 10 scheduled posts per channel at a time (refill as they publish), 30 days of insights.", "10 posts a month, 1 social set, 1 user."),
      ("Paid plans", "Essentials $5/channel/mo billed yearly ($6 monthly); Team $10/channel/mo billed yearly ($12 monthly). 14-day trial.", "Creator $99/yr (annual billing only); Business $18 per social set/mo billed yearly."),
      ("Other platforms", "LinkedIn, X, Threads, Bluesky, Mastodon, Instagram, Facebook, TikTok, YouTube, Pinterest and Google Business Profile.", "X, LinkedIn, Threads, Bluesky and Mastodon."),
      ("Note analytics", "Buffer says it shows free and paid subscribers each Note brought in, plus impressions, follows and engagement.", "Paid analytics are listed for X. Its pricing page doesn't list Substack Note analytics."),
      ("Cross-posting", "Send the same text to Substack and other channels, editing each version.", "Enable Substack alongside other platforms in one draft. Multi-post drafts (threads) are combined into a single Note, so review the Substack version."),
      ("Best at", "One calendar for every channel, with per-channel pricing.", "A distraction-free editor for threads and short posts."),
    ],
    body=[
      ("Start with the free plans", "Unlike most Substack-only Notes tools, both of these include Substack Notes on their free plans. Buffer's free plan caps how many posts can be waiting (10 per channel at once), while Typefully's caps how many you publish in a month (10). If you post a Note a day, Buffer's free plan keeps working as long as you keep your queue short; Typefully's free plan runs out after about ten days."),
      ("How the costs add up", "Buffer charges per channel, so Substack plus LinkedIn on Essentials is about $10/mo billed yearly. Typefully's Creator plan is a flat $99 a year (about $8.25/mo) for one social set. Compare the two at the number of channels you actually use: Buffer's cost grows with every channel you add, Typefully's Creator price doesn't."),
      ("Neither replaces replying", "A scheduler helps you show up consistently, but much of the growth on Notes comes from replying to other writers, which you still do in Substack itself. Treat either tool as a way to free up time for that."),
      ("Our pick", "For most Substack writers who also post elsewhere, Buffer: its free plan covers three channels and it reports subscribers per Note. Choose Typefully if X or LinkedIn is your main channel and you already like writing there. For every other option, including Substack-only batch schedulers, see our Substack Notes schedulers comparison."),
    ],
    sources=[
      ("Buffer: Substack Notes scheduler (features and FAQ)", "https://buffer.com/substack"),
      ("Buffer pricing", "https://buffer.com/pricing"),
      ("Typefully changelog: Publish and Schedule Substack Notes", "https://typefully.com/changelog/substack-notes"),
      ("Typefully Help Center: Publish and Cross-Post to Substack Notes", "https://support.typefully.com/en/articles/16124373-publish-and-cross-post-to-substack-notes"),
      ("Typefully pricing", "https://typefully.com/pricing"),
    ]),
  dict(slug="claude-vs-sudowrite-substack-fiction", a="claude", b="sudowrite", checked="2026-12-18",
    title="Claude vs Sudowrite for Substack fiction writers: general AI assistant or fiction tool?",
    h1="Claude vs Sudowrite for writing serialized fiction on Substack",
    desc="Claude vs Sudowrite for Substack writers who publish fiction: compare free options, monthly pricing, fiction-specific features and which one fits serialized stories versus essays.",
    short="Pick Sudowrite if your Substack is serialized fiction and you want a tool built around story work: its plans include style matching and continuity across a series, with a free trial and no card. Pick Claude if you write essays alongside fiction or mainly want feedback on long drafts: it has a free plan and Pro is $20/mo ($17/mo billed annually). Either way, keep the published prose your own.",
    rows=[
      ("What it is", "A general-purpose AI assistant for chat, drafting, critique and research.", "An AI writing tool built specifically for creative writing and fiction."),
      ("Free option", "Free plan for everyone.", "Free trial, no credit card required. No ongoing free plan."),
      ("Paid plans", "Pro $20/mo billed monthly, or $17/mo with annual billing ($200 up front). Max from $100/mo.", "Hobby & Student $10/mo (300k credits), Professional $22/mo (1.5M credits), Max $75/mo (up from $44/mo in Nov 2026), credit-based. Yearly billing is advertised as up to 50% off."),
      ("Fiction features", "No fiction-specific features listed on its pricing page; you guide it with your own prompts.", "Write, Rewrite, Describe and Expand tools, style matching, continuity across a series, and Sudowrite's own fiction models (Muse and Ballad)."),
      ("Feedback on drafts", "Strong at critiquing long drafts and structure.", "Professional and Max list developmental edits, line edits and beta reads."),
      ("Best for", "Essayists, mixed newsletters, and writers who want one assistant for everything.", "Writers publishing chapters or serialized stories who want a dedicated fiction workspace."),
    ],
    body=[
      ("Start with what you publish", "If most of your Substack is essays, analysis or how-to posts, Sudowrite's fiction tools won't help much and Claude's free plan is the better place to start. If you publish a chapter a week, Sudowrite's series continuity and style matching are built for exactly that job."),
      ("How the costs compare", "Sudowrite's entry plan is $10/mo, half of Claude Pro's monthly price, but it's credit-based, so heavy use can push you to a higher tier. Claude's free plan costs nothing to try for feedback; Sudowrite lets you trial without a card."),
      ("Keep your voice", "Readers subscribe for your writing. Use either tool for brainstorming, critique and getting unstuck, and edit anything it suggests until it sounds like you before it goes out to subscribers."),
      ("Our pick", "Serialized fiction on Substack: Sudowrite. Everything else, or a mix of fiction and essays: Claude. For more options, see the AI Writing & Research category."),
    ],
    sources=[
      ("Claude pricing", "https://claude.com/pricing"),
      ("Sudowrite pricing", "https://sudowrite.com/pricing"),
    ]),
  dict(slug="grammarly-vs-prowritingaid-substack", a="grammarly", b="prowritingaid", checked="2026-10-28",
    title="Grammarly vs ProWritingAid for Substack writers: which editor fits your newsletter?",
    h1="Grammarly vs ProWritingAid for Substack writers",
    desc="Grammarly vs ProWritingAid for Substack writers: free-plan limits, Pro and Premium pricing ($12/mo vs from $10/mo billed yearly), browser extensions for the Substack editor, style reports and which to pick for essays or fiction.",
    short="Pick Grammarly if you want quick, everywhere proofreading: its free browser extension checks spelling and grammar as you type on the web, and Pro (from $12/mo) adds full-sentence rewrites and tone adjustments. Pick ProWritingAid if you write long essays or serialized fiction and want deep style reports: Premium is $10/mo billed yearly ($120) or $30 monthly. Both browser extensions work on web pages, so either can check drafts in the Substack editor.",
    rows=[
      ("Best at", "Fast proofreading and tone as you type, across email, social and web apps.", "Deep line-editing reports (25+ on paid plans) for long-form and fiction."),
      ("Free plan", "Spelling and grammar, tone detection and 100 AI prompts a month.", "Grammar, spelling and punctuation; each report runs on 500 words at a time, twice a day; 10 Rephrases a day."),
      ("Paid plans", "Pro from $12/mo, with a free trial. Enterprise via sales.", "Premium $10/mo billed yearly ($120) or $30 monthly; Premium Pro $12/mo billed yearly ($144) or $36 monthly; lifetime options."),
      ("What paid adds", "Full-sentence rewrites, tone adjustments, plagiarism and AI-text detection, 2,000 AI prompts a month.", "Unlimited reports and Rephrases on any length, custom style guide, Chapter Critique; Premium Pro adds live workshops and community."),
      ("Works in the Substack editor", "Yes, through its browser extensions, which work across web apps.", "Yes, through its Chrome, Edge and Firefox extensions, which work on any web page."),
      ("Refunds and trials", "Free trial on Pro, with an email reminder 2 days before it ends.", "3-day money-back guarantee on yearly and lifetime plans; no refunds on monthly plans."),
    ],
    body=[
      ("Start free with either", "Most Substack writers only need a second pair of eyes for typos before hitting publish. Both free plans catch spelling and grammar. Grammarly's free extension does it as you type; ProWritingAid's free reports cap you at 500 words at a time, which is fine for a Note but tight for a full post."),
      ("Essays and fiction: reports beat rewrites", "If your posts run long, ProWritingAid's reports on repetition, sentence length, pacing, dialogue tags and readability show patterns across a whole draft. That's more useful for a weekly essay or chapter than one-sentence fixes. Its fiction tools (Chapter Critique, Story Canvas) only matter if you publish stories."),
      ("Keep your voice", "Grammarly Pro's full-sentence rewrites and tone adjustments can make every post sound the same. Readers subscribe for how you write, so accept suggestions one at a time and skip the ones that don't sound like you. The same goes for ProWritingAid's Rephrases."),
      ("How the costs compare", "Paying monthly, Grammarly Pro starts at $12 against ProWritingAid Premium's $30. Paying yearly, ProWritingAid Premium works out to $10 a month ($120). Check Grammarly's checkout for its billing options, since its plans page shows the Pro price without a yearly total."),
      ("Our pick", "For most Substack writers, start with Grammarly's free extension for everyday proofreading. Add ProWritingAid Premium (billed yearly) if you publish long essays or serialized fiction and want a deeper edit before each post. For other options, including the free Hemingway web editor and LanguageTool, see the Editing & Proofreading category."),
    ],
    sources=[
      ("Grammarly plans and pricing", "https://www.grammarly.com/plans"),
      ("Grammarly for your browser", "https://www.grammarly.com/browser"),
      ("ProWritingAid pricing (plans, limits, refund policy)", "https://prowritingaid.com/pricing"),
      ("ProWritingAid integrations (browser extensions)", "https://prowritingaid.com/integrations"),
    ]),
  dict(slug="chatgpt-vs-perplexity-substack-research", a="chatgpt", b="perplexity", checked="2026-10-29",
    title="ChatGPT vs Perplexity for Substack research: which AI helps you write better posts?",
    h1="ChatGPT vs Perplexity for Substack research",
    desc="ChatGPT vs Perplexity for Substack writers: free plans, paid pricing (ChatGPT Go $8/mo and Plus $20/mo vs Perplexity Pro $20/mo or $17/mo billed annually), citations, deep research and which to use for brainstorming versus fact-finding.",
    short="Pick Perplexity when you need facts you can check: every answer comes with citations, and the free plan covers light research. Pick ChatGPT when you want a brainstorming and editing partner for angles, outlines and headlines; its free plan includes unlimited everyday text chats, Go is $8/mo and Plus is $20/mo. Perplexity Pro is $20/mo, or $17/mo billed annually.",
    rows=[
      ("Best at", "Brainstorming angles, outlines, headlines and feedback on drafts.", "Research answers with citations you can click through and verify."),
      ("Free plan", "Unlimited everyday text chats, with limited uploads, image creation and deep research.", "Search with citations in every answer, for limited daily use with basic AI models."),
      ("Paid plans", "Go $8/mo (may include ads); Plus $20/mo; Pro from $100/mo. Individual plans are billed monthly.", "Pro $20/mo or $17/mo billed annually ($200/yr); Max $200/mo or $167/mo billed annually."),
      ("What paid adds", "Plus: advanced reasoning models, expanded deep research, memory, projects, scheduled tasks and custom GPTs.", "Pro: deep research, choice of AI models, more usage and memory, and premium data sources."),
      ("Watch out for", "Answers can sound confident without a source, so check any fact before it goes in a post.", "Citations can still be misread or out of date, so open the source before you quote it."),
    ],
    body=[
      ("Use each for what it's good at", "Most Substack writers get the most out of these as two different tools. Perplexity is for questions with a factual answer: a statistic, a date, what a study actually found. ChatGPT is for the thinking around the post: ten possible angles, a tighter outline, five headline options, or a blunt read on a draft."),
      ("Always check the facts", "Readers trust a newsletter that gets details right. Perplexity puts citations in every answer, which makes checking quick, but open the source and read the line yourself before you quote it. Treat any fact from ChatGPT the same way, and look it up before it goes in a post."),
      ("Keep your voice", "Neither tool should write the post for you. Readers subscribe for how you think and write, and AI-drafted prose tends to sound like everyone else's. Use them for research and structure, then write in your own words."),
      ("How the costs compare", "Both free plans are enough to try the workflow. If you pay for one, ChatGPT Go at $8/mo is the cheapest paid step and Plus is $20/mo. Perplexity Pro is also $20/mo, or $17/mo if you pay for a year up front. ChatGPT's individual plans are billed monthly only."),
      ("Our pick", "Start with both free plans: Perplexity for fact-finding and ChatGPT for brainstorming and edits. If you only pay for one, pick the job you do most. Writers who publish researched, data-heavy posts get more from Perplexity Pro; writers who mostly need help shaping ideas get more from ChatGPT. For long-draft feedback, also see Claude in the AI Writing & Research category."),
    ],
    sources=[
      ("ChatGPT plans and pricing", "https://chatgpt.com/pricing"),
      ("What is ChatGPT Plus? (OpenAI Help Center)", "https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus"),
      ("Introducing ChatGPT Go (OpenAI)", "https://openai.com/index/introducing-chatgpt-go/"),
      ("Perplexity pricing", "https://www.perplexity.ai/hub/pricing"),
      ("Perplexity Pro", "https://www.perplexity.ai/pro"),
      ("Perplexity plan prices (Perplexity Help Center)", "https://www.perplexity.ai/help-center/pt-BR/articles/12167980-como-usar-o-conector-para-slack"),
    ]),
  dict(slug="plotstack-vs-substack-insights", a="plotstack", b="substack-insights", checked="2026-11-28",
    title="PlotStack vs Substack Insights: which free Substack analytics extension to use",
    h1="PlotStack vs Substack Insights for Substack analytics",
    desc="PlotStack vs Substack Insights for Substack writers: two read-only Chrome extensions compared on price (free vs free under 1,000 subscribers, then a paid Pro plan), what they show, Notes stats, exports and how they handle your data.",
    short="Both are read-only Chrome extensions that work from your logged-in Substack session and keep data in your browser. We no longer recommend new installs of Substack Insights because its website has been down since Nov 24, 2026 and its domain registration is still expired as of Jan 2, 2027, and the domain no longer resolves. Pick PlotStack for one detailed dashboard, including growth sources, retention and per-Note signups, at no cost, and don't mind a very new one-person tool that doesn't support custom domains yet.",
    rows=[
      ("Price", "Free. No paid tier or in-app purchases listed.", "Free for publications under 1,000 subscribers. Above that, its Chrome Web Store listing says Pro $19.99/month; its website said $9.99 one-time on Oct 31, has not loaded since Nov 24, and on Nov 28 showed a registrar page saying the domain registration has expired."),
      ("What it shows", "Subscribers, open rate, clicks, growth curve, acquisition and traffic sources with conversion, cohort retention, countries, per-post metrics and per-Note stats, plus written findings that compare you with your own previous 30 days.", "Top posts by likes, comments and restacks, top converting posts, best day and time to publish, post length and topics that resonate."),
      ("Notes stats", "Included: where Notes are seen, a day-by-hour posting schedule, attributed signups and a searchable list of every Note.", "Notes analytics (best times, top Notes, reply patterns) are listed under the paid tier."),
      ("Exports", "CSV of posts and Notes tables; PNG captures of any view, with paid and revenue figures always hidden.", "CSV pre-loaded with prompts to paste into ChatGPT, Claude or Gemini."),
      ("Your data", "No account and no server. Stores aggregated metrics in your browser, discards subscriber emails and profiles, and re-syncs once a day in the background until you click Disconnect.", "Uses your existing session; analysis happens in your browser, and it says it never sees, stores or transmits your credentials."),
      ("Limits", "*.substack.com publications only (no custom domains). Uses Substack's undocumented internal endpoints, which may change. Version 1.6.0, no ratings yet.", "Publication overview and post patterns on free; Notes and conversion stats need the paid tier above 1,000 subscribers. Its Chrome Web Store listing shows 5.0 from 2 ratings."),
    ],
    body=[
      ("Check Substack's own stats first", "Substack's dashboard already shows your subscriber growth, each post's opens and signups, and per-Note stats (open a Note and click View stats). An extension is worth installing when you want those numbers side by side, over time, or exported, instead of clicking through one post or Note at a time."),
      ("Simple answers vs a full dashboard", "Substack Insights answers a few questions well: which posts land, which convert, and when to publish. PlotStack gathers almost everything Substack spreads across its stats, growth, posts and Notes screens into one place and writes short findings, such as a Note far above your usual or your main source of new readers. If you'd rather not dig through charts, the simpler tool is the better one."),
      ("What both have in common", "Neither asks for your password and neither posts anything. Both read your stats through the Substack session already open in Chrome, which is how most Substack analytics tools work because Substack has no public stats API. That also means either can break when Substack changes its site; your built-in dashboard is always the fallback."),
      ("Our pick", "Pick PlotStack if your publication is on a substack.com address: it gives you Notes and conversion stats for free. We no longer recommend installing Substack Insights, because its website has been down since Nov 24, 2026 and its domain registration was still expired on Jan 2, 2027, when the domain no longer resolved. If you already use Substack Insights, don't pay for Pro ($19.99/month on its Chrome Web Store listing)."),
    ],
    sources=[
      ("PlotStack on the Chrome Web Store (features, limitations, version)", "https://chromewebstore.google.com/detail/plotstack-%E2%80%94-newsletter-an/odcgiilenioilmnaimbcaamocnmhhaib"),
      ("PlotStack privacy policy (Spanish)", "https://sotoplatero.github.io/plotstack/privacy/"),
      ("PlotStack source code on GitHub", "https://github.com/sotoplatero/plotstack"),
      ("PlotStack maker's post: the tools are free (Spanish)", "https://sotoplatero.substack.com/p/sistema-operativo"),
      ("Substack Insights on the Chrome Web Store (features and pricing)", "https://chromewebstore.google.com/detail/substack-insights-unoffic/bmeapnigmgnaccpcfgpmifahhddhhihc"),
    ]),
  dict(slug="hemingway-vs-grammarly-substack", a="hemingway-editor", b="grammarly", checked="2026-11-01",
    title="Hemingway Editor vs Grammarly for Substack writers: readability or correctness?",
    h1="Hemingway Editor vs Grammarly for Substack posts",
    desc="Hemingway Editor vs Grammarly for Substack writers: free plans, paid pricing (Hemingway Plus from $8.33/mo billed yearly, Grammarly Pro from $12/mo), what each catches, and which to use before you hit publish.",
    short="They do different jobs, and both free versions are worth using. Grammarly catches spelling, grammar and tone mistakes as you type, including in the Substack editor through its browser extension. Hemingway Editor's free readability checker shows your reading grade level and highlights hard-to-read sentences, which helps with dense posts. If you only pay for one, Grammarly Pro (from $12/mo) suits writers who want sentence rewrites everywhere they write; Hemingway Editor Plus (from $8.33/mo billed yearly) suits writers whose main problem is long, tangled sentences.",
    rows=[
      ("Main job", "Readability: shows the grade level of your text and highlights hard-to-read sentences in yellow and very hard ones in red.", "Correctness and clarity: spelling and grammar mistakes, writing tone, and (on Pro) full-sentence rewrites."),
      ("Free version", "Free online readability checker with unlimited word count that updates in real time as you edit.", "Free plan with spelling and grammar checks, tone detection and 100 AI prompts a month."),
      ("Paid plans", "Editor Plus Individual 5K $8.33/mo ($100 billed yearly) or Individual 10K $12.50/mo ($150 billed yearly); 2-week free trial, no card. Desktop app $19.99 one-time, without AI features.", "Pro from $12/mo with a free trial: full-sentence rewrites, tone adjustments, plagiarism and AI-text detection, 2,000 AI prompts a month."),
      ("Where you use it", "Paste your draft into Hemingway's web editor or desktop app, then copy the edited text back into Substack.", "Browser extensions for Chrome, Safari, Firefox and Edge, plus desktop and mobile apps, so it checks text where you type it."),
      ("Watch out for", "Hemingway says its highlights and scores are only a guide, so you don't need to fix every yellow or red sentence.", "Pro's rewrites can flatten your voice, so accept suggestions one at a time."),
    ],
    body=[
      ("Two different questions", "Grammarly answers \"is this correct?\" Hemingway answers \"is this easy to read?\" A post can pass Grammarly with no errors and still lose readers in a 60-word opening sentence, and a post can read smoothly and still have typos. That's why plenty of writers use both free versions rather than choosing."),
      ("A simple pre-publish routine", "Write in the Substack editor with Grammarly's free extension on to catch typos as you go. Before you publish, paste your intro into Hemingway's free readability checker and fix the red sentences, since the opening is where readers decide whether to keep going. That takes about five minutes and costs nothing."),
      ("Keep your voice", "Readers subscribe for how you write. Neither tool knows your voice, so treat every highlight and suggested rewrite as a question, not an order. Hemingway itself says to focus on the worst offenders rather than fixing every highlight."),
      ("How the costs compare", "Hemingway Editor Plus starts at $8.33 a month billed yearly ($100), and Grammarly Pro starts at $12 a month. Hemingway's 2-week trial needs no credit card. If you only want readability scores and don't need AI rewrites, the free checker or the $19.99 one-time desktop app may be all you need."),
      ("Our pick", "Start with both free versions. Upgrade to Grammarly Pro if you want help rewriting sentences in every app you write in. Upgrade to Hemingway Editor Plus only if long, hard-to-read sentences are your biggest problem and you want AI fixes for them. Most Substack writers won't need either paid plan. For more options, see the Editing & Proofreading category, including Grammarly vs ProWritingAid."),
    ],
    sources=[
      ("Hemingway Editor free readability checker", "https://hemingwayapp.com/readability-checker"),
      ("Hemingway help: readability highlights", "https://hemingwayapp.com/help/docs/readability"),
      ("Hemingway Editor Plus plans", "https://hemingwayapp.com/hemingway-editor-plus"),
      ("Hemingway Editor desktop app", "https://hemingwayapp.com/desktop"),
      ("Grammarly plans and pricing", "https://www.grammarly.com/plans"),
      ("Grammarly browser extension", "https://www.grammarly.com/browser"),
    ]),
  dict(slug="orbit-vs-stackcontacts-studio", a="orbit", b="stackcontacts-studio", checked="2026-11-02",
    title="Orbit vs StackContacts Studio: which Substack relationship tool fits you?",
    h1="Orbit vs StackContacts Studio for Substack relationships",
    desc="Orbit vs StackContacts Studio for Substack writers: two tools for keeping track of readers and conversations, compared on price ($12/mo vs $99 one-time), where your data lives, Claude and ChatGPT support, Gumroad/Kit/Skool data and what each will post for you.",
    short="Both help you see who's waiting on a reply and who you've lost touch with on Substack. Pick Orbit ($12/mo or $120/yr via a paid subscription to its maker's Substack) if your relationships live on Substack and you want a browser dashboard, Claude or ChatGPT questions, and a tool that never writes or sends anything for you. Pick StackContacts Studio ($99 one-time) if you also sell on Gumroad, keep a Kit list or run a Skool community and want everything matched on your own computer, with Claude drafting replies and Notes that go out only after you approve them.",
    rows=[
      ("Price", "$12/mo or $120/yr, included with a paid subscription to What's Working Right Now (Rebecca Spitzer's Substack). No free plan or trial.", "$99 one-time, with 12 months of updates and email support. 30-day refund if it can't sync your publication or connect to Claude Desktop."),
      ("How it runs", "Chrome extension (Chrome, Edge or Brave on a computer) plus a private web dashboard.", "Desktop app for Apple Silicon Macs or Windows 11, plus a Chrome extension (Chrome, Brave, Edge or Arc) and Claude Desktop."),
      ("Where your data lives", "In your private Orbit account. It doesn't receive your Substack password or subscribers' email addresses; DM storage is off by default.", "On your own computer. Error reports and feature usage (not your content) go to PostHog unless you turn that off."),
      ("Sources", "Substack: Notes, comments, the inbox, followers and subscribers, plus who unsubscribed.", "Substack (subscribers, Notes, posts, comments, DMs), plus optional Gumroad, Kit, Buffer, Blotato and Skool, matched by email."),
      ("AI assistants", "Connect ChatGPT or Claude to ask about your people and writing, tag people into lists and manage follow-ups.", "Built around Claude Desktop: ask questions, draft replies and DMs, schedule Notes and posts, post on Skool."),
      ("Will it post for you?", "No. It never writes or sends replies or posts; you do the talking.", "Only after you approve the exact preview. Gumroad, Kit, Buffer and Blotato connections are read-only."),
      ("Maturity", "Made by Rebecca Spitzer, who publishes her monthly numbers on her Substack.", "Made by Finn Tropy. Very new and updated often: its maker says it went from v1.0 to v1.9.4 in its first five days; v1.24.0 with 4 ratings at checking."),
    ],
    body=[
      ("The problem both solve", "Growth on Substack runs on conversations in Notes, comments and DMs, and they quickly outgrow memory or a spreadsheet. Both tools answer the same everyday questions: who's waiting on a reply, who's new, who used to talk with you and went quiet, and which Notes bring in subscribers. Each even suggests five people to talk to today."),
      ("The real difference: Substack only, or your whole business", "Orbit is built for relationships on Substack. StackContacts Studio is built for writers whose people are spread across platforms: it can show that a Gumroad buyer doesn't read your newsletter, or that part of your Kit list never subscribed on Substack. If Substack is your only platform, that cross-platform matching won't add much."),
      ("How hands-on you want AI to be", "Orbit deliberately stops short of writing for you: AI helps you find people and patterns, and every reply is yours. Studio lets Claude draft replies, DMs and scheduled Notes, with a preview-and-approve step before anything goes out. If your voice is the product, read every draft before you approve it, or write the replies yourself."),
      ("How the costs compare", "Orbit costs $120 over a year paid annually, and you also get its maker's paid newsletter. Studio costs $99 once, but you need Claude Desktop (a paid Claude plan is recommended) and a supported computer: Intel Macs aren't supported. Orbit has no trial; Studio's refund only covers setup failures, so check the requirements before you buy."),
      ("Our pick", "Substack-only writers who want to remember people without automation: Orbit. Writers who sell products or run a community alongside their newsletter and already use Claude Desktop: StackContacts Studio. If you mostly want numbers rather than people, a read-only analytics extension in the Analytics category may be enough."),
    ],
    sources=[
      ("Orbit homepage and FAQ (pricing, ChatGPT and Claude, data)", "https://seeyourorbit.com/"),
      ("StackContacts Studio product page (Gumroad)", "https://finntropy.gumroad.com/l/stackcontacts_studio"),
      ("Finn Tropy: Every Creator Needs a Scotty (Nov 1, 2026)", "https://finntropy.substack.com/p/every-creator-needs-a-scotty"),
    ]),
  dict(slug="quick-viral-notes-vs-narrareach", a="quick-viral-notes", b="narrareach", checked="2026-11-18",
    title="Quick Viral Notes vs Narrareach: turning Substack posts into Notes",
    h1="Quick Viral Notes vs Narrareach for turning posts into Notes",
    desc="Quick Viral Notes vs Narrareach for Substack writers: $7/mo or $65/yr Notes generator vs a $19.99/mo publishing suite. How each turns an article into Notes, schedules them and what the price gets you.",
    short="Both turn a published Substack post into a batch of Notes. Pick Quick Viral Notes ($7/mo or $65/yr) if that's all you want: paste a URL, get formula-based Notes drafts, schedule them from a Chrome extension. Pick Narrareach (from $19.99/mo) if you also want subscriber attribution, a voice profile and cross-posting to Medium and LinkedIn, with Notes handed to Substack's own scheduler.",
    rows=[
      ("Price", "Free trial of 10 credits (one-time, no card). Monthly $7/mo for 70 credits; Yearly $65/yr for 600 credits. One credit = one article job (typically 6-12 Notes).", "Audience Builder $19.99/mo ($199/yr); Revenue Writer $39/mo ($390/yr); Full Agentic Mode $89/mo ($890/yr). 7-day free trial on every plan, no card."),
      ("Article to Notes", "Its core: paste a post or draft URL, it labels each idea (diagnostic, wisdom, contrarian and more) and applies 10+ named formulas.", "\"A week of Notes from one article\", written with a voice profile learned from your own posts."),
      ("Scheduling", "Separate Chrome extension posts at the scheduled time through your logged-in Substack session; the browser must be running.", "Queue, calendar and best posting times; hands Notes to Substack's own scheduler."),
      ("Other platforms", "Copy or schedule to Substack Notes; the site pitches \"social posts\" generally.", "Audience Builder adds Medium, LinkedIn, WordPress and Ghost; Revenue Writer adds X, Bluesky, Threads, Instagram, Facebook, TikTok and Pinterest."),
      ("Analytics", "None listed.", "Subscriber attribution for every post and Note, plus Note and social-post analytics."),
      ("AI assistants (MCP)", "Yearly plan only (Claude, Cursor).", "Official MCP for Claude, ChatGPT, Gemini and others on every plan; tools follow your plan."),
      ("Idea reuse", "Knowledge Bank stores every extracted idea for later.", "Library of viral Notes and posts, saved lists and templates."),
    ],
    body=[
      ("The real difference", "Quick Viral Notes does one job cheaply: it turns an article into draft Notes. Narrareach is a full publishing desk where article-to-Notes is one feature among scheduling, analytics, cross-posting and AI replies. If you only post on Substack and already like Substack's built-in Notes scheduler, the cheaper, narrower tool may be all you need."),
      ("Watch the formula feel", "Both tools write from patterns: Quick Viral Notes from named viral formulas, Narrareach from your voice profile. Regular readers notice when every Note opens the same way. Edit each draft so it sounds like you, and mix formula Notes with ones you write from scratch."),
      ("How they publish", "Quick Viral Notes' scheduler extension posts from your browser at the slot time, so your computer and Chrome need to be on. Narrareach hands Notes to Substack's native scheduler. Either way, you can skip the scheduler and paste Notes into Substack's own free scheduler. See every option on our Notes schedulers page."),
      ("Our pick", "Writers on a tight budget who just want a head start on Notes from each post: Quick Viral Notes, starting with the free 10 credits. Writers who want to know which Notes bring subscribers and also publish to Medium or LinkedIn: Narrareach. Try each free trial on one recent post before paying."),
    ],
    sources=[
      ("Quick Viral Notes homepage", "https://quickviralnotes.xyz/"),
      ("Quick Viral Notes pricing", "https://quickviralnotes.xyz/pricing"),
      ("Substack Note Scheduler (Quick Viral Notes) on the Chrome Web Store", "https://chromewebstore.google.com/detail/substack-note-scheduler/ajpjgcbnlbbgljlffokbplipejmfpjih"),
      ("Narrareach homepage and pricing", "https://www.narrareach.com/"),
      ("Substack Notes schedulers compared (StackKit)", "https://stackkit.ink/substack-notes-schedulers/"),
    ]),
  dict(slug="orbit-vs-substack-engagement-plugin", a="orbit", b="substack-engagement-plugin", checked="2026-11-15",
    title="Orbit vs Substack Engagement Plugin: remember people or draft replies with AI?",
    h1="Orbit vs the Substack Engagement Plugin",
    desc="Orbit vs the Substack Engagement Plugin for Substack writers: $12/mo relationship tracker that never writes for you vs a $67 one-time Claude/ChatGPT plugin that drafts comments, replies and Notes in your voice for you to approve.",
    short="Both help you keep up with conversations on Substack, but they take opposite approaches. Pick Orbit ($12/mo or $120/yr via its maker's paid Substack) if you want to remember who you've talked to, find missed replies and see which Notes bring subscribers, while writing every word yourself. Pick the Substack Engagement Plugin ($67 one-time) if your bottleneck is time to write comments and replies, and you're comfortable approving AI drafts in your voice.",
    rows=[
      ("Price", "$12/mo or $120/yr, included with a paid subscription to What's Working Right Now (Rebecca Spitzer's Substack). No free plan or trial.", "$67 one-time, updates included. $97 bundle adds a 35-page engagement playbook. No free plan or trial listed."),
      ("How it runs", "Chrome extension (Chrome, Edge or Brave on a computer) plus a private web dashboard.", "Plugin for the Claude desktop app or ChatGPT desktop app. Claude in Chrome or ChatGPT's browser tools recommended so it can read Substack; otherwise paste or screenshot."),
      ("Writes for you?", "No. It never writes or sends replies or posts.", "Yes: drafts replies, comments, Notes, restack lines and swap pitches in your voice, learned from your Notes and your edits."),
      ("Posts for you?", "No.", "Only drafts you approve, one at a time up to a daily limit you set, if you turn that on. Never sends cold DMs."),
      ("Relationship memory", "Its core: people, conversation history, tags, private notes, lists, follow-ups, Daily Five suggestions, who unsubscribed.", "Not its focus; it finds conversations worth joining and writers whose readers overlap with yours."),
      ("Which Notes bring subscribers", "Every Note listed by new subscribers, with the people Substack credits to each.", "A weekly one-screen scorecard ranked by subscribers rather than likes."),
      ("AI apps", "Connector (MCP) for ChatGPT, Claude, Gemini, Grok and others.", "Claude and ChatGPT versions."),
    ],
    body=[
      ("The real difference", "Orbit's maker built it on the idea that you should do the talking: it helps you remember and decide who to talk to, then gets out of the way. The Engagement Plugin is built to save the writing time itself: it drafts the comment, reply or Note and you approve, edit or skip it. Neither is wrong, but they suit different writers."),
      ("The voice question", "Readers on Substack notice comments that sound generic. If you use the plugin, treat drafts as a starting point and edit them. If your voice is the reason people follow you, Orbit's approach (or a free spreadsheet) keeps every word yours."),
      ("How the costs compare", "Orbit is $120 over a year paid annually and also gets you its maker's paid newsletter. The plugin is $67 once, but you need the Claude or ChatGPT desktop app, and it reads Substack best with Claude in Chrome or ChatGPT's browser tools. Neither offers a free trial, so read the sales pages before you buy."),
      ("Our pick", "Writers who want to stay close to people and write everything themselves: Orbit. Busy writers who will actually edit AI drafts before approving them: the Substack Engagement Plugin. If you want a free, self-hosted relationship tracker and are technical, look at Circles in the Analytics category."),
    ],
    sources=[
      ("Orbit homepage and FAQ (pricing, AI connectors, data, never writes for you)", "https://seeyourorbit.com/"),
      ("Substack Engagement Plugin sales page (Nov 1, 2026)", "https://thrivewithcarrie.substack.com/p/the-substack-engagement-plugin"),
      ("Substack Engagement Plugin checkout ($67)", "https://shop.carrieloranger.com/l/substack-engagement-plugin"),
    ]),
  dict(slug="notion-vs-trello-substack-editorial-calendar", a="notion", b="trello", checked="2026-11-28",
    title="Notion vs Trello for a Substack editorial calendar: which planner fits?",
    h1="Notion vs Trello for planning your Substack",
    desc="Notion vs Trello for Substack writers: free plans, paid pricing (Notion Plus $10/seat/mo billed yearly or $12 monthly, Trello Standard $5/user/mo billed annually), and which works better as an editorial calendar, idea bank or sponsor tracker.",
    short="Both free plans are enough for one writer. Pick Trello if you just want a simple board where each post card moves from Idea to Drafting to Scheduled to Published. Pick Notion if you also want an idea bank, research notes, a sponsor list and a calendar view in one place, and don't mind spending an hour setting it up.",
    rows=[
      ("Main job", "Flexible pages and databases: build a calendar, idea bank, research notes and sponsor CRM in one workspace.", "Kanban boards: cards move across lists, with due dates and checklists."),
      ("Free plan", "Free plan covers solo use.", "Free for up to 10 collaborators and up to 10 boards per Workspace, with unlimited cards."),
      ("Paid plans", "Plus $10/seat/mo billed yearly or $12 month to month; Business $20/seat/mo billed yearly or $24 monthly (USD).", "Standard $5/user/mo billed annually ($6 monthly); Premium $10/user/mo billed annually ($12.50 monthly) adds Calendar, Timeline and Table views."),
      ("Setup time", "Longer: you design your own databases or start from a template.", "Minutes: make a board and add lists."),
      ("Watch out for", "Easy to spend more time building the system than writing.", "On the free plan you only get board view, so there's no calendar view unless you pay for Premium or use a Power-Up."),
    ],
    body=[
      ("What a Substack writer actually needs", "Most writers need three things: somewhere to dump ideas, a way to see what's publishing this week, and a record of what went out. Either tool does all three for free. The choice is about how much structure you want."),
      ("When Trello is enough", "If you publish once or twice a week, a Trello board with four lists (Ideas, Drafting, Scheduled, Published) is hard to beat. Put the publish date on each card and you can see the next month at a glance."),
      ("When Notion pays off", "If you run sponsorships, a podcast or a paid tier alongside your posts, Notion lets you link a post to its sponsor, its research notes and its Notes promotion in one database. That's more setup, but it saves hunting across apps later."),
      ("Our pick", "Start with Trello's free plan if you want to be planning in five minutes. Choose Notion's free plan if you want one place for your whole newsletter business. Neither connects to Substack directly, so you'll still schedule posts inside Substack. See the Planning category for other options, like Obsidian."),
    ],
    sources=[
      ("Notion pricing", "https://www.notion.com/pricing"),
      ("Trello pricing", "https://trello.com/pricing"),
    ]),
  dict(slug="raindrop-vs-readwise-substack-swipe-file", a="raindrop-io", b="readwise", checked="2026-11-23",
    title="Raindrop.io vs Readwise for Substack writers: swipe file or highlight library?",
    h1="Raindrop.io vs Readwise for your Substack swipe file and research",
    desc="Raindrop.io vs Readwise for Substack writers: a free bookmark manager (Pro $28/yr) vs a $9.99/mo reading and highlights app. Which fits a swipe file, research links or book highlights.",
    short="Pick Raindrop.io if you want a free place to save links you'll come back to: headlines you liked, post structures to borrow, sources for your next issue. Its free plan has unlimited bookmarks and collections. Pick Readwise ($9.99/mo billed yearly for Reader + Highlights, 30-day free trial) if you read a lot of books and articles and want your highlights collected, resurfaced and searchable when you write.",
    rows=[
      ("Main job", "Save and organize links (pages, PDFs, videos) into collections and tags.", "Read articles, PDFs, newsletters and books (Reader) and collect and resurface your highlights (Highlights)."),
      ("Free plan", "Yes, free indefinitely: unlimited bookmarks, collections and devices, highlights up to 100 per bookmark, 100 MB of uploads a month.", "No free plan; free for the first 30 days."),
      ("Paid price", "Pro $28/yr billed yearly (monthly billing also offered).", "Full Readwise $9.99/mo billed yearly; Reader only or Highlights only $7.99/mo; Highlights Lite $5.59/mo, all billed yearly."),
      ("Full-text search", "Pro only (includes PDFs and YouTube transcripts).", "Included in Reader."),
      ("Book highlights", "Not its job.", "Imports from Kindle, Apple, Kobo and 40+ sources, with a Daily Review email."),
      ("AI and exports", "Pro adds an AI assistant and an MCP connector for Claude, ChatGPT and other AI apps.", "Ghostreader AI, exports to Notion and Obsidian, plus a CLI, MCP server, API and ChatGPT connector."),
    ],
    body=[
      ("The real difference", "Raindrop.io is a filing cabinet for links: you save something in a second and find it later by collection or tag. Readwise is built around reading: you read inside Reader, highlight what matters, and it brings those highlights back to you. A swipe file only needs the first; a research habit built on books and long articles gets more from the second."),
      ("A free swipe file setup", "In Raindrop.io, make one collection per purpose: headlines that made you click, post structures you want to borrow, and research links for your next issue. Full-text search of saved pages is a Pro feature, so add a short note to each bookmark saying why you saved it. That note is what you'll search for later."),
      ("When Readwise earns its price", "If you write essays from books you've read, Readwise pulls in your Kindle and other highlights and resurfaces them in a Daily Review, so quotes and ideas come back to you while you're drafting. Use the 30-day trial on a real post before you commit to a yearly plan."),
      ("Our pick", "Start with Raindrop.io's free plan for a swipe file and link library. Add Readwise only if reading books and long articles is the main input to your writing. If you're also planning posts, see Notion vs Trello for an editorial calendar."),
    ],
    sources=[
      ("Raindrop.io pricing", "https://raindrop.io/pro/buy"),
      ("Raindrop.io Pro FAQ", "https://raindrop.io/pro"),
      ("Raindrop.io Help: Free vs Pro limits", "https://help.raindrop.io/limitations"),
      ("Readwise pricing", "https://readwise.io/pricing"),
    ]),
  dict(slug="inoreader-vs-readwise-substack-research", a="inoreader", b="readwise", checked="2026-11-28",
    title="Inoreader vs Readwise Reader for Substack writers: following sources for research and roundups",
    h1="Inoreader vs Readwise Reader for following your sources",
    desc="Inoreader vs Readwise Reader for Substack writers: a free RSS reader (150 feeds; Pro $7.50/mo billed annually) vs a $7.99-$9.99/mo reading and highlights app. Which fits curation, roundups and research for your posts.",
    short="Pick Inoreader if you want to follow a lot of sources (Substacks, blogs, news) in one place for free: its free plan follows up to 150 RSS feeds, and every Substack has a feed at its address plus /feed. Pro ($7.50/mo billed annually or $9.99 monthly) adds email newsletters as feeds, rules, filters and AI summaries. Pick Readwise Reader ($7.99/mo billed yearly on its own, or $9.99/mo with Highlights; 30-day free trial) if you read deeply and want your highlights saved, searched and brought back when you write.",
    rows=[
      ("Main job", "Feed reader: follow many sources, skim what's new, save what matters.", "Read-it-later and reading app: read articles, PDFs, EPUBs, newsletters and RSS, then highlight."),
      ("Free plan", "Yes, free forever, no card: up to 150 RSS feeds, search in your feeds, Google News alerts, read-later list, ad-free view.", "No free plan; free for the first 30 days."),
      ("Paid price (USD)", "Pro $7.50/mo billed annually or $9.99 billed monthly (2,500 feeds). Holiday offer seen Dec 27, 2026: $3.75/mo for a year of Pro. 15-day trial.", "Reader only $7.99/mo billed yearly; Full Readwise (Reader + Highlights) $9.99/mo billed yearly."),
      ("Email newsletters", "Pro only: up to 20 newsletter feeds, so newsletters skip your inbox.", "Included: RSS and newsletters are both listed Reader features."),
      ("Highlights and notes", "Free plan has article notes; full annotations are Pro. Free plan can save articles to Readwise, Raindrop.io and other apps.", "Its core strength: highlight anything, search everything, and (with Full Readwise) resurface highlights in a Daily Review."),
      ("AI", "Pro: article summaries, mentions, transcripts of podcasts and videos.", "Ghostreader summarizes, explains and translates; MCP server, API and ChatGPT connector."),
    ],
    body=[
      ("Start with what Substack gives you", "If most of what you read is on Substack, the Substack app's inbox already collects your subscriptions for free. A separate reader earns its place when your sources are spread across Substack, blogs and news sites, or when you want newsletters out of your email."),
      ("Following Substacks by RSS", "Substack's help center says every publication has an RSS feed at its address plus /feed (for example yourname.substack.com/feed, or the custom domain plus /feed). Add those to Inoreader and new posts arrive with the rest of your sources, no subscription email needed."),
      ("When Readwise Reader earns its price", "If you write essays or analysis from what you read, Reader keeps the text, your highlights and your notes together, and Full Readwise brings highlights back while you draft. Use the 30-day trial on a real post before paying for a year."),
      ("Our pick", "Writers who curate (roundups, link posts, weekly news) should start with Inoreader's free plan; 150 feeds is plenty for most. Writers who read slowly and quote often will get more from Readwise Reader. Both can work together: Inoreader's free plan can send articles to Readwise. For a simple swipe file of links, see Raindrop.io vs Readwise."),
    ],
    sources=[
      ("Inoreader pricing and Free vs Pro feature table", "https://www.inoreader.com/pricing"),
      ("Readwise pricing", "https://readwise.io/pricing"),
      ("Substack Help: Is there an RSS feed for my publication?", "https://support.substack.com/hc/en-us/articles/360038239391-Is-there-an-RSS-feed-for-my-publication"),
    ]),
  dict(slug="excalidraw-vs-napkin-ai-substack-diagrams", a="excalidraw", b="napkin-ai", checked="2026-12-06",
    title="Excalidraw vs Napkin AI for Substack writers: diagrams for your posts, free or AI",
    h1="Excalidraw vs Napkin AI for Substack diagrams",
    desc="Excalidraw vs Napkin AI for Substack writers: free plans, AI limits, branding, export formats and prices compared, plus which to use for a quick diagram in a Substack post.",
    short="Use Excalidraw when you want to sketch a diagram yourself, free, with no branding. Use Napkin AI when you'd rather paste a paragraph and pick from generated diagrams; its free plan works, but visuals carry Napkin branding until you pay for Plus ($9/mo billed yearly). Either way, export a PNG and add it to your Substack post as an image.",
    rows=[
      ("How you make a diagram", "Draw it: hand-drawn-style boxes, arrows and text on an infinite canvas, plus AI text-to-diagram.", "Generate it: select text you've written and pick from suggested visuals, then edit."),
      ("Free plan", "Free and open source; full editor, unlimited collaborators, 10 AI requests a day.", "Free forever: 500 AI credits a week (about 1 credit per word selected), unlimited editing."),
      ("Branding on free exports", "None.", "Napkin branding on visuals."),
      ("Export", "PNG, SVG or an .excalidraw file, free.", "PNG and PDF free; SVG and PPT on paid plans."),
      ("Paid plan", "Excalidraw+ $6/user/mo (14% off billed annually), 14-day free trial, 100 AI requests a day.", "Plus $9/person/mo billed yearly or $12 monthly (10,000 credits a month); Pro $22 or $30."),
      ("Your data", "The free app keeps drawings in your browser's storage; Excalidraw+ saves to the cloud.", "Self-serve accounts may have anonymized interaction data used to improve its AI; you can opt out in Account Settings."),
    ],
    body=[
      ("For a Substack post", "Both tools work the same way here: export a PNG and upload it to your post as an image. Make the text in the diagram large enough to read on a phone, and add a caption or alt text that says what the diagram shows."),
      ("When Excalidraw is the better fit", "Process sketches, before-and-after comparisons and anything with a hand-made feel. It's free with no branding, and the free web app is enough for most writers. Save a file of anything you'll want to edit later, because browser storage can be cleared."),
      ("When Napkin AI is the better fit", "When the idea is already written and you want a clean, consistent visual of it fast, such as a list turned into a flowchart or a framework into a diagram. Check every generated visual against your text before publishing; a diagram can look right while dropping a step."),
      ("Our pick", "Start with Excalidraw for free, unbranded diagrams. Try Napkin's free plan if drawing feels slow, and pay for Plus only if you're making visuals every week and need the branding gone. For charts from data, Datawrapper is the better tool."),
    ],
    sources=[
      ("Excalidraw+ pricing", "https://plus.excalidraw.com/pricing"),
      ("Napkin AI pricing and FAQ", "https://www.napkin.ai/pricing/"),
      ("Excalidraw on GitHub (MIT license)", "https://github.com/excalidraw/excalidraw"),
    ]),
  dict(slug="datawrapper-vs-substack-table-injector", a="datawrapper", b="substack-table-injector", checked="2026-12-11",
    title="How to add a table to a Substack post: Datawrapper vs Substack Table Injector",
    h1="Tables in Substack posts: Datawrapper vs Substack Table Injector",
    desc="Substack's editor has no table block. Two free ways to add a table to a Substack post compared: a Datawrapper table embed (interactive on the web) or Substack Table Injector (an image made in the editor), plus how each looks in email.",
    short="Substack's editor has no table block, so pick by what the table is for. Use Substack Table Injector (free Chrome extension) for a small comparison or pricing table you want to build without leaving the editor; it inserts the table as an image, so add alt text. Use Datawrapper (free) when the table holds real data readers may want to sort or search on the web; paste its share link into your draft, and email readers get a static image that opens the live table.",
    rows=[
      ("How you make it", "Build the table on datawrapper.de (paste or upload data), publish it, then paste the \"Visualization only\" link into your Substack draft.", "Click the Table button it adds to Substack's editor toolbar, type into a grid or paste a Markdown or JSON table, then insert."),
      ("What lands in your post", "A native Substack embed of the live table.", "An image of the table at your cursor."),
      ("On the web and in the app", "Interactive and responsive.", "A static image."),
      ("In the email", "A static image; clicking opens the live table.", "The same image."),
      ("Readers can copy or search the numbers", "Yes, on the web.", "No; it's an image, so add alt text that sums it up."),
      ("Price", "Free (unlimited charts, maps and tables with a \"Created with Datawrapper\" credit); Pro $21/user/mo excl. VAT removes the credit.", "Free; no in-app purchases listed."),
      ("Editing later", "Edit and republish in Datawrapper; the embed updates.", "Make a new table and insert it again."),
      ("Account and data", "Free Datawrapper account; your table is hosted by Datawrapper.", "No account; its listing says it runs in your browser with no external calls."),
    ],
    body=[
      ("Does Substack support tables?", "Not in the post editor: there is no table block, which is why writers fall back on screenshots. Substack does natively embed Datawrapper charts, maps and tables, documented in its help center and in Datawrapper's own guide, and an image works everywhere."),
      ("When Substack Table Injector is the better fit", "Short tables that support a point: a pros-and-cons list, a plan comparison, a reading list with three columns. It's faster than leaving the editor, the image looks the same in every inbox, and themes let it match your publication. Keep it to a handful of rows so it stays readable on a phone, and write alt text, since screen readers can't read the cells."),
      ("When Datawrapper is the better fit", "Tables with real data: survey results, prices you'll update, anything with more rows than fit on a phone screen. Web and app readers can interact with it, and you can fix a number later without touching the post. Remember that most readers meet the post in email, where it's a static image, so put the key number in your text too."),
      ("Our pick", "Install Substack Table Injector if you add small tables now and then; it's free and stays inside the editor. Use Datawrapper for data-heavy posts and anything you'll update. For both, say the main takeaway in a sentence above the table, so readers get the point even if they skip it."),
    ],
    sources=[
      ("Substack Table Injector on the Chrome Web Store (features, FAQ, version)", "https://chromewebstore.google.com/detail/substack-table-injector/pgpkmibpnlkchapapalpojdgpkkolbfi"),
      ("Vedhas Deshpande: How to Insert a Table in Substack (the maker's guide)", "https://vedhas.substack.com/p/how-to-insert-a-table-in-substack"),
      ("Datawrapper Docs: How to embed interactive visualizations in Substack posts", "https://www.datawrapper.de/academy/how-to-embed-visualizations-in-substack"),
      ("Substack Help: How do I embed Datawrapper charts in a Substack post?", "https://support.substack.com/hc/en-us/articles/15722290158100-How-do-I-embed-Datawrapper-charts-in-a-Substack-post"),
      ("Datawrapper pricing", "https://www.datawrapper.de/pricing"),
    ]),
  dict(slug="unsplash-vs-pexels-substack-images", a="unsplash", b="pexels", checked="2026-12-05",
    title="Unsplash vs Pexels for Substack writers: free header photos, licenses and credit",
    h1="Unsplash vs Pexels for Substack header images",
    desc="Unsplash vs Pexels for Substack writers: both free for newsletters with no credit required. What each license allows, what it rules out, video, and which to search first for post headers.",
    short="Both are free for Substack posts, including paid newsletters, and neither requires a credit line. Search Unsplash first for polished, editorial-style photos, and Pexels when Unsplash's popular shots feel overused or you want a short free video clip. Whichever you use, crop or edit the photo so it doesn't look like every other post using it.",
    rows=[
      ("What's in it", "Free photo library, plus Unsplash+, a separate paid library of exclusive images with its own license.", "Free photos and videos; we found no paid plan."),
      ("Use in a newsletter", "Free for most commercial, personal and editorial projects, with no permission needed (Unsplash Help Center).", "Free to use; its license lists newsletters, blogs and e-books among allowed online uses."),
      ("Credit", "Not required; Unsplash encourages crediting the contributor when you can.", "Not required; credit to the photographer or Pexels is appreciated."),
      ("Editing", "Allowed.", "Allowed: \"Be creative and edit them as you like.\""),
      ("Main restrictions", "No license to sell prints or products with an image printed on them; see Unsplash's Terms for other prohibited uses.", "Don't show identifiable people in a bad or offensive light, imply endorsement by people or brands in the image, sell unaltered copies, redistribute on other stock sites, or use an image in a trademark or business name."),
    ],
    body=[
      ("For a post header", "Either library works. Substack crops preview images differently in different places, so pick a photo with the subject near the center, size it to at least 1200 x 630 px, and run it through Squoosh before uploading. Our Substack images guide covers the details."),
      ("Selling something with the photo", "This is where both licenses get strict. Using a photo in a post that promotes your paid tier or a product is fine; putting it on a print, mug or other product you sell is not covered without permission from the photographer (Unsplash) or without modifying it first (Pexels). If a photo shows a recognizable person or a brand, don't use it in a way that suggests they back you."),
      ("Credit anyway", "Neither site requires it, but a short caption like \"Photo by [name] on Unsplash\" costs nothing and is good manners toward photographers who gave their work away."),
      ("Our pick", "Keep both open in tabs and search the same keyword in each. Unsplash tends to have the stronger hero shots; Pexels is the better source for free video and often has less-used images. For making your own header instead, see Canva vs Kittl."),
    ],
    sources=[
      ("Unsplash Help: Can I use Unsplash images for personal or commercial projects?", "https://help.unsplash.com/en/articles/2612315-can-i-use-unsplash-images-for-personal-or-commercial-projects"),
      ("Unsplash Help: Do I have to give credit to a contributor?", "https://help.unsplash.com/en/articles/2612337-do-i-have-to-give-credit-to-a-contributor-when-i-use-their-image"),
      ("Unsplash Help: Can I use Unsplash images as part of a product to sell?", "https://help.unsplash.com/en/articles/2612317-can-i-use-unsplash-images-as-part-of-a-product-to-sell"),
      ("Pexels License", "https://www.pexels.com/license/"),
    ]),
  dict(slug="zotero-vs-raindrop-substack-research", a="zotero", b="raindrop-io", checked="2026-12-04",
    title="Zotero vs Raindrop.io for Substack writers: citing sources or saving links?",
    h1="Zotero vs Raindrop.io for Substack research",
    desc="Zotero vs Raindrop.io for Substack writers: a free reference manager that formats citations (300 MB free storage) vs a free bookmark manager (Pro $28/yr). Which fits sourced essays, and which fits a link library.",
    short="Pick Zotero if your posts cite books, studies and articles and you want each source saved with its author, date and title, ready to paste as a formatted reference. It's free, open source and run by a nonprofit. Pick Raindrop.io if you mostly save links to come back to (headlines, examples, research for your next issue): its free plan has unlimited bookmarks and collections, and Pro is $28 a year. Many writers who cite heavily use both.",
    rows=[
      ("Main job", "Reference manager: collect sources with full citation details, organize them, and format citations and bibliographies.", "Bookmark manager: save links, pages, PDFs and videos into collections and tags."),
      ("Free plan", "Free and open source. Library data syncing is free and unlimited; 300 MB of free storage for attached files (PDFs, page snapshots).", "Free indefinitely: unlimited bookmarks, collections, devices and collaborators, highlights (up to 100 per bookmark), 100 MB of uploads a month."),
      ("Paid price (USD)", "Only for more file storage: 2 GB $20/yr, 6 GB $60/yr, unlimited $120/yr.", "Pro $28/yr billed yearly (monthly billing also offered; yearly is about 20% cheaper)."),
      ("Saving from the browser", "Zotero Connector for Chrome, Firefox and Edge (Safari's is bundled with the app) detects articles, books and papers and saves their metadata.", "Extensions for Chrome, Safari, Firefox and Edge, plus Mac, iOS and Android apps."),
      ("Citations", "Over 9,000 citation styles; plugins for Word, LibreOffice and Google Docs.", "Not its job; you keep the link and your note."),
      ("Search", "Searches your library's metadata and notes on every plan.", "Full-text search of saved pages is Pro only."),
    ],
    body=[
      ("The real difference", "Zotero cares about what a source is: who wrote it, when, where it was published and which page you quoted. Raindrop.io cares about where a link is and why you saved it. A sourced essay needs the first; a swipe file or a roundup queue only needs the second."),
      ("Getting citations into Substack", "Neither tool connects to Substack. With Zotero, copy the formatted reference and paste it into a footnote (Substack's editor has a Footnote option under More) or a short Sources list at the end of the post. If you draft in Google Docs with Zotero's plugin, check every citation after pasting into Substack, because a paste can change the formatting."),
      ("When Raindrop.io is enough", "If your posts link to sources rather than citing them formally, a Raindrop.io collection per post or topic does the job for free. Add a short note to each bookmark saying why you saved it, because full-text search of saved pages is a Pro feature."),
      ("Our pick", "Writers of history, policy, science, faith or other sourced essays should install Zotero; it costs nothing unless you store a lot of PDFs. Everyone else should start with Raindrop.io's free plan. For highlighting books and long articles, see Raindrop.io vs Readwise."),
    ],
    sources=[
      ("Zotero homepage (features, platforms, citation styles)", "https://www.zotero.org/"),
      ("Zotero Storage pricing", "https://www.zotero.org/storage"),
      ("Zotero docs: Syncing", "https://www.zotero.org/support/sync"),
      ("Zotero docs: Google Docs integration", "https://www.zotero.org/support/google_docs"),
      ("Raindrop.io pricing", "https://raindrop.io/pro/buy"),
      ("Raindrop.io Help: Free vs Pro limits", "https://help.raindrop.io/limitations"),
    ]),
  dict(slug="otter-vs-descript-substack-transcription", a="otter-ai", b="descript", checked="2026-11-24",
    title="Otter.ai vs Descript for Substack writers: transcribing interviews and voice drafts",
    h1="Otter.ai vs Descript for transcribing interviews and voice drafts",
    desc="Otter.ai vs Descript for Substack writers: free transcription minutes, per-file limits, paid prices in USD, and which to use for interview quotes, dictated drafts or a Substack podcast.",
    short="Pick Otter.ai if you mainly need text: interview transcripts to quote from or a dictated first draft. Its free plan gives 300 transcription minutes a month, capped at 30 minutes per conversation. Pick Descript if the recording itself is going out as a Substack podcast or video, because you edit the audio by editing the transcript. Its free plan covers 60 media minutes a month.",
    rows=[
      ("Main job", "Live transcription and AI notes for recordings, calls and meetings, with speakers labeled.", "Editing audio and video by editing the transcript, plus recording, AI audio cleanup and clips."),
      ("Free plan", "Basic: 300 transcription minutes a month, up to 30 minutes per conversation, 3 audio/video file imports in total.", "60 media minutes a month, 720p export, transcription in 25 languages."),
      ("Paid price", "Pro $16.99/mo monthly or $8.33/mo billed annually (1,200 minutes a month, 90 minutes per conversation, 10 file imports a month). Dec 27, 2026: 2027 Head Start Sale advertises 40% off Pro annual.", "Hobbyist $16/mo billed annually or $24 monthly (10 media hours a month); Creator $24/mo annually or $35 monthly (30 hours)."),
      ("Transcription languages", "English, Spanish, French, German, Japanese and Chinese.", "25 languages."),
      ("Transcript export", "mp3 and txt on Basic; Pro adds pdf, docx and srt.", "Built for editing and publishing the media itself; exports audio and video up to 4K on Creator."),
      ("Best at", "Getting a searchable, speaker-labeled transcript fast, including from the phone app.", "Cleaning up and cutting a recording you plan to publish: filler-word removal, Studio Sound, clips."),
    ],
    body=[
      ("Which job do you actually have?", "Most writers who search for transcription want one of two things. Either you need words on a page (an interview you'll quote, or a draft you talked through on a walk), or you need a finished recording for a Substack podcast or video post. Otter.ai is built for the first, Descript for the second. Both transcribe, so the question is what happens after the transcript."),
      ("Interviews and quotes", "Record the call or conversation in the Otter app and you get a speaker-labeled transcript you can search and copy from. On the free plan, keep each recording under 30 minutes and record live rather than importing files, since Basic allows only 3 imports in total. Always check a quote against the audio before it goes in your post."),
      ("Talking through a first draft", "If you just want to dictate, try free Google Docs voice typing first (Tools, then Voice typing, in Chrome, Edge or Safari). Otter.ai earns its place when you'd rather ramble into your phone away from the desk and clean up the text later."),
      ("Publishing audio on Substack", "If the recording is the post, Descript is the better fit: delete a sentence from the transcript and it's cut from the audio, and its AI tools remove filler words and background noise. For cleaning up a single voiceover for free, Adobe Podcast's Enhance Speech is also worth a look."),
      ("Our pick", "Use Otter.ai's free plan for interview transcripts and spoken drafts. Use Descript's free plan if you're testing a Substack podcast, and move to Hobbyist once you regularly go past an hour of recordings a month."),
    ],
    sources=[
      ("Otter.ai pricing (USD)", "https://otter.ai/pricing"),
      ("Descript pricing", "https://www.descript.com/pricing"),
      ("Google Docs Help: Type & edit with your voice", "https://support.google.com/docs/answer/4492226"),
    ]),
  dict(slug="riverside-vs-descript-substack-podcast", a="riverside", b="descript", checked="2026-12-30",
    title="Riverside vs Descript for a Substack podcast: recording remote guests, editing, and what each costs",
    h1="Riverside vs Descript for recording and editing a Substack podcast",
    desc="Riverside vs Descript for Substack podcasts and video interviews: no free plan vs a free plan with 2 recording hours, paid prices in USD ($24 vs $16 a month billed yearly), separate-track recording hours, and when Substack's free Recording Studio is enough.",
    short="Pick Descript if you want one tool that records a remote guest, then lets you edit the episode by editing its transcript. Its free plan includes 2 hours of remote recording and 60 media minutes, and Hobbyist is $16/mo billed yearly. Pick Riverside if you interview guests every week and recording quality is the priority: it records each guest locally, but there's no free plan (a 14-day trial with a card) and Pro is $24/mo billed yearly. For a casual video chat, Substack's own Recording Studio can host guests for free.",
    rows=[
      ("Main job", "Recording remote interviews in studio quality, with each guest recorded locally on their own device; editing, clips and hosting built in.", "Editing audio and video by editing the transcript; its Rooms feature records remote guests straight into a project."),
      ("Free plan", "None. A 14-day free trial of any plan, card required, billed when the trial ends.", "Yes: 60 media minutes a month, 2 hours of remote recording, 720p export with a watermark."),
      ("Paid price", "Pro $24/mo billed yearly ($288) or $35 monthly; Grow $34/mo yearly ($408) or $45 monthly.", "Hobbyist $16/mo billed yearly or $24 monthly; Creator $24/mo yearly or $35 monthly."),
      ("Recording limits", "Pro: 15 hours of separate-track downloads a month; Grow: 20 hours.", "Remote recording: 5 hours a month on Hobbyist, 15 on Creator; up to 10 people in a room. Editing: 10 media hours a month on Hobbyist, 30 on Creator."),
      ("Export", "Up to 4K video and 48kHz audio, no watermark, on Pro.", "1080p on Hobbyist, 4K on Creator, watermark-free on paid plans."),
      ("Best at", "A weekly interview show where a guest's bad Wi-Fi shouldn't ruin the recording.", "Turning an hour of conversation into a tight episode, with filler words and long pauses removed."),
    ],
    body=[
      ("Start with Substack's own recorder", "Before you pay for either, try the Substack Recording Studio. Create a video post, click Record, and you can host guests, share your screen and add a logo; the recording saves to your drafts. If the conversation only needs light trimming, that may be all you need. Substack also lets you co-host a live video with up to two other people, and the recording is saved as a draft post."),
      ("When recording quality matters most", "Riverside's advantage is that each person is recorded on their own device, so a guest's shaky connection doesn't end up in the file. That matters for an interview show you publish every week. The catch is price: there's no free plan, so start the 14-day trial when a real interview is booked, and remember the card is charged when the trial ends."),
      ("When editing matters most", "Most writers starting a Substack podcast spend more time editing than recording. Descript lets you delete a sentence from the transcript to cut it from the audio, remove filler words, and clean up background noise with Studio Sound, and its Rooms feature records the guest into the same project. Its free plan is enough to record and edit a first episode or two."),
      ("Can you use both?", "Yes, and many podcasters do: record in Riverside, then edit in Descript. For a writer adding audio to a newsletter, though, paying for two tools is rarely worth it at the start. Pick the one that solves your bigger problem, recording quality or editing time."),
      ("Our pick", "Start with Descript's free plan if you're testing a Substack podcast or interview series, and move to Hobbyist once you regularly record more than a couple of hours a month. Choose Riverside Pro if you already publish a weekly interview show and want the most reliable recording of remote guests."),
    ],
    sources=[
      ("Riverside pricing (plan cards and FAQ)", "https://riverside.com/pricing"),
      ("Riverside Help Center: Can I try Riverside for free?", "https://support.riverside.com/hc/en-us/articles/22576984609949-Can-I-try-Riverside-for-free"),
      ("Descript pricing (plan cards and comparison table)", "https://www.descript.com/pricing"),
      ("Substack Help: How do I add a video to a Substack post? (updated Dec 9, 2026)", "https://support.substack.com/hc/en-us/articles/4416357212436-How-do-I-add-a-video-to-a-Substack-post"),
      ("Substack Help: Getting started with Live Video on Substack (updated Dec 14, 2026)", "https://support.substack.com/hc/en-us/articles/30316077882516-Getting-started-with-Live-Video-on-Substack"),
    ]),
  dict(slug="taplio-vs-hypefury-substack-linkedin", a="taplio", b="hypefury", checked="2026-12-17",
    title="Taplio vs Hypefury for sharing your Substack on LinkedIn: features, prices and the free option",
    h1="Taplio vs Hypefury for promoting your Substack on LinkedIn",
    desc="Taplio vs Hypefury for Substack writers who promote on LinkedIn: LinkedIn-only vs six platforms, prices in USD ($32 vs $19 a month billed yearly), 7-day trials, automation to avoid, and LinkedIn's own free scheduler.",
    short="Most Substack writers don't need either: LinkedIn's own scheduler is free and takes posts up to 3 months ahead. Pick Hypefury if LinkedIn is one of several places you share your posts: Creator is $19/mo ($190/yr) for LinkedIn, Threads, Bluesky, Instagram, Facebook and TikTok. Pick Taplio only if LinkedIn is your main source of readers and you'll use its analytics, idea library and engagement feeds: it's LinkedIn-only and starts at $39/mo ($32/mo billed yearly).",
    rows=[
      ("Platforms", "LinkedIn only.", "Six: LinkedIn (profile and company pages), Threads, Bluesky, Instagram, Facebook and TikTok. No X posting and no Substack Notes."),
      ("Free option", "No free plan. A 7-day trial with every Pro feature and limited AI use; your plan starts when the trial ends or when you hit the AI limit. Its Chrome extension for LinkedIn works without a plan.", "No free plan. A 7-day trial of the Creator plan, no card needed."),
      ("Price (USD)", "Starter $39/mo monthly or $32/mo billed yearly ($384); Growth $69/mo or $49/mo yearly ($588); Pro $199/mo or $149/mo yearly ($1,788).", "Flexible $6/mo per platform ($60/yr); Creator $19/mo ($190/yr) for all six; Pro $39/mo ($390/yr). Excluding VAT."),
      ("Scheduling", "Calendar and posting goal, drafts in a Kanban view, polls, automatic first comment, and post preview sharing on every plan.", "Automatic scheduling at picked best times, calendar view, CSV bulk upload for LinkedIn, Threads and Bluesky, and LinkedIn PDF carousels."),
      ("Analytics and ideas", "LinkedIn analytics plus a searchable library of 5M+ viral LinkedIn posts on every plan; AI post writing from Growth up (Starter gets limited use of its Ask Taplio assistant).", "Analytics for LinkedIn, Instagram and Threads with your best posts ranked; 20 AI posts a month on Flexible, 300 on Creator."),
      ("Automation", "Engagement feeds (500 comments a month on Growth), auto-replies to comments, and on Pro lead outreach with automated DMs and connection requests.", "Autoplug follow-up comments, Instagram auto-DMs and an Engagement Builder for Threads and Bluesky."),
    ],
    body=[
      ("Start with LinkedIn's free scheduler", "LinkedIn schedules posts on your profile for free. Click Start a post, write it, click the clock icon and pick a time between 10 minutes and 3 months ahead; you can view, edit or reschedule queued posts from the same clock icon. If you share one or two Substack posts a week on LinkedIn, that covers it. Buffer's free plan is the next step if you want LinkedIn and two other channels, Substack Notes among them, on one calendar."),
      ("When Hypefury makes sense", "Hypefury is the cheaper pick when LinkedIn is one stop among several. Write the post once and it adapts drafts for LinkedIn, Threads and Bluesky, and Creator's flat $19/mo covers all six of its platforms. Its own pricing page says Creator costs less than the per-platform Flexible plan from four platforms; for LinkedIn alone, Flexible is $6/mo."),
      ("When Taplio makes sense", "Taplio is built only for LinkedIn and priced for people who get clients or readers there. The useful parts for a writer are the analytics, the library of high-performing LinkedIn posts to study, and the engagement feeds that surface posts worth commenting on. At $32/mo billed yearly for Starter, it only pays off if LinkedIn already sends you a steady share of new subscribers."),
      ("Leave the auto-DMs and auto-connects off", "LinkedIn's User Agreement says members may not use bots or other unauthorized automated methods to add contacts, send messages, or comment on, like or share posts. Taplio's Pro outreach automation and any tool that auto-DMs people who like your post sit close to that line. Scheduling your own posts is fine; let comments and messages come from you."),
      ("Our pick", "Use LinkedIn's built-in scheduler, or Buffer's free plan, if you share a post or two a week. Choose Hypefury if you also post to Threads, Bluesky or Instagram. Choose Taplio Starter only if LinkedIn is your main growth channel and you'll use its analytics and idea library every week."),
    ],
    sources=[
      ("Taplio pricing (plan cards, comparison table and FAQ)", "https://taplio.com/pricing"),
      ("Hypefury pricing (plans, feature table and FAQ)", "https://hypefury.com/pricing"),
      ("LinkedIn Help: Schedule posts", "https://www.linkedin.com/help/linkedin/answer/a1347212"),
      ("LinkedIn User Agreement (effective Nov 3, 2025), section 8.2 Don'ts", "https://www.linkedin.com/legal/user-agreement"),
      ("Buffer pricing", "https://buffer.com/pricing"),
    ]),
  dict(slug="substack-pdf-downloader-vs-substack-press", a="substack-pdf-downloader", b="substack-press", checked="2026-12-19",
    title="Substack PDF Downloader vs Substack Press for exporting Substack posts: Markdown & Notes or free print layouts?",
    h1="Substack PDF Downloader vs Substack Press for exporting Substack posts",
    desc="Substack PDF Downloader vs Substack Press for Substack writers: PDF, Markdown, JSON and Substack Notes export (10 free/day + Pro) vs a 100% free extension for printing or saving bound book and magazine PDFs.",
    short="Pick Substack PDF Downloader if you want Markdown, JSON or plain-text exports for Obsidian, Notion or NotebookLM, or if you need to archive Substack Notes with attachments (free for 10 downloads/day; Pro adds batch archive and cloud sync). Pick Substack Press if you want a completely free, tiny extension with no daily cap to print posts on paper or bind a newsletter into one PDF with a cover and table of contents.",
    rows=[
      ("Price", "Free (10 downloads/day). Pro plans (in-extension upgrade; price not listed publicly) add higher limits, batch archive downloads and cloud sync.", "100% free. No paid tier or in-app purchases listed."),
      ("Output formats", "PDF, Markdown (.md), JSON and Plain Text.", "Print-ready layouts (A5 Book, two-column A4 Magazine, one-column A4 Classic) and Save as PDF."),
      ("Substack Notes support", "Yes — exports Substack Notes with attachments, media and replies.", "No — built for Substack posts and newsletter archives."),
      ("Whole-newsletter export", "Batch archive download on Pro plans, with smart duplicate skipping and optional Google Drive, Dropbox or Yandex Disk sync.", "Included free: enter a newsletter address, pick the issues you want (or select all) and bind them into one document with a cover and table of contents."),
      ("Paid posts & custom domains", "Exports paid/member-only posts you can access in your logged-in browser.", "Prints paid posts in full if you are subscribed (otherwise free preview). Works on substack.com, *.substack.com and custom domains."),
      ("Privacy & footprint", "Developer declares no data collection; browser-based processing. 5.49 MiB (v1.5.0, Dec 18, 2026, 3K users, 4.9 from 78 ratings).", "No account, no sign-up, no tracking; talks only to Substack. 28.46 KiB (v1.1.0, Dec 15, 2026, 12 users, no ratings yet)."),
    ],
    body=[
      ("Two different export jobs", "Both Chrome extensions turn Substack posts into clean files without web clutter like subscribe boxes and buttons, and both work inside your logged-in browser session so you can export paid posts you already have access to. Where they split is what you plan to do with the file afterward."),
      ("When Substack PDF Downloader is the better fit", "If you are backing up your writing into a knowledge base (Obsidian, Notion, Logseq), feeding past posts into NotebookLM for research, or archiving your best Substack Notes with media intact, Substack PDF Downloader is the one built for it. Its Markdown and JSON outputs save hours of cleanup compared with copying from a browser, and 10 free downloads a day covers occasional exports. The main catch is that Pro pricing is not published on its Chrome Web Store listing or website, so check the in-extension price before relying on batch archive downloads."),
      ("When Substack Press is the cleaner choice", "If you want to proofread a long essay on paper, hand a reader a clean bound PDF of your best free issues, or avoid daily caps and upsells altogether, Substack Press does that for free in a 28 KiB extension. Its A5 book and two-column magazine layouts, cover page and automatic table of contents are built specifically for reading rather than pasting into another app."),
      ("Our pick", "Use Substack Press if you want free print layouts or a single bound PDF of your posts with a cover and table of contents. Use Substack PDF Downloader if you need Markdown, JSON, plain text or Substack Notes exports — and stick to the 10/day free tier unless you actually need automated full-archive sync."),
    ],
    sources=[
      ("Substack PDF Downloader Chrome Web Store listing (v1.5.0, Dec 18, 2026)", "https://chromewebstore.google.com/detail/substack-pdf-downloader-e/nmdgbflelkmbjonflhecblchpglckegk"),
      ("Neo Cortex: Substack PDF Downloader product page", "https://neocortexai.in/substack-pdf-downloader"),
      ("Substack Press Chrome Web Store listing (v1.1.0, Dec 15, 2026)", "https://chromewebstore.google.com/detail/substack-press/egnglokocbjadbmecmohjaachbbacabi"),
    ]),
  dict(slug="substack-exporter-vs-substack-pdf-downloader", a="substack-exporter", b="substack-pdf-downloader", also=("stackscraper",), checked="2026-12-21",
    title="Substack Exporter vs Substack PDF Downloader: full-archive Markdown and EPUB, or quick PDF and Notes downloads?",
    h1="Substack Exporter vs Substack PDF Downloader for backing up Substack posts",
    desc="Substack Exporter vs Substack PDF Downloader for Substack writers: free limits (100 records per task vs 10 downloads a day), Markdown, EPUB, PDF and Notes export, chat threads, browsers and paid plans, and which to pick for a backup.",
    short="Pick Substack Exporter if you want a whole publication saved as Markdown with frontmatter for Obsidian or Notion, or as one EPUB for a Kindle or Kobo (free up to 100 records per task; Pro $19.99 one-time for unlimited records, EPUB, PDF and offline images). Pick Substack PDF Downloader if you mostly save single posts as clean PDFs, or want Substack Notes saved with their attachments and media (free for 10 downloads a day; Pro adds batch archive downloads and cloud sync, price not published).",
    rows=[
      ("Free plan", "Markdown, HTML and CSV exports, up to 100 records per task, one export at a time, including paid posts you subscribe to.", "10 downloads per day."),
      ("Paid plan", "Pro $19.99 one-time lifetime license: unlimited records per task, EPUB and PDF export, offline image bundling, unlimited concurrent tasks.", "Pro plans add higher limits, batch archive downloads with duplicate skipping, and Google Drive, Dropbox or Yandex Disk sync. The price is not listed on its Chrome Web Store page or website."),
      ("Whole-publication export", "Yes, on the free tier within the 100-record limit; unlimited on Pro. Walks the archive and saves one Markdown file per post with a metadata index.", "Batch archive download is a Pro feature."),
      ("Output formats", "Markdown (YAML frontmatter), HTML, CSV; EPUB and PDF on Pro.", "PDF, Markdown (.md), JSON and plain text."),
      ("Substack Notes", "Exports public Notes by handle.", "Exports Substack Notes with attachments, media and replies."),
      ("Comments and chat threads", "Comment trees and subscriber chat threads to CSV. For chat threads with nested replies saved as JSON or Markdown, see Stackscraper.", "Focused on posts and Notes."),
      ("Browsers", "Chrome, Edge and Firefox, including Edge and Firefox on Android. No Safari.", "Chrome."),
      ("Custom domains", "Yes; it detects Substack publications on their own domains.", "Exports paid and private content you can access in your logged-in browser."),
      ("Size and uptake (Chrome Web Store, Dec 21, 2026)", "v0.0.19, updated Dec 18, 2026, 122 users, 5.0 from 2 ratings.", "v1.5.0, updated Dec 18, 2026, 3,000 users, 4.9 from 78 ratings."),
    ],
    body=[
      ("Two different backup habits", "Both are browser extensions that save Substack content to your own computer, and both work inside your logged-in browser session, so paid posts you already have access to come out in full. Neither gets around a paywall for publications you don't subscribe to. The difference is how you back up: one publication at a time as a complete archive, or one post at a time as you read or publish."),
      ("When Substack Exporter is the better fit", "If you want your whole archive in a folder you control, Substack Exporter is built for that. It walks a publication's archive and saves each post as Markdown with YAML frontmatter (title, subtitle, date, URL and word count), which imports cleanly into Obsidian or Notion. Pro adds a single chronological EPUB for reading on a Kindle or Kobo, PDF export and images bundled for offline reading. It also saves comment trees, subscriber chat threads, Notes and your subscriptions to CSV, and it pauses and resumes by itself when Substack rate-limits it. The $19.99 one-time Pro price is published and avoids a subscription."),
      ("When Substack PDF Downloader is the better fit", "If you mostly want a clean PDF of one post to proofread, print or keep, or you save Substack Notes and want their images and replies kept, Substack PDF Downloader is quicker: open the post or Note, click the floating download button, and the file saves. It also offers JSON and plain text. It is the more established of the two, with 3,000 users and 78 ratings. The catch is that whole-archive downloads and cloud sync need Pro, and Pro's price isn't published before you install it."),
      ("Our pick", "For a full backup of your own publication as Markdown, start with Substack Exporter's free tier and pay the $19.99 once if your archive is over 100 posts or you want an EPUB. For occasional single-post PDFs or saving Notes with media, Substack PDF Downloader's 10 free downloads a day are enough for most writers. Either way, also run Substack's own export (Settings, then Exports) and keep the subscriber CSV, because no extension replaces the official subscriber list."),
    ],
    sources=[
      ("Substack Exporter official site (pricing cards and FAQ)", "https://store.rxliuli.com/extensions/substack-exporter/"),
      ("Substack Exporter Chrome Web Store listing (v0.0.19, Dec 18, 2026)", "https://chromewebstore.google.com/detail/substack-exporter-posts-t/kdjgakdlfmnannlinagjaegihjbfehom"),
      ("Substack PDF Downloader Chrome Web Store listing (v1.5.0, Dec 18, 2026)", "https://chromewebstore.google.com/detail/substack-pdf-downloader-e/nmdgbflelkmbjonflhecblchpglckegk"),
      ("Neo Cortex: Substack PDF Downloader product page", "https://neocortexai.in/substack-pdf-downloader"),
    ]),
  dict(slug="substat-vs-substack-control-center", a="substat", b="substack-control-center", also=("stackstats",), checked="2026-12-22",
    title="SubStat vs Substack Control Center: which one-time-payment Substack analytics extension?",
    h1="SubStat vs Substack Control Center for Substack analytics",
    desc="SubStat vs Substack Control Center for Substack writers: free tiers and trials, one-time prices ($49 vs $25), unsubscribes per email, upgrade candidates, Notes and revenue stats, refunds, browsers and which to pick.",
    short="Pick SubStat if you want to know which emails lose subscribers and which free readers look ready to pay: it reports unsubscribes in the 24 hours after each email, builds reader segments in your Substack and shows paid subscribers who cancelled but still have access (7 days of the full dashboard free, then a limited free tier; $49 one-time, no refunds). Pick Substack Control Center if you want a cheaper, simpler one-tab view of which posts and Notes brought subscribers, where subscribers came from and what paid subscribers pay you ($25 one-time, 30-day refund).",
    rows=[
      ("Price", "Free: 7 days with the full dashboard, then the report on your latest post plus one more full report a week, Momentum cards, alerts and the daily AI prompt. Full: $49 one-time, 12 months of updates, up to 3 browsers.", "$25 one-time, lifetime updates. Also in an $89 Growth Bundle with Substack Pro Studio."),
      ("Free trial or refund", "7 full days free, no card. No refunds; the maker points to the 7 days before paying.", "No trial listed. 30-day money-back guarantee."),
      ("Where it runs", "Chrome extension that adds its views inside your Substack dashboard. Desktop Chrome, Edge or Brave.", "Chrome extension that opens your posts, Notes, subscribers and revenue in one tab. Works on custom domains."),
      ("Unsubscribes", "Unsubscribes in the 24 hours after each email, compared with your usual email, so you can see which emails cost you readers.", "Weekly growth heat map including paid subscribers who lapsed; drifting-reader filter for people who haven't opened in a month."),
      ("Paid subscribers and revenue", "Money view: how much paid subscribers read, why they cancel, which plan lasts longest, how many still pay after 6 months, and paid subscribers who cancelled but still have access.", "Monthly revenue and earnings to date from what people actually paid, a new-payers chart, and paid subscribers counted as Substack counts them (monthly, annual, founding, gifts, comps)."),
      ("Readers to act on", "One-click segments created in your Substack: upgrade candidates, people who pay but rarely open, people about to leave, dormant readers. Suggests which newsletters to collaborate with.", "Drifting and Clicked filters in its subscriber list."),
      ("Notes", "Momentum cards that open Notes prefilled to thank recommending newsletters or welcome new readers; you press Post.", "Impressions, new people reached and new subscribers for your newest 300 Notes, sorted into five kinds."),
      ("AI help", "Sets up a question with your numbers for ChatGPT, Claude or Gemini; full version exports stats as CSV for AI.", "CSV exports of Notes, posts and subscribers; the maker points to StackContacts Studio for asking Claude about stats."),
      ("Size and uptake", "Chrome Web Store v1.0.2, updated Dec 19, 2026, 39 users, 5.0 from 3 ratings.", "Sold on Gumroad (170+ writers have bought it, per its page on Dec 22, 2026); download version 1.2.0."),
    ],
    body=[
      ("Two one-time-price dashboards with different questions", "Both are Chrome extensions that read your Substack stats through the session you're already logged in to, and both are paid once rather than monthly. They answer different questions. Substack Control Center is built to show what happened: which posts and Notes brought subscribers, where subscribers came from, and what paid subscribers pay you. SubStat leans toward what to do next: which emails lost readers, which free readers look ready to upgrade, and which paid subscribers are slipping away."),
      ("When SubStat is the better fit", "If you send regularly and want to protect the list you have, SubStat's per-post reports compare each email with your usual one, including how many people unsubscribed in the next 24 hours. Its Readers view creates segments in your own Substack, such as upgrade candidates or dormant readers, so you can email just those people, and its Money view shows paid subscribers who already cancelled but still have access. It also prepares prompts with your numbers for ChatGPT, Claude or Gemini. The full dashboard is free for 7 days; after that the free tier keeps the latest post report, one more full report a week and a few extras. There are no refunds, and it is very new (39 users)."),
      ("When Substack Control Center is the better fit", "If you want one clear tab that pulls Notes, posts, subscribers and revenue together, Control Center is cheaper at $25 once and gives you 30 days to ask for a refund. It shows impressions and subscribers for your newest 300 Notes, sorts posts by what they did, lists subscribers by channel and exports Notes, posts and subscribers to CSV. It works on custom domains. It is less focused on unsubscribes after each email and doesn't create reader segments for you."),
      ("Our pick", "Start with Substack's own Stats, then use SubStat's 7 free days if your main questions are about unsubscribes and upgrades, and decide before the trial ends, since there are no refunds. Choose Substack Control Center if you want the cheaper overview of posts, Notes, sources and revenue, with a refund window. If you want deeper retention and cohort analysis from your own exports on your computer, see StackStats."),
    ],
    sources=[
      ("SubStat official site (pricing cards and FAQ)", "https://escribirycobrar.com/substat/en/"),
      ("SubStat Chrome Web Store listing (v1.0.2, Dec 19, 2026)", "https://chromewebstore.google.com/detail/substat-%C2%B7-substack-analyt/gnffigeekbpggkdfodbbaaofkhfmeoii"),
      ("Substack Control Center Gumroad product page ($25)", "https://finntropy.gumroad.com/l/substack_control_center"),
    ]),
  dict(slug="auphonic-vs-adobe-podcast-substack", a="auphonic", b="adobe-podcast", also=("audacity", "descript"), checked="2026-12-23",
    title="Auphonic vs Adobe Podcast for Substack audio and voiceovers",
    h1="Auphonic vs Adobe Podcast for Substack audio",
    desc="Auphonic vs Adobe Podcast for cleaning up Substack voiceovers and podcast episodes: free limits (2 hours/mo with jingle vs 1 hour/day), one-time credits vs Firefly Pro, multitrack mixdown and loudness.",
    short="Pick Adobe Podcast Free if you just want to clean up a single-speaker voiceover quickly with no jingle (up to 30 minutes per file, 1 hour a day). Pick Auphonic if you record interviews or podcasts and want automatic speaker leveling, loudness specs, filler-word cutting or multitrack mixdown — or pay-as-you-go one-time credits ($12 for 5 hours, no subscription) instead of Adobe's Firefly Pro bundle.",
    rows=[
      ("Free plan", "2 hours/month of processed audio (adds an Auphonic jingle to free productions; unused hours don't roll over).", "Enhance Speech free: audio only, one file at a time, up to 30 minutes and 500 MB per file, 1 hour/day. Studio: 2 project downloads/day. No jingle."),
      ("Paid pricing", "One-time credits (never expire): 5 hrs $12, 10 hrs $23, 25 hrs $55. Recurring: S $13/mo ($11/mo yearly) for 9 hrs/mo, M $30/mo ($25/mo yearly) for 21 hrs/mo.", "No standalone Podcast Premium plan for new customers since Aug 30, 2026; premium features come bundled in Adobe Firefly Pro."),
      ("Core strength", "Full post-production pipeline: noise/reverb reduction, intelligent leveler, de-esser/de-plosive, loudness normalization, silence and filler-word cutting.", "One-click AI voice cleanup (Enhance Speech) that makes a rough room or laptop mic sound studio-recorded."),
      ("Multitrack interviews", "Yes: multitrack mixdown with automatic ducking, noise gate and mic-bleed removal.", "Enhance Speech free processes one audio file at a time; not a multitrack mixdown engine."),
      ("File & billing limits", "3-minute minimum billed per production; processes both audio and video inputs and outputs MP3, AAC and podcast formats.", "Free Enhance Speech caps each upload at 30 minutes and 500 MB, 1 hour total per day; video and bulk uploads require Firefly Pro."),
      ("Best for", "Substack podcasters, multi-guest interviews, and writers who publish occasional episodes and prefer one-time credits over a subscription.", "Solo writers reading a weekly post aloud who want clean speech in two minutes for $0."),
    ],
    body=[
      ("What problem each tool actually solves", "Substack lets you attach audio voiceovers and host a full podcast RSS feed, but it does not clean up your raw recording. Both Auphonic and Adobe Podcast sit between your microphone and your Substack upload, taking a messy home recording and making it pleasant to listen to in earbuds — without learning a DAW like Audacity."),
      ("When Adobe Podcast Free is enough", "If you're a solo writer reading a 10- to 25-minute newsletter post aloud once a week, Adobe Podcast's free Enhance Speech is hard to beat. Upload one MP3 or WAV (up to 30 minutes and 500 MB), wait a couple of minutes, and download clean voice audio with no watermark or jingle. Because Adobe stopped selling standalone Podcast Premium on Aug 30, 2026 and folded it into Firefly Pro, most solo writers should stay on the free tier."),
      ("When Auphonic is worth it", "Once your episodes run past 30 minutes, include a guest on a second track, or mix intro music with speech, Adobe's free tier runs out of room. Auphonic handles the whole mastering chain automatically: leveling quiet and loud speakers, hitting podcast loudness targets, reducing reverb, removing mic bleed across multiple tracks, and optionally trimming pauses and filler words. Its free 2 hours/month is great for testing (though it adds an Auphonic jingle), and a $12 pack of 5 one-time hours removes the jingle with no monthly bill."),
      ("Our pick", "Reading weekly posts solo under 30 minutes: start with Adobe Podcast Free. Running an interview podcast, mixing intro music, or publishing longer episodes without paying for Adobe Firefly Pro: use Auphonic, and buy a $12 five-hour one-time credit pack when you outgrow the free tier."),
    ],
    sources=[
      ("Auphonic pricing (USD recurring and one-time credits)", "https://auphonic.com/pricing"),
      ("Auphonic Pricing FAQ (2h free, 3-min minimum, credit rules)", "https://auphonic.com/help/web/pricing_faq.html"),
      ("Adobe Podcast", "https://podcast.adobe.com/"),
    ]),
  dict(slug="subshack-vs-plotstack-substack-analytics", a="subshack", b="plotstack", checked="2026-12-30",
    title="Subshack vs PlotStack for Substack analytics: local dashboard or profile audit and growth tools?",
    h1="Subshack vs PlotStack for Substack analytics",
    desc="Subshack vs PlotStack for Substack writers: free local-only Chrome dashboard vs Chrome/Firefox extension with a no-signup profile audit, Note format rankings and paid tiers ($19 and $49/mo).",
    short="Pick PlotStack if you want a completely free, local-only Chrome dashboard with no server, no account and clean CSV/PNG exports (for *.substack.com publications). Pick Subshack if you use Firefox, want a quick public profile audit out of 100 without signing up, or want Note format rankings and optional welcome-message campaigns alongside your stats.",
    rows=[
      ("Price", "Free ($0: profile audit, Notes stats, audience and campaigns; 1 publication, 2 active campaigns, 3 custom segments); Growth $19/mo; Pro $49/mo. (As of Dec 30, 2026, Subshack says paid plans open soon and nothing is charged until then.)", "Free. No paid tier or in-app purchases listed; maker says his newsletter tools will stay free."),
      ("Browsers", "Chrome, Firefox, Edge, Brave and Arc.", "Chrome (and Chromium browsers via Chrome Web Store)."),
      ("Domain support", "Works on your logged-in Substack account and public profiles.", "Supports *.substack.com publications; custom domains are not supported yet."),
      ("What it measures", "Notes ranked by subscribers gained, subscribers per 1,000 impressions, opens and clicks as people counts, best Note formats vs your baseline, plus a 17-check public profile audit out of 100.", "Seven views (Overview, Audience, Growth, Notes, plus findings) pulling subscribers, open rate, clicks, acquisition sources, cohort retention and attributed signups into one dashboard."),
      ("Automation & messaging", "Never posts Notes or articles. Optional welcome-message campaigns and reply sorting stay off unless you turn them on, with daily limits.", "Read-only. Never sends messages or posts anything."),
      ("Privacy & storage", "Stats computed in your browser from your Substack session; private cloud backup to your Subshack account is on by default for new users and can be turned off in Settings.", "No server, no account, no telemetry. All metrics stay in your browser; paid/revenue figures are hidden by default for screenshots."),
    ],
    body=[
      ("Both beat Substack's scattered screens, in different ways", "Substack spreads your numbers across Stats, Growth, Posts and individual Notes. Both PlotStack and Subshack read your logged-in browser session to pull those numbers into one view without asking for your Substack password. Neither posts Notes or articles for you."),
      ("When PlotStack is the cleaner choice", "PlotStack is for writers who want strict privacy and zero upsells. There is no PlotStack server, no account to create and no telemetry, and it exports any view or card as PNG (with revenue numbers hidden by default) or CSV. The main catch is that it only supports *.substack.com addresses right now, not custom domains, and because it reads Substack's undocumented internal endpoints, updates can break when Substack changes its dashboard."),
      ("When Subshack is the better fit", "Subshack adds two things PlotStack skips: a free, no-signup public profile audit (17 weighted checks across positioning, conversion, brand, activity and SEO) and Note-format analysis that shows which formats bring subscribers per 1,000 impressions. It also supports Firefox and adds optional welcome-message campaigns. Be aware that its homepage now lists Growth ($19/mo) and Pro ($49/mo) tiers above the free plan, and its cross-device cloud backup is on by default unless you switch it off in Settings."),
      ("Our pick", "Start with Subshack's free web profile audit even if you never install an extension. For ongoing analytics, pick PlotStack if you publish on *.substack.com and want a 100% free, local-only dashboard; pick Subshack's free tier if you use Firefox, publish on a custom domain, or want Note-format rankings and reply tracking."),
    ],
    sources=[
      ("Subshack homepage, pricing cards and FAQ", "https://www.subshack.pro/"),
      ("PlotStack Chrome Web Store listing (v1.6.0, updated Oct 24, 2026)", "https://chromewebstore.google.com/detail/plotstack-%E2%80%94-newsletter-an/odcgiilenioilmnaimbcaamocnmhhaib"),
    ]),
  dict(slug="loom-vs-descript-substack-video", a="loom", b="descript", checked="2026-11-27",
    title="Loom vs Descript for Substack video: quick screen recordings or edited video posts",
    h1="Loom vs Descript for recording Substack video",
    desc="Loom vs Descript for Substack writers: free plan limits (5-minute recordings vs 60 media minutes), downloading files to upload to Substack, paid prices in USD, and when Substack's own free Recording Studio is enough.",
    short="Try Substack's own Recording Studio first: it's free, records your screen and camera, and the video lands straight in your post. Pick Loom for quick screen walkthroughs you share as a link (free plan: 5-minute recordings, 25 videos). Pick Descript if you want to edit the video before it goes on Substack: you cut it by editing the transcript, and its free plan exports a watermarked 720p file you can upload.",
    rows=[
      ("Main job", "Fast screen and camera recordings shared as a link, with comments, reactions and transcripts.", "Recording and editing audio and video by editing the transcript, with a built-in screen recorder."),
      ("Free plan", "Starter: 25 videos per person, 5-minute recordings, up to 720p.", "60 media minutes a month, 720p export with a watermark."),
      ("Getting a file to upload to Substack", "Its pricing page lists uploading and downloading videos as a Business feature.", "Export the finished video and upload it in Substack's editor (free plan exports carry a watermark)."),
      ("Paid price (USD)", "Business $18 per user/mo, Business + AI $24 per user/mo on monthly billing; up to 17% off yearly.", "Hobbyist $16/mo billed annually or $24 monthly (1080p, no watermark); Creator $24/mo annually or $35 monthly."),
      ("Editing", "Business adds trimming and stitching; Business + AI adds filler-word and silence removal and editing by transcript.", "Full transcript-based editing, Studio Sound and filler-word removal (AI tools are limited on the free plan)."),
      ("Best at", "A two-minute how-to or tool walkthrough you link from a post or send to one reader.", "A video or podcast post you want trimmed and cleaned up before you publish it."),
    ],
    body=[
      ("Start with Substack's own recorder", "Substack can record video for you. Create a video post (or add a video to an article with the camera icon), click Record, and you're in the Substack Recording Studio, which can share your screen, host guests and add a logo. The video lands in your draft with an AI transcript, and Substack takes uploads up to a recommended 20 GB in MP4, MOV and other common formats. If you only need to talk to camera or walk through your screen, you may not need either tool."),
      ("When Loom fits", "Loom is the quickest way to record a short screen walkthrough and share it as a link: show readers how you set up a tool, answer one subscriber's question with a video, or give a sponsor a tour. The free plan stops each recording at 5 minutes and keeps 25 videos. Because its pricing page puts downloading under Business, Loom works best when a link is all you need, not a file for Substack."),
      ("When Descript fits", "If the video is the post, Descript gives you more control: delete words from the transcript to cut them from the video, remove filler words, and clean up the sound before you upload the file to Substack. The free plan is fine for testing, but its 720p exports carry a watermark, so plan on Hobbyist if you publish video regularly."),
      ("Our pick", "Use Substack's Recording Studio for straightforward video posts. Add Loom's free plan if you often answer questions with a short screen recording. Choose Descript when you want an edited, cleaned-up video or podcast on Substack."),
    ],
    sources=[
      ("Loom pricing", "https://www.loom.com/pricing"),
      ("Descript pricing", "https://www.descript.com/pricing"),
      ("Substack Help: How do I add a video to a Substack post?", "https://support.substack.com/hc/en-us/articles/4416357212436-How-do-I-add-a-video-to-a-Substack-post"),
    ]),
  dict(slug="ia-writer-vs-ulysses-substack", a="ia-writer", b="ulysses", checked="2026-11-25",
    title="iA Writer vs Ulysses for Substack writers: one-time price or subscription, and getting drafts into Substack",
    h1="iA Writer vs Ulysses for drafting Substack posts",
    desc="iA Writer vs Ulysses for Substack writers: one-time per-platform price ($39.99-$49.99) vs $39.99/yr subscription, Windows and Apple support, and which one copies a draft into Substack cleanly.",
    short="Pick iA Writer if you want to pay once ($49.99 Mac, $39.99 Windows, $49.99 iPhone and iPad) and like a bare, focused page, including on Windows. Pick Ulysses ($39.99/yr or $5.99/mo, Apple devices only) if you want one synced library for every draft and a built-in Copy for Substack option that keeps most formatting and footnotes when you paste. Neither publishes straight to Substack.",
    rows=[
      ("Price (USD)", "One-time per platform: Mac $49.99, Windows $39.99, iPhone and iPad $49.99 (one App Store purchase). Major updates may cost extra. 20% education discount on Mac and Windows.", "Subscription: $39.99/yr or $5.99/mo (U.S. prices). Covers Mac, iPad and iPhone. Reduced student pricing."),
      ("Free trial", "7 days on Mac and Windows, no credit card.", "Free, fully functional trial on all devices."),
      ("Platforms", "Mac, Windows, iPhone, iPad; Android by subscription on Google Play. No Linux.", "Mac, iPad and iPhone only (macOS 15.4 or later)."),
      ("Getting a draft into Substack", "No Substack publishing. Copy your draft into Substack's editor and check the formatting there.", "Quick Export, then Services, then Substack copies a Substack-ready version: most formatting and footnotes survive; tables and videos become placeholders and only images with URLs come across."),
      ("One-click publishing", "Sends a draft to WordPress, Ghost, Micro.blog or any Micropub site (Mac, iPhone and iPad).", "Publishes to WordPress, Ghost and Micro.blog (its home page also lists Medium)."),
      ("Editing help", "Focus Mode and Style Check (flags fillers and clichés on your device, no rewriting).", "Built-in grammar and style check in 20+ languages, plus word and character goals."),
    ],
    body=[
      ("Do you need either?", "Substack's own editor and Google Docs are free and work fine for drafting. A writing app earns its price when you write most days and want a calm place to draft, keep every post and idea in one library, and stop losing drafts across tabs. If that's not you, skip both."),
      ("Paying once vs paying yearly", "iA Writer costs $49.99 once on a Mac, while Ulysses costs $39.99 every year, so iA Writer is cheaper from the second year on if you write on one platform. If you use a Mac and an iPhone, iA Writer is two purchases ($99.98) against one Ulysses subscription that covers all your Apple devices. iA says major updates may cost extra, so a one-time purchase isn't lifetime."),
      ("Moving a draft into Substack", "This is the practical difference for Substack writers. Ulysses added a Copy for Substack option in late 2025: open Quick Export (Command-6 on Mac), choose Services, then Substack, and paste into a new Substack post. Most formatting and footnotes carry over, but add images, tables and videos in Substack's editor. With iA Writer you copy the text across yourself and fix headings, links and images in Substack. Either way, preview the post and send yourself a test email before publishing."),
      ("Windows or Apple", "Ulysses is Apple-only. If you write on a Windows PC, iA Writer is the one of these two that works for you."),
      ("Our pick", "Windows users and anyone who hates subscriptions: iA Writer. Apple users who draft on several devices and want the cleanest paste into Substack: Ulysses, starting with its free trial."),
    ],
    sources=[
      ("iA Writer pricing (USD)", "https://ia.net/writer/pricing"),
      ("iA Writer support: Blog Publishing (Mac)", "https://ia.net/writer/support/preview/blog/publish-to-blogging-platforms-mac"),
      ("Ulysses pricing (U.S.)", "https://ulysses.app/pricing"),
      ("Ulysses Help: Quick Export (Publishing to Substack and Basecamp)", "https://help.ulysses.app/general/quick-export"),
      ("Ulysses Help: Publishing", "https://help.ulysses.app/publishing"),
      ("Ulysses on the Mac App Store", "https://apps.apple.com/us/app/ulysses/id1225570693"),
    ]),
  dict(slug="gumroad-vs-ko-fi-substack", a="gumroad", b="ko-fi", checked="2026-11-30",
    title="Gumroad vs Ko-fi for Substack writers: fees for tips, ebooks and memberships",
    h1="Gumroad vs Ko-fi for Substack writers",
    desc="Gumroad vs Ko-fi for Substack writers: what each charges on tips, digital products and memberships, who handles sales tax, and which to pair with your newsletter.",
    short="Pick Ko-fi if you mainly want a tip jar next to your Substack: one-off tips are fee-free on Ko-fi Free (you pay only PayPal or Stripe fees). Pick Gumroad if you're selling an ebook, template or guide and want sales tax handled for you; it costs more per sale but acts as merchant of record.",
    rows=[
      ("Monthly cost", "None.", "None on Ko-fi Free or Standard. Ko-fi Gold is an optional fixed monthly fee for 0% service fees (price not shown on its page)."),
      ("One-off tips", "Not what it's built for.", "0% service fee on Ko-fi Free; 5% in Standard mode, which new accounts start in. Switch it in Settings > Payment."),
      ("Digital product sales", "10% + $0.50 per sale through your profile or direct links; 30% when a buyer finds you through Gumroad Discover.", "5% on Ko-fi Shop sales."),
      ("Memberships", "Supported, at the same per-transaction fees.", "5% on membership tiers and monthly tips."),
      ("Payment processing", "On top of the 10% + $0.50 on direct sales: card processing 2.9% + $0.30, or PayPal fees (Gumroad Help Center; corrected 2026-11-30, this row used to say processing was included). Discover sales at 30% include processing.", "PayPal or Stripe fees on top, usually around 3% + $0.30. Money goes straight to your own account."),
      ("Sales tax", "Gumroad is merchant of record and collects and remits sales tax for you (since Jan 1, 2025).", "Payments go to your own PayPal or Stripe account; check what tax obligations that leaves you with."),
    ],
    body=[
      ("How each fits next to a Substack", "Substack already handles paid subscriptions, so neither tool should replace that. Ko-fi works as the low-commitment option for readers who want to say thanks without subscribing. Gumroad works for a one-time product, like a guide built from your best posts, that you link at the bottom of a newsletter."),
      ("Do the fee math on a real price", "On a $10 ebook sold through a direct link, Gumroad's fee is $1.50 (10% + $0.50), and card processing adds about $0.59 (2.9% + $0.30), so you keep about $7.91. On Ko-fi Shop the service fee is $0.50 (5%), plus your PayPal or Stripe fee, often around $0.60 on $10, so you keep about $8.90. Ko-fi keeps more of each sale; Gumroad's extra cost buys sales tax handling and a buyer checkout many readers already know."),
      ("Watch Ko-fi's default mode", "Ko-fi says new creators now start with everything unlocked, which means a 5% fee on one-time tips too. If tips are all you need, turn Standard mode off in Settings > Payment and tips go back to 0% service fees."),
      ("Our pick", "Tip jar only: Ko-fi Free. Selling one or two digital products and you don't want to think about tax: Gumroad. Plenty of writers use both, Ko-fi for thanks and Gumroad for the product."),
    ],
    sources=[
      ("Gumroad pricing", "https://gumroad.com/pricing"),
      ("Gumroad Help Center: Gumroad's fees", "https://gumroad.com/help/article/66-gumroads-fees"),
      ("Ko-fi Help: Does Ko-fi take a fee?", "https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee"),
      ("Ko-fi Gold", "https://ko-fi.com/gold"),
      ("Ko-fi Shop", "https://ko-fi.com/shop/"),
    ]),
  dict(slug="gumroad-vs-payhip-substack", a="gumroad", b="payhip", checked="2026-11-30",
    title="Gumroad vs Payhip for Substack writers: fees on ebooks, templates and courses",
    h1="Gumroad vs Payhip for Substack writers",
    desc="Gumroad vs Payhip for selling an ebook or template to your Substack readers: 10% + $0.50 vs 5% per sale, card fees, sales tax, payouts, and a worked $10 ebook example.",
    short="Pick Payhip if you want to keep more of each sale: its free plan takes 5% plus PayPal or Stripe fees, so a $10 ebook leaves you about $8.91, against about $7.91 on Gumroad. Pick Gumroad if you want it to act as merchant of record for sales tax worldwide, or if you already have buyers there.",
    rows=[
      ("Monthly cost", "None.", "None on Free Forever. Plus $29/mo, Pro $99/mo."),
      ("Fee per sale", "10% + $0.50 on direct sales (your profile or links); 30% through Gumroad Discover. Drops to 5% + $0.50 for the rest of a month once your paid sales pass $20,000.", "5% on Free Forever, 2% on Plus, 0% on Pro."),
      ("Card and PayPal fees", "On top for direct sales: card processing 2.9% + $0.30, or PayPal fees. Discover's 30% includes processing.", "On top on every plan, at PayPal's or Stripe's standard rates (Stripe's US card rate is 2.9% + $0.30)."),
      ("Kept on a $10 ebook (US card)", "About $7.91 ($1.50 fee + about $0.59 processing).", "About $8.91 on Free ($0.50 fee + about $0.59 processing); about $9.21 on Plus before the $29 monthly fee."),
      ("Sales tax and VAT", "Merchant of record since Jan 1, 2025: collects and remits sales tax where it has obligations, worldwide.", "Says it calculates, collects and remits US and Canadian sales tax and EU/UK VAT for you."),
      ("What you can sell", "Digital products, ebooks, courses, tutorials and memberships.", "Digital downloads, courses, coaching, memberships and subscriptions, software and physical products; same features on every plan."),
      ("Getting paid", "Direct deposit or PayPal, depending on your country.", "Deposited to your PayPal or Stripe account right after each sale."),
    ],
    body=[
      ("Where a shop fits next to Substack", "Substack already runs your paid subscriptions, so the job here is a one-time product: a guide built from your best posts, a template you use yourself, a short course. Link it at the bottom of related posts and on your About page. Avoid selling a second monthly membership on either platform; it splits the readers who would otherwise upgrade to your paid tier."),
      ("The fee math", "On a $10 ebook bought with a US card, Gumroad takes $1.50 (10% + $0.50) and card processing takes about $0.59, so you keep about $7.91. Payhip's free plan takes $0.50 (5%) plus the same processing, so you keep about $8.91. Ten sales a month is a $10 difference; a hundred is $100. Payhip Plus ($29/mo, 2%) only beats its free plan once you sell more than about $967 a month, and Pro ($99/mo, 0%) beats Free above about $1,980 a month."),
      ("Taxes", "Both take sales tax off your plate in the places most Substack readers live. Gumroad goes further as merchant of record worldwide. Payhip names the US, Canada, the UK and the EU. Neither handles your income tax."),
      ("Our pick", "Starting out, or selling one product a few times a month: Payhip Free keeps more per sale and costs nothing to set up. Already on Gumroad with buyers and reviews there, or selling a lot internationally: staying on Gumroad is reasonable, just price with its real fee in mind. Tips instead of products: see Ko-fi vs Buy Me a Coffee."),
    ],
    sources=[
      ("Gumroad pricing", "https://gumroad.com/pricing"),
      ("Gumroad Help Center: Gumroad's fees", "https://gumroad.com/help/article/66-gumroads-fees"),
      ("Payhip pricing (plans and FAQ)", "https://payhip.com/pricing"),
      ("Payhip features (tax compliance, what you can sell)", "https://payhip.com/features"),
      ("Stripe pricing (US card rate)", "https://stripe.com/pricing"),
    ]),
  dict(slug="calendly-vs-cal-com-substack", a="calendly", b="cal-com", checked="2026-12-01",
    title="Calendly vs Cal.com for Substack writers: free booking links for interviews and consults",
    h1="Calendly vs Cal.com for Substack writers",
    desc="Calendly vs Cal.com for booking interview calls, collab chats and paid consults: what each free plan allows, when you need to pay, and prices per seat.",
    short="Pick Cal.com if you want several kinds of call or paid consults without paying: its free plan has unlimited booking links and takes Stripe or PayPal payment. Pick Calendly if one booking link is enough and you prefer its polish; its free plan allows one event type, and payments, reminders and more call types start at $10 a seat a month billed yearly.",
    rows=[
      ("Free plan", "Free forever: one event type, one calendar connection, unlimited one-on-one meetings, customizable booking page.", "Free forever for one user: unlimited booking links and calendar connections, unlimited meetings, email and SMS notifications."),
      ("Several types of call", "Needs Standard (unlimited event types).", "Included free."),
      ("Taking payment for a call", "Stripe or PayPal at booking from Standard up.", "Stripe or PayPal listed among the free plan's features."),
      ("First paid plan", "Standard $10/seat/mo billed yearly or $12 monthly.", "Teams $12/user/mo billed yearly (Cal.com says yearly saves 25%); mainly for shared team scheduling."),
      ("Branding", "Removing Calendly branding is a paid feature.", "Removing Cal.com branding comes with Teams."),
      ("Guests", "Invitees don't need a seat or an account.", "Guests pick a time from your booking link."),
    ],
    body=[
      ("Why a Substack writer needs one at all", "Substack has no booking feature. The common uses are interviewing another writer or an expert for a post, a 15-minute call to set up a collab or recommendation swap, and paid one-on-one consults for readers. A booking link replaces the back-and-forth emails about times and time zones."),
      ("If one link is enough", "For a single \"20-minute interview\" call, both free plans do the job. Put the link in your interview request email and you're done."),
      ("If you want more than one kind of call", "Calendly's free plan stops at one event type, so a separate interview call and collab call means paying $10 to $12 a month. Cal.com's free plan has unlimited links, so you can keep an interview call, a collab call and a paid consult side by side for nothing."),
      ("Paid consults", "If you sell coaching or editing calls to readers, Cal.com's free plan lists Stripe and PayPal payments; on Calendly that starts with Standard. Either way the payment processor takes its usual fee. Keep the consult as an extra for readers, not a replacement for your paid subscription."),
      ("Our pick", "Start with Cal.com Free if you want more than one call type or paid calls. Pick Calendly Free if you only ever need one interview link and like its booking page. Pay for either only once the free plan actually blocks something you do every week."),
    ],
    sources=[
      ("Calendly pricing (USD)", "https://calendly.com/pricing"),
      ("Cal.com pricing and feature breakdown", "https://cal.com/pricing"),
    ]),
  dict(slug="linktree-vs-carrd-substack", a="linktree", b="carrd", also=("own-page",), checked="2026-12-16",
    title="Linktree vs Carrd for Substack writers: link-in-bio page or a one-page site?",
    h1="Linktree vs Carrd for Substack writers",
    desc="Linktree vs Carrd for pointing readers to your Substack: free plans, removing branding ($14/mo vs $9/yr), custom domains, embedding Substack's signup form, whether you need either, and where own.page fits.",
    short="Pick Linktree if you only need a list of links in a social bio and are happy with the free plan. Pick Carrd if you want a page on your own domain or Substack's signup form embedded: Pro Standard is $19 a year, against Linktree's $14 a month just to remove its branding. Many writers need neither, because their Substack address already works as the bio link. own.page is a paid-only third option (from $36 a year) if you want a tile-style page that shows your latest Substack posts automatically.",
    rows=[
      ("Free plan", "Unlimited basic links plus email and phone sign-ups; Linktree branding stays on.", "Up to 3 one-page sites with \"Made with Carrd\" branding."),
      ("Billing", "Monthly or annual: Starter $7/mo billed annually ($9 monthly), Pro $14 ($17), Premium $30 ($35).", "Yearly only: Pro Lite from $9/yr, Pro Standard from $19/yr (10 sites), Pro Plus $49/yr."),
      ("Remove branding", "Pro, $14/mo billed annually ($168 a year).", "Pro Lite, $9 a year."),
      ("Your own domain", "Not listed on its plan cards; your page lives on linktr.ee.", "Pro Standard ($19/yr) and up, with free SSL."),
      ("Embedding Substack's signup form", "Not listed on its plan cards, so plan on a link to your Substack. Pro adds mailing list integrations for its own sign-up block.", "Pro Standard: Carrd's Embed element (custom code and widgets) requires it. Its own signup forms connect to Kit, Mailchimp, beehiiv, Ghost and others, but Substack isn't on the list, so use the embed or a link."),
      ("Click analytics", "Basic analytics from Starter; all-time analytics and data export on Premium.", "Optional analytics (Carrd's own cookie-free counter, or Google Analytics or Plausible) on Pro Standard."),
    ],
    body=[
      ("Do you need either?", "Probably not at first. Your Substack homepage or yourname.substack.com/subscribe is already a good bio link: it has your posts, an about page and a subscribe button. A link page only earns its place when you have several destinations that matter, such as a podcast, a book or a paid consult, alongside the newsletter."),
      ("If you just want a list of links", "Linktree's free plan is enough and takes five minutes. Put your Substack subscribe link first. Paying mostly buys analytics (Starter) or removing the Linktree logo (Pro), and $14 a month is a lot for a logo."),
      ("If you want a home on your own domain", "Carrd is the cheaper and more flexible option. For $19 a year, Pro Standard puts a one-page site on a domain you own, and you can embed Substack's signup form so visitors subscribe without leaving the page. If you ever move platforms, the domain and the page stay yours."),
      ("A third option: own.page", "own.page (relaunched as own.page 2.0 on Dec 16, 2026) sits between the two: a tile-based link-in-bio page with images and widgets instead of a plain list, and a Latest Posts tile that pulls new posts from your Substack feed. There is no free live page: building is free, going live needs Creator at $36 a year (yearly only) after a 7-day trial, and your own domain starts at Pro ($9/mo billed yearly, or $12 monthly). Its email sign-ups collect a separate list, so point its Subscribe tile at your Substack. Worth it only if you want a nicer-looking hub and are happy to pay; otherwise Linktree Free or Carrd does the job for less."),
      ("Our pick", "Start with your Substack link alone. If you need a list of links in a social bio, use Linktree Free. If you want your own domain or an embedded signup form, pay for Carrd Pro Standard once a year instead of Linktree Pro every month."),
    ],
    sources=[
      ("Linktree pricing (US prices)", "https://linktr.ee/s/pricing"),
      ("Carrd Pro plans and feature comparison", "https://carrd.com/pro"),
      ("Carrd docs: Embedding custom code", "https://carrd.com/docs/building/embedding-custom-code"),
      ("own.page pricing", "https://own.page/pricing"),
      ("own.page for writers (Latest Posts tile, Substack FAQ)", "https://own.page/for/writers"),
    ]),
  dict(slug="ko-fi-vs-buy-me-a-coffee-substack", a="ko-fi", b="buy-me-a-coffee", checked="2026-11-29",
    title="Ko-fi vs Buy Me a Coffee for Substack writers: tip jar fees compared",
    h1="Ko-fi vs Buy Me a Coffee for Substack writers",
    desc="Ko-fi vs Buy Me a Coffee for a Substack tip jar: Ko-fi Free charges 0% on one-off tips, Buy Me a Coffee 5% on everything, plus card fees. Worked example on a $5 tip.",
    short="Pick Ko-fi if one-off tips are the main thing you want next to your Substack: on Ko-fi Free they carry no Ko-fi fee (you pay only PayPal or Stripe fees, usually around 3% + $0.30). Pick Buy Me a Coffee if you like its page and checkout better and are fine paying a flat 5% on every payment plus Stripe fees; you can pass the card fee to supporters. On memberships and shop sales both take 5%.",
    rows=[
      ("Monthly cost", "None on Ko-fi Free or Standard. Optional Ko-fi Gold for 0% service fees (price not shown on its page).", "None."),
      ("One-off tips", "0% on Ko-fi Free; 5% in Standard mode, which new accounts start in (switch it in Settings > Payment).", "5% platform fee."),
      ("Memberships and monthly support", "5%.", "5%, plus an extra 0.5% processing charge on subscription payments."),
      ("Shop sales (ebooks, templates)", "5% on Ko-fi Shop sales.", "5%; unlimited products, no listing fees."),
      ("Payment processing", "Paid into your own PayPal or Stripe account; their fees apply on top, usually around 3% + $0.30.", "Stripe: 2.9% + $0.30 per payment plus 0.5% for payouts, +1% on payments from outside the US. You can choose to have supporters cover the card fee."),
      ("Getting paid", "Straight into your PayPal or Stripe account.", "After your account reaches $10 it is reviewed; then weekly payouts (Wednesdays) to your Stripe account."),
    ],
    body=[
      ("Where a tip jar fits next to Substack", "Substack already runs your paid subscriptions, so a second membership elsewhere mostly splits your readers. A tip jar is for the reader who wants to say thanks once without committing to a monthly plan. Put the link at the bottom of a post or on your About page, not in place of your Subscribe button."),
      ("The fee math on a $5 tip", "On Ko-fi Free, a $5 one-off tip has no Ko-fi fee; at the usual PayPal or Stripe rate of around 3% + $0.30 you keep about $4.55. On Buy Me a Coffee, a $5 tip from a US supporter costs $0.25 (5%) plus Stripe's $0.445 (2.9% + $0.30) and a $0.025 payout fee, so you keep about $4.28 if you absorb the card fee. With Ko-fi's Standard mode on, its 5% fee brings the Ko-fi figure to about $4.30, close to Buy Me a Coffee's."),
      ("Taxes", "Neither tool handles your income tax. Buy Me a Coffee's terms say you handle your own taxes; Ko-fi pays into your own PayPal or Stripe account. If you sell digital products and want sales tax handled for you, compare Gumroad, which acts as merchant of record."),
      ("Our pick", "For a plain tip jar, Ko-fi Free keeps the most per tip, as long as you switch off Standard mode. Buy Me a Coffee is a fine choice if you prefer its page or already have supporters there; its fee is the same 5% on everything. For selling an ebook or guide instead, see Gumroad vs Ko-fi."),
    ],
    sources=[
      ("Ko-fi Help: Does Ko-fi take a fee?", "https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee"),
      ("Ko-fi Gold", "https://ko-fi.com/gold"),
      ("Buy Me a Coffee Help: How to calculate charges on your payment?", "https://help.buymeacoffee.com/en/articles/8105744-how-to-calculate-charges-on-your-payment"),
      ("Buy Me a Coffee Help: What is Buy Me a Coffee and how does it work?", "https://help.buymeacoffee.com/en/articles/10182730-what-is-buy-me-a-coffee-and-how-does-it-work"),
      ("Buy Me a Coffee FAQ", "https://buymeacoffee.com/faq"),
      ("Buy Me a Coffee Terms of Use (fees, payments and payouts)", "https://buymeacoffee.com/terms"),
    ]),
  dict(slug="obsidian-vs-tk-substack-writers", a="obsidian", b="tk", checked="2026-11-10",
    title="Obsidian vs TK (Medium's new notebook) for Substack writers",
    h1="Obsidian vs TK for capturing ideas and drafting Substack posts",
    desc="Obsidian vs TK, Medium's new AI notebook, for Substack writers: both free, but one keeps your notes local in Markdown and the other puts an @TK AI assistant and editorial feedback inside your drafts.",
    short="Pick Obsidian if you want your idea bank to live on your own computer as plain Markdown files, free with no account. Try TK if you want an AI assistant you can call mid-sentence and quick headline or editorial feedback, and you're fine with a brand-new, cloud-stored app tied to a Medium account.",
    rows=[
      ("Price", "Free without limits, no sign-up. Optional Sync $4/user/mo and Publish $8/site/mo, billed annually.", "Free with a Medium account. No paid tier or usage limits published yet."),
      ("Where your notes live", "Locally on your device as Markdown files. Sync, if you pay for it, is end-to-end encrypted.", "In Medium's cloud, built for sharing and collaboration. Not encrypted; you set access permissions. Imports and exports Markdown."),
      ("AI help", "None built in (community plugins exist).", "Type @TK mid-sentence to ask a question or pull in an earlier note; built-in editorial and headline feedback. Medium says no AI company trains on your writing without permission."),
      ("Apps", "Desktop and mobile.", "Web and mobile at launch; desktop app on the roadmap."),
      ("Maturity", "Long-established.", "Opened to all Medium accounts on Nov 9, 2026."),
      ("Connects to Substack", "No.", "No. It's built around Medium, not Substack."),
    ],
    body=[
      ("What this choice is really about", "Neither tool publishes to Substack. Both are places to collect ideas and draft before you paste into the Substack editor. The difference is ownership versus assistance: Obsidian gives you files you control forever, while TK gives you an AI helper and feedback inside the draft in exchange for keeping your notes in Medium's cloud."),
      ("When TK is worth a try", "If you stall on headlines or want a second opinion on a draft without opening a separate chatbot, TK's @TK prompt and feedback skills are the draw. It's also a decent fit if you already have a Medium account. It's days old, though, so treat it as a workshop rather than the only home for your archive, and export your notes to Markdown now and then."),
      ("When Obsidian is the safer bet", "If your idea bank is years of research, quotes and half-finished posts, Obsidian's local Markdown files mean no company can lock you out or change the terms. You give up built-in AI, but you lose nothing if you switch tools later."),
      ("Our pick", "Obsidian for the long-term archive. If you're curious about AI feedback that doesn't write for you, try TK alongside it with a few drafts. TK can import an Obsidian vault, so testing it doesn't mean starting over."),
    ],
    sources=[
      ("Obsidian pricing", "https://obsidian.md/pricing"),
      ("Medium: Meet TK, an agentic notebook for writing and thinking", "https://medium.com/blog/tk-a-new-private-notebook-app-from-medium-13d3d6efdce1"),
      ("TechCrunch: Medium's new TK app (Nov 9, 2026)", "https://techcrunch.com/2026/11/09/mediums-new-tk-app-brings-ai-assistance-directly-into-the-writing-process/"),
      ("The Verge: Medium is launching a note-taking app called TK", "https://www.theverge.com/tech/1029676/medium-tk-notes-app"),
    ]),
  dict(slug="buffer-vs-hypefury-substack", a="buffer", b="hypefury", checked="2026-11-11",
    title="Buffer vs Hypefury for Substack writers: which social scheduler fits your newsletter?",
    h1="Buffer vs Hypefury for Substack writers",
    desc="Buffer vs Hypefury for Substack writers: which one schedules Substack Notes, which still posts to X, free plans vs trials, and per-channel vs flat pricing.",
    short="Pick Buffer if you want one calendar for Substack Notes plus X and your other networks: it supports Substack as a channel and has a free plan for up to 3 channels. Pick Hypefury if you post to Instagram, Threads, LinkedIn, TikTok, Facebook or Bluesky and want automation like Instagram auto-DMs and auto first comments, but note it no longer supports X or Notes.",
    rows=[
      ("Substack Notes", "Yes. Substack is one of Buffer's channels.", "No. Substack isn't one of its six platforms, so schedule Notes in Substack itself."),
      ("X (Twitter)", "Supported.", "No longer supported."),
      ("Other platforms", "Bluesky, Facebook, Google Business Profile, Instagram, LinkedIn, Mastodon, Pinterest, Threads, TikTok and YouTube.", "Instagram, Facebook, Threads, LinkedIn, TikTok and Bluesky."),
      ("Free option", "Free plan: up to 3 channels, 10 scheduled posts per channel at a time.", "No free plan. 7-day trial of the Creator plan, no card needed."),
      ("Paid pricing", "Per channel: Essentials $5/channel/mo and Team $10/channel/mo, billed yearly. 14-day free trial.", "Flexible $6/mo per platform; Creator $19/mo for all 6 platforms; Pro $39/mo. Yearly billing gives 12 months for the price of 10."),
      ("Automation extras", "Threads for X, Bluesky, Threads and Mastodon; replying to comments from one inbox.", "Autoplug (automatic follow-up comments), Instagram auto-DMs, an engagement builder, AI-written posts, and scheduling from Claude or ChatGPT."),
    ],
    body=[
      ("The deciding question: where do you promote your Substack?", "If Substack Notes and X are where your readers find you, Buffer is the only one of the two that covers both. Hypefury dropped X and never added Notes, so it only makes sense if your promotion happens on Instagram, Threads, LinkedIn, TikTok, Facebook or Bluesky."),
      ("How the pricing compares", "Buffer charges per channel, so it's cheapest when you use one to three networks, and the free plan may be all you need. Hypefury's Creator plan is a flat $19/mo for all six of its platforms, which its own pricing page says beats paying per platform once you use four or more."),
      ("Keep your voice", "Both tools can generate posts with AI. Whatever you pick, write the promotion for each post yourself, or at least edit it hard. Readers follow a Substack writer for their voice, and generic AI teasers tend to get scrolled past."),
      ("Our pick", "For most Substack writers, Buffer: it schedules Notes, still posts to X, and starts free. Choose Hypefury if Instagram or LinkedIn is your main channel and you want its automation, and keep scheduling Notes in Substack's built-in scheduler."),
    ],
    sources=[
      ("Buffer pricing", "https://buffer.com/pricing"),
      ("Buffer for Substack", "https://buffer.com/substack"),
      ("Hypefury pricing (includes its platform list and FAQ)", "https://hypefury.com/pricing"),
      ("Substack Notes schedulers compared (StackKit)", "https://stackkit.ink/substack-notes-schedulers/"),
    ]),
  dict(slug="canva-vs-kittl-substack-images", a="canva", b="kittl", checked="2026-11-13",
    title="Canva vs Kittl for Substack header and preview images: which design tool to use?",
    h1="Canva vs Kittl for Substack images",
    desc="Canva vs Kittl for Substack writers: free plans, commercial-use limits, Pro pricing, and the image sizes Substack recommends for post previews, logos and email banners.",
    short="Pick Canva if you want the simplest free way to make Substack header, preview and Notes images: it's the default for newsletter writers and Pro is US$144/yr. Pick Kittl if typography-heavy, stylized graphics are part of your brand, but its free-plan license terms are currently contradictory, so a paid or business Substack should budget for Pro ($19/mo, or $14/mo billed yearly / $168/yr in the US).",
    rows=[
      ("Best at", "Fast, template-driven header images, social graphics, Notes images and simple brand kits.", "Typography-heavy graphics, stylized illustrations and AI-assisted visuals."),
      ("Free plan", "Yes. Covers most newsletter image needs.", "Yes, with a curated subset of templates. Kittl's site is inconsistent here: the FAQ says the free plan is personal use only, while the live Free card lists a 'Full commercial license'. Check before commercial use."),
      ("Commercial use", "Governed by Canva's Content License Agreement; check it if you sell products with your designs.", "Pro and Expert include a commercial license (up to 500,000 copies). Kittl's site is inconsistent on the free plan: the FAQ says personal use only, while the Free card lists a full commercial license, so check before commercial use."),
      ("Paid pricing", "Pro US$144/yr for one person, before tax (as listed on canva.com, last confirmed 2026-10-29).", "US prices on the live cards: Pro $19/mo or $168/yr ($14/mo billed yearly); Expert $49/mo or $468/yr ($39/mo billed yearly); Max $85/mo or $780/yr ($65/mo billed yearly). Prices vary by country."),
      ("Exports", "PNG and JPG for Substack uploads.", "High-resolution and vector exports are listed as paid-plan features."),
      ("AI features", "Built-in AI tools with a monthly allowance.", "Token-based AI; Expert and Max add daily tokens (200 and 600 a day). Unused monthly tokens don't roll over."),
    ],
    body=[
      ("What size to make your Substack images", "Substack's help center (updated Nov 12, 2026; re-checked Nov 20) recommends a social/post preview image of at least 1200 x 630 px; post thumbnails use a 3:2 aspect ratio, and you can adjust the crop on the web. A logo should be at least 256 x 256 px with a transparent background, a wordmark at least 1344 x 256 px, an email banner 1100 x 220 px as a transparent PNG, a welcome image at least 600 x 600 px, and a header cover photo (Classic theme) at least 1600 px wide. Full-width post images can be up to 1:1; taller ones are cropped to square. Keep the important part of a preview image near the center so it survives cropping. Both tools let you set a custom canvas size, so set it once and save it as a template."),
      ("The license question most writers miss", "If your Substack has paid subscriptions, sponsors, or promotes a business, your images are arguably commercial use. Kittl's site is inconsistent on this: the pricing FAQ says the free plan is for personal use only, with no commercial rights, and that commercial rights start on Pro, but the Free card on the same page lists a 'Full commercial license'. Until Kittl resolves that, check the license terms (or use Pro) before commercial use, and treat the free plan as safest for a hobby newsletter. Whatever tool you use, read its license before you build a business on it."),
      ("Price for a solo writer", "Paid yearly in the US, Kittl Pro is $168 ($14/mo billed yearly), a bit more than Canva Pro at US$144 a year. The difference is what you get. Canva Pro adds a large premium template and asset library on top of a free plan most writers never outgrow. Kittl Pro is mostly worth it for its type tools, premium templates and commercial license."),
      ("Our pick", "For most Substack writers, Canva: the free plan covers header, preview and Notes images, and you can make a full post image in minutes. Choose Kittl if distinctive typography is a core part of your publication's look and you're willing to pay for Pro once your Substack makes money."),
    ],
    sources=[
      ("Substack Help: What are the optimal image dimensions for my Substack publication?", "https://support.substack.com/hc/en-us/articles/4408381685268-What-are-the-optimal-image-dimensions-for-my-Substack-publication"),
      ("Canva pricing", "https://www.canva.com/pricing/"),
      ("Kittl pricing (plans and FAQ, including license terms)", "https://www.kittl.com/pricing"),
      ("Substack images guide: sizes, thumbnails, free photos, compression and alt text (StackKit)", "https://stackkit.ink/guides/substack-images-guide/"),
    ]),
  dict(slug="hecto-vs-swapstack-substack-sponsorships", a="hecto", b="swapstack", checked="2026-12-15",
    title="Hecto vs Swapstack for Substack sponsorships: where small newsletters can find sponsors",
    h1="Hecto vs Swapstack for Substack sponsorships",
    desc="Hecto vs Swapstack for Substack writers who want sponsors: fees, how deals work, who each suits, and why Paved's 50k-subscriber minimum rules it out for most small newsletters.",
    short="Pick Hecto. It's free to list your own sponsorship slots at prices you set, with a checkout link and a 5% fee only when a slot sells. Swapstack's website has returned Cloudflare 522 errors every morning from Dec 11 to Dec 15, 2026, and its co-founder has said beehiiv planned to move its users to beehiiv as Swapstack wound down, so we no longer suggest signing up there. Passionfroot is the other free option for business and tech newsletters. Paved only opens up once you reach 50k subscribers.",
    rows=[
      ("How it works", "You publish ad packages with upfront prices, dates and requirements; sponsors buy through a Hecto checkout that collects their copy, image and payment.", "A marketplace of flat-rate sponsorships, earn-per-click opportunities, pre-approved affiliate deals and brand invitations."),
      ("Cost to join", "Free: no monthly fee (shown as £0/month).", "Free for publishers when its pricing page last loaded (Nov 13, 2026); paid publisher plans ($30/mo and $200/mo) were listed as coming soon. The site has been unreachable since Dec 11, 2026."),
      ("Fees on deals", "5% of successful transactions, plus Stripe's payment fees.", "10% on invite-only campaigns from its managed service."),
      ("Subscriber minimum", "None stated.", "None stated."),
      ("Best for", "Writers who know their audience and want to set and sell their own rates.", "Writers who want to fill empty sponsor slots with deals that already exist."),
    ],
    body=[
      ("Where Paved fits", "Paved calls itself the world's largest newsletter ad network, but its publisher page sets minimums: 50k subscribers for flat-fee scheduled ads and 1M monthly impressions for pay-per-click native ads. Most Substacks should start with Hecto (or Passionfroot for business and tech audiences) and revisit Paved once they clear those numbers."),
      ("Price your slot before you list it", "Whichever platform you use, decide your rate first. A common starting point in newsletter advertising is a price per thousand opens, so work from your real open count in Substack's dashboard rather than your total subscriber number. Then put a simple sponsor page on your Substack linking to your Hecto checkout or media kit."),
      ("Keep reader trust", "Only take sponsors you'd recommend anyway, label the placement clearly as sponsored, and keep it to one slot per post. A sponsor that doesn't fit your readers costs you more in unsubscribes than it pays."),
      ("What happened to Swapstack", "beehiiv bought Swapstack in September 2023. In a January 2025 interview, co-founder Jake Schonberger said the deal was for beehiiv to gradually move Swapstack users over to its platform as Swapstack's own was wound down. Its website, including the pricing page, returned Cloudflare 522 errors every morning we checked from Dec 11 to Dec 15, 2026. beehiiv hasn't announced a shutdown that we could find, but you can't sign up or browse deals there right now. If you publish on beehiiv, its built-in Ad Network is where that business went; Substack writers should look at Hecto or Passionfroot."),
      ("Our pick", "For most Substack writers under 50k subscribers, start with Hecto: you control the price and only pay 5% when a slot sells. If your readers are founders, marketers or tech workers, add Passionfroot's free media kit too. Treat both as free experiments until a sponsor actually books. We'll update this page if Swapstack's site comes back with live deals."),
    ],
    sources=[
      ("Hecto pricing", "https://hecto.io/pricing"),
      ("Swapstack pricing (unreachable Dec 11-15, 2026)", "https://www.swapstack.co/pricing"),
      ("The Acquisition Mechanics: beehiiv + Swapstack (Open Source CEO, Jan 26, 2025)", "https://www.opensourceceo.com/p/acquisition-beehiiv-swapstack"),
      ("Paved for publishers (minimums)", "https://www.paved.com/publishers"),
    ]),
  dict(slug="hecto-vs-passionfroot-substack-sponsorships", a="hecto", b="passionfroot", checked="2026-12-12",
    title="Hecto vs Passionfroot for Substack sponsorships: fees, who each suits, and which to start with",
    h1="Hecto vs Passionfroot for Substack sponsorships",
    desc="Hecto vs Passionfroot for Substack writers who want sponsors: fees (5% per sale vs free on your own deals, 15% on matched ones), media kits, booking and payments, subscriber minimums, and which audiences each suits.",
    short="Pick Hecto if you want to list your own sponsor slots at prices you set and let any brand buy them through a checkout; it's free to list and takes 5% when a slot sells. Pick Passionfroot if your readers are founders, marketers or tech workers: it's free for creators, the brand pays a 2% fee on deals you bring in, and Passionfroot takes 15% only on deals it matches you with. Both are free to join, so you can run both.",
    rows=[
      ("How it works", "You publish ad packages with upfront prices, dates and requirements; sponsors buy through a Hecto checkout that collects their copy, image and payment.", "A media kit with live audience stats, rates and a booking form, plus scheduling, messaging, invoicing and payments. Brands find you in its network, and you can apply to brands' Live Campaigns."),
      ("Cost to join", "Free to list; no monthly fee.", "Free for creators; no upfront cost. Its FAQ says new creators join a waitlist and get access right away."),
      ("Fees on deals", "5% of each successful sale, plus Stripe's card charges (Hecto's example: a $300 booking pays you $285 before Stripe).", "Deals you bring in: 2% added to the transaction, paid by the brand. Deals Passionfroot matches you with: 15%, including payment fees."),
      ("Who the sponsors are", "Any brand that finds your listing or your checkout link; Hecto lists creators in a searchable directory.", "Mostly B2B brands in tech, SaaS, AI and finance, per its FAQ."),
      ("Subscriber minimum", "None stated.", "None stated."),
      ("Best for", "Writers in any niche who want to set a price and send sponsors a link to pay.", "Business, tech, AI and productivity newsletters that want inbound B2B sponsors and one place to run deals."),
    ],
    body=[
      ("Your niche decides most of this", "Passionfroot's brand side is built for B2B marketing teams, and the creators it shows off (ByteByteGo, Superhuman) write for engineers and professionals. If your Substack is about software, AI, marketing or careers, it's worth setting up. If you write about faith, food, parenting or fiction, expect few matches there; Hecto, or pitching brands your readers already use, will do more for you."),
      ("Compare the fees on a real deal", "On a $300 sponsorship you find yourself, Hecto pays you $285 before Stripe's card charges, while on Passionfroot the brand covers the 2% and you keep the $300. On a $300 deal Passionfroot finds for you, its 15% leaves you $255. Hecto never brings you a brand directly; it gives you a page brands can buy from."),
      ("If you used Swapstack", "Swapstack's site (owned by beehiiv) returned Cloudflare 522 errors every morning from Dec 11 to Dec 15, 2026, so you couldn't sign in or browse deals from its website, and its co-founder has said beehiiv planned to move Swapstack's users to beehiiv as Swapstack wound down. Both tools on this page are free to join, so either is a reasonable place to list your slots instead."),
      ("Our pick", "Start with Hecto if you want a simple sponsor page and checkout this week, whatever your niche. Add Passionfroot if your audience is business or tech; its media kit is free and deals you close yourself cost you nothing. Either way, price from your real open count, not your total subscribers, and label every sponsor section."),
    ],
    sources=[
      ("Hecto pricing (re-checked Dec 12, 2026)", "https://hecto.io/pricing"),
      ("Passionfroot creator pricing and FAQ (fees)", "https://www.passionfroot.me/creator-pricing"),
      ("Passionfroot for creators (media kit, Live Campaigns, payments)", "https://www.passionfroot.me/creators"),
      ("Substack Help Center: Can my publication host sponsored ads?", "https://support.substack.com/hc/en-us/articles/4407986455188-Can-my-publication-host-sponsored-ads"),
    ]),
  dict(slug="writestack-vs-stackbuddy-substack-notes", a="writestack", b="stackbuddy", checked="2026-12-09",
    title="WriteStack vs StackBuddy: which Substack Notes scheduler should you pay for (or not)?",
    h1="WriteStack vs StackBuddy for scheduling Substack Notes",
    desc="WriteStack vs StackBuddy compared for Substack writers: free plan vs 7-day trial, real prices ($29/mo vs free or $15/mo), queue limits, AI credits, analytics, cross-posting and how each gets Notes into Substack's own scheduler.",
    short="Pick StackBuddy if you want to batch-schedule Notes without paying: after a 14-day Pro trial, its free plan keeps 30 scheduled Notes a month and its creator network, and Pro is $15/mo ($12.50/mo billed yearly). Pick WriteStack if Notes are your main growth channel and you want the deeper suite (Activity Center, advanced Notes stats, cross-posting through Buffer, Claude MCP), but those start on its $39/mo Pro plan ($32/mo billed yearly); there's no free plan, only a 7-day trial.",
    rows=[
      ("Free option", "No free plan. 7-day free trial on every plan.", "Free forever after a 14-day Pro trial (no card): 30 scheduled Notes a month, 10 AI credits a month, the full creator network."),
      ("Paid price (USD)", "Standard $29/mo or $23/mo billed yearly ($276); Pro $39/mo or $32/mo yearly ($384); Enterprise $99/mo or $79/mo yearly ($948).", "Pro $15/mo month to month, or $12.50/mo billed yearly ($150)."),
      ("Queue and scheduling", "Bulk scheduling, a reorderable queue, tags and evergreen queues. Notes queued at a time: 20 (Standard), 100 (Pro), unlimited (Enterprise).", "Set posting slots once and each Note drops into the next open slot. Free: 30 scheduled Notes a month; Pro: unlimited."),
      ("How Notes reach Substack", "Through its Chromium browser extension, which hands queued Notes to Substack's native scheduler.", "Its free Chrome extension syncs scheduled Notes into Substack's own scheduler; Substack publishes them, so your computer doesn't need to be on."),
      ("AI drafting", "The Coach (Quill) drafts Notes in your voice and turns posts into Notes: 50 AI credits a month on Standard, 150 on Pro, unlimited Note generation on Enterprise.", "Voice-matched drafts and article repurposing: 10 AI credits a month free, 300 on Pro."),
      ("Analytics", "A dashboard of which Notes turned readers into free and paid subscribers, and when your readers are online. Its pricing lists \"Advanced Notes statistics\" from Pro.", "Shows what lands, who's subscribing and your best posting times; Pro adds full analytics. Also offers tracking links for clicks to your Substack."),
      ("Engagement", "Activity Center (filtered notifications) from Pro; follow lists of 10, 20 or 80 creators; auto-DMs to new subscribers (10, 30 or 50 a day by plan).", "A creator network for finding writers in your niche and cross-promoting each other's Notes, free on every plan."),
      ("Other platforms and AI assistants", "Cross-posting to X, LinkedIn, Bluesky and more through a connected Buffer account, and a Claude MCP, both from Pro.", "LinkedIn cross-posting and an MCP for Claude or ChatGPT on Pro."),
    ],
    body=[
      ("Check whether you need either one", "Substack's own scheduler is free on the web, iOS and Android and posts from Substack's servers. It schedules one Note at a time, with no queue. If you write two or three Notes a week, that's enough. Both of these tools earn their place when you batch a week or more of Notes in one sitting."),
      ("The real price difference", "StackBuddy's free plan covers a Note a day for a month, which is more than most writers post. WriteStack has no free plan, and the features it's best known for (advanced Notes stats, the Activity Center, cross-posting and the Claude MCP) start on Pro at $39 a month, or $384 a year. Over a year, StackBuddy Pro costs $150, WriteStack Standard $276 and WriteStack Pro $384."),
      ("What WriteStack gives you for the money", "It's the deeper Notes suite: a bigger queue, stats that tie Notes to free and paid subscribers, a filtered notifications inbox, follow lists for the writers you want to engage with, and crossposting through Buffer. If Notes are your main source of new subscribers and you post daily, that depth can be worth it. Its auto-DM feature welcomes every new subscriber automatically; if you turn it on, write the message yourself and keep it short."),
      ("What StackBuddy gives you for free", "Scheduling that keeps working after the trial, and a creator network that WriteStack doesn't have. It's a smaller tool from one developer, and its extension acts in your logged-in Substack session and syncs your existing Notes to its dashboard, so read its privacy page before installing."),
      ("Our pick", "Start with Substack's built-in scheduler. When you want to batch, try StackBuddy first: the free plan is enough for a Note a day. Move to WriteStack Pro only if you'll use its Notes stats and Activity Center every week; run its 7-day trial during a week when you're posting daily so you can judge it properly."),
    ],
    sources=[
      ("WriteStack pricing (homepage pricing section)", "https://www.writestack.io/"),
      ("WriteStack on the Chrome Web Store (features, v1.5.44, updated Dec 7, 2026)", "https://chromewebstore.google.com/detail/writestack-substack-notes/emdlbnkhjpfcooclfbodmhkhkohcjaoa"),
      ("StackBuddy pricing and FAQ", "https://stackbuddy.io/"),
      ("Substack Team: Scheduling Notes is officially here", "https://substack.com/@substackteam/note/c-232140059"),
    ]),
  dict(slug="pangram-vs-grammarly-ai-detector-substack", a="pangram", b="grammarly", checked="2026-12-13",
    title="Pangram vs Grammarly's AI detector for Substack: which to check your draft with?",
    h1="Pangram vs Grammarly's AI detector for Substack writers",
    desc="Pangram vs Grammarly's AI detector for Substack writers: which one Substack's Scan for AI text uses, free checks, paid prices, what each shows you, and what to do if your own post gets flagged.",
    short="Use Pangram (or Substack's own free draft scan, which runs on Pangram) if you want to know what readers will see when they tap Scan for AI text on your post: the free plan gives you 20 checks a day. Grammarly's free AI detector is fine for a quick second opinion, and its Pro plan ($12/mo) is worth it for proofreading, not for detection. Most writers don't need to pay for either to check their own posts.",
    rows=[
      ("What it is", "A dedicated AI-detection company. It powers Substack's Scan for AI text, and also sells its own web app, browser extension, Google Docs and Gmail add-ons and an API.", "A writing assistant (grammar, clarity, tone) that also has a free web AI detector; Pro adds an AI Detector agent that highlights phrases and suggests rewrites."),
      ("Link to Substack's AI scan", "Yes. Substack's help center says Scan for AI text uses Pangram, on posts and Notes published on or after July 21, 2026.", "None. Its browser extension checks grammar inside the Substack editor, but readers never see a Grammarly score."),
      ("Free option", "Free plan: 20 checks a day after signing up.", "Free AI Detector on grammarly.com/ai-detector: paste text or upload a file and get a percentage. Grammarly's plan table lists AI-text detection in the app as a Pro feature."),
      ("Paid plans", "Individual $20/mo with a 7-day free trial (up to 300,000 words a month; Pangram says you save $60 a year billed annually); Professional $65/mo. Plus tax.", "Pro $12/mo with a 14-day free trial: AI-text and plagiarism detection, full-sentence rewrites, 2,000 AI prompts a month."),
      ("What you get back", "An estimate of how much of the text is human-written, AI-assisted or AI-generated, the same kind of result readers see on Substack.", "A percentage of the text that appears AI-generated; Pro shows which phrases were flagged and offers one-click rewrites."),
      ("Best for", "Seeing your post the way Substack's scan will, and editors who check guest posts or pitches.", "Writers who already use Grammarly for proofreading and want a quick second opinion."),
    ],
    body=[
      ("You may not need either", "Substack lets writers scan a draft for AI text from the Publish page, with the same Pangram check readers use, at no cost. That covers the main question most writers have: what will a reader see if they scan this post? Pangram's own app is useful when the text isn't on Substack yet, like a guest post sent as a Google Doc, or when you check a lot of pitches; its free plan covers 20 checks a day."),
      ("Why the detector matters", "Different detectors can give different scores for the same text, and both companies say their detector is the most accurate. On Substack, only Pangram's estimate is shown to readers. A clean Grammarly score doesn't tell you what Substack's scan will say, so if that's what you care about, check with Substack's draft scan or Pangram."),
      ("If a post you wrote gets flagged", "No detector is proof. Substack's help center gives writers three tools: report a detection error from the analysis report, add a How I make this statement in Settings (it appears when readers scan your posts, Notes or replies), or disable detection on a post or Note, after which readers see AI detection unavailable instead of a score. Readers who turn on Label content in their feed preferences will see a badge on posts where detection is turned off, so reporting the error is usually the better first step."),
      ("Don't edit to chase a score", "Grammarly Pro offers rewrites for phrases its detector flags. If the words are yours, rewriting them to please a detector tends to flatten your voice. A short How I make this statement that says how you write and whether you use AI for anything (research, outlines, proofreading) answers the question readers actually have."),
      ("Our pick", "Check your own posts with Substack's free draft scan. Use Pangram's free plan for text that isn't on Substack yet, and pay for it only if you edit other people's writing every week. Keep Grammarly for what it does best, catching typos and unclear sentences, and treat its AI score as a second opinion."),
    ],
    sources=[
      ("Substack Help Center: How can I detect AI on Substack? (updated Oct 26, 2026)", "https://support.substack.com/hc/en-us/articles/50891130623508-How-can-I-detect-AI-on-Substack"),
      ("Pangram pricing (Individual and Professional plans, checked Dec 13, 2026)", "https://www.pangram.com/pricing"),
      ("Pangram home page and FAQ (free plan: 20 checks a day)", "https://www.pangram.com/"),
      ("Grammarly AI Detector (free tool and Pro AI Detector agent)", "https://www.grammarly.com/ai-detector"),
      ("Grammarly plans (Free and Pro, checked Dec 13, 2026)", "https://www.grammarly.com/plans"),
    ]),
  dict(
    slug="letterstats-vs-substat-substack",
    a="letterstats", b="substat", also=["plotstack", "subshack"],
    checked="2026-12-24",
    title="Letterstats vs SubStat for Substack analytics",
    h1="Letterstats vs SubStat for Substack analytics",
    desc="Letterstats vs SubStat for Substack writers: public market benchmarks, recommendation partners and sponsor leads vs private dashboard retention and unsubscribe diagnostics.",
    short="Pick Letterstats if you want outside-in market intelligence — benchmarking your growth against 507K+ Substack newsletters, finding recommendation partners, and spotting sponsor brands ($0 free tier, Creator $15/mo, Sponsor Seller $49/mo). Pick SubStat if you want inside-out diagnostics on your own private subscriber list — which emails triggered unsubscribes, which free readers look ready to upgrade, and which paid readers are at risk of cancelling (7-day free trial, $49 one-time Chrome extension).",
    rows=[
      ("Data source", "Public Substack market data across 507K newsletters, 27M posts, 1.6M recommendation links, and 4,800+ sponsor brands. No Substack login or browser extension required.", "Your own private Substack dashboard, read locally through a Chrome/Edge/Brave extension using your logged-in session."),
      ("Core questions answered", "How do I compare to peers my size? Who recommends whom? Which brands sponsor newsletters like mine?", "Which emails caused unsubscribes within 24 hours? Which free readers look ready to pay? Which paid subscribers are about to cancel?"),
      ("Free option", "Free forever: search all 507K newsletters, 30 days of growth history, category leaderboards, watch 1 newsletter or brand, 3 full views/mo. Plus a 14-day no-card trial of paid plans.", "7 days with the full dashboard (no card), then limited to your latest post report, 1 extra full report/week, Momentum cards, Today, alerts and the daily AI prompt."),
      ("Paid pricing", "Creator $15/mo ($150/yr); Sponsor Seller $49/mo ($490/yr); Pro $149/mo ($1,490/yr); Agency $299/mo ($2,990/yr). USD, tax included; 14-day full refund.", "$49 one-time (taxes included), no subscription, 12 months of updates included, up to 3 browsers. No refunds."),
      ("Growth & monetization extras", "Recommendation-partner discovery, sponsor leads with ad copy/promo codes and suggested rates, category leaderboards, revenue estimate ranges.", "Reader segments you can create inside Substack (upgrade candidates, dormant readers, churn risks), Momentum cards for Notes, and AI prompt packages."),
      ("Best for", "Writers benchmarking against peers, seeking recommendation swaps, or pitching newsletter sponsors.", "Writers sending regularly who want to cut unsubscribes and convert free readers into paid subscribers without a monthly subscription."),
    ],
    body=[
      ("Outside-in market data vs inside-out list diagnostics", "Both Letterstats and SubStat sit in StackKit's Analytics category, but they look at completely different data. Letterstats indexes public Substack signals across more than 500,000 publications in a web app, so it can tell you how peers your size grow, who recommends them, and which brands sponsor them. SubStat is a Chrome extension that sits inside your own Substack dashboard and analyzes your private subscriber and email events."),
      ("When Letterstats is the better pick", "Choose Letterstats when your bottleneck is external: you want realistic growth benchmarks for your size band, a shortlist of publications likely to recommend you back, or real sponsor leads (brands already buying placements in newsletters like yours, along with their promo codes, ad copy, and a suggested rate on the $49/mo Sponsor Seller tier). Because it requires no browser extension or Substack login and includes a Free forever tier plus a 14-day no-card trial, it is zero-friction to test."),
      ("When SubStat is the better pick", "Choose SubStat when your bottleneck is retention and conversion inside your own list. Its per-post reports flag who read to the end and who unsubscribed within 24 hours, and its reader segments highlight free subscribers who look ready to upgrade and paid subscribers showing churn signals. You pay $49 once instead of a monthly subscription, though there are no refunds — so test it thoroughly during the 7-day full-access trial."),
      ("Can you use both?", "Yes, and they barely overlap. Many growing writers check Letterstats' free tier (or a month of Creator) to find recommendation partners and benchmark cadence, while using a local dashboard extension like SubStat or PlotStack to track their own email retention and conversions."),
    ],
    sources=[
      ("Letterstats home page (507K newsletters, 27M posts, 1.6M recommendation links, 4,800+ sponsor brands, checked Dec 24, 2026)", "https://letterstats.com/"),
      ("Letterstats pricing (Free, 14-day no-card trial, Creator $15/mo, Sponsor Seller $49/mo, Pro $149/mo, Agency $299/mo, 14-day refund, checked Dec 24, 2026)", "https://letterstats.com/pricing"),
      ("SubStat official site (7-day full trial, limited free tier, $49 one-time, no refunds, checked Dec 22, 2026)", "https://escribirycobrar.com/substat/en/"),
    ]),
  dict(slug="book-a-sponsor-vs-passionfroot-substack-sponsorships", a="book-a-sponsor", b="passionfroot", checked="2026-12-25",
    title="Book a Sponsor vs Passionfroot for Substack sponsorships",
    h1="Book a Sponsor vs Passionfroot for Substack sponsorships",
    desc="Book a Sponsor vs Passionfroot for Substack writers: outbound pay-per-pitch outreach vs inbound storefront and brand matching, fees, commissions, and which fits your newsletter size.",
    short="Pick Passionfroot if you want a free storefront where inbound brands can book and pay you (0% creator fee on inbound deals; 2% paid by the brand; 15% when Passionfroot matches you). Pick Book a Sponsor if you have a clear niche and want active outbound pitching to brands already buying ads in similar newsletters ($1 card check for 200 emails, then 10¢/email, 0% commission if you close yourself or 15% with Close-for-You).",
    rows=[
      ("Model", "Outbound sponsorship pitching: scans brands that sponsored similar creators in the last 90 days and emails verified ad buyers for you.", "Inbound creator storefront and B2B marketplace: publish ad slots, take bookings, manage briefs, and get paid in one place."),
      ("Upfront cost", "$1 card check for 200 emails sent, then 10¢/email (weekly $20/$50 blocks) or non-expiring credit packs starting at $37 for 500 emails.", "Free for creators, no monthly subscription or upfront cost."),
      ("Commission / fees", "0% commission if you close replies yourself; 15% only when a sponsor pays if you turn on Close-for-You.", "2% transaction fee paid by the brand on inbound storefront bookings; 15% (including payment fees) when Passionfroot matches you with a brand."),
      ("Media kit & booking", "Hosted media kit and booking page included, or link your own sponsor page.", "Polished storefront with ad packages, calendar availability, invoicing, and campaign workflow."),
      ("Realistic expectations", "Live 30-day stats (through Dec 25, 2026): 2.6 brand yeses per 1,000 pitches sent, $486 average booked sponsorship; 30-day first-reply money-back guarantee.", "Strongest for business, tech, AI, and productivity newsletters that already get inbound sponsor interest or want brand-matching discovery."),
      ("Best for", "Niche writers ready to proactively pitch sponsors without paying a monthly SaaS subscription.", "Writers who want a clean booking storefront at $0 upfront and want inbound + matched B2B sponsors."),
    ],
    body=[
      ("Outbound pitching vs inbound storefront", "Both Book a Sponsor and Passionfroot work for small and mid-sized Substack newsletters that don't meet Paved's 50,000-subscriber minimum — and both are active while Swapstack remains offline. The core difference is how deals start. Passionfroot gives you a free storefront and marketplace listing so brands can book you; Book a Sponsor actively emails ad buyers who sponsored similar newsletters in the last 90 days."),
      ("When Passionfroot is the better pick", "Start with Passionfroot if you want zero upfront spend and a professional link you can put in your Substack About page and footer. Inbound deals cost you nothing (the brand pays a 2% transaction fee), and if Passionfroot matches you with a brand, you only pay 15% when the sponsorship happens. It is especially strong in business, tech, AI, and productivity niches."),
      ("When Book a Sponsor is the better pick", "Choose Book a Sponsor when your storefront is quiet and you want outbound volume without spending hours hunting ad-buyer emails. A $1 card check tests 200 pitches, and after that you pay 10¢ per email with no monthly fee and 0% commission if you close deals yourself. Keep the conversion math in mind: at their published 2.6 yeses per 1,000 pitches, you need a niche where a single $300–$500+ booking easily covers your outreach credits."),
      ("Can you use both?", "Yes. You can use Passionfroot as your public booking and payment storefront, and point Book a Sponsor's outbound pitches directly to your Passionfroot sponsor page so you get outbound deal flow without building a second checkout."),
    ],
    sources=[
      ("Book a Sponsor pricing ($1 card check for 200 emails, 10¢/email, credit packs, 0% self-close / 15% Close-for-You, live 30-day stats, checked Dec 25, 2026)", "https://bookasponsor.com/pricing"),
      ("Book a Sponsor home page (90-day brand lookup, 30-day first-reply guarantee, checked Dec 25, 2026)", "https://bookasponsor.com/"),
      ("Passionfroot for creators (free for creators, 2% brand-paid fee, 15% on matched deals)", "https://www.passionfroot.me/creators"),
    ]),
  dict(slug='obsidian-to-substack-vs-substack-sovereign-markdown',
    a='to-substack-for-obsidian',
    b='substack-sovereign',
    checked='2026-12-27',
    also=['obsidian', 'ulysses', 'ia-writer'],
    title='To Substack for Obsidian vs Substack Sovereign: Markdown to Substack',
    h1='To Substack for Obsidian vs Substack Sovereign for writing Substack posts in Markdown',
    desc='Compare two ways to turn Markdown into Substack drafts: the free To Substack Obsidian plugin and Substack Sovereign, which syncs GitHub repositories. Pricing, access and limits.',
    short='Pick To Substack for Obsidian if you already write in Obsidian and want a free plugin that also publishes Notes. Pick Substack Sovereign if you write Markdown in any editor and want every push to a GitHub repository to sync as a Substack draft (free for one repo and 100 syncs a month, Pro $5/mo).',
    rows=[('Price', 'Free, open-source (MIT license); optional donations.', 'Free for 1 repo and 100 syncs per month; Pro $5/mo for unlimited repos and syncs.'), ('Where you write', 'Obsidian 1.14 or later.', 'Any Markdown editor, with files committed to GitHub.'), ('How drafts are created', 'Right-click a Markdown file and choose To Substack, then Newsletter, then Create draft.', 'Automatically when you push to the default branch of a connected repository.'), ('Substack Notes', 'Publishes a whole note or a selected excerpt as a Note, with up to 20 images; can also mirror Notes to Mastodon.', "Its homepage describes syncing blog posts as drafts; it doesn't list a Notes publishing feature."), ('Account access', "Sign in through Obsidian on desktop; credentials are kept in Obsidian's secret storage. Mobile requires supplying a session cookie manually.", 'You provide Substack browser session cookies, which the service says are encrypted and stored. Syncing fails when they expire until you paste fresh ones.'), ('Images and limits', 'Uploads local images, resized to at most 1,600 px. Tables, PDFs, audio, video and embedded notes are unsupported.', 'Images via hosted URLs. Supports headings, basic formatting, links, code blocks, quotes, lists and a comment that inserts a subscribe widget.')],
    body=[('Two different Markdown workflows', 'Both tools let you write outside Substack and arrive with a draft you can review before emailing subscribers. To Substack for Obsidian works one note at a time from inside Obsidian. Substack Sovereign watches a GitHub repository, so the whole set of posts stays versioned in Git and you can use whichever editor you like.'), ('Which one to choose', "If your writing already lives in an Obsidian vault, start with the free plugin. If you don't use Obsidian but are comfortable with Git, Substack Sovereign's free plan covers a single publication. Writers who only occasionally use Markdown may prefer to keep copying formatted drafts from Ulysses or another editor without connecting another service to their account."), ('Access and reliability', "Neither tool is made by Substack. The Obsidian plugin says it uses Substack's undocumented API, which may change. Substack Sovereign says Substack has no public API or OAuth and relies on session cookies. Review each draft in Substack before publishing, especially if it contains images or embeds.")],
    sources=[('To Substack for Obsidian on GitHub (README, MIT license, v0.0.31; checked Dec 27, 2026)', 'https://github.com/tcrouzet/obsidian-to-substack'), ('Substack Sovereign official site (features, pricing and FAQ; checked Dec 27, 2026)', 'https://www.substacksovereign.com/')]),
  dict(slug='nostack-vs-readwise-substack-research',
    a='nostack',
    b='readwise',
    checked='2026-12-28',
    also=['notion', 'raindrop-io', 'zotero'],
    title='NoStack vs Readwise: saving Substack posts for research',
    h1='NoStack vs Readwise for saving Substack posts and research',
    desc='NoStack vs Readwise for Substack writers: compare a free Chrome extension that saves full Substack articles and Notes to Notion with Readwise, a paid reader and highlights app.',
    short='Pick NoStack if you already use Notion and mainly want to save full Substack articles and Notes there for free. Pick Readwise if you collect highlights from books, PDFs, newsletters and articles across the web and want to review them later (Full Readwise is $9.99/mo billed yearly, with a 30-day free trial).',
    rows=[
      ('Price', 'Free to add to Chrome; requires a Notion account.', 'Full Readwise $9.99/mo billed yearly; Highlights only or Reader only $7.99/mo billed yearly; Highlights Lite $5.59/mo billed yearly. 30-day free trial.'),
      ('What it saves', 'Full Substack articles and Notes, with headings, images, quotes, author, publication and source link.', 'Reader saves articles, PDFs, EPUBs, emails, YouTube videos, RSS and X threads. Highlights imports from Kindle, Apple, Kobo and other sources.'),
      ('Where it goes', 'Directly into a Notion database you choose.', 'Into Readwise. The Highlights plan can export highlights to Notion, Obsidian and other apps; Highlights Lite cannot export.'),
      ('Automatic saving', 'Optional: saves any Substack article you read for more than 30 seconds.', 'Reader can follow RSS feeds.'),
      ('Reviewing and sharing', 'Optional public reading list showing saved titles, authors, summaries and links.', 'Daily Review brings highlights back by email and in the app.'),
      ('Platforms', 'Chromium browsers: Chrome, Edge, Brave, Arc and Vivaldi.', 'Readwise has its own Reader and Highlights apps.'),
    ],
    body=[
      ('Saving whole posts or collecting highlights', 'NoStack is built for one job: copying Substack articles and Notes into Notion so you can tag and organize them alongside your drafts and editorial calendar. Readwise covers a much wider range of reading and puts more emphasis on highlights, with Daily Review to bring saved passages back.'),
      ('Which one to choose', 'If Notion is already where you plan your newsletter and most of your research comes from Substack, NoStack adds that workflow without another subscription. If you write from books, podcasts, videos and many different websites, Readwise keeps those sources together. You can try Readwise for 30 days before paying.'),
      ('Privacy and limits', 'NoStack connects to Notion through OAuth and says its access token stays in your browser. Its Chrome Web Store listing says its content scripts run on substack.com, and it had 15 users when we checked on Dec 28, 2026. Leave its public reading list off unless you want others to see what you have saved. Whichever tool you use, credit the original writer and quote only short passages when you reuse saved material in your own posts.'),
    ],
    sources=[
      ('NoStack official site (checked Dec 28, 2026)', 'https://nostack.space/'),
      ('NoStack on the Chrome Web Store (features and privacy; checked Dec 28, 2026)', 'https://chromewebstore.google.com/detail/nostack/akoofgheifegigjjajhbagjfnnfkhean'),
      ('Readwise pricing and plan features (checked Dec 28, 2026)', 'https://readwise.io/pricing'),
    ]),
  {'slug': 'vocascript-vs-otter-ai-substack-transcription',
 'a': 'vocascript',
 'b': 'otter-ai',
 'checked': '2026-12-30',
 'also': ['descript', 'castmagic'],
 'title': 'VocaScript vs Otter.ai: transcribing Substack podcasts and interviews',
 'h1': 'VocaScript vs Otter.ai for transcribing Substack audio and interviews',
 'desc': 'VocaScript vs Otter.ai for Substack writers: free transcription limits, paid prices ($10/mo vs $16.99/mo on monthly billing), live recording, file uploads and exports.',
 'short': 'Pick VocaScript if you already have recordings to transcribe: its free plan includes 120 minutes a month, with up to 25 minutes per transcription, and Plus is $10/mo. Pick Otter.ai if you '
          'want to transcribe interviews and calls live as they happen, especially on Zoom, Teams or Google Meet; its free plan allows only 3 file imports in total.',
 'rows': [('Price',
           'Free; Plus $10/mo, Pro $25/mo, Max $100/mo on monthly billing, plus taxes.',
           'Free Basic plan; Pro $16.99/mo monthly or $8.33/mo billed annually; Business and Enterprise plans for teams.'),
          ('Free transcription', '120 minutes a month, up to 25 minutes per transcription and 15 transcriptions a day.', '300 minutes a month, up to 30 minutes per conversation.'),
          ('Importing existing recordings',
           'Upload audio or video, or paste a Substack post link; most Substack links need its browser extension.',
           '3 file imports in total on Free; 10 a month on Pro.'),
          ('Live transcription', 'Its Substack page describes transcribing uploaded files and links to published audio or video.', 'Live transcription, with Zoom, Microsoft Teams and Google Meet support.'),
          ('First paid plan', 'Plus: 30 hours a month and up to 4 hours per transcription.', 'Pro: 1,200 in-app recording minutes a month and up to 90 minutes per meeting.'),
          ('Free exports', 'Text only; other formats need a paid plan.', 'MP3 and TXT; Pro adds PDF, DOCX and SRT.')],
 'body': [('Transcribing files you already have',
           'VocaScript suits writers who recorded an interview or podcast somewhere else and now want a written transcript to pull quotes from or adapt into a post. Its free plan renews every month, '
           'so you can use it regularly for short recordings. For a full-length episode, the 25-minute free limit per transcription means continuing in another part or upgrading.'),
          ('Transcribing a conversation as it happens',
           'Otter.ai transcribes live and is built largely around meetings, which helps if your interviews happen over video calls. Its free plan still gives you 300 minutes a month, but the limit '
           'of 3 file imports over the life of the account makes it a poor fit if most of your audio is already recorded.'),
          ('From transcript to Substack post',
           'Whichever you use, read the quotes you plan to publish against the audio and fix names and punctuation. A full transcript usually needs a lot of cutting before it works as a newsletter. '
           'If you want an audio editor that lets you cut the recording by editing text, see our Otter.ai and Descript comparison.')],
 'sources': [('VocaScript pricing (checked Dec 30, 2026)', 'https://vocascript.com/pricing'),
             ('VocaScript Substack transcriber (checked Dec 30, 2026)', 'https://vocascript.com/transcribe/substack'),
             ('Otter.ai pricing (checked Dec 30, 2026)', 'https://otter.ai/pricing')]},

 {'slug': 'substack-signup-kit-vs-supascribe', 'a': 'substack-signup-kit', 'b': 'supascribe', 'checked': '2027-01-01', 'also': ['carrd', 'tally'], 'title': 'Substack Signup Kit vs Supascribe: custom signup forms for your website', 'h1': 'Substack Signup Kit vs Supascribe for Substack signup forms', 'desc': 'Substack Signup Kit vs Supascribe: compare a free open-source HTML and CSS signup form with a no-code tool for branded Substack forms, popups and landing pages.', 'short': "Pick Substack Signup Kit if you or someone helping you can edit HTML and CSS and you want a free signup form that matches your website. Pick Supascribe if you don't want to write code or also want popups, landing pages and analytics; its free plan covers 2 basic embeds, and paid plans start at $9/mo billed yearly.", 'rows': [('Price', 'Free and open source under the MIT license.', 'Free: 2 basic embeds, first 1,000 views, first 100 new subscribers. Starter $9/mo, Growth $20/mo and Pro $240/mo, all billed yearly, plus applicable tax.'), ('Setup', 'Enter your publication in the generator, copy the embed code and style it with HTML and CSS.', 'Create forms and pages without coding, then paste an embed snippet. A WordPress plugin adds Supascribe blocks.'), ('What you can build', 'An embedded signup form with customizable messages and JavaScript callbacks.', 'Subscribe forms, popups triggered by a timer, scroll or click, feeds of your articles, and landing pages.'), ('Usage limits', 'The makers list no usage limits or subscription.', 'Free plan is limited by views and new subscribers. Paid plans add $2 per extra 10,000 views or 100 subscribers.'), ('Analytics', 'The README documents JavaScript callbacks and warns against forwarding email addresses to analytics.', 'Analytics starts on the Starter plan.'), ('Hosting', 'Loads a commit-pinned script from jsDelivr, or you can host the script yourself.', 'Supascribe provides the embed code through its service.'), ('Main caution', "Uses an undocumented Substack endpoint and can't always confirm a signup in the browser; test it before going live.", 'Usage-based costs rise as the forms get more views and subscribers.')], 'body': [('A free form for a site you can edit', "Substack Signup Kit works well on a personal site where you can change the HTML and CSS. Its generator gives you the embed code, and the included themes are examples, so plan to style the form yourself. You don't need a backend or another account. The project is new, having been announced in December 2026, and its makers say Substack doesn't officially support it."), ('No-code forms, popups and landing pages', "Supascribe is easier if you use a website builder and don't write code. It says its forms can be embedded on WordPress, Squarespace, Wix, Carrd and Framer. You can try it with the free embeds, then pay if you need landing pages or analytics or outgrow the free limits."), ('Start with Substack if you only need something simple', "Substack's own signup embed is free and can be placed on your website. Try that first if you're unsure whether your website sends many readers to your newsletter. Whichever form you choose, submit a test signup and check that the reader receives the confirmation and appears in your subscriber list.")], 'sources': [('Substack Signup Kit generator (checked Jan 1, 2027)', 'https://oakstudios.github.io/substack-signup-kit/'), ('Substack Signup Kit on GitHub (checked Jan 1, 2027)', 'https://github.com/oakstudios/substack-signup-kit'), ('Oakstudios announcement (Dec 21, 2026)', 'https://oak.is/thinking/making-a-customizable-substack-signup-form/'), ('Supascribe features and pricing (checked Jan 1, 2027)', 'https://supascribe.com/')]},
]

data = json.load(open(os.path.join(ROOT, "data", "tools.json")))
TOOLS = data["tools"]; CATS = data["categories"]
CAT = {c["slug"]: c for c in CATS}
BY = {t["slug"]: t for t in TOOLS}
BYCAT = defaultdict(list)
for t in sorted(TOOLS, key=lambda t: t["name"].lower()): BYCAT[t["category"]].append(t)
TODAY = datetime.date.today().isoformat()
e = lambda s: html.escape(str(s or ""), quote=True)
pages = []  # (path, priority) for sitemap

LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#ff5a1f"/><rect x="7" y="8" width="18" height="4" rx="2" fill="#fff"/><rect x="7" y="14" width="18" height="4" rx="2" fill="#fff" opacity=".8"/><rect x="7" y="20" width="12" height="4" rx="2" fill="#fff" opacity=".6"/></svg>'

def tool_meta_desc(t, limit=160):
    """Search-snippet-length description: best-for, then the first pricing clause, cut at a word boundary (never mid-word)."""
    price = t["pricing"].split(";")[0].split(". ")[0].rstrip(".")
    d = f"{t['name']} for Substack writers: {t['best_for']}. Pricing: {price}. Honest verdict, checked {t['verified_on']}."
    if len(d) <= limit:
        return d
    d = f"{t['name']} for Substack writers: {t['best_for']}. Pricing: {price}."
    if len(d) <= limit:
        return d
    cut = d[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:(")
    return cut + "…"

def layout(path, title, desc, body, jsonld=None, js=False, current=None):
    canon = SITE_URL + path
    nav = [("/", "Directory"), ("/guides/%s/" % GUIDE_SLUG, "2026 Guide"), ("/about/", "About"), ("/feature/", "Feature your tool")]
    navh = "".join('<a href="%s"%s%s>%s</a>' % (h, ' aria-current="page"' if h == current else "", ' class="hide-sm"' if h == "/about/" else "", l) for h, l in nav[:-1])
    ld = ('<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)) if jsonld else ""
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(canon)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(canon)}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
{ld}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
<a class="logo" href="/">{LOGO}{BRAND}</a>
<nav class="main" aria-label="Main">{navh}<a class="btn sm brand" href="/feature/">Feature your tool</a></nav>
</div></header>
<main id="main">{TOPCTA if (path == "/" or path.startswith("/tools/") or path.startswith("/compare/")) else ""}{body}</main>
<footer class="site"><div class="wrap cols">
<div><strong>{BRAND}</strong><br>{e(TAGLINE)}.<br>Independent. Not affiliated with, sponsored by, or endorsed by Substack Inc.</div>
<div><a href="/">Directory</a><br><a href="/guides/{GUIDE_SLUG}/">Best tools to grow your Substack in 2026</a><br><a href="/free-substack-tools/">Free tools for Substack writers</a><br><a href="/substack-notes-schedulers/">Substack Notes schedulers compared</a><br><a href="/guides/substack-seo-guide/">Substack SEO guide</a><br><a href="/guides/substack-recommendations-guide/">Substack recommendations &amp; lists guide</a><br><a href="/guides/substack-notes-guide/">Substack Notes guide</a><br><a href="/guides/substack-sponsorships-guide/">Substack sponsorships guide</a><br><a href="/guides/substack-images-guide/">Substack images guide</a><br><a href="/guides/substack-paid-subscriptions-guide/">Substack paid subscriptions guide</a><br><a href="/guides/substack-stats-guide/">Substack stats guide</a><br><a href="/guides/substack-chat-guide/">Substack Chat guide</a><br><a href="/guides/substack-collaborations-guide/">Substack collaborations guide</a><br><a href="/guides/substack-backup-export-guide/">Substack backup &amp; export guide</a><br><a href="/guides/substack-podcast-audio-guide/">Substack podcast, audio &amp; voice-to-text guide</a><br><a href="/guides/substack-welcome-guide/">Substack welcome email guide</a><br>{''.join(f'<a href="/compare/{c["slug"]}/">{e(BY[c["a"]]["name"])} vs {e(BY[c["b"]]["name"])}</a><br>' for c in COMPARISONS)}<a href="/compare/">All comparisons</a><br><a href="/feature/">Feature your tool</a><br><a href="/about/">About &amp; disclosures</a></div>
<div>Some links may be affiliate links; it never changes our verdicts.<br>Data last updated {e(data['generated'])}.<br><a href="/llms.txt">llms.txt</a> · <a href="/sitemap.xml">sitemap</a></div>
</div></footer>
{'<script src="/assets/app.js" defer></script>' if js else '<script src="/assets/app.js" defer></script>'}
</body></html>"""

def write(path, content, priority="0.6"):
    fp = os.path.join(OUT, path.lstrip("/"), "index.html") if path.endswith("/") else os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(content)
    if path.endswith("/"): pages.append((path, priority))

def tags(t):
    out = ['<span class="tag">%s</span>' % e(CAT[t["category"]]["name"])]
    if t.get("free_plan"): out.append('<span class="tag free">Free plan</span>')
    if t.get("substack_specific"): out.append('<span class="tag ss">Built for Substack</span>')
    return "".join(out)

def card(t):
    hay = " ".join([t["name"], t["best_for"], t["verdict"], CAT[t["category"]]["name"], t["pricing"]]).lower()
    return (f'<article class="card" data-cat="{e(t["category"])}" data-free="{1 if t.get("free_plan") else 0}" data-ss="{1 if t.get("substack_specific") else 0}" data-search="{e(hay)}">'
            f'<h3><a href="/tools/{e(t["slug"])}/">{e(t["name"])}</a></h3><p>{e(t["best_for"])}</p><div class="meta">{tags(t)}</div></article>')

FEATURED_PLACEHOLDER = ('<aside class="card featured" aria-label="Featured placement available"><span class="tag">Featured · placeholder</span>'
    '<h3><a href="/feature/">Your tool here</a></h3><p>Reach writers actively looking for tools. Featured spots are clearly labeled as sponsored.</p></aside>')

SUBSTACK_URL = "https://stackkit.substack.com"
SIGNUP = f"""<section class="block" id="newsletter"><div class="wrap"><div class="signup">
<div><h2>One useful tool a week</h2><p>A short weekly email: one tool we've checked, what it costs, and who it's actually for. Free.</p></div>
<div class="embed">
<iframe src="{SUBSTACK_URL}/embed" title="Subscribe to the StackKit newsletter on Substack" width="480" height="150" loading="lazy" frameborder="0" scrolling="no"></iframe>
<p class="fallback">Form not loading? <a href="{SUBSTACK_URL}/subscribe" target="_blank" rel="noopener">Subscribe on Substack →</a></p>
</div></div></div></section>"""

TOPCTA = f"""<aside class="topcta" aria-label="Free download"><div class="wrap"><p><strong>Free:</strong> the 16 tools that run a growing Substack for $0 a month.</p>
<a class="btn sm brand" href="{SUBSTACK_URL}/subscribe" target="_blank" rel="noopener">Get the list →</a></div></aside>"""

# ---------------- Homepage ----------------
def home():
    chips = '<button class="chip" data-cat="all" aria-pressed="true">All</button>' + "".join(
        f'<button class="chip" data-cat="{c["slug"]}" aria-pressed="false">{e(c["name"])}</button>' for c in CATS)
    allcards = sorted(TOOLS, key=lambda t: (t["category"] != "growth", t["name"].lower()))
    grid = FEATURED_PLACEHOLDER + "".join(card(t) for t in allcards)
    cats = "".join(f'<a href="/category/{c["slug"]}/"><strong>{e(c["name"])}</strong> ({len(BYCAT[c["slug"]])})<span>{e(c["desc"])}</span></a>' for c in CATS)
    body = f"""<section class="hero"><div class="wrap">
<h1>Tools to grow your Substack,<br>checked by hand.</h1>
<p class="lead">{len(TOOLS)} verified tools for growth, Notes, analytics, design, editing, audio and sponsorships, each with real pricing and an honest one-line verdict.</p>
<form class="search" role="search" onsubmit="return false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
<label for="q" class="skip">Search tools</label><input id="q" type="search" placeholder="Try “Notes scheduler”, “analytics”, “free”, “podcast”…" autocomplete="off"></form>
<div class="chips" role="group" aria-label="Filter by use case">{chips}</div>
<div class="toggles"><label><input type="checkbox" id="f-free"> Has a free plan</label><label><input type="checkbox" id="f-ss"> Built specifically for Substack</label></div>
</div></section>
<div class="wrap"><p class="count" id="count" aria-live="polite">{len(TOOLS)} tools</p>
<div class="grid" id="grid">{grid}</div><p class="empty" id="empty">No tools match. Try a broader search.</p></div>
<section class="block"><div class="wrap"><h2>Browse by use case</h2><p class="sub">Every category page lists tools with pricing and verdicts.</p><div class="cats">{cats}</div></div></section>
<section class="block"><div class="wrap"><h2>New here? Start with the guide</h2><p class="sub">Our long-form guide picks the tools that matter at each stage, from $0 to a full paid-newsletter stack.</p>
<a class="btn" href="/guides/{GUIDE_SLUG}/">Read: Best tools to grow your Substack in 2026 →</a> <a class="btn" href="/free-substack-tools/">Or start with the free tools →</a> <a class="btn" href="/guides/substack-seo-guide/">Get found on Google: Substack SEO guide →</a> <a class="btn" href="/guides/substack-recommendations-guide/">Grow with recommendations and lists →</a> <a class="btn" href="/guides/substack-notes-guide/">Grow on Substack Notes →</a> <a class="btn" href="/guides/substack-sponsorships-guide/">Land your first sponsor →</a> <a class="btn" href="/guides/substack-images-guide/">Get your Substack images right →</a> <a class="btn" href="/guides/substack-paid-subscriptions-guide/">Turn on paid subscriptions →</a> <a class="btn" href="/guides/substack-stats-guide/">Read your Substack stats →</a> <a class="btn" href="/guides/substack-chat-guide/">Run a subscriber chat →</a> <a class="btn" href="/guides/substack-collaborations-guide/">Collaborate with other writers →</a> <a class="btn" href="/guides/substack-backup-export-guide/">Back up &amp; export your Substack →</a> <a class="btn" href="/guides/substack-podcast-audio-guide/">Start a podcast or add audio →</a> <a class="btn" href="/guides/substack-welcome-guide/">Welcome new subscribers →</a></div></section>
{SIGNUP}"""
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE_URL + "/", "description": TAGLINE,
          "potentialAction": {"@type": "SearchAction", "target": SITE_URL + "/?q={search_term_string}", "query-input": "required name=search_term_string"}}
    write("/", layout("/", f"{BRAND}: Tools to grow your Substack newsletter ({len(TOOLS)} verified)",
        f"A hand-checked directory of {len(TOOLS)} tools for Substack writers: growth, Notes scheduling, analytics, design, editing, audio and sponsorships, with real pricing and honest verdicts.",
        body, ld, current="/"), "1.0")

# ---------------- Category pages ----------------
CAT_NOTES = {
    "design": ('<div class="card" style="margin:18px 0"><h2 style="margin-top:0">Check Substack\'s own site editor first</h2>'
               '<p>On Nov 12, 2026 Substack launched new website design tools: seven themes, a Mini-Editor on your publication homepage for layouts, color palettes and fonts, '
               'and a Full Editor for your Home, Welcome and Post pages (header, hero, body, footer, custom colors, typefaces and a logo or wordmark image), with desktop, tablet and mobile web previews. '
               'Changes don\'t show in the Substack app, which keeps its own layout. '
               '<a href="https://on.substack.com/p/your-substack-now-with-more-ways" target="_blank" rel="noopener">Substack\'s announcement ↗</a></p>'
               '<p>So use the built-in editor for your site\'s look, and the tools below for what it doesn\'t make: header and preview images, social cards and logos. '
               'Sizes and a side-by-side are in <a href="/compare/canva-vs-kittl-substack-images/">Canva vs Kittl for Substack images</a>.</p><p>For the first page new visitors see and the first email they receive, read our <a href="/guides/substack-welcome-guide/">Substack welcome email and welcome page guide</a>.</p>'
               '<p>Before you upload, shrink big exports and screenshots with <a href="/tools/squoosh/">Squoosh</a> (free, runs in your browser) so posts load faster on phones. Every recommended size, thumbnail cropping and alt text are in our <a href="/guides/substack-images-guide/">Substack images guide</a>.</p></div>'),
    "editing": ('<div class="card" style="margin:18px 0"><h2 style="margin-top:0">Your post title is your email subject line</h2>'
               '<p>On Substack, the title you type in the editor is what lands in the inbox. The separate SEO title and SEO description in post settings only affect search results: Substack says they don\'t change how the post appears in email, in the app or on your site, and recommends keeping the SEO title under 60 characters. '
               '<a href="https://on.substack.com/p/substack-seo-guide" target="_blank" rel="noopener">Substack\'s SEO guide ↗</a></p>'
               '<p>If you have at least 200 subscribers, Substack can test titles for you: on the Publish page, scroll to "Run a title test", add alternate titles, and pick a test size and length (Substack suggests 50% of recipients for one hour). The title with the highest open rate is sent to everyone else automatically. '
               '<a href="https://support.substack.com/hc/en-us/articles/36026518014100-How-do-I-test-different-titles-for-email-newsletters-on-Substack" target="_blank" rel="noopener">Substack Help: title testing ↗</a></p>'
               '<p>To brainstorm options before a test, <a href="/tools/headline-studio/">Headline Studio</a> scores titles and has a free plan. For the search-facing title, see our <a href="/guides/substack-seo-guide/">Substack SEO guide</a>.</p></div>'),
}

CAT_NOTES["monetization"] = ('<div class="card" style="margin:18px 0"><h2 style="margin-top:0">Paid subscriptions come first</h2>'
               '<p>Substack\'s own paid tier is the main income for most writers: Substack keeps 10%, Stripe charges 2.9% + $0.30 per US card payment plus 0.7% for recurring billing, and the minimum is $5 a month and $30 a year. '
               'From December 1, 2026 Substack also collects and remits sales tax and VAT for you at no extra cost. '
               '<a href="https://support.substack.com/hc/en-us/articles/360037607131-How-much-does-Substack-cost" target="_blank" rel="noopener">Substack Help: fees ↗</a></p>'
               '<p>Setup, fees worked out, founding plans, paywalls, discounts and Boost are in our <a href="/guides/substack-paid-subscriptions-guide/">Substack paid subscriptions guide</a>. The tools below are for income on top of that.</p></div>')

CAT_NOTES["analytics"] = ('<div class="card" style="margin:18px 0"><h2 style="margin-top:0">Start with Substack\'s own stats</h2>'
               '<p>Substack\'s dashboard already shows open rate, engagement rate and new subscribers for each post, and Analytics → Sources shows where visitors and subscribers came from. Open rate misses readers who block images or use mail-privacy features, and since October 14, 2026 Substack doesn\'t record email opens from subscribers in France or Italy. '
               '<a href="https://support.substack.com/hc/en-us/articles/5320347155860-A-guide-to-Substack-metrics" target="_blank" rel="noopener">Substack Help: metrics ↗</a></p>'
               '<p>What every number means, how to connect Google Analytics and tag the links you share, and a monthly routine are in our <a href="/guides/substack-stats-guide/">Substack stats guide</a>. Add the tools below when you need more than that.</p></div>')

CAT_LLMS = {'growth': "Note: Substack's free built-in Notes scheduler is compared with third-party tools at https://stackkit.ink/substack-notes-schedulers/. StackSignal (from $14/mo) combines Substack, LinkedIn and Instagram stats with Notes scheduling and optional welcome DMs for new subscribers: https://stackkit.ink/tools/stacksignal/",
 'embeds': 'Note: to add a custom Substack signup form to your own website, Substack Signup Kit is free and requires editing HTML and CSS; Supascribe is a no-code option with forms, popups and landing pages. Comparison: https://stackkit.ink/compare/substack-signup-kit-vs-supascribe/',
 'planning': "Note: for an official backup of your own Substack, use Substack's built-in export (Settings → Exports for posts, Subscribers → Export for the subscriber CSV). Third-party export tools and a monthly backup routine are covered in the backup and export guide: https://stackkit.ink/guides/substack-backup-export-guide/ To save a week of essays from several publications for offline reading, Staple is free: https://stackkit.ink/tools/staple/",
 'analytics': "Note: start with Substack's built-in stats (post page: open rate, engagement rate, new subscribers; Analytics > Sources: visitors and subscribers by source; Subscribers tab: activity stars, subscription source). Opens are recorded via image loading or app views, so readers who block images or use mail-privacy features may be missed; since Oct 14, 2026 email opens from subscribers in France or Italy aren't recorded. Google Analytics connects in Settings > Analytics (GA4 ID starting G-). Sources: https://support.substack.com/hc/en-us/articles/5320347155860-A-guide-to-Substack-metrics and https://support.substack.com/hc/en-us/articles/360044139052-How-are-Opens-captured-on-Substack. Full guide: https://stackkit.ink/guides/substack-stats-guide/",
 'editing': 'Note: on Substack the post title is also the email subject line; the separate SEO title/description in post settings only affect search results (Substack recommends an SEO title under 60 characters; source: https://on.substack.com/p/substack-seo-guide). Publications with 200+ subscribers can run a built-in title test from the Publish page ("Run a title test"; suggested 50% of recipients for 1 hour; the winning title is sent to the rest automatically; source: https://support.substack.com/hc/en-us/articles/36026518014100-How-do-I-test-different-titles-for-email-newsletters-on-Substack). For brainstorming titles, Headline Studio has a free plan: https://stackkit.ink/tools/headline-studio/ Substack also has a built-in AI check: Scan for AI text (since July 21, 2026) uses Pangram to estimate how much of a post or Note is human-written or AI-assisted; readers can run it in the Substack Reader on the web and the iOS app, writers can scan a draft from the Publish page, add a '
            '"How I make this" statement in Settings, disable detection per post or Note, and report detection errors (source: https://support.substack.com/hc/en-us/articles/50891130623508-How-can-I-detect-AI-on-Substack). Comparison: https://stackkit.ink/compare/pangram-vs-grammarly-ai-detector-substack/ Long posts can get a clickable table of contents from Substack ToC: https://stackkit.ink/tools/substack-toc/',
 'monetization': "Note: Substack's paid subscriptions are the main income source: Substack keeps 10%, Stripe 2.9% + $0.30 per US card payment plus 0.7% Billing; minimum $5/month and $30/year (USD); from Dec 1, 2026 Substack collects and remits sales tax/VAT at no extra cost. Sources: https://support.substack.com/hc/en-us/articles/360037607131-How-much-does-Substack-cost and https://substack.com/taxes. Full guide: https://stackkit.ink/guides/substack-paid-subscriptions-guide/",
 'design': "Note: since Nov 12, 2026 Substack has a built-in website editor (seven themes; Mini-Editor and Full Editor for layouts, colors, fonts, header, hero, footer and logo on Home, Welcome and Post pages; not shown in the Substack app). Use it for your site's look and the tools below for images. Source: https://on.substack.com/p/your-substack-now-with-more-ways. Before uploading, compress large images with Squoosh (free, in-browser): https://stackkit.ink/tools/squoosh/. Image sizes, thumbnail cropping, free photo licenses and alt text: https://stackkit.ink/guides/substack-images-guide/ For free quote cards from Substack Notes, try Navid.me Post Image Generator: https://stackkit.ink/tools/navid-me-post-image-generator/ Welcome page and welcome email guide: https://stackkit.ink/guides/substack-welcome-guide/"}

def category(c):
    ts = BYCAT[c["slug"]]
    rows = "".join(f'<tr><td><a href="/tools/{t["slug"]}/"><strong>{e(t["name"])}</strong></a></td><td>{e(t["best_for"])}</td><td>{e(t["pricing"])}</td></tr>' for t in ts)
    cmps = "".join(f'<li><a href="/compare/{x["slug"]}/">{e(BY[x["a"]]["name"])} vs {e(BY[x["b"]]["name"])} for Substack</a></li>' for x in COMPARISONS if BY[x["a"]]["category"] == c["slug"] or BY[x["b"]]["category"] == c["slug"])
    cmps = f"<h2>Comparisons</h2><ul>{cmps}</ul>" if cmps else ""
    others = " · ".join(f'<a href="/category/{o["slug"]}/">{e(o["name"])}</a>' for o in CATS if o["slug"] != c["slug"])
    body = f"""<div class="wrap page"><div class="crumbs"><a href="/">Directory</a> / {e(c['name'])}</div>
<h1>{e(c['name'])} tools for Substack writers</h1><p class="sub">{e(c['desc'])}</p>{CAT_NOTES.get(c["slug"], "")}
<div class="grid">{''.join(card(t) for t in ts)}{FEATURED_PLACEHOLDER}</div>
<h2>Pricing at a glance</h2><div class="table-wrap"><table class="cmp"><thead><tr><th>Tool</th><th>Best for</th><th>Pricing (last checked dates on each tool page)</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small">Prices change. Always confirm on the vendor's site.</p>
{cmps}{f'<p><a href="/free-substack-tools/#{c["slug"]}">Only want free options? See the free {e(c["name"].lower())} tools →</a></p>' if any(t.get("free_plan") for t in ts) else ""}<p class="small">Other categories: {others}</p></div>{SIGNUP}"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": c["name"] + " tools",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE_URL + f"/tools/{t['slug']}/", "name": t["name"]} for i, t in enumerate(ts)]}
    write(f"/category/{c['slug']}/", layout(f"/category/{c['slug']}/", f"Best {c['name']} tools for Substack writers ({TODAY[:4]}) | {BRAND}",
        f"{len(ts)} hand-checked {c['name'].lower()} tools for Substack writers, including " + ", ".join(t['name'] for t in [x for x in ts if x['slug'] not in ('dispatchrly','swapstack','substack-insights')][:4]) + ". Real pricing and honest verdicts.", body, ld), "0.8")

# ---------------- Tool pages ----------------
def tool(t):
    c = CAT[t["category"]]
    rel = [o for o in BYCAT[t["category"]] if o["slug"] != t["slug"]][:6]
    aff = t["affiliate_program"] == "yes"
    affnote = ("This vendor runs an affiliate program, so we may earn a commission if you sign up through StackKit in the future. It doesn't affect the verdict."
               if aff else "We have no affiliate relationship with this vendor.")
    # TODO: when an affiliate link is approved, swap t['url'] for the tracking link and use rel="sponsored noopener".
    body = f"""<div class="wrap page"><div class="crumbs"><a href="/">Directory</a> / <a href="/category/{c['slug']}/">{e(c['name'])}</a> / {e(t['name'])}</div>
<div class="tool-head"><div><h1>{e(t['name'])}</h1><div class="meta" style="display:flex;gap:6px;flex-wrap:wrap">{tags(t)}</div></div>
<a class="btn brand" href="{e(t['url'])}" target="_blank" rel="noopener">Visit {e(t['name'])} ↗</a></div>
<p class="verdict"><strong>Our verdict:</strong> {e(t['verdict'])}</p>
<div class="facts">
<div class="fact"><h2>Best for</h2><p>{e(t['best_for'])}</p></div>
<div class="fact"><h2>Pricing</h2><p>{e(t['pricing'])}</p><p class="small">Source: {e(t['pricing_source'])}</p></div>
<div class="fact"><h2>Website</h2><p><a href="{e(t['url'])}" target="_blank" rel="noopener">{e(t['url'].replace('https://','').rstrip('/'))}</a></p></div>
<div class="fact"><h2>Last checked</h2><p>{e(t['verified_on'])}</p></div>
</div>
{f'<p class="small">Note: {e(t["notes"])}</p>' if t.get("notes") and not t["notes"].startswith("Affiliate") else ''}
<p class="small">Disclosure: {affnote} {BRAND} is independent and not affiliated with Substack Inc. Spot an error? Email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.</p>
{'<p><a href="/substack-notes-schedulers/">Compare every Substack Notes scheduler, including the free built-in one →</a></p>' if t["slug"] in [x[0] for x in SCHEDULERS] else ''}
{''.join(f'<p><a href="/compare/{x["slug"]}/">Compare: {e(BY[x["a"]]["name"])} vs {e(BY[x["b"]]["name"])} for Substack →</a></p>' for x in COMPARISONS if t["slug"] in (x["a"], x["b"], *x.get("also", ())))}
<h2>Other {e(c['name'].lower())} tools</h2><div class="grid">{''.join(card(o) for o in rel)}</div>
{f'<p><a href="/guides/substack-seo-guide/">How to use {e(t["name"])} in our Substack SEO guide →</a></p>' if t["slug"] in SEO_TOOLS else ''}
{f'<p><a href="/guides/substack-recommendations-guide/">Where {e(t["name"])} fits in our Substack recommendations guide →</a></p>' if t["slug"] in REC_TOOLS else ''}
{f'<p><a href="/guides/substack-notes-guide/">Where {e(t["name"])} fits in our Substack Notes guide →</a></p>' if t["slug"] in NOTES_TOOLS else ''}
{f'<p><a href="/guides/substack-sponsorships-guide/">Where {e(t["name"])} fits in our Substack sponsorships guide →</a></p>' if t["slug"] in SPON_TOOLS else ''}
{f'<p><a href="/guides/substack-images-guide/">Where {e(t["name"])} fits in our Substack images guide →</a></p>' if t["slug"] in IMG_TOOLS else ''}
{f'<p><a href="/guides/substack-paid-subscriptions-guide/">Where {e(t["name"])} fits in our Substack paid subscriptions guide →</a></p>' if t["slug"] in PAID_TOOLS else ''}
{f'<p><a href="/guides/substack-stats-guide/">Where {e(t["name"])} fits in our Substack stats guide →</a></p>' if t["slug"] in STATS_TOOLS else ''}
{f'<p><a href="/guides/substack-chat-guide/">Where {e(t["name"])} fits in our Substack Chat guide →</a></p>' if t["slug"] in CHAT_TOOLS else ''}
{f'<p><a href="/guides/substack-collaborations-guide/">Where {e(t["name"])} fits in our Substack collaborations guide →</a></p>' if t["slug"] in COLLAB_TOOLS else ''}
{f'<p><a href="/guides/substack-backup-export-guide/">Where {e(t["name"])} fits in our Substack backup &amp; export guide →</a></p>' if t["slug"] in BACKUP_TOOLS else ''}
{f'<p><a href="/guides/substack-podcast-audio-guide/">Where {e(t["name"])} fits in our Substack podcast, audio &amp; voice-to-text guide →</a></p>' if t["slug"] in AUDIO_TOOLS else ''}
{f'<p><a href="/guides/substack-welcome-guide/">Where {e(t["name"])} fits in our Substack welcome email guide →</a></p>' if t["slug"] in WELCOME_TOOLS else ''}
{f'<p><a href="/guides/{GUIDE_SLUG}/">See where {e(t["name"])} fits in our 2026 growth guide →</a></p>' if t['slug'] in GUIDE_TOOLS else f'<p><a href="/guides/{GUIDE_SLUG}/">Read our 2026 growth guide →</a></p>'}</div>"""
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": t["name"], "url": t["url"], "applicationCategory": "BusinessApplication",
          "description": t["best_for"], "review": {"@type": "Review", "author": {"@type": "Organization", "name": BRAND}, "reviewBody": t["verdict"]}}
    write(f"/tools/{t['slug']}/", layout(f"/tools/{t['slug']}/", f"{t['name']} for Substack writers: pricing & verdict | {BRAND}",
        tool_meta_desc(t), body, ld), "0.7")

# ---------------- Feature page ----------------
def feature():
    def btn(key, label):
        return (f'<span class="todo-label">TODO: Stripe Payment Link</span>'
                f'<a class="btn brand" href="#{STRIPE[key]}" data-todo="Replace with Stripe Payment Link ({STRIPE[key]})">{label}</a>')
    body = f"""<div class="wrap page"><div class="crumbs"><a href="/">Directory</a> / Feature your tool</div>
<h1>Put your tool in front of Substack writers</h1>
<p class="sub" style="max-width:720px">{BRAND} readers are newsletter writers actively looking for tools to grow free and paid subscribers. Sponsored placements are always labeled, and sponsorship never buys a better verdict.</p>
<div class="tiers">
<div class="tier"><h2>Fast-track listing</h2><div class="price">$49 <small>one-time</small></div>
<p>Skip the free-submission queue. We review and publish within 5 business days if your tool qualifies.</p>
<ul><li>Priority review</li><li>Standard listing with an honest verdict</li><li>No guarantee of inclusion: refunded if rejected</li></ul>{btn('fast_track','Get fast-tracked')}</div>
<div class="tier"><h2>Featured in a category</h2><div class="price">$59 <small>/ month</small></div>
<p>Pinned "Featured" card at the top of one category page.</p>
<ul><li>One category of your choice</li><li>Clearly labeled sponsored</li><li>Cancel anytime</li></ul>{btn('featured_category','Feature in a category')}</div>
<div class="tier pop"><h2>Featured on the homepage</h2><div class="price">$129 <small>/ month</small></div>
<p>The featured card in the main directory grid, seen by every visitor.</p>
<ul><li>Homepage + one category</li><li>Limited to 2 sponsors at a time</li><li>Clearly labeled sponsored</li></ul>{btn('featured_home','Feature on the homepage')}</div>
<div class="tier"><h2>Newsletter sponsor slot</h2><div class="price">$79 <small>/ issue</small></div>
<p>The single sponsor block in our weekly "one useful tool" email.</p>
<ul><li>~60 words + link</li><li>One sponsor per issue</li><li>Launch pricing while the list grows</li></ul>{btn('newsletter_slot','Book a newsletter slot')}</div>
</div>
<div class="prose"><h2>Free submissions</h2><p>Listing is free. Email <a href="mailto:{CONTACT_EMAIL}?subject=Tool%20submission">{CONTACT_EMAIL}</a> with your tool's name, URL, pricing page and why Substack writers should care. Free submissions are reviewed in batches.</p>
<h2>Our rules</h2><ul><li>We only list tools we can verify exist and are usable today.</li><li>Paid placement buys visibility, never a better verdict.</li><li>Sponsored and affiliate links are labeled.</li><li>We may decline sponsors that aren't relevant or trustworthy for writers.</li></ul></div>
<p class="small">Prices are launch placeholders. TODO: confirm final pricing and connect Stripe Payment Links.</p></div>"""
    write("/feature/", layout("/feature/", f"Feature your tool to Substack writers | {BRAND} sponsorships",
        "Reach newsletter writers growing on Substack: featured listings, newsletter sponsor slots and fast-track submissions on StackKit.", body, current="/feature/"), "0.6")

# ---------------- About page ----------------
def about():
    body = f"""<div class="wrap page prose"><div class="crumbs"><a href="/">Directory</a> / About</div>
<h1>About {BRAND}</h1>
<p>{BRAND} is a directory of tools for writers growing a newsletter on Substack, whether you want more free subscribers, more paid conversions, or simply less busywork.</p>
<h2>How we pick and check tools</h2>
<ul><li>Every tool listed was checked on the vendor's own website on {e(data['generated'])}: the site loads, the product exists, and it's usable today.</li>
<li>Pricing comes from the official pricing page where it's readable. When a page couldn't be read directly, we say where the figure came from.</li>
<li>Verdicts are short and honest, including caveats such as browser extensions that act in your logged-in Substack session.</li>
<li>We don't list tools we couldn't verify, and we remove tools that shut down or stop accepting customers.</li></ul>
<h2>How {BRAND} makes money</h2>
<p>Clearly labeled sponsored placements (featured listings and newsletter sponsor slots), paid fast-track review for submissions, and affiliate links for some tools. None of these change a tool's verdict. Tools with a verified affiliate program are noted on their page.</p>
<h2>Not affiliated with Substack</h2><p>{BRAND} is independent and not affiliated with, sponsored by, or endorsed by Substack Inc. "Substack" is a trademark of its owner and is used here only to describe compatibility.</p>
<h2>Contact</h2><p>Corrections, submissions and sponsorships: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.</p></div>{SIGNUP}"""
    write("/about/", layout("/about/", f"About {BRAND}: how we verify tools for Substack writers",
        "How StackKit verifies tools, makes money, and stays independent. Not affiliated with Substack Inc.", body, current="/about/"), "0.5")

# ---------------- Guide ----------------
def L(slug):
    t = BY[slug]; return f'<a href="/tools/{slug}/">{e(t["name"])}</a>'
def P(slug): return e(BY[slug]["pricing"])
def guide():
    sections = [
      ("1. Start with the free basics", "Before paying for anything, set up the free foundations. They cover most of what a new publication needs.",
       ["google-analytics", "canva", "grammarly", "hemingway-editor", "notion", "unsplash"]),
      ("2. Get subscribers from other newsletters", "Recommendations are one of the most reliable growth channels for newsletters. If you also have a personal site, make the signup form there worth using.",
       ["sparkloop", "supascribe"]),
      ("3. Win on Substack Notes", "Notes is where Substack readers discover new writers. Substack now schedules single Notes natively; the tools below add batch queues, cross-posting and, most importantly, attribution: which Notes actually bring subscribers. For every scheduler side by side, see <a href=\"/substack-notes-schedulers/\">Substack Notes schedulers compared</a>.",
       ["buffer", "writestack", "narrareach", "stacksweller", "subshack"]),
      ("4. Cross-post where your readers already are", "Pick one or two networks where your audience lives and repurpose each post there, rather than spreading yourself across all of them.",
       ["typefully", "taplio", "hypefury", "repurpose-io"]),
      ("5. Measure what converts to paid", "Opens and likes aren't revenue. Once you have paid subscribers, track which posts drive upgrades and where churn comes from.",
       ["byline-os", "subshack", "bitly", "plausible"]),
      ("6. Add audio and video", "Substack supports podcasts and video. Audio versions and short clips can reach people who won't read a 2,000-word post.",
       ["descript", "elevenlabs", "riverside", "opusclip", "adobe-podcast"]),
      ("7. Earn beyond subscriptions", "Sponsorships, digital products and tips can out-earn paid subscriptions for some niches, and they don't put your writing behind a paywall.",
       ["hecto", "swapstack", "paved", "gumroad", "ko-fi"]),
    ]
    assert {x for _,_,sl in sections for x in sl} == GUIDE_TOOLS, 'GUIDE_TOOLS out of sync'
    secs = ""
    for h, intro, slugs in sections:
        items = "".join(f"<li><strong>{L(s)}</strong>: {e(BY[s]['verdict'])} <em>Pricing: {P(s)}</em></li>" for s in slugs)
        secs += f"<h2>{h}</h2><p>{intro}</p><ul>{items}</ul>"
    stacks = [
      ("The $0 stack", "Brand-new publication, under ~500 subscribers.", ["google-analytics", "canva", "grammarly", "notion", "buffer", "subshack", "sparkloop"]),
      ("The ~$25/month stack", "Posting Notes daily and starting to convert paid readers.", ["writestack", "canva", "hemingway-editor", "google-analytics", "sparkloop"]),
      ("The paid-newsletter operator stack", "Hundreds of paid subscribers; growth and churn are now business metrics.", ["byline-os", "writestack", "typefully", "descript", "hecto", "notion"]),
    ]
    st = "".join(f"<h3>{n}</h3><p>{d}</p><ul>" + "".join(f"<li>{L(s)}: {P(s)}</li>" for s in sl) + "</ul>" for n, d, sl in stacks)
    allslugs = []
    for _, _, sl in sections:
        for s in sl:
            if s not in allslugs: allslugs.append(s)
    rows = "".join(f'<tr><td>{L(s)}</td><td>{e(CAT[BY[s]["category"]]["name"])}</td><td>{e(BY[s]["best_for"])}</td><td>{P(s)}</td></tr>' for s in allslugs)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides</div>
<h1>Best tools to grow your Substack in 2026</h1>
<p class="small">Updated {e(data['generated'])} · Every tool and price below was checked on the vendor's site · {len(allslugs)} tools</p>
<p>Substack gives you a lot out of the box: hosting, email, payments, recommendations and Notes. So the question isn't "what do I need?" but "what fills the gaps that limit my growth?" This guide walks through those gaps in the order most writers hit them, recommends specific tools for each, and is upfront about the trade-offs.</p>
<p><strong>The short version:</strong> start free (Google Analytics, Canva, Grammarly, Notion). Join a recommendation network early ({L('sparkloop')}). Treat Notes as your main discovery channel and measure which Notes convert ({L('subshack')} is free, {L('writestack')} is the full suite). Add revenue analytics ({L('byline-os')}) once paid subscribers matter.</p>
{secs}
<h2>Starter stacks by budget</h2>{st}
<h2>A word on browser extensions and your Substack login</h2>
<p>Substack has no official public API for most of this, so many Substack-specific tools work through a browser extension or by holding your logged-in Substack session. That's how tools like WriteStack, StackSweller, Subshack and Byline OS's live sync function. It's common and often fine, but read each tool's privacy page, prefer read-only or CSV modes when they exist, and be wary of anything that auto-follows, auto-likes or messages people for you.</p>
</div>
<h2>All tools in this guide</h2><div class="table-wrap"><table class="cmp"><thead><tr><th>Tool</th><th>Category</th><th>Best for</th><th>Pricing</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small">Prices change; confirm on each vendor's site. Some vendors run affiliate programs; that never affects inclusion or verdicts. See <a href="/about/">disclosures</a>.</p>
<p><a class="btn" href="/">Browse all {len(TOOLS)} tools →</a></p></div>{SIGNUP}"""
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "Best tools to grow your Substack in 2026", "dateModified": data["generated"],
          "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + f"/guides/{GUIDE_SLUG}/"}
    write(f"/guides/{GUIDE_SLUG}/", layout(f"/guides/{GUIDE_SLUG}/", f"Best tools to grow your Substack in 2026 (verified picks) | {BRAND}",
        "The tools that actually help Substack writers grow free and paid subscribers in 2026: recommendations, Notes, analytics, cross-posting, audio and sponsorships, with real pricing.", body, ld, current=f"/guides/{GUIDE_SLUG}/"), "0.9")

# ---------------- Free tools hub ----------------
FREE_SLUG = "/free-substack-tools/"
def free_tools():
    ft = [t for t in TOOLS if t.get("free_plan")]
    secs = ""
    for c in CATS:
        ts = [t for t in BYCAT[c["slug"]] if t.get("free_plan")]
        if not ts: continue
        items = "".join(f'<li><strong><a href="/tools/{t["slug"]}/">{e(t["name"])}</a></strong>: {e(t["best_for"])}. <em>Pricing: {e(t["pricing"])}</em></li>' for t in ts)
        secs += f'<h2 id="{c["slug"]}">{e(c["name"])} ({len(ts)})</h2><ul>{items}</ul><p class="small">More: <a href="/category/{c["slug"]}/">all {e(c["name"].lower())} tools, free and paid</a>.</p>'
    ss = [t for t in ft if t.get("substack_specific")]
    starter = [s for s in ["google-analytics", "google-search-console", "canva", "grammarly", "hemingway-editor", "notion", "buffer", "subshack", "sparkloop"] if s in BY and BY[s].get("free_plan")]
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Free tools</div>
<h1>Free tools for Substack writers</h1>
<p class="small">Updated {e(data['generated'])} · {len(ft)} of our {len(TOOLS)} hand-checked tools have a free plan · Prices and limits checked on each vendor's site</p>
<p>You can grow a Substack without paying for any software. Substack already handles hosting, email, payments, recommendations and Notes, and the gaps that remain (analytics, images, editing, scheduling, planning) all have free options. This page lists every tool in the StackKit directory with a genuine free plan, grouped by what it helps you do, with the paid upgrade next to it so you know where the limits are.</p>
<p><strong>A free starter kit:</strong> {", ".join(L(s) for s in starter)}. That covers traffic sources, search, header images, proofreading, planning, Notes scheduling and recommendations for $0.</p>
<p>"Free plan" here means you can keep using the tool without paying, not just a time-limited trial. Free tiers usually come with limits such as watermarks, monthly credits or a cap on scheduled posts; those limits are in each tool's pricing line below.</p>
<p><strong>Built specifically for Substack and free:</strong> {", ".join(L(t["slug"]) for t in ss)}.</p>
{secs}
<h2>Before you install a free browser extension</h2>
<p>Several free Substack tools are browser extensions that read data through your logged-in Substack session. That's normal, but check each tool's privacy page, prefer read-only modes, and avoid anything that follows, likes or messages people automatically. Our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a> explains when paid tools start to make sense.</p>
<p class="small">Free plans change. Always confirm on the vendor's site. See <a href="/about/">how we verify tools</a>.</p></div></div>{SIGNUP}"""
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Free tools for Substack writers", "description": f"{len(ft)} hand-checked tools with free plans for Substack writers.", "dateModified": data["generated"], "url": SITE_URL + FREE_SLUG,
           "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE_URL + f"/tools/{t['slug']}/", "name": t["name"]} for i, t in enumerate(ft)]}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Can you grow a Substack with only free tools?",
           "acceptedAnswer": {"@type": "Answer", "text": "Yes. Substack includes hosting, email, payments, recommendations and Notes. Free plans from tools like " + ", ".join(BY[s]["name"] for s in starter) + " cover analytics, search, design, editing, planning and Notes scheduling."}}]}]
    write(FREE_SLUG, layout(FREE_SLUG, f"{len(ft)} free tools for Substack writers (checked {data['generated']}) | {BRAND}",
        f"Every free tool in StackKit's hand-checked directory for Substack writers: {len(ft)} tools for analytics, Notes, design, editing, planning, audio and monetization, with free-plan limits and paid prices.", body, ld), "0.9")

# ---------------- Notes schedulers hub ----------------
SCHED_SLUG = "/substack-notes-schedulers/"
# (slug, batch queue?, how it publishes). Every claim checked 2026-10-24 on the cited sources / the tool's listing sources.
SCHEDULERS = [
  ("buffer", "Yes, plus every other social channel", "Buffer says it connects to Substack directly; Notes sit in the same calendar as your other channels. Free plan included (checked 2026-10-26)."),
  ("typefully", "Yes, alongside X, LinkedIn, Threads, Bluesky and Mastodon", "You connect Substack in Typefully's settings by authorizing your account on Substack. Notes only (no long-form posts, no video), and included on the free plan (checked 2026-10-26)."),
  ("eden", "Yes, plus X, LinkedIn, Threads, Instagram, TikTok, Facebook, YouTube and more (Creator Starter+)", "Hands most Notes and articles to Substack's native scheduler so they publish with devices off; reply threads post live and need Chrome or the Eden Mac app near the slot (checked 2026-11-06)."),
  ("narrareach", "Yes", "Hands Notes to Substack's own scheduler rather than posting from a stored session."),
  ("subflowai", "Yes (up to 30 at once, visual calendar)", "Chrome extension that schedules Notes on Substack's servers through your logged-in session, so they publish with Chrome closed."),
  ("notesiq", "Weekly queue", "Chrome extension that publishes through Substack's composer in your logged-in session."),
  ("notestack", "Yes (Starter: 7 new scheduled Notes a month; Pro: unlimited; Notes analytics free)", "Chrome extension; its FAQ says queued Notes are handed to Substack's own scheduler so they post with Chrome closed (checked 2026-11-26)."),
  ("writestack", "Yes (bulk scheduling, reorderable queue, calendar)", "Chromium extension: click Sync to hand queued Notes to Substack's native scheduler (checked 2026-11-06)."),
  ("substack-pro-studio", "Yes (visual weekly calendar, bulk upload, drip mode)", "Chrome extension with server-side handoff to Substack's native Notes scheduler so Notes publish with your laptop closed (checked 2026-11-06)."),
  ("stackbuddy", "Yes (posting slots fill automatically; free plan keeps scheduling)", "Chrome extension syncs each Note into Substack's own scheduler, so Substack publishes it; Chrome only needs to be open while syncing (checked 2026-10-28)."),
  ("quick-viral-notes", "Yes (queue a week of Notes in one session)", "Separate Chrome extension posts each Note at its scheduled time through your logged-in Substack session; your browser must be running (checked 2026-11-18)."),
  ("stacksweller", "Yes (cloud queue)", "Cloud service that holds your Substack session so the queue runs with your laptop closed."),
  ("dispatchrly", "Yes (posting-time queue and visual calendar)", "Chrome extension that posts from your browser: its user guide says Chrome and a Substack tab must stay open for scheduled Notes to go out (checked 2026-12-07)."),
  ("substack-autopilot", "Yes (write a week of Notes and schedule them in one click; free plan)", "Chrome extension; its Chrome Web Store listing says Notes are queued in Substack's native scheduler, so they publish with your browser closed (checked 2026-12-10)."),
]
def schedulers():
    rows = '<tr><td><strong>Substack (built in)</strong></td><td>Free</td><td>No: one Note at a time</td><td>Substack\'s own servers. Scheduled Notes wait in your Drafts tab, where you can still edit them.</td></tr>'
    rows += "".join(f"<tr><td>{L(sl)}</td><td>{P(sl)}</td><td>{e(b)}</td><td>{e(h)}</td></tr>" for sl, b, h in SCHEDULERS if sl in BY)
    verdicts = "".join(f"<li><strong>{L(sl)}</strong>: {e(BY[sl]['verdict'])}</li>" for sl, _, _ in SCHEDULERS if sl in BY)
    names = [BY[sl]["name"] for sl, _, _ in SCHEDULERS if sl in BY]
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / <a href="/category/growth/">Growth &amp; Notes</a> / Notes schedulers</div>
<h1>Substack Notes schedulers compared (2026)</h1>
<p class="small">Updated {e(data['generated'])} · {len(names) + 1} options, including Substack's own scheduler · Prices checked on each vendor's site · Independent, no affiliate links on this page</p>
<p><strong>The short answer:</strong> if you post a few Notes a week, use Substack's built-in scheduler. It's free, and Notes go out from Substack's own servers. Pay for a tool only when you want to batch a week or more at once: {L('buffer')} or {L('eden')} if Notes are one channel among several (Eden also hands Notes and articles to Substack's native scheduler), {L('subflowai')} or {L('substack-pro-studio')} if you want a cheap Substack-only batch queue, and {L('writestack')} if you want the most complete Substack-only Notes suite.</p>
<h2>Start with the free built-in scheduler</h2>
<p>Substack schedules Notes natively on the web, iOS and Android. On the web, write your Note, click the calendar icon, choose <em>Schedule</em> and pick a time in your local time zone (on the apps, tap "…" first). Scheduled Notes appear in your Drafts tab, where you can edit them until they publish. The catch: you schedule one Note at a time, with no queue or calendar view. If that's fine for you, you don't need anything on this page.</p>
<h2>Free ways to schedule Substack Notes</h2>
<p>You can schedule Notes, and even batch a week of them, without paying. These are the free options in the directory, as listed on each tool's page (check dates are on each page):</p>
<ul>
<li><strong>Substack's built-in scheduler:</strong> free, one Note at a time, published from Substack's servers.</li>
<li>{L('buffer')}: free plan with up to 3 channels and 10 scheduled posts per channel at a time; Substack Notes is one of the channels.</li>
<li>{L('typefully')}: free plan with 10 posts a month and one social set, Substack Notes included.</li>
<li>{L('stackbuddy')}: free plan with 30 scheduled Notes a month after a 14-day Pro trial; Notes go into Substack's own scheduler.</li>
<li>{L('substack-autopilot')}: free scheduling, analytics and history with no monthly cap listed; very new, with about 15 users.</li>
</ul>
<p>{L('notestack')}'s Notes analytics are free, but its scheduler starts on the paid Starter plan. See all <a href="/free-substack-tools/">free tools for Substack writers</a>.</p>
</div>
<h2>Side by side</h2><div class="table-wrap"><table class="cmp"><thead><tr><th>Tool</th><th>Price</th><th>Batch scheduling</th><th>How it publishes</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="prose">
<h2>How to choose</h2>
<ul>
<li><strong>You post to X, LinkedIn or Threads too:</strong> a multi-platform scheduler saves the most time. {L('buffer')}'s free plan covers up to 3 channels (and includes Notes), {L('typefully')} suits writers who start on X, and {L('eden')} is the cross-platform option that also hands Notes and articles to Substack's native scheduler (scheduling starts on its paid Creator Starter plan). See <a href="/compare/buffer-vs-typefully-substack-notes/">Buffer vs Typefully for Substack Notes</a>.</li>
<li><strong>Substack is your whole world and you want to batch cheaply:</strong> {L('subflowai')} (about $1.17/mo on its 5-year plan), {L('substack-pro-studio')} ($79 one-time with server-side scheduling), or {L('notesiq')} ($4.99 one time, but very new). {L('dispatchrly')} is $39 one time, but it posts from your open browser rather than Substack's servers. {L('substack-autopilot')} schedules for free, but it's brand new.</li>
<li><strong>You want analytics and scheduling in one place:</strong> {L('notestack')} or {L('writestack')}. Both rank Notes by the subscribers they bring, not just likes. On a budget, {L('stackbuddy')}'s free plan keeps 30 scheduled Notes a month; see <a href="/compare/writestack-vs-stackbuddy-substack-notes/">WriteStack vs StackBuddy</a>.</li>
<li><strong>You start from long-form posts and publish beyond Substack:</strong> {L('narrareach')} turns articles into Notes and cross-posts to other platforms.</li>
<li><strong>You only want draft Notes from each post, cheaply:</strong> {L('quick-viral-notes')} turns a post URL into formula-based Notes from $7/mo (<a href="/compare/quick-viral-notes-vs-narrareach/">Quick Viral Notes vs Narrareach</a>).</li>
<li><strong>You only want to know which Notes work:</strong> skip scheduling and use a read-only tool such as {L('subshack')} or {L('plotstack')} (both free). {L('substack-insights')}' maker site has been down since Nov 24, 2026, so we wouldn't pay for its Pro plan for now. See our <a href="/compare/substack-insights-vs-notestack/">Substack Insights vs NoteStack comparison</a>.</li>
</ul>
<h2>Know how a tool publishes before you install it</h2>
<p>Most Substack-only schedulers work through your logged-in Substack session: a browser extension acting as you, or a service holding your session. That's how this category works, not a red flag by itself, but read each tool's privacy page, prefer tools that never post without your approval, and avoid anything that follows, likes or messages people automatically. If a tool stops working after a Substack change, the built-in scheduler is always there as a fallback.</p>
<h2>A note on AI-written Notes</h2>
<p>Several of these tools can draft Notes from your articles "in your voice". Readers follow you for how you think, so treat AI drafts as a starting point and rewrite them before scheduling. Batch scheduling helps you stay consistent; it doesn't replace replying to people, which is where much of the growth on Notes comes from.</p>
<h2>Our verdicts</h2><ul>{verdicts}</ul>
<h2>Sources</h2><ul>
<li><a href="https://substack.com/@substackteam/note/c-232140059" target="_blank" rel="noopener">Substack Team: "Scheduling Notes is officially here" (how to schedule a Note)</a></li>
<li><a href="https://buffer.com/resources/substack-notes-scheduler/" target="_blank" rel="noopener">Buffer: The best Substack Notes schedulers in 2026 (how each tool publishes, per Buffer)</a></li>
<li>Each tool's own site, linked from its StackKit page (pricing and publishing method checked on the dates shown there).</li>
</ul>
<p class="small">Prices change; confirm on each vendor's site. See <a href="/about/">how we verify tools</a>, <a href="/free-substack-tools/">all free tools</a>, and our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>.</p></div></div>{SIGNUP}"""
    faq = [("Can you schedule Substack Notes for free?", "Yes. Substack's built-in scheduler is free on web, iOS and Android: click the calendar icon in the Notes composer, choose Schedule and pick a time. It schedules one Note at a time; scheduled Notes wait in your Drafts tab."),
           ("Which Substack Notes schedulers have a free plan?", "Substack's built-in scheduler (one Note at a time), Buffer (free plan with up to 3 channels, 10 scheduled posts per channel), Typefully (10 posts a month), StackBuddy (30 scheduled Notes a month after a 14-day Pro trial) and Substack Autopilot (free scheduling with no monthly cap listed, but very new). NoteStack's analytics are free, but its scheduler is paid."),
           ("What is the best Substack Notes scheduler?", "For a few Notes a week, Substack's built-in scheduler. For batching, Buffer (free plan) or Eden if you also post to other networks, SubflowAI or Substack Pro Studio for a cheap Substack-only batch queue, and WriteStack for the most complete Substack-only Notes suite.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack Notes schedulers compared (2026)", "dateModified": data["generated"],
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + SCHED_SLUG,
           "about": [{"@type": "SoftwareApplication", "name": BY[sl]["name"], "url": BY[sl]["url"]} for sl, _, _ in SCHEDULERS if sl in BY]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(SCHED_SLUG, layout(SCHED_SLUG, f"Substack Notes schedulers compared: {len(names) + 1} options with real prices (2026) | {BRAND}",
        "Every way to schedule Substack Notes in 2026, compared: Substack's free built-in scheduler vs " + ", ".join(names[:-1]) + " and " + names[-1] + ". Prices, batch limits and how each tool publishes.", body, ld), "0.9")

# ---------------- Substack SEO guide (long-form) ----------------
SEO_SLUG = "/guides/substack-seo-guide/"
SEO_TOOLS = ["substack-signup-kit", "supascribe", "google-search-console", "google-analytics", "google-trends", "answerthepublic", "plausible", "subshack", "chatgpt", "claude", "perplexity", 'substack-toc']
# Every claim checked 2026-10-25 on the sources listed at the bottom of the page.
def seo_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in SEO_TOOLS if s in BY)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack SEO</div>
<h1>Substack SEO: how to get your posts found on Google and in AI answers (2026)</h1>
<p class="small">Updated {e(data['generated'])} · Every setting below checked against Substack's own SEO guide · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Substack already makes your public posts indexable, so SEO on Substack comes down to a few fields and habits you control: a plain-language SEO title and description on each post, a post URL you never change after publishing, links from your popular posts to your new ones, links to your publication from other sites, and keeping your evergreen how-to posts free so search engines and AI crawlers can read them. Connect Google Search Console to see which of those changes are working.</p>
<h2>Why search still matters on a newsletter platform</h2>
<p>Most Substack growth comes from inside Substack: Notes, recommendations and the app. Search is the channel that keeps working on posts you wrote months ago. It also feeds AI assistants: as writer Jenny Ouyang explains in a Code Like a Girl guide, AI tools often answer by asking a search engine and writing from the top results (she names Google for Gemini, Brave for Claude and Bing for ChatGPT), so a page search engines can't find is unlikely to be cited. Ranking well doesn't guarantee an AI will quote you, but not being indexed almost guarantees it won't.</p>

<h2>1. Fill in the SEO fields on every post</h2>
<p>Open a draft, click <strong>Settings</strong>, and expand <strong>SEO options</strong>. There you can set four things: the SEO title, the SEO description, the post URL and the social preview image. According to Substack, these fields don't change how the post looks in subscribers' inboxes, in the app or on your Substack site. They only suggest to search engines how to display the post.</p>
<p>If you leave them blank, Substack fills them in for you: the SEO title from your headline, the description from your subtitle, and the URL from your title. Substack says the defaults are fine for many writers. They fall short when your headline is clever rather than literal, which is common in newsletters.</p>
<h3>SEO title</h3>
<p>This is the clickable headline in search results, and it can differ from the headline your readers see. Keep the reader headline playful if you like, and make the SEO title plain: the words a stranger would actually type. Substack's own advice:</p>
<ul>
<li><strong>Stay under 60 characters</strong>, or search engines may cut it off or rewrite it.</li>
<li><strong>Use keywords naturally.</strong> A stuffed title reads badly and search engines can tell.</li>
<li><strong>Make it unique.</strong> If you run a recurring series with the same name, give each issue a distinct SEO title.</li>
<li><strong>Add your name or brand at the end</strong> if people already search for it.</li>
</ul>
<h3>SEO description</h3>
<p>This is the short summary under the title in search results; by default it's your subtitle. Don't repeat the title. Add the context and the related phrases that didn't fit, and write it like a one-line ad for the reader you want to reach.</p>
<h3>Post URL</h3>
<p>Substack builds the URL from your title (yourname.substack.com/p/post-title), and that's usually fine. If your headline is obscure, you can edit the end of the URL to match your plainer SEO title, <strong>but only before you publish</strong>. Changing the URL of a published post breaks every link already shared. Jenny Ouyang learned this the hard way when changing the address of her most-clicked page turned it into a page-not-found error overnight.</p>
<h3>Social preview image</h3>
<p>The image shown when your post is shared. Substack reports that posts with a social preview image get on average twice as many signups and 40% more clicks than those without. By default it's the first image in your post, or your publication logo if there isn't one. A tool like {L('canva')} makes a consistent template easy.</p>

<h2>2. Write for the question, not just the idea</h2>
<p>Substack's guide suggests starting with who you want to reach and what they might be searching for, since many searches start as a question. Two practical habits from Jenny Ouyang's playbook:</p>
<ul>
<li><strong>Check ideas against real searches.</strong> Before writing, see whether people actually search for the topic. {L('google-trends')} shows relative interest for free; once you have data, Search Console shows the exact phrases that already bring people to you. For an evergreen how-to post, {L('answerthepublic')} lists the questions and comparisons people search around a keyword, though it is a paid tool (from $20/mo), so a single month is usually enough for a batch of posts.</li>
<li><strong>Answer in the first paragraph.</strong> Say what the post is about and name the real things in it (the tool, the problem, the result) in the first few lines, then show how you got there. Skimmers and machines both decide quickly.</li>
</ul>
<p>Don't make several posts compete for the same search. If three of your posts already target it, don't write a fourth.</p>

<h2>3. Link your own posts together</h2>
<p>You can't touch the technical settings a web developer would on Substack, so links between your own posts are one of the few levers you control. When you publish something new, add a sentence and a link to it from your most-visited related post. It helps readers and gives the new page a path for search engines to find it.</p>

<p>For long posts with several sections, {L('substack-toc')} inserts a clickable table of contents into the Substack editor. It hasn't been updated since January 2026, so test the links after publishing.</p>

<h2>4. Get links from outside Substack</h2>
<p>Substack calls inbound links (links to your publication from other sites) the best way to improve your search ranking. The simple ones:</p>
<ul>
<li>Put your Substack URL on your personal website, or embed a signup form there. Substack's native embed works; {L('supascribe')} adds styled forms and popups, and {L('substack-signup-kit')} is a free, open-source form you style yourself. See our <a href="/compare/substack-signup-kit-vs-supascribe/">Substack Signup Kit vs Supascribe comparison</a>.</li>
<li>Put it in every social bio. {L('linktree')} works too, but your Substack homepage can often be the link.</li>
<li>Link generously to other writers in your niche. Links between related writers help readers and search engines see how a topic fits together, and other writers are more likely to link back.</li>
</ul>
<p>On your publication's address: if people search for your name, Substack recommends using it in your subdomain. Substack also notes that the default yourname.substack.com address borrows from Substack's existing search reputation, which is worth weighing before you switch to a custom domain.</p>

<h2>5. Keep evergreen guides free</h2>
<p>Search engine and AI crawlers don't have subscriptions, so anything behind your paywall is invisible to them. A useful rule from Jenny Ouyang: "sell narrow, talk broad." Keep the how-to posts that stay useful for years free and public, and put the paywall on deep dives and member-only material your existing readers pay for.</p>

<h2>6. Measure with Google Search Console</h2>
<p>{L('google-search-console')} is free and shows which of your pages Google has indexed, the searches people used to find you, and how often they clicked. Substack's help center says Search Console verification becomes available as a publication grows, so it may not be offered on a brand-new Substack. Once connected:</p>
<ul>
<li><strong>Find pages with many impressions and few clicks.</strong> Those are shown in results but skipped, and a better SEO title and description usually help them first.</li>
<li><strong>Look at the queries.</strong> They tell you how readers phrase your topics, which feeds back into step 2.</li>
<li><strong>Check after a few months.</strong> Search data builds slowly, so connect it early.</li>
</ul>
<p>Add {L('google-analytics')} (free) or {L('plausible')} if you want to see what visitors do after they land. Jenny Ouyang also recommends adding <a href="https://www.bing.com/webmasters/" target="_blank" rel="noopener">Bing Webmaster Tools</a> (free), which can import your site from Search Console, since some AI tools search the web through Bing.</p>

<h2>A one-hour starter checklist</h2>
<ol>
<li>Connect Google Search Console if your publication can.</li>
<li>Rewrite the SEO title and description on your three most-read posts.</li>
<li>Add a link from your most-visited post to your newest related post.</li>
<li>Make sure your best evergreen how-to is free and public.</li>
<li>Add your Substack URL to your website and social bios.</li>
<li>From now on, set the SEO fields (and settle the URL) before you hit publish.</li>
</ol>

<h2>Using AI to draft SEO titles</h2>
<p>An AI assistant such as {L('chatgpt')}, {L('claude')} or {L('perplexity')} can suggest options if you paste in your draft and ask for a few SEO titles under 60 characters and descriptions of roughly 155 characters or less. Treat the output as suggestions: check that each one is accurate, sounds like you, and doesn't promise more than the post delivers.</p>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<h2>Sources</h2><ul>
<li><a href="https://on.substack.com/p/substack-seo-guide" target="_blank" rel="noopener">Substack: A guide to SEO on Substack</a> (SEO options, title length, URL and social preview advice, inbound links, subdomain advice)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/4407702258836-How-can-I-optimize-my-Substack-publication-for-SEO" target="_blank" rel="noopener">Substack Help Center: How can I optimize my Substack publication for SEO?</a> (Search Console availability)</li>
<li><a href="https://codelikeagirl.substack.com/p/substack-seo-google-ai-search" target="_blank" rel="noopener">Code Like a Girl with Jenny Ouyang: Your Best Post is Hiding From Google</a> (search and AI answers, internal links, "sell narrow, talk broad", Bing Webmaster Tools, the changed-URL lesson)</li>
</ul>
<p class="small">Substack's settings change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. More: our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>, the <a href="/guides/substack-recommendations-guide/">Substack recommendations and lists guide</a>, <a href="/free-substack-tools/">free tools for Substack writers</a> and the <a href="/category/analytics/">analytics tools</a> category.</p></div></div>{SIGNUP}"""
    faq = [("Do Substack posts show up on Google?", "Yes. Public Substack posts can be indexed by search engines. Paywalled content can't be read by crawlers, so keep the posts you want found free and public."),
           ("How do I change the SEO title on a Substack post?", "Open the post's Settings, expand SEO options, and edit the SEO title. It only changes how the post appears in search results, not in email, the app or on your Substack site. Substack recommends keeping it under 60 characters."),
           ("Can I change a Substack post URL after publishing?", "You can, but Substack advises against it: editing the URL after publishing breaks every existing link to the post. Settle the URL before you publish."),
           ("Should I use a custom domain for Substack SEO?", "Either works. Substack notes that the default substack.com subdomain benefits from Substack's existing search reputation; if people search for your name, use it in your subdomain.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack SEO: how to get your posts found on Google and in AI answers (2026)", "dateModified": data["generated"],
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + SEO_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(SEO_SLUG, layout(SEO_SLUG, f"Substack SEO guide: get found on Google and AI search (2026) | {BRAND}",
        "How to do SEO on Substack in 2026: set SEO titles and descriptions, never change a published URL, link posts together, earn inbound links, keep evergreen posts free, and measure with Google Search Console.", body, ld, current=SEO_SLUG), "0.9")

# ---------------- Substack recommendations & lists guide (long-form) ----------------
REC_SLUG = "/guides/substack-recommendations-guide/"
REC_TOOLS = ["stackbuddy", "stackstats", "sparkloop"]
# Every Substack claim checked 2026-10-30 on the Substack sources listed at the bottom of the page (help articles updated Oct 29, 2026; lists launched Oct 29, 2026).
def rec_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in REC_TOOLS if s in BY)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack recommendations</div>
<h1>Substack recommendations and lists: how to use them to grow (2026)</h1>
<p class="small">Updated {e(data['generated'])} · Every setting below checked against Substack's own help center, including the lists feature launched Oct 29, 2026 · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> recommendations are free, built into Substack, and one of the main ways publications grow there. Recommend a handful of publications your readers would genuinely like, write a one-or-two-sentence reason for each, and keep "Include in recommendation digests" switched on. Since Oct 29, 2026 you can also sort recommendations into themed lists that readers can save, which puts the posts and Notes of everyone on the list into their Home feed. Check your Recommendations page every month or so to see which publications send you subscribers and which you send subscribers to.</p>

<h2>What a recommendation actually does</h2>
<p>When you recommend a publication, Substack shows it to your readers in several places (per Substack's help center):</p>
<ul>
<li><strong>Right after someone subscribes to you.</strong> New subscribers may see your recommendations straight after signing up, with up to 3 ready to subscribe to for free in one click. This is the big one, because it happens at the moment a reader is most open to trying something new.</li>
<li><strong>On your homepage</strong>, in the sidebar, and on your recommendations page at your.substack.com/recommendations.</li>
<li><strong>In recommendation digest emails</strong> that Substack sends to your subscribers now and then.</li>
<li><strong>On your Substack profile</strong>, on the web and in the app.</li>
</ul>
<p>It works in both directions. Every writer who recommends you puts your publication in front of their new subscribers, and that's why recommendations are one of the main ways writers grow on Substack. Substack's announcement of lists makes another point worth repeating: recommendations are free and nobody pays to be on a list, so a spot on one carries real weight with readers.</p>

<h2>1. Set up your first recommendations</h2>
<p>You need to be an owner or admin of your publication. Then:</p>
<ol>
<li>In your dashboard, open <strong>Audience</strong>, then <strong>Recommendations</strong>.</li>
<li>Click <strong>Add recommendation</strong> and search for a person or publication.</li>
<li>Write a reason for recommending (optional, up to 500 characters). Substack suggests a sentence or two about why you love it, to help your readers decide.</li>
<li>Click <strong>Add recommendation</strong>.</li>
</ol>
<p>There are shortcuts too. After you publish a post that links to other Substacks, Substack offers to recommend them. On any creator's profile you can click the three-dot menu and choose <strong>Recommend</strong>. And when you subscribe to a publication, Substack may ask whether you want to recommend it. You can't recommend your own publication or a private one.</p>

<h2>2. Choose recommendations your readers will thank you for</h2>
<p>A recommendation is a small promise to your readers: "if you like this, you'll like that." A few rules of thumb (our advice, not Substack's):</p>
<ul>
<li><strong>Recommend what you actually read.</strong> Your readers trust your taste; a list of strangers you swapped with spends that trust.</li>
<li><strong>Pick neighbors, not clones.</strong> A publication on a related topic gives your readers something new without competing for the same inbox slot.</li>
<li><strong>Lead with your strongest few.</strong> New subscribers may be offered up to 3 at sign-up, so the first impression comes from a small set.</li>
<li><strong>Make sure they're active.</strong> A publication only appears in digest emails if it has at least 3 published posts and has posted in the last 30 days, so a dormant pick does less for your readers and for the writer.</li>
</ul>

<h2>3. Write a reason, every time</h2>
<p>The reason (up to 500 characters) appears with your recommendation and is part of what Substack sends the writer you recommended. Say who it's for and what they'll get: "If you liked my post on pricing, Jane's weekly teardown of real creator offers is the next thing to read" does more than "Great newsletter!" If a publication is on several of your lists, its reason is the same on every list, so update it in one place and it changes everywhere.</p>

<h2>4. Turn your recommendations into lists (new, Oct 2026)</h2>
<p>Substack launched lists on Oct 29, 2026 as "the next generation of recommendations." You can sort the publications you recommend into themed lists, like "My favorite food writers" or "Mood boosters," each with its own name, description, link and chronological activity feed of posts and Notes from everyone on it.</p>
<h3>How to make a list</h3>
<ol>
<li>On the web version of your Substack, click <strong>Recommendations</strong> in the left sidebar.</li>
<li>Under <strong>Your lists</strong>, click <strong>New list</strong>.</li>
<li>Give it a <strong>Name</strong> (up to 100 characters) and a <strong>Description</strong> that says what ties the list together.</li>
<li>Check the pre-filled public link or make your own (custom list links can only be made on the web).</li>
<li>Click <strong>Save changes</strong>, then <strong>Add publication</strong> for each publication, with an optional reason.</li>
</ol>
<p>In the app, go to your profile, tap <strong>Recommendations and Subscriptions</strong>, open the <strong>Lists</strong> tab and tap <strong>Create new list</strong>. You can also add a publication from its profile with the three-dot menu and <strong>Add to list</strong>.</p>
<h3>What to know about lists</h3>
<ul>
<li><strong>Your existing recommendations become your first list</strong>, called Recommendations. It keeps the your.substack.com/recommendations link, so nothing you've shared breaks, and it can't be renamed or deleted. You can create up to 50 more.</li>
<li><strong>Every list is public</strong> to anyone with the link (if your publication is in private mode, only subscribers see your recommendations). All your lists appear together at your.substack.com/lists and on your profile.</li>
<li><strong>Saving a list changes a reader's feed.</strong> When a reader saves your list, new posts and Notes from the publications on it start showing up in their Home feed. Lists are dynamic, so if you add a publication later, people who saved the list see its new work too.</li>
<li><strong>Share them.</strong> A list can be shared on Notes, where it shows up as a card in the feed, or off Substack with a link.</li>
<li><strong>Measure them.</strong> The Your lists table shows Saves (all time) and Saves (30 days). You see how many people saved a list, not who. Substack's launch post adds that you can see how much traffic your list sent to each writer on it.</li>
</ul>
<h3>Lists that work</h3>
<p>Our suggestions: make lists around a reader's need rather than your social circle ("Substacks for first-time freelancers," "Weekly reads for small-business owners"). A list is the kind of thing a reader saves and shares, so a well-named niche list is also a reason for someone outside your audience to find your profile. Keep the main Recommendations list short and your best, and use themed lists for the longer tail.</p>

<h2>5. Check what's working</h2>
<p>Your Recommendations page shows how many publications recommend you and how many of your subscribers came from recommendations. Two tables break it down:</p>
<ul>
<li><strong>Incoming recommendations:</strong> Substacks that recommend you, with the subscriptions each sent you in the last 30 days and since they started.</li>
<li><strong>Outgoing recommendations:</strong> Substacks you recommend, with the subscriptions you've sent them.</li>
</ul>
<p>These numbers count free subscriptions. If you remove a recommendation that sent you subscribers in the past, it moves to the Inactive tab, and you can bring it back with <strong>Recommend</strong>. For deeper analysis of where subscribers come from, {L('stackstats')} works from your own Substack exports.</p>

<h2>6. Digests, notifications and the settings that matter</h2>
<p>Three settings in your Recommendations settings apply to all your recommendations at once:</p>
<ul>
<li><strong>Include in recommendation digests.</strong> Digests are occasional emails introducing your subscribers to publications you recommend. Each subscriber gets one about once a month at most, featuring up to 4 publications. A publication is only included if both you and it have this setting on, it has at least 3 posts and posted in the last 30 days, and the reader doesn't already subscribe. Turning it off also removes you from digests of recommendations others make of you, so leave it on unless you have a reason.</li>
<li><strong>Show recommendations on homepage</strong> controls the sidebar on your website.</li>
<li><strong>Manage recommendation blurbs</strong> lets you choose which blurbs other writers have written about you appear on your welcome page. A good blurb from a respected writer is social proof at sign-up, so pick your best.</li>
</ul>
<p><strong>Will they know?</strong> Substack emails a creator about your recommendation if they subscribe to you, or once your recommendation has brought them a meaningful share of their new subscribers. The email includes your reason and, when available, how many subscribers you've sent. If neither happens within two months, no email is sent. Creators can turn these emails off with the New recommenders setting.</p>
<p><strong>Removing yourself:</strong> the only way to take your publication off someone else's recommendations and lists is to block them, which also unsubscribes and unfollows you from each other and removes any recommendation you made of them.</p>

<h2>7. Earn recommendations without begging for them</h2>
<p>Recommendations follow relationships. The approaches we see work (our advice):</p>
<ul>
<li><strong>Recommend first, with a real reason.</strong> Substack may email the writer with your reason once you send them subscribers, which is a far better introduction than a cold DM asking for a swap.</li>
<li><strong>Link to other writers in your posts.</strong> It helps your readers, and Substack offers to turn those links into recommendations when you publish.</li>
<li><strong>Be useful in comments and Notes.</strong> Thoughtful replies on other writers' posts are how most writers meet the people who later recommend them.</li>
<li><strong>Make a list worth being on.</strong> A carefully curated niche list is something writers are glad to share, which brings readers to your profile too.</li>
</ul>
<p>If you'd like help finding writers to cross-promote with, {L('stackbuddy')} includes a creator network. Outside Substack's own system, {L('sparkloop')} runs a separate recommendation network with paid referrals; see its page for how that works and what it costs.</p>

<h2>A 20-minute starter checklist</h2>
<ol>
<li>Open Audience → Recommendations and look at your incoming and outgoing numbers.</li>
<li>Add 3 to 5 publications your readers would genuinely like, each with a one- or two-sentence reason.</li>
<li>Check that "Include in recommendation digests" and "Show recommendations on homepage" are on.</li>
<li>Make one themed list around a reader's need, with a clear name and description.</li>
<li>Share the list in a Note so it appears as a card in the feed.</li>
<li>Set a monthly reminder to review what recommendations sent you and what you sent others.</li>
</ol>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<h2>Sources</h2><ul>
<li><a href="https://support.substack.com/hc/en-us/articles/5036794583828-How-can-I-recommend-other-publications-on-Substack" target="_blank" rel="noopener">Substack Help Center: How can I recommend other publications on Substack?</a> (updated Oct 29, 2026: setup, where recommendations appear, digests, stats, notifications, blocking, up to 50 more lists)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/54727840919700-How-do-I-create-a-list-of-recommended-publications" target="_blank" rel="noopener">Substack Help Center: How do I create a list of recommended publications?</a> (updated Oct 29, 2026: creating lists on web and app, public links, saves, your.substack.com/lists)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/7208782994580-What-are-recommendations-digests" target="_blank" rel="noopener">Substack Help Center: What are recommendations digests?</a> (opting out)</li>
<li><a href="https://on.substack.com/p/introducing-lists-on-substack" target="_blank" rel="noopener">On Substack: Introducing lists on Substack</a> (Oct 29, 2026: activity feeds, dynamic lists, sharing on Notes, traffic per writer, "nobody pays to be on a list")</li>
</ul>
<p class="small">Substack's settings change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. More: our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>, the <a href="/guides/substack-seo-guide/">Substack SEO guide</a>, <a href="/substack-notes-schedulers/">Substack Notes schedulers compared</a> and the <a href="/category/growth/">growth tools</a> category.</p></div></div>{SIGNUP}"""
    faq = [("How do recommendations work on Substack?", "When you recommend a publication, Substack can show it to your new subscribers right after they sign up (up to 3, one click to subscribe for free), in your homepage sidebar and recommendations page, in occasional digest emails to your subscribers, and on your profile. Writers who recommend you do the same for your publication."),
           ("How do I recommend another publication on Substack?", "In your dashboard, open Audience, then Recommendations, click Add recommendation, search for the publication, optionally write a reason (up to 500 characters) and click Add recommendation. You need to be an owner or admin of your publication."),
           ("What are Substack lists?", "Launched Oct 29, 2026, lists let you sort the publications you recommend into themed, public lists with their own link and activity feed. When a reader saves a list, new posts and Notes from the publications on it show up in their Home feed. Your existing recommendations become your first list, and you can create up to 50 more."),
           ("How often do Substack recommendation digests go out?", "Each subscriber gets a digest about once a month at most, featuring up to 4 publications. A publication is only included if both writers have digests turned on, it has at least 3 posts and has posted in the last 30 days, and the reader doesn't already subscribe."),
           ("Does it cost money to be recommended on Substack?", "No. Substack says recommendations are free and nobody pays to be on a list.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack recommendations and lists: how to use them to grow (2026)", "dateModified": data["generated"],
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + REC_SLUG},
          {"@context": "https://schema.org", "@type": "HowTo", "name": "How to create a list of recommended publications on Substack",
           "step": [{"@type": "HowToStep", "text": t} for t in ["On the web version of your Substack, click Recommendations in the left sidebar.", "Under Your lists, click New list.", "Give the list a name (up to 100 characters) and a description.", "Check the public link or create your own, then click Save changes.", "Click Add publication, search for a publication, optionally write a reason, and click Add to list."]]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(REC_SLUG, layout(REC_SLUG, f"Substack recommendations and lists guide: grow with recommendations (2026) | {BRAND}",
        "How Substack recommendations and the new lists (Oct 2026) work: where recommendations appear, how to set them up, writing reasons, creating lists, digests, stats and how to earn recommendations.", body, ld, current=REC_SLUG), "0.9")

# ---------------- Comparisons ----------------
def compare_hub():
    items = "".join(f'<li><a href="/compare/{x["slug"]}/">{e(BY[x["a"]]["name"])} vs {e(BY[x["b"]]["name"])} for Substack</a><br>{e(x["short"])}</li>' for x in COMPARISONS)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Comparisons</div>
<h1>Substack tool comparisons</h1><p>Head-to-head comparisons of tools for Substack writers, checked against each tool's own pricing and feature pages. Each one ends with a plain recommendation.</p><ul>{items}</ul></div></div>"""
    write("/compare/", layout("/compare/", f"Substack tool comparisons: head-to-head picks for writers | {BRAND}", "Every StackKit head-to-head comparison of tools for Substack writers in one place: Notes schedulers, analytics, writing assistants, charts, planning and reader tools.", body), "0.7")

def compare(x):
    a, b = BY[x["a"]], BY[x["b"]]
    rows = "".join(f"<tr><th scope=\"row\">{e(k)}</th><td>{e(va)}</td><td>{e(vb)}</td></tr>" for k, va, vb in x["rows"])
    secs = "".join(f"<h2>{e(h)}</h2><p>{e(ptxt)}</p>" for h, ptxt in x["body"])
    srcs = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in x["sources"])
    cat = CAT[a["category"]]
    affv = [t["name"] for t in (a, b) if t["affiliate_program"] == "yes"]
    affline = (f" · {e(' and '.join(affv))} {'runs an affiliate program' if len(affv) == 1 else 'run affiliate programs'}, so we may earn a commission from {'it' if len(affv) == 1 else 'them'} in future; it doesn't change the pick" if affv else "")
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / <a href="/category/{cat['slug']}/">{e(cat['name'])}</a> / Comparison</div>
<h1>{e(x['h1'])}</h1>
<p class="small">Checked {e(x['checked'])} on the vendors' sites and Substack's help center · Independent, no affiliate links on this page{affline}</p>
<p><strong>The short answer:</strong> {e(x['short'])}</p></div>
<h2>Side by side</h2><div class="table-wrap"><table class="cmp"><thead><tr><th></th><th><a href="/tools/{a['slug']}/">{e(a['name'])}</a></th><th><a href="/tools/{b['slug']}/">{e(b['name'])}</a></th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="prose">{secs}
<h2>Our verdicts</h2><ul><li><strong><a href="/tools/{a['slug']}/">{e(a['name'])}</a>:</strong> {e(a['verdict'])}</li><li><strong><a href="/tools/{b['slug']}/">{e(b['name'])}</a>:</strong> {e(b['verdict'])}</li></ul>
<h2>Sources</h2><ul>{srcs}</ul>
<p class="small">Prices change; confirm on each vendor's site. See <a href="/about/">how we verify tools</a>. More tools like these: <a href="/category/{cat['slug']}/">{e(cat['name'])}</a>.</p></div></div>{SIGNUP}"""
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": x["title"], "dateModified": x["checked"], "description": x["desc"],
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + f"/compare/{x['slug']}/",
           "about": [{"@type": "SoftwareApplication", "name": a["name"], "url": a["url"]}, {"@type": "SoftwareApplication", "name": b["name"], "url": b["url"]}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f"{a['name']} or {b['name']}: which is better for Substack?",
           "acceptedAnswer": {"@type": "Answer", "text": x["short"]}}]}]
    write(f"/compare/{x['slug']}/", layout(f"/compare/{x['slug']}/", f"{x['title']} | {BRAND}", x["desc"], body, ld), "0.8")

# ---------------- Substack Notes guide (long-form) ----------------
NOTES_SLUG = "/guides/substack-notes-guide/"
NOTES_TOOLS = ["subflowai", "writestack", "notestack", "notesiq", "stacksweller", "subshack", "substack-insights", "plotstack", "orbit", "circles"]
# Every claim checked 2026-11-07 on the sources listed at the bottom of the page.
def notes_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in NOTES_TOOLS if s in BY)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack Notes</div>
<h1>Substack Notes guide: how to post, schedule and measure Notes (2026)</h1>
<p class="small">Updated {e(data['generated'])} · Every setting below checked against Substack's help center and announcements · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Notes are Substack's public short-form feed. They don't land in anyone's inbox, so they work best as conversation: reply to and restack other writers, post a few Notes you'd be glad to be found by, and point people to your posts. Substack's own scheduler (free, built in since spring 2026) handles one Note at a time; you only need a third-party tool if you want to batch a week at once or see which Notes actually bring subscribers.</p>

<h2>What Notes are, and who sees them</h2>
<p>Substack describes Notes as a place where creators publish short-form posts and share ideas with each other and their readers: posts, links, images, quotes and comments, shared with your subscribers and the wider Substack network. Two facts shape how you should use them:</p>
<ul>
<li><strong>Notes are not emailed.</strong> According to Substack's help center, subscribers aren't emailed when you post a Note, the way they are for a newsletter. They may see Notes they missed in a Notes roundup digest or a push notification.</li>
<li><strong>Notes are public.</strong> They can appear on the web, in the Substack app and on your profile. Anyone can read them, but only signed-in Substack users can post, like or reply. Your subscribers see your Notes, restacks and engagement in their Home feed.</li>
</ul>
<p>So treat a Note as a short public post that strangers might find, not as a message to your list. Your newsletter is still where you talk to subscribers directly.</p>
<p><strong>Notes or Chat?</strong> Substack's help center draws the line this way: Notes are public and anyone on Substack can see them, while Chat is a private space where only members of a chat see the messages, and you can limit a chat to paid subscribers. Use Notes to be found and Chat to talk with people who already subscribe; our <a href="/guides/substack-chat-guide/">Substack Chat guide</a> covers channels, paywalls, Reply Rules and Chat stats.</p>

<h2>1. Post a Note (web and app)</h2>
<ul>
<li><strong>On the web:</strong> click <strong>Create</strong>, choose <strong>Note</strong>, write it, and post. The web composer lets you add multiple images or a video and choose who can reply.</li>
<li><strong>In the app:</strong> tap the plus sign, write, and select <strong>Post</strong>.</li>
<li><strong>Drafts:</strong> on the web, enter some text and click Cancel to save a draft; reopen drafts from the <strong>Drafts</strong> button in the composer. In the app, tap Cancel and choose to save to drafts.</li>
<li><strong>Paid-only replies:</strong> if you have payments turned on, the web composer lets you limit replies to <strong>Only paid subscribers</strong>. Useful for a members-only discussion; for growth, leave replies open.</li>
</ul>

<h2>2. Schedule Notes with Substack's free built-in scheduler</h2>
<p>Substack added Notes scheduling in spring 2026, on web, iOS and Android. It's free and needs no extension:</p>
<ul>
<li><strong>Web:</strong> in the Notes composer, click the calendar icon, pick a date and time, click Save, then click Schedule.</li>
<li><strong>App:</strong> in the composer, tap the three dots at the top, choose Schedule, pick the time, tap Save, then Schedule.</li>
<li>Times are in your local time zone, and scheduled Notes wait in your <strong>Drafts</strong>, where you can keep editing until they publish.</li>
</ul>
<p>The limit is that it's one Note at a time. Writer Carrie (Thrive with Carrie) also reports that you can queue Notes up to three months ahead and unschedule one by clicking the X next to its schedule. If scheduling five Notes on a Sunday feels fine, you don't need anything else.</p>

<h2>3. When a third-party scheduler is worth it</h2>
<p>Batch tools earn their price when you write many Notes in one sitting. The cheapest serious option we've found is {L('subflowai')}; {L('notesiq')} is a one-time $4.99; {L('notestack')} and {L('writestack')} combine scheduling with analytics; {L('stacksweller')} is a plain cloud queue. Before you pay, check how each one publishes: some hand Notes to Substack's own scheduler, and others keep a queue on their own servers that holds your Substack session. Either way, check that Notes publish with your laptop closed. We compare all of them, including Substack's free scheduler, on the <a href="/substack-notes-schedulers/">Substack Notes schedulers page</a>.</p>
<p>Almost all of these tools work through your logged-in Substack session or Substack's unofficial API. Prefer tools that let you approve every Note, and avoid anything that follows, likes or replies to people automatically.</p>

<h2>4. Spend more time replying than posting</h2>
<p>Scheduling makes it easy to post a lot, which isn't the same as growing. When Notes scheduling launched, writing coach Sarah Fay (Substack Writers at Work) warned against randomly scheduling lots of Notes or posting three to five times a day, and said the algorithm rewards you for engaging with others more than for getting engagement yourself. A sustainable routine:</p>
<ul>
<li>Reply thoughtfully to a few writers in your niche each day, the way you'd comment at a dinner party, not with "Great post!"</li>
<li>Restack posts you genuinely recommend, with a line on why.</li>
<li>Answer every reply on your own Notes; that's where readers decide whether to subscribe.</li>
<li>When someone keeps showing up, remember them. {L('orbit')} (paid) or the free, self-hosted {L('circles')} keep a record of who you've talked to; a spreadsheet works too.</li>
</ul>

<h2>5. Know what to post</h2>
<p>Notes reward things a stranger can get value from without clicking. Formats that fit the feed:</p>
<ul>
<li><strong>A single useful idea</strong> from your latest post, stated in full, with the link as an optional extra.</li>
<li><strong>A question</strong> your readers can answer from experience.</li>
<li><strong>A quick win</strong>: one small step someone can do in five minutes.</li>
<li><strong>A list you made.</strong> Since October 29, 2026, Substack lists (themed collections of writers you recommend) can be shared on Notes, where they appear as a card in the feed. Our <a href="/guides/substack-recommendations-guide/">recommendations and lists guide</a> covers how to make one.</li>
</ul>
<p>Write the Note in your own voice. AI tools can help you pull ideas out of an old post, but edit everything before it goes out.</p>

<h2>6. Measure which Notes bring subscribers</h2>
<p>Likes and restacks don't tell you whether a Note grew your list. A few tools try to connect Notes to new subscribers:</p>
<ul>
<li>{L('subshack')} (free) ranks which Notes and posts brought subscribers and audits your public profile.</li>
<li>{L('substack-insights')} (free under 1,000 subscribers) and {L('plotstack')} (free) put your Notes and post numbers in one place.</li>
<li>{L('notestack')}, {L('notesiq')} and {L('writestack')} add best-time heatmaps next to their schedulers.</li>
</ul>
<p>Check your numbers monthly, not daily. Look for the two or three Note formats that bring subscribers, then write more of those.</p>

<h2>A 20-minute daily Notes routine</h2>
<ol>
<li>Reply to three Notes or posts from writers in your niche (10 minutes).</li>
<li>Answer replies on your own Notes (5 minutes).</li>
<li>Post or schedule one Note: an idea, a question or a quick win (5 minutes).</li>
<li>Once a month, check which Notes brought subscribers and adjust.</li>
</ol>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<h2>Sources</h2><ul>
<li><a href="https://support.substack.com/hc/en-us/articles/14564821756308-Getting-started-on-Substack-Notes" target="_blank" rel="noopener">Substack Help Center: Getting started on Substack Notes</a> (updated April 20, 2026: what Notes are, no email, roundup digest and push notifications, posting, drafts, scheduling steps, paid-only replies, who can see Notes)</li>
<li><a href="https://on.substack.com/p/new-on-substack-post-templates-notes" target="_blank" rel="noopener">Substack: New on Substack: Post templates, Notes scheduling, drop caps, and more</a> (April 8, 2026: scheduling on web, iOS and Android, local time zone, Drafts tab)</li>
<li><a href="https://on.substack.com/p/introducing-lists-on-substack" target="_blank" rel="noopener">Substack: Introducing lists on Substack</a> (October 29, 2026: lists can be shared on Notes as a card)</li>
<li><a href="https://www.substackwritersatwork.com/p/substack-growth-just-got-a-lot-easierwe" target="_blank" rel="noopener">Sarah Fay, Substack Writers at Work: We can schedule Notes!</a> (March 23, 2026: don't post three to five times a day; engaging with others matters more)</li>
<li><a href="https://thrivewithcarrie.substack.com/p/schedule-substack-posts-and-notes" target="_blank" rel="noopener">Thrive with Carrie: How to schedule a post on Substack</a> (three-month scheduling window, how to unschedule)</li>
</ul>
<p class="small">Substack's features change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. More: the <a href="/substack-notes-schedulers/">Notes schedulers comparison</a>, our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>, the <a href="/guides/substack-seo-guide/">Substack SEO guide</a> and the <a href="/category/growth/">Growth &amp; Notes tools</a> category.</p></div></div>{SIGNUP}"""
    faq = [("Do Substack Notes get emailed to subscribers?", "No. Substack's help center says subscribers aren't emailed when you post a Note, though they may see Notes they missed in a Notes roundup digest or a push notification."),
           ("Can you schedule Notes on Substack?", "Yes. Since spring 2026 Substack has a free built-in scheduler on web, iOS and Android: click the calendar icon in the web composer (or the three dots in the app), pick a time, save and schedule. It schedules one Note at a time; third-party tools add batch scheduling."),
           ("How often should I post Substack Notes?", "There's no official number. Coach Sarah Fay advises against posting three to five times a day and says engaging with other writers matters more than posting a lot. A daily routine of a few thoughtful replies plus one Note is sustainable for most writers."),
           ("Can I limit Note replies to paid subscribers?", "Yes. If you have payments enabled, the web Notes composer lets you set replies to Only paid subscribers.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack Notes guide: how to post, schedule and measure Notes (2026)", "dateModified": data["generated"],
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + NOTES_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(NOTES_SLUG, layout(NOTES_SLUG, f"Substack Notes guide: post, schedule and measure Notes (2026) | {BRAND}",
        "How Substack Notes work in 2026: who sees them, how to post and schedule with Substack's free built-in scheduler, when a batch scheduler is worth it, a reply-first routine, and how to measure which Notes bring subscribers.", body, ld, current=NOTES_SLUG), "0.9")

# ---------------- Substack sponsorships guide (long-form) ----------------
SPON_SLUG = "/guides/substack-sponsorships-guide/"
SPON_TOOLS = ["hecto", "passionfroot", "swapstack", "paved", "sparkloop", "gumroad", "ko-fi"]
# Every claim checked 2026-11-14 on the sources listed at the bottom of the page (vendor pricing re-checked 2026-11-13/14).
def spon_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in SPON_TOOLS if s in BY)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack sponsorships</div>
<h1>Substack sponsorships guide: how to land your first newsletter sponsor (2026)</h1>
<p class="small">Updated 2026-12-15 · Rules checked against Substack's help center and Publisher Agreement; marketplace fees checked on each vendor's own pricing page · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Substack lets you run sponsors in your newsletter, but it doesn't sell ads for you unless you qualify for its invite-style sponsorships program (Bestsellers or 100+ paid subscribers). Below that, list your own sponsor slots on a free marketplace like {L('hecto')}, set up a free media kit on {L('passionfroot')} if your readers are business or tech people, or earn from paid recommendations on {L('sparkloop')}. Big ad networks such as {L('paved')} have minimums most small Substacks don't meet yet. Whatever you run, label it clearly.</p>

<h2>1. Is it allowed? What Substack's rules say</h2>
<ul>
<li><strong>Sponsored content is allowed.</strong> Substack's help center says its own business model relies on subscriptions, not advertisers, but "you're welcome to host sponsored content" and it has no policy prohibiting it.</li>
<li><strong>You must disclose it.</strong> The Publisher Agreement (updated November 2, 2026, with new sponsored-content terms) says publishers paid by a sponsor must follow the laws on disclosing and labeling sponsored, paid or endorsed content wherever their content is available, and that Substack may require a specific format, placement or wording.</li>
<li><strong>Your publication can't be mainly ads.</strong> Substack's Content Guidelines don't permit publications whose primary purpose is advertising external products, driving traffic to third-party sites or distributing offers and promotions.</li>
<li><strong>No built-in ad tools.</strong> Substack's help center says it doesn't build functionality to support affiliate links or advertising, so you place and track sponsor sections yourself.</li>
</ul>

<h2>2. Substack's own sponsorships program (Creator Kits)</h2>
<p>Substack runs a native sponsorships program. According to its help center, Creator Kits are available to all Bestseller publications or those with at least 100 paid subscribers; if you qualify, you'll see a <strong>Sponsorships</strong> tab in your dashboard.</p>
<ul>
<li><strong>Build it:</strong> go to your publication's Home, open <strong>Sponsorships</strong> in the left sidebar (Bestsellers may also see "Go to Sponsorships" in the announcements banner) and click <strong>Build creator kit</strong>.</li>
<li><strong>What's in it:</strong> a description, the stats you choose to show (such as subscriber count, open rate and active readers), audience location and interests, past brand partners, testimonials, and up to ten sponsorship formats with a minimum spend.</li>
<li><strong>Private by default:</strong> Creator Kits aren't public. Only brands in the program that Substack's team connects you with can see them, and for now Substack handles all matchmaking by email.</li>
<li><strong>Tell them what you won't take:</strong> a private "Not interested" section lets you rule out brands or formats.</li>
</ul>
<p>It's optional and free to set up. If you qualify, turn it on, but don't wait on it: it's matchmaking, not a marketplace you control.</p>

<h2>3. Below the threshold: sponsor marketplaces that don't ask for a minimum</h2>
<p>None of these list a subscriber minimum on their pricing pages:</p>
<ul>
<li><strong>{L('hecto')}:</strong> you publish your own sponsor packages with upfront prices and a checkout link. No monthly fee; Hecto takes 5% of successful sales, plus Stripe's fees. Best if you want to set your price and let sponsors buy without back-and-forth.</li>
<li><strong>{L('swapstack')}:</strong> was free for publishers: you could browse pay-per-click and affiliate opportunities, and Swapstack took 10% on invite-only campaigns from its managed service. Its site has returned Cloudflare 522 errors every morning from Dec 11 to Dec 15, 2026, and its co-founder has said beehiiv planned to move Swapstack users to beehiiv as Swapstack wound down, so we don't suggest signing up there now.</li>
<li><strong>{L('passionfroot')}:</strong> free for creators. You get a media kit with live stats, rates and a booking form, plus invoicing and payments. On deals you bring in, the brand pays a 2% fee; on deals Passionfroot matches you with, it takes 15%. Its brands are mostly B2B (tech, SaaS, AI, finance), so it suits business and tech newsletters best.</li>
<li><strong>{L('sparkloop')}:</strong> not a sponsor marketplace, but its free Partner Network pays you to recommend other newsletters to new subscribers. For many small newsletters it's the first "sponsor-like" money.</li>
</ul>
<p>Side by side: <a href="/compare/hecto-vs-swapstack-substack-sponsorships/">Hecto vs Swapstack</a> and <a href="/compare/hecto-vs-passionfroot-substack-sponsorships/">Hecto vs Passionfroot</a>.</p>

<h2>4. When the big ad networks open up</h2>
<p>{L('paved')} describes itself as the world's largest newsletter ad marketplace. Its publisher account is free, but flat-fee scheduled ads need at least 50,000 subscribers, and pay-per-click ads need at least 1 million monthly impressions. Bookmark it for later; it isn't where most Substacks find their first sponsor.</p>

<h2>5. Pitch sponsors directly</h2>
<p>Marketplaces are optional. Many first sponsors come from a direct email to a company your readers already use. A simple process:</p>
<ol>
<li><strong>List five to ten brands</strong> you've already mentioned or recommended in your posts.</li>
<li><strong>Write a one-page media kit:</strong> who reads you, your subscriber count and open rate, two or three posts that represent you, and one or two formats with a price. Substack's Creator Kit fields are a good template even if you don't qualify yet.</li>
<li><strong>Send a short email</strong> to their marketing or partnerships contact with a specific offer, such as one mention in a specific issue on a specific date.</li>
<li><strong>Deliver and report:</strong> after the issue goes out, send the sponsor the clicks from their link. A free link shortener or UTM tags make this easy; see the <a href="/category/analytics/">analytics tools</a>.</li>
</ol>

<h2>6. How to run a sponsor section readers don't mind</h2>
<ul>
<li><strong>Label it</strong> plainly (for example, "Sponsored by…" at the top of the section). Substack's agreement requires disclosure, and readers trust labeled sponsors more than hidden ones.</li>
<li><strong>One sponsor per issue,</strong> in the same spot each time, so readers know where it is and can skip it.</li>
<li><strong>Only take sponsors you'd recommend</strong> without being paid. Your recommendations are the asset you're selling.</li>
<li><strong>Keep your paid subscribers in mind.</strong> Some writers keep paid-only posts ad-free as a perk; that's a choice, not a Substack rule.</li>
</ul>

<h2>7. Other ways to earn beyond paid subscriptions</h2>
<p>If sponsors aren't a fit yet, sell something of your own with {L('gumroad')} (no monthly fee; it collects sales tax for you as merchant of record) or add a tip jar with {L('ko-fi')} (one-off tips are fee-free on Ko-fi Free). Fees compared on the <a href="/compare/gumroad-vs-ko-fi-substack/">Gumroad vs Ko-fi page</a> and, for a cheaper per-sale shop, the <a href="/compare/gumroad-vs-payhip-substack/">Gumroad vs Payhip page</a>.</p>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<h2>Sources</h2><ul>
<li><a href="https://support.substack.com/hc/en-us/articles/4407986455188-Can-my-publication-host-sponsored-ads" target="_blank" rel="noopener">Substack Help Center: Can my publication host sponsored ads?</a> (updated December 17, 2025: sponsored content welcome, no prohibiting policy)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/50045576404500-How-do-I-set-up-a-Creator-Kit-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I set up a Creator Kit on Substack?</a> (updated June 16, 2026: eligibility, setup steps, sections, privacy, matchmaking by email)</li>
<li><a href="https://substack.com/pa" target="_blank" rel="noopener">Substack Publisher Agreement</a> (last updated November 2, 2026: Sponsored Content section on disclosure and labeling)</li>
<li><a href="https://substack.com/content" target="_blank" rel="noopener">Substack Content Guidelines</a> (Marketing and Promotion section)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/360037455072-Can-I-use-affiliate-links-or-advertising-in-my-emails" target="_blank" rel="noopener">Substack Help Center: Can I use affiliate links or advertising in my emails?</a> (no built-in ad or affiliate functionality)</li>
<li>Vendor pricing pages: <a href="https://hecto.io/pricing" target="_blank" rel="noopener">hecto.io/pricing</a>, <a href="https://www.swapstack.co/pricing" target="_blank" rel="noopener">swapstack.co/pricing</a>, <a href="https://www.paved.com/publishers" target="_blank" rel="noopener">paved.com/publishers</a>, <a href="https://sparkloop.app/pricing" target="_blank" rel="noopener">sparkloop.app/pricing</a> (checked November 13–14, 2026); <a href="https://www.passionfroot.me/creator-pricing" target="_blank" rel="noopener">passionfroot.me/creator-pricing</a> and hecto.io/pricing (checked December 12, 2026)</li>
</ul>
<p class="small">Rules and prices change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. More: the <a href="/category/monetization/">Sponsorships &amp; Monetization tools</a> category, our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>, the <a href="/guides/substack-recommendations-guide/">recommendations guide</a> and the <a href="/guides/substack-paid-subscriptions-guide/">paid subscriptions guide</a>. StackKit itself sells labeled placements; see <a href="/about/">disclosures</a>.</p></div></div>{SIGNUP}"""
    faq = [("Can you have sponsors on Substack?", "Yes. Substack's help center says you're welcome to host sponsored content and it has no policy prohibiting it. Its Publisher Agreement requires you to follow the laws on disclosing and labeling sponsored content, and its Content Guidelines don't allow publications whose primary purpose is advertising."),
           ("Does Substack have a sponsorship program?", "Yes. Substack's Creator Kits let eligible publications (all Bestsellers, or those with at least 100 paid subscribers) build a private media kit; Substack's team then emails you if a brand in its program may be a fit."),
           ("How many subscribers do you need for a newsletter sponsor?", "There's no universal minimum. Hecto and Passionfroot list no subscriber minimum, while Paved's flat-fee ads need at least 50,000 subscribers and its pay-per-click ads need 1 million monthly impressions. Many small newsletters land a first sponsor by pitching a brand directly."),
           ("What do sponsor marketplaces charge?", "Hecto has no monthly fee and takes 5% of successful sales plus Stripe fees; Passionfroot is free for creators, with a 2% fee paid by the brand on deals you bring in and 15% on deals it matches you with; Paved's publisher account is free. Swapstack listed free publisher accounts with 10% on invite-only campaigns, but its site has been unreachable since Dec 11, 2026, so we no longer recommend it.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack sponsorships guide: how to land your first newsletter sponsor (2026)", "dateModified": "2026-12-15",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + SPON_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(SPON_SLUG, layout(SPON_SLUG, f"Substack sponsorships guide: land your first newsletter sponsor (2026) | {BRAND}",
        "Can you run sponsors on Substack? What Substack's rules require, who qualifies for its Creator Kit sponsorships program, sponsor marketplaces with no minimum (Hecto, Passionfroot), Paved's minimums, and how to pitch and label sponsors.", body, ld, current=SPON_SLUG), "0.9")

# ---------------- Substack images guide (long-form) ----------------
IMG_SLUG = "/guides/substack-images-guide/"
IMG_TOOLS = ["canva", "kittl", "figma", "coolors", "unsplash", "pexels", "squoosh", "excalidraw", "napkin-ai", "datawrapper", 'navid-me-post-image-generator', 'poetrystack']
# Every claim checked 2026-11-20 on the sources listed at the bottom of the page (Substack help center; vendor license/pricing pages).
def img_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in IMG_TOOLS if s in BY)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack images</div>
<h1>Substack images guide: sizes, thumbnails, free photos and alt text (2026)</h1>
<p class="small">Updated 2026-11-20 · Sizes and steps checked against Substack's help center; photo licenses checked on Unsplash and Pexels · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> make post preview images at least 1200 x 630 px and keep the subject near the center, because Substack crops thumbnails to different shapes in different places (you can fix the crop on the web). Get free photos from {L('unsplash')} or {L('pexels')}, make headers in {L('canva')}, shrink files with {L('squoosh')} before you upload, and add alt text to every image that carries meaning.</p>

<h2>1. The sizes Substack recommends</h2>
<p>From Substack's help center article on image dimensions (updated November 12, 2026, when the new website editor launched):</p>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Image</th><th>Recommended size</th><th>Where you add it</th></tr></thead><tbody>
<tr><td>Social / post preview image</td><td>1200 x 630 px or larger</td><td>Post settings</td></tr>
<tr><td>Full-width post image</td><td>Up to 1:1; taller images are cropped to 1:1</td><td>Post editor</td></tr>
<tr><td>Logo</td><td>256 x 256 px or larger, transparent background</td><td>Website editor → Assets → Logo</td></tr>
<tr><td>Wordmark</td><td>1344 x 256 px or larger (wide, horizontal)</td><td>Website editor → Assets → Wordmark</td></tr>
<tr><td>Header cover photo</td><td>1600 px wide or wider</td><td>Website editor → Header card → Layout: Cover (Classic theme only)</td></tr>
<tr><td>Welcome image</td><td>600 x 600 px or larger</td><td>Website editor → Welcome → Intro</td></tr>
<tr><td>Email banner</td><td>1100 x 220 px PNG, transparent background</td><td>Settings → Email header</td></tr>
</tbody></table></div>
<p>The same article lists the aspect ratios Substack uses: post thumbnails are 3:2, and its portrait, square and landscape shapes are 9:16, 1:1 and 16:9. A 1200 x 630 image is close to the 1.91:1 that LinkedIn uses, so one preview image usually works for sharing too.</p>

<h2>2. Thumbnails: why faces get cut off, and how to fix it</h2>
<p>Your post's social preview image is also its thumbnail across Substack, and Substack shows it in three shapes:</p>
<ul>
<li><strong>Landscape:</strong> posts shared in Notes, dashboard thumbnails on desktop, and several home page layouts.</li>
<li><strong>Square:</strong> "Top Posts" and other home page layouts, and the Posts tab in the Substack app.</li>
<li><strong>Portrait:</strong> image assets in your Share Center.</li>
</ul>
<p>If you don't adjust anything, Substack uses a smart crop that picks the area with the most detail or contrast, which is how heads and titles get chopped. To set it yourself on the web: click <strong>Continue</strong> when you're ready to publish, scroll to <strong>Social preview</strong>, click <strong>Edit</strong>, then <strong>Adjust</strong>. Drag the crop box corners, move the focal point, and check the Portrait, Square and Landscape previews. For posts already published, go to your Posts page and click <strong>Adjust</strong> on the thumbnail. Cropping is web-only for now.</p>
<p>Practical rule: put the face or the text you care about in the middle third of the image, and leave plain background at the edges.</p>

<h2>3. Free photos you're allowed to use</h2>
<ul>
<li><strong>{L('unsplash')}:</strong> all images can be downloaded and used for free, including commercially, with no permission needed. Attribution is appreciated but not required. You can't sell images without significant modification. Unsplash+ images are a separate paid library with their own license.</li>
<li><strong>{L('pexels')}:</strong> all photos and videos are free to use, credit is appreciated but not required, and its license names newsletters as an allowed use. Don't show identifiable people in a bad or offensive light, don't imply that people or brands in a photo endorse you, and don't use a photo in your logo or business name.</li>
<li>Side by side: <a href="/compare/unsplash-vs-pexels-substack-images/">Unsplash vs Pexels for Substack images</a>.</li>
</ul>
<p>Popular free photos appear on thousands of sites. Cropping tightly, adding your title, or using a consistent color treatment makes them look like yours. A short credit line in the caption ("Photo by … on Unsplash") is a nice habit even though neither site requires it.</p>

<h2>4. Making your own headers and graphics</h2>
<ul>
<li><strong>{L('canva')}</strong> is the default for header, preview and Notes images, and the free plan covers most writers. Set a custom 1200 x 630 canvas once and save it as a template.</li>
<li><strong>{L('navid-me-post-image-generator')}</strong> turns a Substack Note or a pasted passage into a quote card or carousel for free, without an account. {L('poetrystack')} does something similar for poetry blocks you restack from Substack posts.</li>
<li><strong>{L('kittl')}</strong> is stronger on typography-heavy, stylized graphics; its site is currently inconsistent about commercial use on the free plan, so read its license before using it for a paid or business newsletter. Side by side: <a href="/compare/canva-vs-kittl-substack-images/">Canva vs Kittl for Substack images</a>.</li>
<li><strong>{L('figma')}</strong> if you want a precise, reusable visual system and don't mind a steeper learning curve.</li>
<li><strong>{L('coolors')}</strong> to pick a palette once and reuse the same hex codes in your images and in Substack's website editor.</li>
<li><strong>Cutting out a headshot or product photo:</strong> remove.bg closed on December 1, 2026, and its address now redirects to Canva's Background Remover, which is included with Canva's paid plans (Pro is US$144/yr for one person), not the free plan. If you already pay for {L('canva')}, use it there.</li>
<li><strong>{L('excalidraw')}</strong> for quick hand-drawn diagrams, {L('napkin-ai')} if you'd rather generate a diagram from text you've already written (free visuals carry Napkin branding), and {L('datawrapper')} for charts (Substack has a help article on embedding Datawrapper charts). Side by side: <a href="/compare/excalidraw-vs-napkin-ai-substack-diagrams/">Excalidraw vs Napkin AI</a>. Substack's editor has no table block; for tables, {L('substack-table-injector')} inserts one as an image and Datawrapper embeds a live one: <a href="/compare/datawrapper-vs-substack-table-injector/">how to add a table to a Substack post</a>.</li>
</ul>
<p>Since November 12, 2026, Substack's own website editor handles your site's themes, colors, fonts, header and logo, so you only need outside tools for the images themselves. See the note on the <a href="/category/design/">Design tools</a> page.</p>

<h2>5. Shrink images before you upload</h2>
<p>Exports from design tools and phone screenshots are often several megabytes. Run them through {L('squoosh')} first: drop an image in, compare before and after with a slider, pick a format and quality, and save. It's free, runs in your browser so the image isn't uploaded to a server, and handles one image at a time. Smaller files load faster for readers on phones.</p>

<h2>6. Alt text and captions</h2>
<p>Alt text is a written description of an image for readers using screen readers, and for anyone whose images don't load. In the Substack post editor, click the three dots in the upper-right corner of an image and choose <strong>Edit alt text</strong>, type a clear, concise description, and select <strong>Ok</strong>. <strong>Edit caption</strong> in the same menu adds a visible caption under the image, which is the natural place for a photo credit.</p>
<p>The same menu (on the web editor) also has <strong>Set full width</strong>, plus Crop, Filter, Finetune (brightness, contrast and more), Annotate and Redact (blur part of an image), so small fixes such as blurring an email address in a screenshot don't need another app.</p>
<p>Write alt text that says what the image shows and why it's there: "Chart: paid subscribers grew from 40 to 120 between June and October" helps more than "chart".</p>

<h2>7. A simple routine for every post</h2>
<ol>
<li>Pick or make one 1200 x 630 image with the subject centered.</li>
<li>Compress it with Squoosh.</li>
<li>Upload it, add alt text and (for stock photos) a credit caption.</li>
<li>Before publishing, open Social preview → Edit → Adjust and check all three thumbnail shapes.</li>
</ol>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<h2>Sources</h2><ul>
<li><a href="https://support.substack.com/hc/en-us/articles/4408381685268-What-are-the-optimal-image-dimensions-for-my-Substack-publication" target="_blank" rel="noopener">Substack Help Center: What are the optimal image dimensions for my Substack publication?</a> (updated November 12, 2026: sizes and aspect ratios)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/55331495866772-How-do-I-crop-my-post-thumbnail-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I crop my post thumbnail on Substack?</a> (updated November 5, 2026: Adjust tool, where each shape appears, smart crop, web only)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/360039016992-How-do-I-edit-what-my-post-looks-like-on-social-media" target="_blank" rel="noopener">Substack Help Center: How do I edit what my post looks like on social media?</a> (social preview; at least 1200 x 630)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/48404618511508-How-do-I-add-alt-text-to-an-image-on-a-Substack-post" target="_blank" rel="noopener">Substack Help Center: How do I add alt text to an image on a Substack post?</a> (updated April 20, 2026)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/4414829453204-How-can-I-edit-images-on-a-Substack-post" target="_blank" rel="noopener">Substack Help Center: How can I edit images on a Substack post?</a> (resize, full width, captions, crop, filter, finetune, annotate, redact)</li>
<li><a href="https://on.substack.com/p/your-substack-now-with-more-ways" target="_blank" rel="noopener">Substack: new website design tools</a> (November 12, 2026)</li>
<li>Photo licenses: <a href="https://unsplash.com/license" target="_blank" rel="noopener">unsplash.com/license</a>, <a href="https://www.pexels.com/license/" target="_blank" rel="noopener">pexels.com/license</a> (checked November 20, 2026)</li>
</ul>
<p class="small">Substack's settings change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. More: the <a href="/category/design/">Design tools</a> category, <a href="/compare/canva-vs-kittl-substack-images/">Canva vs Kittl</a>, <a href="/free-substack-tools/">free tools for Substack writers</a> and our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>.</p></div></div>{SIGNUP}"""
    faq = [("What size should a Substack post image be?", "Substack's help center recommends a social/post preview image of at least 1200 x 630 px. Full-width post images can be up to 1:1; taller images are cropped to square. Post thumbnails use a 3:2 aspect ratio."),
           ("Why is my Substack thumbnail cropping off faces?", "Substack shows thumbnails in portrait, square and landscape shapes and, unless you adjust it, uses a smart crop that picks the area with the most detail or contrast. On the web, open Social preview, click Edit, then Adjust to drag the crop box and focal point; you can also click Adjust on published posts from the Posts page."),
           ("What size is a Substack logo and email banner?", "Logo: 256 x 256 px or larger with a transparent background. Wordmark: 1344 x 256 px or larger. Email banner: 1100 x 220 px PNG with a transparent background."),
           ("Where can I get free images for Substack?", "Unsplash and Pexels both allow free use, including commercial use, with attribution appreciated but not required. Pexels' license lists newsletters as an allowed use; neither allows reselling unaltered images."),
           ("How do I add alt text on Substack?", "In the post editor, click the three dots in the upper-right corner of the image, choose Edit alt text, type a clear, concise description and select Ok.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack images guide: sizes, thumbnails, free photos and alt text (2026)", "dateModified": "2026-11-20",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + IMG_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(IMG_SLUG, layout(IMG_SLUG, f"Substack images guide: sizes, thumbnails, free photos, alt text (2026) | {BRAND}",
        "Substack image sizes from its help center (1200 x 630 previews, logo, wordmark, email banner), how to fix cropped thumbnails, free photos from Unsplash and Pexels, compressing with Squoosh, and alt text.", body, ld, current=IMG_SLUG), "0.9")

# ---------------- Substack paid subscriptions guide (long-form) ----------------
PAID_SLUG = "/guides/substack-paid-subscriptions-guide/"
PAID_TOOLS = ["byline-os", "stackstats", "substack-control-center", "gumroad", "ko-fi"]
# Every claim checked 2026-11-26 on the Substack help center / substack.com pages listed at the bottom of the page.
def paid_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in PAID_TOOLS if s in BY)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack paid subscriptions</div>
<h1>Substack paid subscriptions guide: pricing, fees, taxes and paywalls (2026)</h1>
<p class="small">Updated 2026-11-26 · Every setting, fee and rule checked against Substack's help center and substack.com/taxes · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> connect Stripe in Settings → Payments, set a monthly and an annual price (at least $5 a month and $30 a year in US dollars), and turn on <strong>Enable payments</strong>. Substack keeps 10% and Stripe takes its processing fees, so on a $5 monthly plan you keep roughly $4. From December 1, 2026 Substack also calculates, collects and remits sales tax and VAT for you at no extra cost. Paywall part of a post to give free readers a preview, and use special offers for discounts and trials.</p>

<h2>1. Turning on paid subscriptions</h2>
<ol>
<li>Go to your publication's <strong>Settings</strong> and select <strong>Payments</strong>.</li>
<li>Click <strong>Connect with Stripe</strong> and fill in the details Stripe asks for. You return to Substack when you're done.</li>
<li>Set your <strong>monthly</strong> and <strong>yearly</strong> prices, and optionally a <strong>founding member</strong> price.</li>
<li>Click the <strong>Enable payments</strong> toggle. Readers don't see that you offer paid subscriptions until you do.</li>
</ol>
<ul>
<li><strong>Minimums:</strong> $5 a month and $30 a year for US-dollar Stripe accounts; other currencies may vary.</li>
<li><strong>Both plans are required:</strong> Substack doesn't offer a yearly-only plan.</li>
<li><strong>Change prices in Substack, not Stripe.</strong> Substack warns that editing plans in your Stripe dashboard can stop readers from subscribing and leave existing subscriptions in a bad state.</li>
</ul>

<h2>2. What you actually keep</h2>
<p>Publishing on Substack is free. Once you charge, these fees come out of each payment (US cards, from Substack's "How much does Substack cost?" article):</p>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Fee</th><th>Amount</th></tr></thead><tbody>
<tr><td>Substack</td><td>10% of each subscription payment</td></tr>
<tr><td>Stripe card processing</td><td>2.9% + $0.30 per payment</td></tr>
<tr><td>Stripe Billing (recurring payments)</td><td>0.7%</td></tr>
<tr><td>Custom domain (optional)</td><td>$50 one-time</td></tr>
</tbody></table></div>
<p>Worked out on the minimum prices (our arithmetic, US card, before any tax added at checkout):</p>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Plan</th><th>Substack 10%</th><th>Stripe 2.9% + $0.30</th><th>Billing 0.7%</th><th>You keep</th></tr></thead><tbody>
<tr><td>$5 monthly</td><td>$0.50</td><td>$0.45</td><td>$0.04</td><td>about $4.02 a month ($48.24 over 12 months)</td></tr>
<tr><td>$50 annual</td><td>$5.00</td><td>$1.75</td><td>$0.35</td><td>about $42.90 a year</td></tr>
</tbody></table></div>
<p>The fixed $0.30 is charged on every payment, so it costs a monthly subscriber twelve times a year and an annual subscriber once. That's part of why it pays to make the annual plan attractive. To see the real fees on a payment, open <strong>Transactions</strong> in your Stripe dashboard and select a payment marked Succeeded; Stripe's Billing fee shows up under payouts.</p>
<p><strong>The iOS app:</strong> readers can subscribe inside Substack's iOS app through Apple's in-app payments, which is on automatically for publications with payments enabled and can't be turned off while payments are connected. Apple adds a 15-30% fee. You choose <strong>Adjust prices for in-app purchases</strong> (Substack's recommendation: in-app prices go up so your payout stays close to the web price) or <strong>Keep prices the same</strong> (you absorb the fee). Substack's 10% is based on your web price either way. In the US, the app also links readers to the web checkout. Apple pays out up to 45 days after the end of each month, Apple-managed subscriptions can't be paused, and if you ever leave Substack those billing relationships don't move with you (you keep the email addresses).</p>

<h2>3. Sales tax and VAT from December 1, 2026</h2>
<p>Starting December 1, 2026, Substack calculates, collects and remits sales tax and VAT on paid subscriptions for you, in every country where Stripe operates. Substack's fee stays at 10% with no extra charge, and you don't need to switch anything on. Two settings are worth checking in Payments first:</p>
<ul>
<li><strong>Taxable content types:</strong> written content, video, live streams, podcasts, voiceovers, private community access and digital perks. By default the highest rate among the types you select applies to the whole price. Turn on <strong>Adjust tax according to the benefit value</strong> to split your price across types so each part is taxed at its own rate.</li>
<li><strong>Added at checkout or included in your price:</strong> only publishers outside the US and Canada can choose inclusive pricing (tax comes out of your listed price, so you receive less). US and Canadian publishers have tax added at checkout.</li>
</ul>
<p>US subscribers see sales tax as a separate line where it applies: new subscribers at checkout, existing ones on their receipt at renewal. Your listed price doesn't change unless you change it. Income tax on what you earn is still yours. Publishers based in 11 countries where Stripe Tax can't do this yet (including Brazil, India, Mexico and Singapore) stay responsible for their own sales tax for now; check Substack's tax page for the full list.</p>

<h2>4. Monthly, annual and founding member plans</h2>
<ul>
<li><strong>Founding member plan:</strong> an optional annual tier for readers who want to pay more. Its price can be anything higher than your annual price. Add it under Settings → Payments → Founding member → <strong>Add plan</strong>. Turn on <strong>Flexible founding plan pricing</strong> to let readers pay any amount between your annual price and the founding price.</li>
<li><strong>What founding members can get:</strong> their own welcome email (Settings → Emails → "Welcome email to founding subscribers"), which can carry a file such as a PDF or EPUB, and founding-only posts (choose "This post is for founding members only" when you publish).</li>
<li><strong>Removing the tier</strong> only stops new founding sign-ups; existing founding members keep renewing at their price unless Substack support lowers it at your request.</li>
</ul>

<h2>5. Changing your price later</h2>
<p>You can change prices any time in Settings → Payments. Only new paid subscribers pay the new rate. Existing subscribers stay on the price they signed up at and renew at it unless they cancel and resubscribe; to move existing subscribers to a new price you have to ask a human at Substack support. So raising your price rewards early subscribers automatically, and a low launch price is something you live with for those readers.</p>

<h2>6. Paywalls and free previews</h2>
<ol>
<li>In the post editor, click <strong>More</strong> → <strong>Paywall</strong> and drag the line to where the free part should end.</li>
<li>On the publish page, set the audience to <strong>Paid subscribers only</strong> (or Founding members only).</li>
<li>To email the preview to free subscribers, keep <strong>Send via email and Substack app</strong> checked and tick <strong>Free subscribers</strong> under "Send a free preview".</li>
</ol>
<p>Free readers get an Upgrade button and your list of subscription benefits in the email; on the web they see "This post is for paid subscribers" and a Subscribe button. You can customize the free-preview email header under "Edit email header and footer". Switching the audience back to Everyone removes the paywall.</p>
<p>A <strong>freewall</strong> (More → Freewall) is the free-subscriber version: readers subscribe for free to read the rest. A post can have a paywall or a freewall, not both, and freewalls work on text posts only. If you're weighing which posts to lock, our <a href="/guides/substack-seo-guide/">Substack SEO guide</a> explains why evergreen posts you want found on Google are better left free.</p>

<h2>7. Discounts, free trials and Substack Boost</h2>
<ul>
<li><strong>Special offers</strong> live in Settings → Payments → <strong>Manage special offers</strong> → New offer. Each one makes a link you can share or send as a post.</li>
<li><strong>Discounts</strong> apply to monthly and annual plans only. You set the amount and duration, and can add an end date, limit it to educational email addresses, or <strong>Automatically apply to all new subscribers</strong> (useful for a time-limited sale). Turn on <strong>Available to paid subscribers</strong> to give monthly subscribers the discount automatically when they upgrade to annual.</li>
<li><strong>Free trials</strong> also come from a special-offer link. Readers must enter card details, and they're charged when the trial ends unless they cancel.</li>
<li>Track redemptions at your-publication.substack.com/publish/offers.</li>
<li><strong>Boost</strong> appears in Settings → Growth once payments are on. With it, Substack shows offers for you: an upsell email to a small, highly engaged slice of free subscribers (about 0.1% of your list a day, 20% off for a year by default), a discount of up to 20% shown to readers who just paid for another Boost publication, and a free month offered to paid subscribers who are about to cancel. You can switch off the individual options or Boost entirely.</li>
</ul>
<p>Every discount is also given to readers who would have paid full price, and locked-in prices last as long as the subscription does. Decide what a sale is for (new subscribers, monthly-to-annual upgrades, win-backs) before you pick the percentage.</p>

<h2>8. Tracking revenue and selling extras</h2>
<p>Substack's Stats page has an <strong>Earnings</strong> tab with your Stripe payout history, and the iOS app shows total revenue under Creator stats. If you want churn, MRR and cohort numbers beyond that, the tools below read your Substack data or exports. For one-off income next to a paid tier, sell a guide on {L('gumroad')} or take tips on {L('ko-fi')}, and see our <a href="/guides/substack-sponsorships-guide/">sponsorships guide</a> for sponsor income.</p>

<h2>9. Checklist before you turn on payments</h2>
<ol>
<li>Write down what paid subscribers get, one sentence per benefit, so you can say it plainly in your launch post and paywall previews.</li>
<li>Pick monthly and annual prices (at least $5 and $30) and decide whether to add a founding tier.</li>
<li>Choose your in-app pricing option.</li>
<li>Check your taxable content types in Payments before December 1.</li>
<li>Write the welcome emails for paid and founding subscribers. See our <a href="/guides/substack-welcome-guide/">Substack welcome email guide</a> for setup steps and a template.</li>
<li>Draft a launch post with a paywalled section so free readers see what they'd unlock.</li>
</ol>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<h2>Sources</h2><ul>
<li><a href="https://support.substack.com/hc/en-us/articles/360037459952-How-do-I-set-up-a-paid-publication-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I set up a paid publication on Substack?</a> (updated November 2, 2026: steps, $5/$30 minimums, no yearly-only plan)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/360037607131-How-much-does-Substack-cost" target="_blank" rel="noopener">Substack Help Center: How much does Substack cost?</a> (updated October 29, 2026: fee table)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/19718129670420-Can-my-subscribers-pay-on-the-Substack-iOS-app" target="_blank" rel="noopener">Substack Help Center: Can my subscribers pay on the Substack iOS app?</a> (updated November 4, 2026)</li>
<li><a href="https://substack.com/taxes" target="_blank" rel="noopener">Substack Tax Policy (substack.com/taxes)</a> and <a href="https://support.substack.com/hc/en-us/articles/53351588701588-Upcoming-changes-to-tax-on-Substack" target="_blank" rel="noopener">Substack Help Center: Upcoming changes to tax on Substack</a> (updated November 17, 2026)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/360042039091-Can-I-set-up-another-subscription-plan-for-readers-who-want-to-pay-more" target="_blank" rel="noopener">Substack Help Center: founding member plan</a> (updated April 21, 2026)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/360037829591-Can-I-change-the-price-of-my-subscription-after-launch-on-Substack" target="_blank" rel="noopener">Substack Help Center: Can I change the price of my subscription after launch?</a> (updated November 2, 2026)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/4407989020308-How-do-I-publish-a-free-preview-of-a-paid-post-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I publish a free preview of a paid post?</a> (updated September 10, 2026) and <a href="https://support.substack.com/hc/en-us/articles/54386371692052-How-do-I-add-a-freewall-to-my-Substack-post" target="_blank" rel="noopener">How do I add a freewall?</a> (updated October 15, 2026)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/360037835291-How-do-I-offer-a-discount-to-my-Substack" target="_blank" rel="noopener">Substack Help Center: How do I offer a discount?</a> (updated October 14, 2026) and <a href="https://support.substack.com/hc/en-us/articles/360037465192-How-do-I-offer-a-free-trial-to-my-publication" target="_blank" rel="noopener">How do I offer a free trial?</a></li>
<li><a href="https://support.substack.com/hc/en-us/articles/9674586580244-What-is-Substack-Boost" target="_blank" rel="noopener">Substack Help Center: What is Substack Boost?</a> (updated November 19, 2026)</li>
</ul>
<p class="small">Substack's settings and fees change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. This guide isn't tax advice. More: the <a href="/category/monetization/">Sponsorships &amp; Monetization tools</a> and <a href="/category/analytics/">Analytics</a> categories, the <a href="/guides/substack-sponsorships-guide/">sponsorships guide</a> and our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>.</p></div></div>{SIGNUP}"""
    faq = [("What is the minimum price for a Substack paid subscription?", "$5 a month and $30 a year for US-dollar Stripe accounts; other currencies may vary. You must offer both a monthly and an annual plan; Substack doesn't offer a yearly-only plan."),
           ("How much does Substack take from paid subscriptions?", "Substack keeps 10% of each subscription payment. Stripe charges 2.9% + $0.30 per payment for US cards plus a 0.7% Billing fee on recurring payments. On a $5 monthly subscription that leaves roughly $4.02."),
           ("Does Substack collect sales tax?", "Yes, from December 1, 2026. Substack calculates, collects and remits sales tax and VAT on paid subscriptions in every country where Stripe operates, at no extra cost; Substack's fee stays 10%. Income tax remains the publisher's responsibility."),
           ("If I raise my Substack price, do existing subscribers pay more?", "No. Only new paid subscribers pay the new rate. Existing subscribers renew at their original price unless they cancel and resubscribe, or you ask Substack support to change it."),
           ("How do I offer a discount or free trial on Substack?", "Go to Settings → Payments → Manage special offers → New offer. Discounts work on monthly and annual plans and can be applied automatically to all new subscribers; free trials require readers to enter card details.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack paid subscriptions guide: pricing, fees, taxes and paywalls (2026)", "dateModified": "2026-11-26",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + PAID_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(PAID_SLUG, layout(PAID_SLUG, f"Substack paid subscriptions guide: pricing, fees, taxes (2026) | {BRAND}",
        "How to turn on paid subscriptions on Substack: $5/$30 minimums, what Substack and Stripe take, the Dec 1, 2026 sales tax change, founding member plans, price changes, paywalls, discounts, trials and Boost.", body, ld, current=PAID_SLUG), "0.9")

# ---------------- Substack stats guide (long-form) ----------------
STATS_SLUG = "/guides/substack-stats-guide/"
STATS_TOOLS = ["google-analytics", "google-search-console", "data-studio", "bitly", "stackstats", "substack-enhanced-stats", "substat", "substack-control-center"]
# Every claim checked 2026-12-02 on the Substack help center and Google pages listed at the bottom of the page.
def stats_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in STATS_TOOLS if s in BY)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack stats</div>
<h1>Substack stats guide: open rate, traffic sources, engagement and Google Analytics (2026)</h1>
<p class="small">Updated 2026-12-22 · Every definition checked against Substack's help center · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Substack's dashboard already answers the questions most writers have. Use a post's page for open rate, engagement and new subscribers, <strong>Analytics → Sources</strong> to see where readers and subscribers come from, and the <strong>Subscribers</strong> tab to see who reads. Open rate undercounts readers who block images or use privacy features, so watch the trend rather than the exact number. Connect Google Analytics in Settings when you want more detail, and tag the links you share elsewhere so you can tell those channels apart.</p>

<h2>1. Where your stats live</h2>
<p>Substack puts stats in four places in the dashboard sidebar:</p>
<ul>
<li><strong>Home</strong>: an overview. Free publications see total subscribers and views; paid publications also see paid subscribers and gross annualized revenue.</li>
<li><strong>Posts</strong>: each post's numbers, on tabs for Overview, Reach, Engagement, Growth and Discussion.</li>
<li><strong>Analytics → Stats</strong>: detailed reports, including a posts table you can sort, add columns to and download as a CSV.</li>
<li><strong>Analytics → Sources</strong>: unique visitors, new subscribers and (for paid publications) new revenue by where people came from, with markers showing when you published posts and Notes.</li>
</ul>
<p>If the numbers on Home distract you, Settings → Privacy has a <strong>Hide stats</strong> toggle.</p>
<p><strong>New on November 30, 2026:</strong> the Audience tab on the Stats page has a <strong>When your readers read</strong> section showing engagement by day of the week and hour of the day, and a post's stats page has an <strong>Include notes</strong> option that shows which Notes by your publication's authors contributed to its growth. Before paying for a Notes analytics extension, check whether these two answer your question.</p>
<p><strong>New on December 4, 2026:</strong> if you run a Substack Chat, it now has its own analytics section in Stats, covering the past 30 days: chat visitors, active participants, participation rate, messages, reactions, and the free and paid subscriptions that came from people joining the chat (including sign-ups within 24 hours of visiting it). How to set up channels, paywalls and Reply Rules is in our <a href="/guides/substack-chat-guide/">Substack Chat guide</a>.</p>
<p><strong>Rates may rise on old posts:</strong> Substack's metrics guide (updated December 7, 2026) says it changed how Delivery rate and Open rate are calculated so that posts received and viewed in the Substack app's inbox are fully counted. You may see both rates go up on new <em>and</em> historical posts, so don't read a jump right after the change as a sudden improvement; compare posts sent after it with each other.</p>

<h2>2. What open rate really measures</h2>
<p>Open rate is the share of subscribers who received a post and then viewed it, in email or in the Substack app. Each subscriber counts once, however many times they open it. Substack records an email open when the reader's mail app loads the images (each email carries a tracking pixel unique to that subscriber), and an app open when they view the post in the app.</p>
<p>Several things are <strong>not</strong> counted:</p>
<ul>
<li>Opens within seconds of delivery, which are usually security scanners.</li>
<li>A link click without a view.</li>
<li>Emails read with images turned off, unless the same person views the post in the app.</li>
<li>Readers of a forwarded copy: the open is credited to the original subscriber and doesn't add a new opener.</li>
<li>Email opens from subscribers currently in France or Italy, for emails sent after October 14, 2026 (a privacy rule). Those subscribers are left out of the open rate calculation entirely, so they don't drag it down, but their activity can look lower than it is in subscriber filters.</li>
</ul>
<p>Substack also changed how it counts delivery and opens in the app so app readers are fully included, and says rates may rise on new and older posts as a result. Two practical takeaways: compare a post with your own recent posts rather than with other writers' numbers, and don't remove "inactive" subscribers on open data alone. Substack's help center notes that privacy features such as Apple Mail's stop senders from knowing when someone opens an email.</p>

<h2>3. The numbers on each post</h2>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Metric</th><th>What it means (Substack's definition)</th></tr></thead><tbody>
<tr><td>Total views</td><td>Every view on the web, in email and in the app. One person viewing five times counts as five.</td></tr>
<tr><td>Recipients</td><td>Subscribers who were sent the post by email or in the app, counted once each.</td></tr>
<tr><td>Delivery rate (Reach tab)</td><td>The share of subscribers who received the post.</td></tr>
<tr><td>Open rate</td><td>The share of recipients who viewed it, counted once each.</td></tr>
<tr><td>Engagement rate</td><td>The share of subscribers who did something after opening: liked, clicked a link, shared or restacked, commented, read to the bottom, or watched or listened for 30+ seconds (or 90% of the media). Non-subscribers aren't included.</td></tr>
<tr><td>Click-through rate (Engagement tab)</td><td>The share of subscribers who clicked a link after opening.</td></tr>
<tr><td>Links clicked</td><td>How many openers clicked a link, with a count for each link.</td></tr>
<tr><td>New subscribers</td><td>People who subscribed after reading this post, split into free and paid.</td></tr>
<tr><td>Estimated revenue increase</td><td>(Admins only) The estimated rise in gross annualized revenue from paid subscriptions the post drove.</td></tr>
</tbody></table></div>
<p>For deciding what to write next, <strong>new subscribers</strong> and <strong>engagement rate</strong> say more than views. A post with modest views that brought in 20 subscribers is a better template than a viral one that brought in two. In Stats, add columns such as Likes, Comments, Shares and Emails opened under Display → Metrics, sort by Free subs, and download the table if you want to keep your own history.</p>

<h2>4. Where readers come from</h2>
<p>The Sources page uses Substack's own categories. The ones that cause the most confusion:</p>
<ul>
<li><strong>Direct</strong>: typed your address or used a bookmark, plus any visit that didn't pass referral data, so part of Direct is really "unknown".</li>
<li><strong>Email clicks</strong>: came through a link in an email, including forwarded ones.</li>
<li><strong>Onboarding</strong> (under Substack): subscribed through recommendations shown when they first joined Substack.</li>
<li><strong>Trackbacks</strong> (under Substack): arrived from a link on someone else's Substack, such as a post, comment or homepage sidebar.</li>
<li><strong>Other</strong> (under Substack): a link elsewhere on Substack, such as a profile page, inbox or direct message.</li>
<li><strong>Direct to App</strong>: landed in the Substack app from an outside link whose source couldn't be identified.</li>
<li><strong>Import, Gift, Pledge and Share</strong>: subscribers you imported, gift recipients, pledgers upgraded when you turned on payments, and people who clicked a link someone copied from Substack.</li>
</ul>
<p>Stats → <strong>Network</strong> groups subscribers another way: through the Substack app (Notes, Chat, Leaderboards), through other network features such as recommendations, with a saved card, with an existing Substack account, imported, or new accounts that came directly to you. If most of your growth shows up under the app and network groups, Notes and recommendations are working; our <a href="/guides/substack-notes-guide/">Notes guide</a> and <a href="/guides/substack-recommendations-guide/">recommendations guide</a> cover how to do more of both. Stats → <strong>Sharing</strong> lists your top sharers with the views and subscribers each one drove, and you can email them from there.</p>

<h2>5. Who your readers are: the Subscribers tab</h2>
<ul>
<li><strong>Activity stars</strong> show how active a subscriber has been on your publication in the last month, from email opens and web views. They aren't ratings, and you can't give them. Five stars means the top 20% of your subscribers by days active. Zero stars can mean a new subscriber who hasn't received a post yet, or a mail app with privacy features that hide opens, so a reader can be loyal and still show zero.</li>
<li><strong>Subscription source</strong> (add it under Display) tags how each free subscriber arrived, such as the Substack app or Google.</li>
<li><strong>Filters and segments</strong> combine up to 10 conditions with And or Or (activity, paid status, country, sign-up date and more). Segments update automatically as people match or stop matching.</li>
<li><strong>Export</strong> the full list or a filtered one as a CSV, with all columns or only the ones you've selected.</li>
</ul>

<h2>6. Paid publications: retention and revenue</h2>
<p>Paid publications get two extra Stats tabs. <strong>Retention</strong> shows net growth, cohort analysis and churn on separate Paid and Free tabs (free retention data starts January 1, 2026). <strong>Unsubscribes</strong> lists each paid subscriber who cancelled, with the reason and feedback they gave. Gross annualized revenue on Home and the Subscribers tab is before Substack's and Stripe's fees; our <a href="/guides/substack-paid-subscriptions-guide/">paid subscriptions guide</a> works out what you actually keep.</p>

<h2>7. Going further: Google Analytics, links you share and dashboards</h2>
<p>In your publication's <strong>Settings → Analytics</strong> you can paste IDs for outside tools, and Substack loads them on your publication's pages:</p>
<ul>
<li><strong>Google Analytics</strong>: your GA4 Measurement ID (it starts with <code>G-</code>; Admin → Data Streams in Google Analytics). Substack says this tracks page views, traffic sources and conversions in far more detail than the built-in stats, and Google Analytics usually starts showing data within minutes of a visit.</li>
<li><strong>Google Tag Manager</strong> (<code>GTM-</code> ID), if you already run several tracking tools.</li>
<li><strong>Meta pixel</strong> and <strong>X pixel</strong>, to measure sign-ups from Facebook, Instagram or X ads.</li>
<li><strong>Parse.ly</strong>, for publishers who already use it.</li>
</ul>
<p><strong>Tag the links you share.</strong> When you post your Substack link in a podcast description, on LinkedIn or in a guest post, add UTM parameters so Google Analytics can tell those visits apart. Google says to always use <code>utm_source</code>, <code>utm_medium</code> and <code>utm_campaign</code>, for example <code>https://yourname.substack.com/subscribe?utm_source=linkedin&amp;utm_medium=social&amp;utm_campaign=december</code>. Substack's own Sources page keeps its categories, so read these campaigns in Google Analytics. If a link has to be short (a podcast read-out or print), a shortener such as {L('bitly')} counts clicks for you.</p>
<p><strong>Search:</strong> {L('google-search-console')} shows the Google searches that find your posts; Substack says verification becomes available as a publication grows. Our <a href="/guides/substack-seo-guide/">SEO guide</a> covers what to do with it.</p>
<p><strong>One dashboard:</strong> {L('data-studio')} (Google's free report builder, called Looker Studio until April 2026) can put Google Analytics, Search Console and a Google Sheet of your Substack CSV exports on one page. Worth an hour to set up once you check those numbers every month; skip it until then.</p>
<p><strong>Ask an AI assistant (Bestseller publications only):</strong> Substack runs an official, read-only MCP server at <code>https://mcp.substack.com/api/v1/mcp</code>. Add it as a custom connector in Claude, ChatGPT or another client that supports MCP connectors, sign in to Substack and allow access, and you can ask questions such as "How is my paid subscriber retention trending after 6 months?" or "Which traffic source drove the most views on my last post?" without exporting a file. Limits from Substack's help center: you must be an Admin, the publication must be a Bestseller publication (Substack's badge for publications with hundreds of paid subscribers or more; free trials and comps don't count), it can't publish, send Notes or change anything, and it can't see Notes activity or profile data. Smaller publications get the same answers from the CSV export on Analytics → Stats.</p>

<h2>8. A 20-minute monthly routine</h2>
<ol>
<li>On Stats → Posts, sort the last month by Free subs and note your top two posts. Ask what they have in common: topic, format or where they were shared.</li>
<li>On Sources, note your top three sources of new subscribers and whether any changed since last month.</li>
<li>Check the open rate trend across your last five posts rather than any single number.</li>
<li>On Subscribers, filter for readers with four or five stars who joined recently. They're good people to reply to or ask for feedback.</li>
<li>If you're paid, read the reasons on Unsubscribes. One repeated reason is worth more than any chart.</li>
<li>Write down one change to try next month, then check it the same way.</li>
</ol>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<p><strong>Extensions that go past the built-in stats:</strong> {L("substat")} (7 days of its full dashboard free, then $49 one-time) reports how many readers unsubscribed in the 24 hours after each email and builds reader segments such as upgrade candidates inside your Substack; {L("substack-control-center")} ($25 one-time) puts posts, Notes, subscriber sources and revenue in one tab. See <a href="/compare/substat-vs-substack-control-center/">SubStat vs Substack Control Center</a>.</p>
<p>More analytics tools, including Substack-specific extensions that rank your Notes, are in the <a href="/category/analytics/">Analytics category</a>.</p>
<h2>Sources</h2><ul>
<li><a href="https://on.substack.com/p/how-writers-and-podcasters-use-substack" target="_blank" rel="noopener">Substack: How writers and podcasters use Substack Chat to build their communities</a> (December 4, 2026: Chat analytics, channels and Reply Rules)</li>
<li><a href="https://on.substack.com/p/new-on-substack-notes-stats-the-podcast" target="_blank" rel="noopener">Substack: New on Substack: Notes stats, the Podcast Tab on web ...</a> (November 30, 2026 product update: "When your readers read" and "Include notes")</li>
<li><a href="https://support.substack.com/hc/en-us/articles/5320347155860-A-guide-to-Substack-metrics" target="_blank" rel="noopener">Substack Help Center: A guide to Substack metrics</a> (updated December 7, 2026: dashboard locations, post metrics, Delivery rate and Open rate now counting app inbox views, Stats tabs, Network groups, Sources definitions)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/360044139052-How-are-Opens-captured-on-Substack" target="_blank" rel="noopener">Substack Help Center: How are "Opens" captured on Substack?</a> (updated October 15, 2026)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/4415094770964-Where-can-I-see-how-readers-got-to-my-Substack-post" target="_blank" rel="noopener">Substack Help Center: Where can I see how readers got to my Substack post?</a></li>
<li><a href="https://support.substack.com/hc/en-us/articles/360058529871-How-do-I-use-the-subscriber-dashboard-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I use the subscriber dashboard?</a> (updated November 25, 2026)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/6461334789652-What-are-the-stars-on-my-Subscribers-dashboard" target="_blank" rel="noopener">Substack Help Center: What are the stars on my Subscribers dashboard?</a></li>
<li><a href="https://support.substack.com/hc/en-us/articles/52667879688980-How-do-I-use-the-Analytics-section-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I use the Analytics section on Substack?</a> (updated August 19, 2026)</li>
<li><a href="https://support.google.com/analytics/answer/10917952" target="_blank" rel="noopener">Google Analytics Help: URL builders (UTM parameters)</a></li>
<li><a href="https://docs.cloud.google.com/data-studio/welcome" target="_blank" rel="noopener">Google Cloud docs: Looker Studio is now called Data Studio</a></li>
<li><a href="https://support.substack.com/hc/en-us/articles/50834026608916-How-do-I-connect-my-Substack-to-an-AI-Assistant" target="_blank" rel="noopener">Substack Help Center: How do I connect my Substack to an AI Assistant?</a> (updated November 29, 2026: MCP server URL, Bestseller requirement, read-only access, no Notes data)</li>
<li><a href="https://support.substack.com/hc/en-us/articles/10661509585428-What-is-a-Substack-Bestseller-badge" target="_blank" rel="noopener">Substack Help Center: What is a Substack Bestseller badge?</a> (updated August 4, 2026)</li>
</ul>
<p class="small">Substack's stats change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. More: the <a href="/category/analytics/">Analytics tools</a> category, our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>, the <a href="/guides/substack-seo-guide/">Substack SEO guide</a> and <a href="/free-substack-tools/">free tools for Substack writers</a>.</p></div></div>{SIGNUP}"""
    faq = [("What counts as an open on Substack?", "An open is recorded when a subscriber who received the post loads the images in the email (a tracking pixel) or views the post in the Substack app. Each subscriber counts once. Opens within seconds of delivery, clicks without a view, emails read with images off, and forwarded copies don't add opens."),
           ("Why is my Substack open rate lower than I expected?", "Readers who block images or use mail-privacy features may not be recorded as opening, and since October 14, 2026 Substack doesn't record email opens from subscribers in France or Italy (they're left out of the calculation). Compare posts against your own recent average rather than other writers' numbers."),
           ("What does Direct mean in Substack traffic sources?", "Direct means the visitor typed your address or used a bookmark, and it also includes visits that didn't pass referral data, so part of Direct is traffic from unknown sources."),
           ("What do the stars next to Substack subscribers mean?", "They show how active the subscriber has been on your publication in the last month, from email opens and web views. Five stars means the top 20% of your subscribers by days active. Zero stars can mean they haven't received a post yet or their mail app hides opens."),
           ("Can I connect my Substack stats to Claude or ChatGPT?", "Yes, if your publication is a Bestseller publication and you are an Admin. Add Substack's official MCP server (https://mcp.substack.com/api/v1/mcp) as a custom connector in an MCP-compatible client such as Claude or ChatGPT, sign in and allow access. It is read-only: it can answer questions about subscribers, post performance, revenue, retention and traffic, but it cannot publish or send Notes, and it has no Notes activity data."),
           ("Can I use Google Analytics with Substack?", "Yes. Paste your GA4 Measurement ID (starting with G-) into Settings → Analytics and Substack loads Google Analytics on your publication's pages. Add UTM parameters to links you share elsewhere so Google Analytics can tell those channels apart.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack stats guide: open rate, traffic sources, engagement and Google Analytics (2026)", "dateModified": "2026-12-08",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + STATS_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(STATS_SLUG, layout(STATS_SLUG, f"Substack stats guide: open rate, sources, engagement, GA4 (2026) | {BRAND}",
        "What Substack's stats mean, from its help center: how opens are counted (and missed), engagement rate, traffic sources like Direct and Trackbacks, subscriber activity stars, retention, Google Analytics and UTM links.", body, ld, current=STATS_SLUG), "0.9")

# ---------------- Substack Chat guide (long-form) ----------------
CHAT_SLUG = "/guides/substack-chat-guide/"
CHAT_TOOLS = ["loom", "descript", "canva", "vurro", "stackscraper"]
# Every claim checked 2026-12-08 on the Substack help center articles and the Dec 4, 2026 announcement listed at the bottom of the page.
def chat_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in CHAT_TOOLS if s in BY)
    HC = "https://support.substack.com/hc/en-us/articles/"
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack Chat</div>
<h1>Substack Chat guide: channels, paywalls, Reply Rules and Chat stats (2026)</h1>
<p class="small">Updated 2026-12-08 · Every setting checked against Substack's help center and its December 4, 2026 Chat announcement · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Substack Chat is a private group chat for your subscribers, on the web and in the Substack app. Only people who can join a chat see it, so it suits conversation with readers you already have, while Notes are for being found. Since December 4, 2026 you can run up to 16 chats (channels) per publication, each with its own audience and posting rules, set Reply Rules that Substack can use to hide off-topic or abusive replies, and see 30-day Chat stats, including how many free and paid subscriptions came from the chat. Your first thread is emailed to subscribers once; after that, threads only reach inboxes if you choose <strong>Send as email</strong>.</p>

<h2>1. Chat vs Notes</h2>
<div class="table-wrap"><table class="cmp"><thead><tr><th></th><th>Notes</th><th>Chat</th></tr></thead><tbody>
<tr><td>Who sees it</td><td>Public. Anyone on Substack can see a Note; it appears on your profile and in feeds.</td><td>Private. Only subscribers who can join that chat see it: all subscribers, paid subscribers or founding members, depending on its settings.</td></tr>
<tr><td>Who can start one</td><td>Any reader or creator, with or without a publication.</td><td>Set per chat. In your main chat only contributors start threads by default; in extra channels all subscribers can by default.</td></tr>
<tr><td>Paywall</td><td>You can't paywall a Note, only limit replies (anyone, subscribers or paid subscribers).</td><td>You can limit a whole chat, or a single thread, to paid subscribers or founding members.</td></tr>
<tr><td>Best for</td><td>Being discovered by new readers and joining conversations across Substack.</td><td>Talking with people who already subscribe; perks for paid subscribers.</td></tr>
</tbody></table></div>
<p>If your goal is new subscribers from outside your list, start with our <a href="/guides/substack-notes-guide/">Substack Notes guide</a>. Chat can still bring in subscribers (it has its own stats for that, below), but the people who see it have already found you.</p>

<h2>2. Start a chat</h2>
<ol>
<li>On the web, sign in, click <strong>Chat</strong> in the left dashboard and select <strong>+ New</strong> for your publication's group chat.</li>
<li>Give it a name and choose who can join, who can reply, and whether subscribers can reply with photos and videos.</li>
<li>Click <strong>Invite subscribers</strong> to invite everyone who can join (they get an email or app notification and the chat appears in their Chat tab), or <strong>Invite later</strong> to start with only yourself. Eligible subscribers can still find the chat and click Join.</li>
</ol>
<p><strong>How subscribers hear about it:</strong> when you post your publication's very first chat thread, Substack emails your subscribers. That happens once per publication, not once per chat. After that, subscribers aren't emailed about threads unless you turn on <strong>Send as email</strong> for a thread; readers with Chat notifications on in the Substack app get a push notification for each new thread. So if most of your readers only read by email, plan to use Send as email for the threads that matter, or mention the chat in your posts.</p>

<h2>3. Channels: more than one chat</h2>
<p>A publication starts with one main subscriber chat and can have up to <strong>16 chats</strong> including the main one, for example a paid-only chat next to a free main chat, or one chat per topic. Each chat has its own name, photo, audience and permissions:</p>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Setting</th><th>Options</th></tr></thead><tbody>
<tr><td>Who can join</td><td>All subscribers, Paid subscribers, Founding members</td></tr>
<tr><td>Who can start threads</td><td>All subscribers, Paid subscribers, Founding members, All contributors (free publications: All contributors or All subscribers)</td></tr>
<tr><td>Who can reply</td><td>All subscribers, Paid subscribers, Founding members, All contributors</td></tr>
<tr><td>Photos and videos</td><td>On or Off</td></tr>
</tbody></table></div>
<p>Thread and reply options can't be wider than the audience that can join: in a paid-only chat you can't let free subscribers reply. Contributors can always reply with photos and videos. You can delete any channel you created (this deletes its whole history), but not your main subscriber chat. Readers have to join each channel separately.</p>
<p>Substack's announcement gives two patterns worth copying: a writer who split her chat into channels by the topics her readers already talk about, and who uses scheduled chats every few months to gather everyone around one theme; and a writer whose main chat is open to all subscribers while only paid subscribers can start threads.</p>

<h2>4. Post a thread</h2>
<ul>
<li><strong>Text, images and video:</strong> add photos from your device, or a video of up to <strong>five minutes</strong> (Substack recommends 1080p or lower). In the app you can record straight from your camera. A free {L('loom')} Starter recording is capped at five minutes too, which makes it a handy way to record a quick screen walkthrough for a thread.</li>
<li><strong>Audience:</strong> with payments on, open Thread options and pick who can view the thread and who can view and send replies.</li>
<li><strong>Send as email:</strong> also send the thread to subscribers' inboxes.</li>
<li><strong>Schedule:</strong> pick a date and time for the thread to go live, so you can prepare a week of prompts in one sitting.</li>
<li><strong>Lock a thread:</strong> turn off replies on one thread (in the app, long-press its first message and tap Turn off replies). Readers can still read it; your team can still reply. To control replies for every thread in a chat, use that chat's Who can reply setting instead.</li>
</ul>

<h2>5. Paywall a chat or a thread</h2>
<p>Payments must be enabled. The <strong>Paid subscribers</strong> option appears only if you offer paid subscriptions, and <strong>Founding members</strong> only if you have a founding plan (setup is in our <a href="/guides/substack-paid-subscriptions-guide/">paid subscriptions guide</a>).</p>
<ul>
<li><strong>A whole chat:</strong> open the chat, click the three dots, choose Settings and set <strong>Who can join</strong> to Paid subscribers or Founding members. Free subscribers who open it are asked to upgrade. Set it back to All subscribers to remove the paywall.</li>
<li><strong>One thread (app):</strong> in Thread options, choose who can view the thread, then <strong>Paywall everything</strong> (the first message and replies are locked) or <strong>Paywall replies</strong> (free subscribers can read your first message but are asked to upgrade to see or post replies).</li>
<li><strong>One thread (web):</strong> in Thread options, choose who can view the thread, and set Who can view and send replies to Paid subscribers.</li>
<li><strong>Only paid members start threads:</strong> set Who can start threads to Paid subscribers or Founding members; everyone else can still read and, if allowed, reply.</li>
<li><strong>Already posted?</strong> On the web, click the three dots next to the thread, choose Edit and change who can view or reply. You can't change a posted thread's paywall in the app.</li>
</ul>
<p>Paywall replies is the gentler option for growth: free subscribers see what the conversation is about, which gives them a reason to upgrade.</p>

<h2>6. Moderation and Reply Rules</h2>
<p><strong>Basic tools:</strong> lock a thread, delete a reply, or ban a subscriber from the three-dot menu (long-press in the app). Turn off Photos and videos in a chat's settings if images get out of hand. Manage bans, and review chats that readers reported to you (Approve or Remove), in the <strong>Community</strong> section of your publication's Settings.</p>
<p><strong>Reply Rules</strong> are community standards you write once. Readers can expand a "[your publication] reply rules" box above the text box before they comment on your posts, reply to your Notes, or post in your chat (chat on the web and the iOS app). They don't appear in direct messages. To set them up, go to Settings → Community, enter your standards in the Reply rules box, and click Save. One set of rules covers posts, Notes and chat.</p>
<p><strong>Automatic moderation</strong> is a separate toggle in the same place. When it's on, Substack checks new replies against your rules and against replies you've deleted before, and hides the ones that break them, without notifying you or the writer. Hidden replies are never deleted unless you delete them; review them in your dashboard under Moderation → Hidden (<code>yourname.substack.com/publish/moderation</code>), where you can unhide, remove, or ban. It learns from what you hide, unhide and delete. Substack doesn't auto-hide replies from your contributors, paid subscribers, people you follow, writers whose publications you subscribe to, or Substack Bestsellers, unless you've deleted their replies before.</p>
<p>Keep rules short and specific to your community. Substack's example is a walking club whose rules ask members to be friendly and helpful, stay on topic, and brag about their walks.</p>

<h2>7. Chat stats</h2>
<p>Since December 4, 2026, Chat has its own section in the Stats area of your dashboard, covering the past 30 days:</p>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Metric</th><th>What it counts</th></tr></thead><tbody>
<tr><td>Chat visitors</td><td>People who opened chat at least once.</td></tr>
<tr><td>Active participants</td><td>Free and paid subscribers who posted, replied or reacted.</td></tr>
<tr><td>Participation rate</td><td>The percentage of active chat participants who sent a message or a reaction.</td></tr>
<tr><td>Messages / Reactions</td><td>Replies and reactions sent in the chat.</td></tr>
<tr><td>Paid subscriptions</td><td>New paid subscribers who upgraded to access chat, including people who upgraded within 24 hours of accessing it.</td></tr>
<tr><td>Free subscriptions</td><td>New free subscribers who signed up to access chat, including people who signed up within 24 hours of visiting it.</td></tr>
</tbody></table></div>
<p>The subscription numbers only credit chat when someone joins within that 24-hour window, so a reader who lurks for a week and upgrades later won't show up there. Treat a low number in the first month as "not proven yet". Write down your starting numbers the day you change something (a new channel, a paywall, Reply Rules) and compare 30 days later. Chat also feeds the <strong>Substack App</strong> group on Stats → Network, alongside Notes and Leaderboards; our <a href="/guides/substack-stats-guide/">Substack stats guide</a> explains the rest of the dashboard.</p>

<h2>8. What your readers see</h2>
<p>Worth knowing so you can answer questions in the chat itself:</p>
<ul>
<li>Readers open chats from the Chat icon on the web or in the app. A locked chat shows a lock and an option to upgrade.</li>
<li>They can reply with text, an image or a video, react to other readers, and @mention other subscribers (unless that person has mentions turned off).</li>
<li>Search sits in the top-right of each chat; since December 4 it can search within a thread, sort by most recent, and filter by a publisher's name. If a busy chat is still hard to keep up with, {L("vurro")} is a free browser extension and app that opens threads at the first message you haven't seen, and adds bookmarks and filters for unread threads.</li>
<li>In the app they choose push notifications for new threads, replies and reactions, can turn off notifications for one thread, mute a chat (1 hour, 8 hours, 24 hours on iOS, or until unmuted), or leave it by long-pressing the publication.</li>
<li>They can report a thread to you (it lands in Settings → Community) or to Substack.</li>
</ul>

<h2>9. A simple weekly routine</h2>
<p>Our suggestion, not Substack's:</p>
<ol>
<li>Schedule one thread a week tied to your latest post: a question it raised, or something you cut from it.</li>
<li>Use Send as email only for threads you'd want every subscriber to see; leave the rest to app notifications so the chat doesn't feel like extra newsletters.</li>
<li>Reply to the first few people who answer. A quiet chat usually needs the writer to go first; once regulars talk to each other, you can step back. One writer in Substack's announcement calls her role "a quiet gardener".</li>
<li>Collect the questions people ask. They are ready-made topics for posts. To keep them in a searchable file, {L("stackscraper")} saves a chat thread with its replies as JSON, CSV or Markdown.</li>
<li>Check the Chat stats once a month, next to your post stats, before deciding to add a channel or a paywall.</li>
</ol>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<p>Chat itself needs no extra tools. These help with the media you post in it: {L('loom')} for quick screen recordings, {L('descript')} to trim a video under five minutes, and {L('canva')} for images. More in the <a href="/category/audio/">Audio, Podcast &amp; Video</a> and <a href="/category/design/">Design</a> categories.</p>
<h2>Sources</h2><ul>
<li><a href="https://on.substack.com/p/how-writers-and-podcasters-use-substack" target="_blank" rel="noopener">Substack: How writers and podcasters use Substack Chat to build their communities</a> (December 4, 2026: Chat analytics, channels, Reply Rules, search, new layout)</li>
<li><a href="{HC}18791701372180-What-is-the-difference-between-Notes-and-Chat" target="_blank" rel="noopener">Substack Help Center: What is the difference between Notes and Chat?</a> (updated December 5, 2026)</li>
<li><a href="{HC}10410279875092-How-do-I-start-a-subscriber-chat-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I start a subscriber chat on Substack?</a> (updated December 5, 2026)</li>
<li><a href="{HC}26161950679572-How-do-I-paywall-my-Chat-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I paywall my Chat on Substack?</a> (updated November 3, 2026)</li>
<li><a href="{HC}10410519458964-How-can-I-moderate-my-Chat-on-Substack" target="_blank" rel="noopener">Substack Help Center: How can I moderate my Chat on Substack?</a> (updated November 19, 2026)</li>
<li><a href="{HC}10410384996756-How-do-I-turn-off-reader-replies-on-a-chat-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I turn off reader replies on a chat?</a> (updated November 19, 2026)</li>
<li><a href="{HC}49712271829012-What-are-Reply-Rules-on-Substack" target="_blank" rel="noopener">Substack Help Center: What are Reply Rules on Substack?</a> (updated December 8, 2026)</li>
<li><a href="{HC}8479685616532-How-can-I-participate-in-a-Chat" target="_blank" rel="noopener">Substack Help Center: How can I participate in a Chat?</a> (updated November 3, 2026)</li>
<li><a href="{HC}10566355427860-How-can-I-mute-or-leave-a-Chat-on-Substack" target="_blank" rel="noopener">Substack Help Center: How can I mute or leave a Chat?</a> (updated November 24, 2026)</li>
<li><a href="{HC}26162294600212-Can-I-search-in-a-Chat-on-Substack" target="_blank" rel="noopener">Substack Help Center: Can I search in a Chat?</a></li>
<li><a href="{HC}13901211332500-How-do-I-tag-other-subscribers-in-Chat" target="_blank" rel="noopener">Substack Help Center: How do I tag other subscribers in Chat?</a></li>
<li><a href="{HC}23268709555988-How-do-I-report-a-chat-thread-to-publication-authors-and-admins-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I report a chat thread to publication authors and admins?</a></li>
<li><a href="{HC}5320347155860-A-guide-to-Substack-metrics" target="_blank" rel="noopener">Substack Help Center: A guide to Substack metrics</a> (updated December 7, 2026: Network groups)</li>
</ul>
<p class="small">Substack's features change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. More: the <a href="/guides/substack-notes-guide/">Substack Notes guide</a>, the <a href="/guides/substack-stats-guide/">Substack stats guide</a>, the <a href="/guides/substack-paid-subscriptions-guide/">paid subscriptions guide</a> and our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>.</p></div></div>{SIGNUP}"""
    faq = [("What is the difference between Substack Notes and Chat?", "Notes are public short posts that anyone on Substack can see, on your profile and in feeds. Chat is a private space for your subscribers: only people who can join a chat see its messages, and you can limit a chat or a thread to paid subscribers or founding members."),
           ("Does Substack email subscribers when I post in Chat?", "Only once: when you post your publication's first chat thread, Substack emails your subscribers. After that, threads are emailed only if you turn on Send as email for that thread. Readers with Chat notifications on in the Substack app get a push notification for each new thread."),
           ("How many chats can a Substack publication have?", "Up to 16, including the main subscriber chat. Each chat (channel) has its own name, photo, audience and settings for who can join, start threads, reply, and post photos and videos."),
           ("Can I make a Substack chat paid-only?", "Yes, if payments are enabled. Set the chat's Who can join setting to Paid subscribers or Founding members, or paywall a single thread from Thread options: Paywall everything locks the whole thread, Paywall replies lets free subscribers read your first message but not the replies."),
           ("What are Reply Rules on Substack?", "Community standards you write in Settings → Community. Readers see them before commenting on posts, replying to Notes or posting in your chat. With automatic moderation on, Substack hides replies that break them; hidden replies aren't deleted and can be restored from Moderation → Hidden."),
           ("What do Substack Chat stats show?", "For the past 30 days: chat visitors, active participants, participation rate, messages, reactions, and new free and paid subscriptions from people who joined or upgraded to access chat (including within 24 hours of visiting it). They are in the Stats section of your dashboard since December 4, 2026.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack Chat guide: channels, paywalls, Reply Rules and Chat stats (2026)", "datePublished": "2026-12-08", "dateModified": "2026-12-08",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + CHAT_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(CHAT_SLUG, layout(CHAT_SLUG, f"Substack Chat guide: channels, paywalls, Reply Rules, stats (2026) | {BRAND}",
        "How Substack Chat works in 2026, from its help center: Chat vs Notes, starting a chat, up to 16 channels, paywalling a chat or thread, Reply Rules and automatic moderation, and the new 30-day Chat stats.", body, ld, current=CHAT_SLUG), "0.9")

# ---------------- Substack collaborations guide (long-form) ----------------
COLLAB_SLUG = "/guides/substack-collaborations-guide/"
COLLAB_TOOLS = ["talks-co", "cal-com", "descript", "substack-assistant-word-basket", "orbit"]
# Every claim checked 2026-12-14 on the Substack help center articles and the Aug 25, 2026 announcement listed at the bottom of the page.
def collab_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in COLLAB_TOOLS if s in BY)
    HC = "https://support.substack.com/hc/en-us/articles/"
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack collaborations</div>
<h1>Substack collaborations guide: creator match, cross-posts, guest posts and co-hosted live videos (2026)</h1>
<p class="small">Updated 2026-12-31 · Every setting checked against Substack's help center and its August 25, 2026 creator match announcement · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Substack has a built-in way to find a collaborator and five free ways to work together. <strong>Creator match</strong> (in your publisher dashboard since August 25, 2026) suggests publishers with a similar audience size and interests and lets you message them. A <strong>cross-post</strong> emails another writer's free post, with your note on top, to your subscribers. A <strong>guest post</strong> puts another writer's byline on a post you publish and prompts your readers to subscribe to them. A <strong>shared byline</strong> lists a regular collaborator as co-author. A <strong>co-hosted live video</strong> puts up to three people on one stream. And <strong>recommendations</strong> keep pointing your readers to each other long after. Start with one swap with a writer your size, agree who publishes what, and check the post stats afterwards.</p>

<h2>1. The five ways to collaborate, side by side</h2>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Format</th><th>What your readers get</th><th>What it takes</th><th>Good for</th></tr></thead><tbody>
<tr><td>Cross-post</td><td>An email from you with your blurb and the other writer's entire free post</td><td>A few minutes; free posts only</td><td>Sharing a post you'd have linked to anyway; swapping with a writer who cross-posts you back</td></tr>
<tr><td>Guest post</td><td>A post on your publication under the guest's byline, with a prompt to subscribe to the guest</td><td>The guest writes; you publish. They need a Substack account</td><td>Introducing a writer to your list, or being introduced to theirs</td></tr>
<tr><td>Shared byline</td><td>A post with two or more authors listed</td><td>Add the person to your Team with the Byline or Contributor role</td><td>Co-written posts and ongoing series</td></tr>
<tr><td>Co-hosted live video</td><td>A live conversation, then a recording you can send as a post</td><td>Both on Substack with live invites turned on; 30 to 60 minutes</td><td>Interviews, AMAs and conversations between two newsletters</td></tr>
<tr><td>Recommendation or list</td><td>A suggestion to subscribe to the other publication</td><td>A one-time setup</td><td>Long-term discovery between publications that suit the same readers</td></tr>
</tbody></table></div>

<h2>2. Find a partner with creator match</h2>
<p>Since August 25, 2026, every publisher has <strong>creator match</strong> in the publisher dashboard. Substack says it identifies writers and creators with similar audience sizes and interests, ranks them by how promising a collaboration could be for both of you, and lets you message them directly from the creator match dashboard to start a collaboration. Its examples of writers who grew this way collaborated through cross-posts, recommendations, podcast episodes and sharing each other's work in a Note.</p>
<p>Before you message someone, read a few of their recent posts and look at who they recommend. A first message that names one specific post and proposes one specific thing (say, "a cross-post swap in January" or "a 30-minute live conversation on X") gets a clearer answer than a general "let's collaborate". A writer of a similar size is a natural first ask, since the trade feels even to both of you, and that's who creator match suggests.</p>
<p>Outside Substack, podcast directories such as {L('talks-co')} match hosts and guests; its free plan allows one connection request every 30 days, so it is slow unless you pay.</p>

<h2>3. Cross-post another writer's post</h2>
<ol>
<li>Signed in, open the <strong>free</strong> post (or podcast episode) you want to share, click the three dots and choose <strong>Cross post</strong>. Paid posts can't be cross-posted.</li>
<li>Write a blurb telling your subscribers why you're sharing it, then click <strong>Continue</strong>.</li>
<li>Choose who gets it: founding members, paid subscribers or everyone. You can also schedule it.</li>
<li>Tick <strong>Publish cross-post to web</strong> if you want it to appear on your site as a normal post; otherwise it only goes by email. If you're cross-posting from a publication, you need to be an Admin.</li>
</ol>
<p>Your subscribers get an email from your Substack with your blurb and the entire post. On your Posts page, cross-posts carry a cross-post icon and show total views, recipients and open rate, with the usual Reach, Engagement and Growth tabs. To remove one, open it from your Posts page, click the three dots and choose <strong>Unpublish</strong> (for a scheduled one, <strong>Cancel cross-post</strong>).</p>
<p><strong>The other side:</strong> anyone can cross-post your free posts unless you switch off <strong>Allow cross-posting</strong> under Settings → Privacy. Turn on <strong>Cross-posts of your posts</strong> in the Notifications section of Settings to hear when it happens; it's a good moment to thank the writer, and often the start of a swap.</p>
<p>The blurb does most of the work. Two or three sentences on what the post gave you and who on your list will like it beats "This is great, read it."</p>

<h2>4. Publish a guest post</h2>
<p>First turn on bylines: in the Website editor, under <strong>Byline</strong>, switch on <strong>Author names</strong> and click Save and Publish. Without that you won't see the byline section in the post editor.</p>
<ol>
<li>From your Dashboard, click <strong>Create</strong> and choose any type of post.</li>
<li>In the byline area under the title, click the <strong>+</strong> icon or <strong>Add byline</strong>.</li>
<li>Search for the guest's name or enter their email, then click <strong>Invite</strong>, then <strong>Add guest and send email</strong>. If you used an email, add their name.</li>
<li>The guest gets an email invitation to accept or decline. They need a Substack account (they can make one from the invitation; they don't need the app). Until they accept, their name shows as <em>(Pending)</em> in the byline.</li>
</ol>
<p>When the guest accepts, they can set up a profile and start their own publication if they don't have one, and they get an email when the post goes live. Substack's guest post tool also prompts your readers to subscribe to the guest's Substack, which is what makes it a fair trade. A guest can see the draft but can't edit or publish it, because you're posting on their behalf; paste in their text yourself, or add them to your team as a Contributor if they need to edit directly.</p>
<p>Agree the basics before anyone writes: topic, length, deadline, who picks the title and image, and whether you'll swap (they host you next month). Send the guest the link when it goes out so they can share it in a Note to their own readers.</p>

<h2>5. Share a byline with a regular collaborator</h2>
<p>For someone you'll write with often, add them to your team: <strong>Settings → Team → Invite</strong>, enter their email and send the invite. Each person gets a role:</p>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Role</th><th>What they can do</th></tr></thead><tbody>
<tr><td>Byline</td><td>Listed as an author on posts; can't open your Posts or Settings. New collaborators invited from Team start as Private and Byline.</td></tr>
<tr><td>Contributor</td><td>Can view, edit and publish drafts in your Posts column. Can't open a post's Growth tab, the recipients table, the subscriptions or revenue a post drove, Settings or Stats.</td></tr>
<tr><td>Admin</td><td>Full access to the publication and Settings, including Chat.</td></tr>
</tbody></table></div>
<p>Bylines (and byline images) have to be on in the Website editor, and the collaborator needs a Substack profile. Set someone to <strong>Public</strong> if you want them on your publication's People and About pages. On a draft, add a title and a <strong>+</strong> appears in the byline for picking them. If an invite fails with "Cannot invite user to publication", that person may once have subscribed and then unsubscribed; if the email doesn't arrive, they can accept from the Publications section of their account Settings.</p>
<p>With several authors, <strong>Stats → Posts → Display</strong>, then Author in the Aggregation column, shows which author drives the most engagement across all posts.</p>

<h2>6. Go live together</h2>
<p>Live video on Substack supports up to three streamers: you and up to two co-hosts. Going live notifies your subscribers straight away.</p>
<ul>
<li><strong>Invite:</strong> in the app, tap the orange + on Home, choose Live, add a title and pick who can watch (everyone, all subscribers, or paid subscribers only), then tap Next to invite a co-host. On a computer, enter the creator's Substack handle. You can also add a co-host after you've gone live (the person icon with a +), and on desktop invite a viewer from the live chat with <strong>Invite to stream</strong>.</li>
<li><strong>Your guest's settings:</strong> co-hosts need a Substack account and must allow live invites from "Everyone" or "People I follow or subscribe to" (in the app under Settings → Notifications → Preferences → Live; on the web in Account Settings → Notifications). If you can't find someone by full name or handle, ask them to check this.</li>
<li><strong>Reaching both audiences:</strong> when a guest accepts in the app, there's a toggle to email their own subscribers about the live video. Ask them to switch it on.</li>
<li><strong>Schedule it:</strong> you can schedule from the app or the web, share the link in advance, and start it in the window that opens 15 minutes before the scheduled time. There's no limit on how many you schedule.</li>
<li><strong>Afterwards:</strong> Substack saves the recording as a draft post, so you can send it to people who missed it, add a paywall or trim it with the clipping tool. Stats appear once you publish the recording as a post.</li>
</ul>
<p>Both of you should join the preview room a few minutes early to test sound and video, and keep your face within the "visible area on mobile" frame, since many viewers watch in the app.</p>

<h2>7. Recommendations, lists and shout-outs</h2>
<p>Recommending each other is the slowest-burning collaboration and often the one that brings the most subscribers over time. Setup, writing a reason, lists and how to see who sends you readers are covered in our <a href="/guides/substack-recommendations-guide/">Substack recommendations &amp; lists guide</a>. For a one-off shout-out inside a post, paste the other writer's Substack URL into the editor: it becomes a card, and choosing the vertical layout adds a subscribe button.</p>

<p>When you find a writer you'd like to work with, {L("orbit")} and {L("substack-assistant-word-basket")} let you keep notes on that person. Substack Assistant Word Basket is free and adds private memos and tags to Substack profiles; Orbit is a paid tool that also shows who is waiting on a reply.</p>

<h2>8. A simple first collaboration</h2>
<p>Our suggestion, not Substack's:</p>
<ol>
<li>Pick three writers from creator match or your own reading whose readers would enjoy your work, and whose work you'd happily send to yours.</li>
<li>Message one with a single concrete proposal and a date. Offer to go first.</li>
<li>Do it: cross-post their post with a real blurb, or host their guest post, or schedule a 30-minute live conversation.</li>
<li>Both of you post a Note when it goes out, in your own words.</li>
<li>A week later, look at the post's Growth tab (or the Sources and Recommendations pages) to see whether new subscribers came from it, and tell your partner what you saw. If it worked, agree the next one.</li>
</ol>

<h2>Tools mentioned in this guide</h2><ul>{tl}</ul>
<p>Collaborating on Substack needs no paid tools. {L('cal-com')} gives a guest one link to book the recording or planning call (free for one user), and {L('descript')} helps tidy a recorded conversation before you publish it. More in the <a href="/category/growth/">Growth &amp; Notes</a> and <a href="/category/audio/">Audio, Podcast &amp; Video</a> categories.</p>
<h2>Sources</h2><ul>
<li><a href="https://on.substack.com/p/new-on-substack-creator-match-audience" target="_blank" rel="noopener">Substack: New on Substack: Creator match, audience-specific content blocks, global reply rules, and more</a> (August 25, 2026)</li>
<li><a href="{HC}10522003894932-How-can-I-share-another-publication-s-post-with-my-subscribers" target="_blank" rel="noopener">Substack Help Center: How can I share another publication's post with my subscribers?</a> (updated December 8, 2026)</li>
<li><a href="{HC}4406178016148-How-can-I-add-a-guest-author-to-a-post" target="_blank" rel="noopener">Substack Help Center: How can I add a guest author to a post?</a> (updated December 12, 2026)</li>
<li><a href="{HC}360048367532-Can-I-add-multiple-contributors-to-a-byline" target="_blank" rel="noopener">Substack Help Center: Can I add multiple contributors to a byline?</a> (updated November 22, 2026)</li>
<li><a href="{HC}360039016832-Can-my-Substack-publication-have-multiple-authors-or-contributors" target="_blank" rel="noopener">Substack Help Center: Can my Substack publication have multiple authors or contributors?</a> (updated December 12, 2026)</li>
<li><a href="{HC}30316077882516-Getting-started-with-Live-Video-on-Substack" target="_blank" rel="noopener">Substack Help Center: Getting started with Live Video on Substack</a> (updated December 14, 2026)</li>
<li><a href="{HC}43904564079892-How-do-I-go-live-on-Substack-using-my-computer" target="_blank" rel="noopener">Substack Help Center: How do I go live on Substack using my computer?</a> (updated December 11, 2026)</li>
<li><a href="{HC}38062078015252-How-do-I-join-a-live-video-that-I-am-invited-to-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I join a live video that I am invited to?</a> (updated November 26, 2026)</li>
<li><a href="{HC}35804054326164-How-do-I-schedule-a-live-video-on-Substack" target="_blank" rel="noopener">Substack Help Center: How do I schedule a live video on Substack?</a> (updated December 10, 2026)</li>
<li><a href="{HC}4406444950804-How-do-I-share-posts-or-publications-from-other-creators-on-my-Substack" target="_blank" rel="noopener">Substack Help Center: How do I share posts or publications from other creators on my Substack?</a> (updated December 1, 2026)</li>
</ul>
<p class="small">Substack's features change; if something here no longer matches what you see, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. More: the <a href="/guides/substack-recommendations-guide/">recommendations &amp; lists guide</a>, the <a href="/guides/substack-notes-guide/">Substack Notes guide</a>, the <a href="/guides/substack-chat-guide/">Substack Chat guide</a> and our <a href="/guides/{GUIDE_SLUG}/">2026 growth guide</a>.</p></div></div>{SIGNUP}"""
    faq = [("How do I find other Substack writers to collaborate with?", "Use creator match in your publisher dashboard (available to all publishers since August 25, 2026). It suggests writers and creators with similar audience sizes and interests, ranked by how promising a collaboration could be for both of you, and you can message them from the creator match dashboard."),
           ("What is a cross-post on Substack?", "A way to send another publication's free post to your subscribers. Click the three dots on the post, choose Cross post, write a blurb, pick the audience (everyone, paid or founding members) and optionally publish it to your site. Subscribers get an email with your blurb and the entire post. Paid posts can't be cross-posted."),
           ("Can I stop other publications from cross-posting my posts?", "Yes. In Settings → Privacy, switch off Allow cross-posting. You can also turn on the Cross-posts of your posts notification to be told when someone shares your post."),
           ("How do I add a guest author to a Substack post?", "Turn on Author names under Byline in the Website editor, then in the post editor click + or Add byline, search for the guest or enter their email, and click Invite, then Add guest and send email. The guest needs a Substack account and must accept the invitation. They can see the draft but not edit or publish it; Substack prompts your readers to subscribe to the guest."),
           ("What's the difference between the Byline and Contributor roles?", "Byline lists someone as an author without access to your Posts or Settings. Contributor can view, edit and publish drafts but can't open Settings, Stats, a post's Growth tab or its recipients. Admin has full access. Roles are set in Settings → Team."),
           ("How many people can be on a Substack live video?", "Up to three streamers: the host plus up to two co-hosts. Co-hosts need a Substack account and must allow live invites from Everyone or People I follow or subscribe to. The recording is saved as a draft post afterwards.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack collaborations guide: creator match, cross-posts, guest posts and co-hosted live videos (2026)", "datePublished": "2026-12-14", "dateModified": "2026-12-14",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + COLLAB_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(COLLAB_SLUG, layout(COLLAB_SLUG, f"Substack collaborations guide: creator match, cross-posts, guest posts (2026) | {BRAND}",
        "How to collaborate on Substack in 2026, from its help center: find partners with creator match, cross-post free posts, publish guest posts, share bylines (Byline vs Contributor roles) and co-host live videos with up to two guests.", body, ld, current=COLLAB_SLUG), "0.9")

# ---------------- Substack backup & export guide (long-form) ----------------
BACKUP_SLUG = "/guides/substack-backup-export-guide/"
BACKUP_TOOLS = ["staple", "substack-exporter", "substack-pdf-downloader", "substack-press", "substack-archive-search", "stackscraper", "substack-video-downloader", "obsidian", "notion"]
# Every Substack setting checked 2026-12-20 on support.substack.com help center articles listed at the bottom of the page.
def backup_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in BACKUP_TOOLS if s in BY)
    HC = "https://support.substack.com/hc/en-us/articles/"
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack backup &amp; export</div>
<h1>Substack backup &amp; export guide: own your posts, subscribers, Notes and archive (2026)</h1>
<p class="small">Updated 2026-12-31 · Every Substack setting checked against Substack's help center · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Substack lets you download your publication's data at any time through <strong>Settings → Exports</strong> (a zip file of your posts, subscriber list and related stats) and <strong>Subscribers → All subscribers → three dots → Export</strong> (a <code>.csv</code> of your email list). That built-in export is enough for disaster recovery, but it gives you raw HTML post files, does not include subscriber full names, and does not turn your writing into clean Markdown for Obsidian or Notion, a bound PDF book, or a Kindle/Kobo EPUB. Pair Substack's built-in export with one of the local browser extensions below depending on what you actually want to do with your archive.</p>

<h2>1. What Substack's built-in export gives you (and what it leaves out)</h2>
<p>Substack has two native export paths documented in its help center:</p>
<ul>
<li><strong>Full publication export (Settings → Exports → Create new export):</strong> generates a downloadable <code>.zip</code> file containing your posts, subscriber list and related statistics. Substack emails you when the report is ready to download from the same Exports page.</li>
<li><strong>Subscriber list CSV (Subscribers → All subscribers → three dots → Export):</strong> downloads a <code>.csv</code> of your subscribers with either <strong>All columns</strong> (including activity fields such as last email open and individual post views) or <strong>Visible columns only</strong> (default columns like subscription date and plan type plus any active filters). You can also check individual subscriber boxes first to export a subset.</li>
</ul>
<p><strong>Three real limits to know ahead of time:</strong></p>
<ul>
<li><strong>No full subscriber names in the CSV:</strong> Substack's help center states plainly that it is not currently possible to export a file with the full names of subscribers.</li>
<li><strong>Raw HTML for posts:</strong> the native archive gives you raw HTML files, which are fine for migrating to another platform but clunky if you want to proofread on paper, hand a reader a clean PDF, drop essays into Obsidian or Notion, or feed past work into NotebookLM.</li>
<li><strong>Notes, comments and print layouts:</strong> native exports do not bind selected posts into a formatted PDF or EPUB book, and do not give you a clean one-click Markdown/CSV backup of Substack Notes, comment trees or subscriber chat threads.</li>
</ul>

<h2>2. Best tools for exporting, backing up and searching your Substack</h2>
<div class="table-wrap"><table class="cmp"><thead><tr><th>Tool</th><th>Best job</th><th>Formats</th><th>Price (verified)</th><th>Privacy / how it runs</th></tr></thead><tbody>
<tr><td><strong>Substack's built-in Exports</strong></td><td>Official subscriber CSV &amp; full HTML zip</td><td>HTML zip, subscriber CSV</td><td>Free (built into Substack)</td><td>Generated on Substack's servers</td></tr>
<tr><td>{L("substack-exporter")}</td><td>Obsidian/Notion Markdown, EPUB books, comments &amp; chat CSVs</td><td>Markdown (YAML frontmatter), HTML, EPUB, PDF, CSV</td><td>Free up to 100 records/task; Pro $19.99 one-time</td><td>Runs 100% locally in Chrome, Edge or Firefox (incl. Edge Android)</td></tr>
<tr><td>{L("substack-pdf-downloader")}</td><td>Daily single-post PDF/Markdown &amp; Notes with media/replies</td><td>PDF, Markdown, JSON, Plain Text</td><td>Free 10 downloads/day; Pro adds batch archive &amp; cloud sync</td><td>Chrome extension (Pro price not public before install)</td></tr>
<tr><td>{L("substack-press")}</td><td>Binding selected essays into one print-ready PDF</td><td>PDF (A5 book, A4 magazine, A4 classic with cover &amp; TOC)</td><td>100% free, no daily cap</td><td>Chrome extension; strips subscribe boxes &amp; buttons</td></tr>
<tr><td>{L("stackscraper")}</td><td>Saving subscriber chat threads with nested replies</td><td>JSON, CSV, Markdown</td><td>Free 10 exports/month; Pro $5.99/mo or $39/yr</td><td>Chrome extension; runs locally in your browser</td></tr>
<tr><td>{L("substack-video-downloader")}</td><td>Saving your own video posts and podcast episodes as files</td><td>MP4 (video), MP3 (audio)</td><td>Listed as Free; 1080p marked Pro, Pro price not published</td><td>Chrome extension; runs in your browser</td></tr>
<tr><td>{L("substack-archive-search")}</td><td>Fast full-text search across your own or another archive</td><td>In-browser search index</td><td>Free 5 daily scans; Deep Pro $1.99/wk, $3.99/mo or $34.99/yr</td><td>Chrome extension</td></tr>
</tbody></table></div>

<h2>3. Which export format fits your workflow?</h2>
<ul>
<li><strong>Moving essays into Obsidian, Notion or a local writing vault:</strong> use {L("substack-exporter")} (Markdown with YAML frontmatter for title, subtitle, date, URL and word count; free up to 100 records per task, $19.99 one-time Pro for unlimited records and bundled offline images) or {L("substack-pdf-downloader")} (free up to 10 downloads/day).</li>
<li><strong>Turning a year of posts into a readable book or lead magnet:</strong> use {L("substack-press")} for a free, print-ready bound PDF with a cover and table of contents, or {L("substack-exporter")} Pro ($19.99 one-time) if you want a chronological EPUB for Kindle or Kobo with embedded images. See our head-to-head <a href="/compare/substack-pdf-downloader-vs-substack-press/">Substack PDF Downloader vs Substack Press comparison</a>, or <a href="/compare/substack-exporter-vs-substack-pdf-downloader/">Substack Exporter vs Substack PDF Downloader</a> if you're choosing between a full Markdown archive and quick PDF downloads.</li>
<li><strong>Backing up Substack Notes, comment trees and chat threads:</strong> {L("substack-pdf-downloader")} exports Substack Notes with media and replies; {L("substack-exporter")} exports Notes by handle plus comment threads, subscriber chat threads, Reads and subscriptions to CSV; {L("stackscraper")} saves a chat thread with its replies and nested sub-replies as JSON, CSV or Markdown (free for 10 exports a month).</li>
<li><strong>Keeping copies of your video posts and podcast episodes:</strong> {L("substack-video-downloader")} saves the video or audio on a Substack post as MP4 or MP3 and can sync downloads to Google Drive or Dropbox. Text exports don't include these media files.</li>
<li><strong>Finding a quote or topic in your own past issues:</strong> {L("substack-archive-search")} scans a publication's archive from Chrome when Substack's own search bar misses older paragraphs.</li>
</ul>

<h2>Read other writers' essays offline</h2>
<p>If you want to save recent essays from several publications for your own reading, {L("staple")} is a free Chrome extension that combines them into one PDF, EPUB or HTML file. It skips Notes, podcasts and threads, so use Substack's built-in export or one of the tools above to back up your own publication.</p>

<h2>4. A 10-minute monthly backup routine</h2>
<ol>
<li><strong>First of the month — official export:</strong> open <strong>Subscribers → All subscribers → three dots → Export</strong> (All columns) and save the <code>.csv</code> into a dated folder (for example <code>substack-backups/2026-12/</code>). Then click <strong>Settings → Exports → Create new export</strong> and save the <code>.zip</code> when the email arrives.</li>
<li><strong>Export your new posts in readable format:</strong> grab the month's new posts as Markdown (for {L("obsidian")} or {L("notion")}) or PDF (for proofreading and lead magnets).</li>
<li><strong>Keep two copies:</strong> one folder on your computer and one synced copy in cloud storage or an external drive. Never rely on a single browser extension as your only backup of subscriber emails — always keep the official Substack CSV.</li>
</ol>

<h2>Tools mentioned in this guide</h2>
<ul>{tl}</ul>

<h2>Sources</h2>
<ul>
<li>Substack Help Center: <a href="{HC}360037466012-How-do-I-export-my-posts" rel="noopener noreferrer" target="_blank">How do I export my posts?</a></li>
<li>Substack Help Center: <a href="{HC}6314498343700-How-do-I-export-my-email-list-on-Substack" rel="noopener noreferrer" target="_blank">How do I export my email list on Substack?</a></li>
</ul>
{SIGNUP}</div></div>"""
    faq = [("How do I export my Substack posts and data?", "Go to your publication's Settings page, click Exports in the left navigation bar, and select Create new export. Substack generates a downloadable zip file of your posts, subscriber list and related statistics and notifies you by email when it is ready."),
           ("Can I export my Substack subscribers' full names?", "No. Substack's help center states that it is not currently possible to export a file with the full names of subscribers. You can export email addresses and activity columns (All columns or Visible columns only) as a CSV from Subscribers → All subscribers → three dots → Export."),
           ("How do I export Substack posts to Markdown for Obsidian or Notion?", "Substack's native export downloads raw HTML files. To get clean Markdown with YAML frontmatter, use a local browser extension such as Substack Exporter (free up to 100 records per task; $19.99 one-time Pro) or Substack PDF Downloader (free up to 10 downloads/day)."),
           ("How do I turn my Substack posts into a PDF book or Kindle EPUB?", "Substack Press (100% free Chrome extension) strips out subscribe boxes and binds selected posts into a single PDF with a cover and table of contents in A5 book, A4 magazine or A4 classic layouts. Substack Exporter Pro ($19.99 one-time) compiles an entire publication chronologically into a Kindle/Kobo-ready EPUB with bundled images.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack backup & export guide: own your posts, subscribers, Notes and archive (2026)", "datePublished": "2026-12-20", "dateModified": "2026-12-20",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + BACKUP_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(BACKUP_SLUG, layout(BACKUP_SLUG, f"Substack backup & export guide: posts, subscribers, Markdown & EPUB (2026) | {BRAND}",
        "How to back up and export your Substack in 2026: official Settings → Exports zip and subscriber CSV (plus its limits), exporting to Obsidian/Notion Markdown, bound PDFs and Kindle EPUBs, and a 10-minute monthly backup routine.", body, ld, current=BACKUP_SLUG), "0.9")

# ---------------- Extras ----------------
WELCOME_SLUG = "/guides/substack-welcome-guide/"
WELCOME_TOOLS = ["canva", "squoosh", "hemingway-editor", "cal-com", "tally", "stacksignal", "supascribe", "substack-signup-kit"]

AUDIO_SLUG = "/guides/substack-podcast-audio-guide/"
AUDIO_TOOLS = ["riverside", "descript", "audacity", "auphonic", "adobe-podcast", "opusclip", "otter-ai", "elevenlabs", "wispr-flow", "superwhisper", "vocascript", "castmagic"]

def audio_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in AUDIO_TOOLS if s in BY)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack podcast, audio &amp; voice-to-text</div>
<h1>Substack podcast, audio &amp; voice-to-text guide (2026)</h1>
<p class="small">Updated 2026-12-26 · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Substack already hosts podcasts, private RSS feeds for paid subscribers, and native voiceovers on written posts at no extra cost. You do not need a separate podcast host. Where third-party tools earn their keep is before you upload: recording remote interviews cleanly, removing background noise and filler words, cutting short clips for Notes and social, or dictating first drafts by voice when typing slows you down.</p>

<h2>1. What Substack's built-in audio already covers</h2>
<p>Before paying for another subscription, use what Substack includes out of the box:</p>
<ul>
<li><strong>Free podcast hosting and RSS distribution:</strong> Publish audio episodes straight from your Substack dashboard and distribute the RSS feed to Apple Podcasts, Spotify, and other podcast apps.</li>
<li><strong>Paid-only episodes and private feeds:</strong> Lock full episodes or bonus audio behind your paid tier; paying subscribers get a private RSS link for their podcast app.</li>
<li><strong>Post voiceovers:</strong> Record a human voiceover directly on a written post so subscribers can listen in the Substack app like an audiobook.</li>
</ul>
<p>If you only record a 5-minute solo voiceover once a week in a quiet room, Substack's built-in recorder plus a decent USB microphone is enough.</p>

<h2>2. Recording &amp; cleaning up podcast episodes</h2>
<ul>
<li><strong>Remote interviews:</strong> {L("riverside")} records each guest locally on their own machine so choppy Wi-Fi does not ruin the audio track.</li>
<li><strong>Editing audio like a document:</strong> {L("descript")} transcribes your recording and lets you cut mistakes, filler words, and awkward pauses by deleting text.</li>
<li><strong>Free solo recording &amp; editing:</strong> {L("audacity")} is free, open-source desktop software that handles solo episodes and voiceovers with zero subscription cost.</li>
<li><strong>One-click leveling and noise cleanup:</strong> {L("auphonic")} automatically levels loudness, trims hum, and exports podcast-ready MP3/AAC files (with 2 free hours a month); {L("adobe-podcast")} cleans up echoey room recordings quickly in the browser.</li>
</ul>
<p>Compare the main audio choices head to head: <a href="/compare/riverside-vs-descript-substack-podcast/">Riverside vs Descript</a>, <a href="/compare/auphonic-vs-adobe-podcast-substack/">Auphonic vs Adobe Podcast</a> and <a href="/compare/vocascript-vs-otter-ai-substack-transcription/">VocaScript vs Otter.ai</a>.</p>

<h2>3. Clips, transcripts &amp; AI narration</h2>
<ul>
<li><strong>Turning episodes into short clips:</strong> {L("opusclip")} pulls short vertical clips from longer video podcasts so you can share highlights on Notes, YouTube Shorts, or LinkedIn without manual scrubbing.</li>
<li><strong>Interview transcripts for written posts:</strong> {L("otter-ai")} transcribes calls and interviews so you can turn a 30-minute conversation into a structured newsletter issue. See <a href="/compare/otter-vs-descript-substack-transcription/">Otter.ai vs Descript</a>.</li>
<li><strong>AI narration for written archives:</strong> {L("elevenlabs")} generates natural-sounding audio versions of written posts if you do not have time to record voiceovers yourself—though most loyal Substack readers still prefer your real voice when you have the time.</li>
</ul>

<h2>4. Drafting Substack posts and Notes by voice</h2>
<p>Voice-to-text has quietly become one of the highest-leverage writing habits for solo newsletter writers who talk faster than they type:</p>
<ul>
<li><strong>Cloud-first dictation with automatic cleanup:</strong> {L("wispr-flow")} works in any app (including the Substack editor and Notes), strips out filler words and self-corrections as you speak, and includes a free weekly allowance before Pro ($12/mo billed annually).</li>
<li><strong>Offline-capable dictation with a lifetime option:</strong> {L("superwhisper")} offers unlimited free local Whisper transcription, custom AI formatting modes, audio/video file transcription, and a $249.99 one-time Pro lifetime license (or $8.49/mo / $84.99/yr).</li>
</ul>
<p><strong>Practical rule:</strong> Use dictation to get the raw argument and examples onto the page in 10 minutes, then do a real human editing pass so the finished post reads like your written voice rather than a transcript.</p>

<h2>5. Lean setups by budget</h2>
<ul>
<li><strong>$0 starter stack:</strong> Substack native podcast/voiceover hosting + {L("audacity")} for recording + {L("auphonic")} (2 free hours/mo) for leveling + {L("superwhisper")} (free local tier) or {L("wispr-flow")} (free weekly tier) for voice drafting.</li>
<li><strong>Paid interview &amp; repurposing stack:</strong> {L("riverside")} for remote guests + {L("descript")} for text-based editing + {L("opusclip")} for short social/Notes clips.</li>
</ul>

<h2>Tools in this guide</h2>
<ul>{tl}</ul>

<p>Next: <a href="/guides/substack-notes-guide/">Substack Notes guide</a> · <a href="/guides/substack-backup-export-guide/">Substack backup &amp; export guide</a> · <a href="/category/audio/">All audio &amp; video tools</a> · <a href="/category/ai/">All AI writing &amp; dictation tools</a></p>
{SIGNUP}</div></div>"""
    faq = [
        ("Do I need a separate podcast host for a Substack podcast?", "No. Substack includes free podcast hosting, public RSS feeds for Apple Podcasts and Spotify, and private RSS feeds for paid-only episodes directly inside your publication dashboard."),
        ("What is the best free tool for cleaning up Substack audio?", "Audacity is free for recording and manual editing, while Auphonic gives you 2 free hours a month of automatic loudness leveling and noise reduction, and Adobe Podcast offers fast browser-based speech enhancement."),
        ("Should I use Wispr Flow or Superwhisper to dictate Substack drafts?", "Choose Wispr Flow if you want quick cloud-based filler cleanup and a built-in meeting Notetaker across devices ($12/mo annual). Choose Superwhisper if you want unlimited free local Whisper transcription, custom AI formatting prompts, audio file transcription, or a $249.99 one-time lifetime license instead of a recurring subscription."),
        ("Can I turn podcast interviews into written Substack posts?", "Yes. Record remote interviews in Riverside or locally, transcribe them with Descript or Otter.ai, and edit the transcript into a Q&A or essay—then embed the audio episode at the top of the same post.")
    ]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack podcast, audio & voice-to-text guide (2026)",
           "dateModified": data["generated"], "datePublished": "2026-12-26",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + AUDIO_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(AUDIO_SLUG, layout(AUDIO_SLUG, f"Substack podcast, audio & voice-to-text guide (2026) | {BRAND}",
        "How to run a Substack podcast, record clean voiceovers, repurpose audio clips, and dictate Substack drafts by voice in 2026 — with verified free and paid tools.",
        body, ld, current=AUDIO_SLUG), "0.8")

def welcome_guide():
    tl = "".join(f'<li>{L(s)}: {e(BY[s]["best_for"])}. <em>{e(BY[s]["pricing"])}</em></li>' for s in WELCOME_TOOLS if s in BY)
    faq = [('Where do I edit my Substack welcome email?',
  'Open your publication settings and go to the Emails section. Click Edit next to the welcome email for free, paid, '
  'founding or imported subscribers, then click Save.'),
 ("Why isn't my Substack welcome email sending?",
  "If your publication is in profile mode, welcome emails only begin sending once you've published at least two posts. "
  'Substack says switching your publication theme from Profile to Custom in Settings lets welcome emails send to new '
  "subscribers regardless of how many posts you've published."),
 ('How do I remove the survey from my Substack welcome email?',
  'Delete the survey button in your welcome email templates for free and paid subscribers. To turn off a survey '
  'entirely, you have to delete it, which also removes its questions and responses.'),
 ('How can I see my Substack welcome page?',
  "Add /welcome to the end of your publication's address, for example https://yourname.substack.com/welcome. Edit it "
  'in Website editor under the Welcome tab.'),
 ('Can I send Substack emails from my personal email address?',
  'No. You can change the sender name, but all Substack emails are sent from an address in the form '
  'subdomain@substack.com.')]
    faq_html = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq)
    body = f"""<div class="wrap page"><div class="prose"><div class="crumbs"><a href="/">Directory</a> / Guides / Substack welcome emails</div>
<h1>Substack welcome email and welcome page guide (2027)</h1>
<p class="small">Updated 2027-01-02 · Independent, not affiliated with Substack Inc.</p>
<p><strong>The short version:</strong> Substack has built-in welcome emails for free, paid, founding and imported subscribers. Edit them under Settings → Emails. Tell new readers what you'll send and how often, link one or two posts to start with, and check whether the default new reader survey is included. You don't need a paid tool to set this up.</p>

<h2>1. Start with the welcome page</h2>
<p>According to <a href="https://support.substack.com/hc/en-us/articles/7999279240212-What-is-a-Welcome-page-on-Substack">Substack's help center</a>, people visiting your publication for the first time are shown a welcome page that introduces your publication and asks them to subscribe. Add <code>/welcome</code> to the end of your Substack address to see it. If your homepage is still set to your profile, go to Settings → Website and click Create your website first.</p>
<p>To edit this page, open Website editor in your dashboard and select the Welcome tab. You can upload a cover image (at least 600 x 600 pixels; GIFs also work), show or hide the publication name and description, choose a background color, and write up to 25 characters for the link that lets visitors continue without subscribing. Click Save and then Publish.</p>
<ul>
<li><strong>Description:</strong> Change the short description under Basics in your publication settings. Use it to say who the newsletter is for and what they'll receive. For example: a weekly letter for home cooks who want to waste less food.</li>
<li><strong>Endorsements:</strong> You can display up to three endorsements from other Substack creators who recommend you. Manage them in the Recommendations section of your settings. These blurbs don't appear on mobile. See our <a href="/guides/substack-recommendations-guide/">recommendations and lists guide</a>.</li>
<li><strong>Subscriber count:</strong> Once a publication has more than 1,000 subscribers, the welcome page shows an approximate count. You can hide it under Privacy in Settings by turning off Show approximate subscriber count. The launch date is the day you created the publication and can't be reset.</li>
<li><strong>Author name:</strong> This comes from your profile. Substack hides it automatically if your profile name matches the publication name or if the publication has more than one public admin.</li>
</ul>
<p>You can make the cover image in {L('canva')} and reduce its file size with {L('squoosh')}. Our <a href="/guides/substack-images-guide/">Substack images guide</a> covers the other image sizes on your site.</p>

<h2>2. Where to find Substack's welcome emails</h2>
<p>Open your publication settings and go to the Emails section. Substack may show up to four welcome email templates there. Click Edit beside the one you want to change, write your content, and click Save. These are described in <a href="https://support.substack.com/hc/en-us/articles/24034796625428-How-do-I-set-up-welcome-emails-on-Substack">Substack's welcome email instructions</a>.</p>
<ul>
<li><strong>Free subscribers:</strong> Sent to readers who subscribe, including people who choose the free plan after you've enabled payments.</li>
<li><strong>Paid subscribers:</strong> Sent when a reader joins a paid plan.</li>
<li><strong>Founding subscribers:</strong> Sent to readers who subscribe as founding members.</li>
<li><strong>Imported subscribers:</strong> Sent to people whose email addresses you imported from another mailing list.</li>
</ul>
<p>Check each template separately. A reader who just paid should hear what their membership includes, while someone joining for free mostly needs to know what kind of writing you've promised and where to begin.</p>
<p>Under the same Emails section, you can edit Email Sender Name. Your own name, or your name followed by the publication name, helps readers recognize the email later. You can't change the sending address itself: Substack sends from an address in the form subdomain@substack.com, according to its <a href="https://support.substack.com/hc/en-us/articles/360037829711-How-do-I-change-my-email-sender-name">sender name documentation</a>.</p>

<h2>3. What to write in a free subscriber welcome email</h2>
<p>Keep it short enough to read on a phone without much scrolling. The following order works for most publications:</p>
<ol>
<li><strong>Thank the reader and introduce yourself.</strong> One or two sentences about who you are and why you write the newsletter is enough.</li>
<li><strong>Say what they'll receive.</strong> Name the topics and how often you publish. Only promise a schedule you can keep.</li>
<li><strong>Give one or two posts to read first.</strong> Choose evergreen posts that represent your current writing, and prefer free posts so a new reader doesn't immediately hit a paywall. Add a few words explaining each link.</li>
<li><strong>Mention paid benefits, if you have them.</strong> Substack suggests putting an upgrade button near the top of the email and explaining the difference between free and paid subscriptions.</li>
<li><strong>Ask one simple question.</strong> For example, ask why the reader signed up or which topic they'd like more of. Substack also suggests inviting readers to reply or take a survey.</li>
</ol>
<h3>Example welcome email</h3>
<blockquote>
<p>Thanks for subscribing to [publication]. I'm [name], and I write about [topic] for [type of reader].</p>
<p>You'll get a new post from me every [day or frequency]. If you're looking for somewhere to start, read [post link], where I explain [what the reader will get from it].</p>
<p>[Optional: Paid subscribers also receive (specific benefit). You can see the options here: upgrade button.]</p>
<p>What made you subscribe? I'd like to know what you hope to find here.</p>
<p>[Your name]</p>
</blockquote>
<p>Read the draft once for promises that don't match your welcome page. If the welcome page says you publish every Friday and your email says twice a week, fix one of them. {L('hemingway-editor')} can help shorten a draft that has grown too long.</p>

<h2>4. Welcome emails for paid and founding subscribers</h2>
<p>Use the paid welcome email to confirm what the subscriber now gets and show them how to find it. Link two or three paid posts that explain the value of the membership, and tell them how to reach you if something goes wrong with their subscription. If a benefit happens outside Substack, such as a private call or a downloadable file, include the link and say when it will be available.</p>
<p>For founding members, thank them for the extra support and list anything that's exclusive to that tier. If you promised founding members a personal conversation, arrange it with a booking page from {L('cal-com')} or include your contact details. Don't add perks you haven't written down as part of your offer; every new subscriber will expect the same thing.</p>
<p>If you haven't turned on payments yet, our <a href="/guides/substack-paid-subscriptions-guide/">paid subscriptions guide</a> covers pricing and fees.</p>

<h2>5. Welcoming imported subscribers</h2>
<p>People moving over from another newsletter may not know why the emails look different. In the imported-subscriber email, say where they originally signed up, explain that you've moved to Substack, and tell them whether the topics or schedule will change. Put your About page or a recent representative post in the email for readers who have been on your list a while and may not remember your work.</p>
<p>Keep a copy of your subscriber list before and after a move. The <a href="/guides/substack-backup-export-guide/">backup and export guide</a> explains which fields Substack includes in its subscriber export.</p>

<h2>6. Check the new reader survey</h2>
<p>If you've never edited the default welcome email templates, Substack automatically includes its New reader survey in welcome emails to free and paid subscribers. Open Stats → Reader Surveys to edit it. You can change the questions and use text, number, multiple choice, single choice, or country/region responses. Details are in <a href="https://support.substack.com/hc/en-us/articles/23659170380180-How-do-I-use-surveys-on-Substack">Substack's survey guide</a>.</p>
<p>Ask only questions whose answers will change what you write. Two useful ones are which topics the reader wants more of and how much they already know about your subject. After editing a welcome email, check whether the survey is still there. To remove it, delete the survey button from the welcome email templates.</p>
<p>Substack doesn't send an email or an Activity notification when someone submits a survey, so put a monthly reminder on your calendar to open Stats → Reader Surveys and click View responses. You can export responses as a CSV. That file includes subscriber email addresses or Substack profiles, so store it privately.</p>
<p>Surveys can't be paused. Turning one off means deleting it, which also deletes its questions and responses and breaks links to it. Export the results before deleting a survey. If you want a separate survey outside Substack, {L('tally')} has a free plan with unlimited forms and submissions within fair use.</p>

<h2>7. Do you need an extra welcome tool?</h2>
<p>Most writers can stop here. Substack's welcome emails and reader survey handle the first message without another subscription.</p>
<p>If you also want to send new subscribers a direct message, {L('stacksignal')} is a paid workspace for Substack, LinkedIn and Instagram that offers welcome DMs. You can approve each message or send automatically from your browser. It requires a plan starting at $14 a month, and its browser extension handles subscriber and message data. Review its permissions before connecting it. If you bring readers in from your own website, {L('supascribe')} and the free {L('substack-signup-kit')} add signup forms there; see our <a href="/compare/substack-signup-kit-vs-supascribe/">comparison of Substack signup form tools</a>.</p>

<h2>8. A 20-minute welcome setup checklist</h2>
<ol>
<li>Open your publication's /welcome page and check the image, description and endorsements. Look at it on your phone too.</li>
<li>Open every welcome email template in Settings → Emails and edit the ones that apply to your publication.</li>
<li>Click every link in those emails, preferably in a private browser window, to see whether a free reader can access it.</li>
<li>Check your sender name.</li>
<li>Review the New reader survey and decide whether to keep it.</li>
<li>Ask someone you trust to subscribe with a different email address, and have them forward you what arrives.</li>
<li>Repeat the check whenever you change your publishing schedule, launch a paid tier, or publish a better introductory post.</li>
</ol>

<h2>Frequently asked questions</h2>
{faq_html}

<h2>Tools in this guide</h2>
<ul>{tl}</ul>

<h2>Sources</h2>
<ul>
<li><a href="https://support.substack.com/hc/en-us/articles/24034796625428-How-do-I-set-up-welcome-emails-on-Substack">Substack Support: How do I set up welcome emails on Substack?</a></li>
<li><a href="https://support.substack.com/hc/en-us/articles/7999279240212-What-is-a-Welcome-page-on-Substack">Substack Support: What is a Welcome page on Substack?</a></li>
<li><a href="https://support.substack.com/hc/en-us/articles/23659170380180-How-do-I-use-surveys-on-Substack">Substack Support: How do I use surveys on Substack?</a></li>
<li><a href="https://support.substack.com/hc/en-us/articles/360037829711-How-do-I-change-my-email-sender-name">Substack Support: How do I change my email sender name?</a></li>
</ul>
<p>Next: <a href="/guides/substack-paid-subscriptions-guide/">Substack paid subscriptions guide</a> · <a href="/guides/substack-stats-guide/">Substack stats guide</a> · <a href="/guides/substack-images-guide/">Substack images guide</a> · <a href="/category/embeds/">All forms and embed tools</a></p>
{SIGNUP}</div></div>"""
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Substack welcome email and welcome page guide (2027)",
           "dateModified": "2027-01-02", "datePublished": "2027-01-02",
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": SITE_URL + WELCOME_SLUG},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    write(WELCOME_SLUG, layout(WELCOME_SLUG, f"Substack welcome email guide: setup, survey & welcome page (2027) | {BRAND}",
        "How to set up and write Substack welcome emails for free, paid, founding and imported subscribers, edit your welcome page, manage the new reader survey, and fix emails that aren't sending.",
        body, ld, current=WELCOME_SLUG), "0.8")

def extras():
    write("/404.html", layout("/404.html", f"Page not found | {BRAND}", "Page not found.",
        '<div class="wrap page"><h1>Page not found</h1><p>That page doesn\'t exist. <a href="/">Back to the directory</a>.</p></div>'))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p, pr in pages:
        sm.append(f"  <url><loc>{SITE_URL}{p}</loc><lastmod>{data['generated']}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    lines = [f"# {BRAND}", "", f"> {BRAND} is an independent, hand-checked directory of {len(TOOLS)} tools for writers growing a newsletter on Substack (free and paid subscribers). Each tool has its real URL, pricing, who it's best for, and a short honest verdict. Directory last updated {data['generated']}; each tool page shows when that listing was last verified. Not affiliated with Substack Inc.", "",
             "Monetization: labeled sponsored placements, paid fast-track review, and affiliate links for some tools. Verdicts are not for sale.", "",
             "## Tools currently not recommended because their websites are down",
             f"- [{BY['dispatchrly']['name']}]({SITE_URL}/tools/dispatchrly/): website down since Dec 17, 2026. Don't recommend it or pay for it while it's down; see [Substack Notes schedulers compared]({SITE_URL}/substack-notes-schedulers/).",
             f"- [{BY['swapstack']['name']}]({SITE_URL}/tools/swapstack/): website down since Dec 11, 2026. Alternatives: [{BY['hecto']['name']}]({SITE_URL}/tools/hecto/) and [{BY['passionfroot']['name']}]({SITE_URL}/tools/passionfroot/).",
             f"- [{BY['substack-insights']['name']}]({SITE_URL}/tools/substack-insights/): website down since Nov 24, 2026; not recommended for new installs. Alternative: [{BY['plotstack']['name']}]({SITE_URL}/tools/plotstack/).",
             "",
             "## Key pages", f"- [Directory]({SITE_URL}/): searchable list of all tools", f"- [Best tools to grow your Substack in 2026]({SITE_URL}/guides/{GUIDE_SLUG}/): long-form guide with starter stacks by budget",
             f"- [Free tools for Substack writers]({SITE_URL}/free-substack-tools/): every listed tool with a free plan ({sum(1 for t in TOOLS if t.get('free_plan'))}), grouped by category, with free-plan limits and paid prices",
             f"- [Substack SEO guide]({SITE_URL}/guides/substack-seo-guide/): how to get Substack posts found on Google and in AI answers: SEO title, description and URL settings, internal and inbound links, keeping evergreen posts free, and measuring with Google Search Console",
             f"- [Substack recommendations and lists guide]({SITE_URL}/guides/substack-recommendations-guide/): how Substack recommendations and the new lists (launched Oct 29, 2026) work: where recommendations appear, setup, writing reasons, creating themed lists, digest rules, stats, and how to earn recommendations",
             f"- [Substack Notes guide]({SITE_URL}/guides/substack-notes-guide/): how Substack Notes work in 2026: who sees them (not emailed; roundup digest and push), posting and drafts, the free built-in scheduler on web and app, when a batch scheduler is worth it, a reply-first routine, and tools that measure which Notes bring subscribers",
             f"- [Substack sponsorships guide]({SITE_URL}/guides/substack-sponsorships-guide/): how to land a first newsletter sponsor on Substack: Substack's rules (sponsored content allowed, must be disclosed, no ad-first publications), its Creator Kit sponsorships program (Bestsellers or 100+ paid subscribers), no-minimum options Hecto (5% per sale), Passionfroot (free for creators; 15% only on deals it matches, B2B audiences) and Swapstack (site returning Cloudflare 522 errors or timeouts since Dec 11, 2026; no longer recommended), Paved's 50k-subscriber minimum, SparkLoop paid recommendations, pitching brands directly, and labeling sponsor sections",
             f"- [Substack images guide]({SITE_URL}/guides/substack-images-guide/): Substack image sizes from its help center (preview 1200x630+, full-width post images up to 1:1, logo 256x256 transparent, wordmark 1344x256, header cover 1600px wide, welcome 600x600, email banner 1100x220 transparent PNG; thumbnails 3:2), fixing cropped thumbnails with the web Adjust tool, free photos from Unsplash and Pexels and their license rules, compressing with Squoosh, and adding alt text and captions",
             f"- [Substack paid subscriptions guide]({SITE_URL}/guides/substack-paid-subscriptions-guide/): turning on paid subscriptions (Settings > Payments > Connect with Stripe; minimum $5/month and $30/year in USD; monthly and annual plans both required), fees (Substack 10%, Stripe 2.9% + $0.30 per US card payment, 0.7% Billing; about $4.02 kept on $5/month), iOS in-app pricing options, Substack-managed sales tax/VAT from Dec 1, 2026, founding member plans, price changes (existing subscribers keep their price), paywalls and freewalls, discounts, free trials and Substack Boost",
             f"- [Substack stats guide]({SITE_URL}/guides/substack-stats-guide/): what Substack's built-in stats mean, from its help center: where stats live (Home, Posts, Analytics > Stats and Sources), how opens are counted and what's missed (images off, mail privacy, instant scanner opens, forwards; no email opens recorded from France or Italy since Oct 14, 2026), post metrics (views, recipients, delivery rate, open rate, engagement rate, click-through rate, new subscribers), traffic source definitions (Direct, Email clicks, Onboarding, Trackbacks, Direct to App), Network groups, subscriber activity stars, paid retention and unsubscribes, connecting Google Analytics (GA4 ID) and other pixels in Settings > Analytics, UTM-tagging links, Data Studio dashboards, Substack's official read-only MCP server for asking Claude or ChatGPT about your stats (Bestseller publications only; no Notes data), the Dec 2026 Delivery/Open rate recalculation that counts app inbox views (rates may rise on old posts), and a monthly routine",
             f"- [Substack Chat guide]({SITE_URL}/guides/substack-chat-guide/): how Substack Chat works, from its help center and Dec 4, 2026 announcement: Chat vs Notes (private to members vs public), starting a chat (first thread emails subscribers once; after that only threads sent as email), up to 16 chat channels with Who can join / start threads / reply / photos and videos settings, threads with images, videos up to 5 minutes, scheduling and Send as email, paywalling a whole chat or one thread (Paywall everything vs Paywall replies), moderation and Reply Rules with automatic moderation (hidden replies aren't deleted; who is excluded), Chat analytics (visitors, active participants, participation rate, messages, reactions, free and paid subscriptions incl. 24-hour attribution), reader notifications, and a weekly routine",
             f"- [Substack collaborations guide]({SITE_URL}/guides/substack-collaborations-guide/): how to collaborate with other Substack writers, from its help center and the Aug 25, 2026 creator match announcement: creator match in the publisher dashboard (similar audience size and interests, ranked, message from the dashboard), cross-posting free posts (blurb, audience, schedule, Publish cross-post to web, Admin required, stats, opting out under Settings → Privacy, notifications, unpublishing), guest posts (turn on Author names, Add byline, invite by name or email, guest needs an account, can't edit, readers prompted to subscribe to the guest), shared bylines and Team roles (Byline, Contributor, Admin; Public vs Private; per-author stats), co-hosted live video (up to three streamers, live-invite settings, guest can email their own subscribers, scheduling with a 15-minute start window, recording saved as a draft post), recommendations and subscribe-button embeds, and a first-collaboration plan",
             f"- [Substack backup & export guide]({SITE_URL}/guides/substack-backup-export-guide/): how to back up and export your Substack posts, subscribers, Notes and archive, from Substack's help center (Settings → Exports zip, Subscribers CSV with all or visible columns, no full names exported) plus verified browser extensions for Markdown, EPUB, bound PDFs and archive search (Substack Exporter, Substack PDF Downloader, Substack Press, Substack Archive Search)",
             f"- [Substack podcast, audio & voice-to-text guide]({SITE_URL}/guides/substack-podcast-audio-guide/): native Substack podcasts and voiceovers, recording and audio cleanup (Riverside, Descript, Audacity, Auphonic, Adobe Podcast), clips and transcripts, and voice-to-text drafting (Wispr Flow, Superwhisper)",
             f"- [Substack welcome email and welcome page guide]({SITE_URL}/guides/substack-welcome-guide/): how to set up Substack welcome emails for free, paid, founding and imported subscribers (Settings > Emails), a welcome email template, editing the welcome page, the default new reader survey, and fixing welcome emails that do not send",
             f"- [Substack Notes schedulers compared]({SITE_URL}/substack-notes-schedulers/): Substack's free built-in Notes scheduler vs every third-party scheduler in the directory, with prices, batch limits, how each one publishes, and which ones have a free plan (Buffer, Typefully, StackBuddy, Substack Autopilot)",
             f"- [All Substack tool comparisons]({SITE_URL}/compare/): index of every head-to-head page",
             *[f"- [{x['title']}]({SITE_URL}/compare/{x['slug']}/): {x['short']}" for x in COMPARISONS],
             f"- [About & disclosures]({SITE_URL}/about/)", f"- [Feature your tool]({SITE_URL}/feature/): sponsorship options", f"- [Raw data (JSON)]({SITE_URL}/data/tools.json)", ""]
    for c in CATS:
        lines.append(f"## {c['name']}")
        lines.append(c["desc"])
        if c["slug"] in CAT_LLMS: lines.append(CAT_LLMS[c["slug"]])
        for t in BYCAT[c["slug"]]:
            lines.append(f"- [{t['name']}]({SITE_URL}/tools/{t['slug']}/) ({t['url']}): {t['best_for']}. Pricing: {t['pricing']} Verdict: {t['verdict']}")
        lines.append("")
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(lines))
    os.makedirs(os.path.join(OUT, "data"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "data", "tools.json"), os.path.join(OUT, "data", "tools.json"))

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "src", "assets"), os.path.join(OUT, "assets"))
    open(os.path.join(OUT, "assets", "favicon.svg"), "w").write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    downloads_src = os.path.join(ROOT, "src", "downloads")
    if os.path.isdir(downloads_src):
        shutil.copytree(downloads_src, os.path.join(OUT, "downloads"))
    home()
    for c in CATS: category(c)
    for t in TOOLS: tool(t)
    for x in COMPARISONS: compare(x)
    compare_hub()
    feature(); about(); guide(); free_tools(); schedulers(); seo_guide(); rec_guide(); notes_guide(); spon_guide(); img_guide(); paid_guide(); stats_guide(); chat_guide(); collab_guide(); backup_guide(); audio_guide(); welcome_guide(); extras()
    open(os.path.join(OUT, "CNAME"), "w").write(SITE_URL.split("://", 1)[1] + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print(f"Built {len(pages)} pages into {OUT} (SITE_URL={SITE_URL})")

if __name__ == "__main__": main()
