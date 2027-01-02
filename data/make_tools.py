# Source of truth for data/tools.json. Every entry was checked on 2026-10-18 (V15 = 2026-11-03; entries with verified=V2 re-checked or added 2026-10-21; V3 = 2026-10-22; V4 = 2026-10-23; V5 = 2026-10-24; V6 = 2026-10-25; V7 = 2026-10-26; V8 = 2026-10-27; V9 = 2026-10-28; V10 = 2026-10-29; V11 = 2026-10-30; V12 = 2026-10-31; V13 = 2026-11-01; V14 = 2026-11-02):
# URL loaded (HTTP 200 or bot-check page on the real domain), pricing from the
# official pricing page unless "pricing_source" says otherwise.
import json, re
V = "2026-10-18"
V2 = "2026-10-21"  # entries added or re-checked in the 2026-10-21 daily ops pass
V3 = "2026-10-22"  # entries added or re-checked in the 2026-10-22 daily ops pass
V4 = "2026-10-23"  # entries added or re-checked in the 2026-10-23 daily ops pass
V5 = "2026-10-24"  # entries added or re-checked in the 2026-10-24 daily ops pass
V6 = "2026-10-25"  # entries re-checked in the 2026-10-25 daily ops pass
V7 = "2026-10-26"  # entries re-checked in the 2026-10-26 daily ops pass
V8 = "2026-10-27"  # entries added or re-checked in the 2026-10-27 daily ops pass
V9 = "2026-10-28"  # entries added or re-checked in the 2026-10-28 daily ops pass
V10 = "2026-10-29"  # entries re-checked in the 2026-10-29 daily ops pass
V11 = "2026-10-30"  # entries added or re-checked in the 2026-10-30 daily ops pass
V12 = "2026-10-31"  # entries added or re-checked in the 2026-10-31 daily ops pass
V13 = "2026-11-01"  # entries re-checked in the 2026-11-01 daily ops pass
V14 = "2026-11-02"  # entries added or re-checked in the 2026-11-02 daily ops pass
V15 = "2026-11-03"  # entries re-checked in the 2026-11-03 daily ops pass
V16 = "2026-11-06"  # entries added or re-checked in the 2026-11-06 daily ops pass
V17 = "2026-11-07"  # entries added or re-checked in the 2026-11-07 daily ops pass
V18 = "2026-11-10"  # entries added or re-checked in the 2026-11-10 daily ops pass
V19 = "2026-11-11"  # entries re-checked in the 2026-11-11 daily ops pass
V20 = "2026-11-12"  # entries re-checked in the 2026-11-12 daily ops pass
V21 = "2026-11-13"  # entries re-checked in the 2026-11-13 daily ops pass
V22 = "2026-11-14"  # entries re-checked in the 2026-11-14 daily ops pass
V23 = "2026-11-15"  # entries added or re-checked in the 2026-11-15 daily ops pass
V24 = "2026-11-17"  # entries re-checked in the 2026-11-17 daily ops pass
V25 = "2026-11-18"  # entries added or re-checked in the 2026-11-18 daily ops pass
V26 = "2026-11-19"  # entries added or re-checked in the 2026-11-19 daily ops pass
V27 = "2026-11-20"  # entries added or re-checked in the 2026-11-20 daily ops pass
V28 = "2026-11-21"  # entries added or re-checked in the 2026-11-21 daily ops pass
V29 = "2026-11-22"  # entries added or re-checked in the 2026-11-22 daily ops pass
V30 = "2026-11-23"  # entries added or re-checked in the 2026-11-23 daily ops pass
V31 = "2026-11-24"  # entries added or re-checked in the 2026-11-24 daily ops pass
V32 = "2026-11-25"  # entries added or re-checked in the 2026-11-25 daily ops pass
V33 = "2026-11-26"  # entries re-checked in the 2026-11-26 daily ops pass
V34 = "2026-11-27"  # entries added or re-checked in the 2026-11-27 daily ops pass
V35 = "2026-11-28"  # entries added or re-checked in the 2026-11-28 daily ops pass
V36 = "2026-11-29"  # entries added or re-checked in the 2026-11-29 daily ops pass
V37 = "2026-11-30"  # entries added or re-checked in the 2026-11-30 daily ops pass
V38 = "2026-12-01"  # entries added or re-checked in the 2026-12-01 daily ops pass
V39 = "2026-12-02"  # entries added or re-checked in the 2026-12-02 daily ops pass
V40 = "2026-12-03"  # entries added or re-checked in the 2026-12-03 daily ops pass
V41 = "2026-12-04"  # entries added or re-checked in the 2026-12-04 daily ops pass
V42 = "2026-12-05"  # entries added or re-checked in the 2026-12-05 daily ops pass (remove.bg removed: closed Dec 1, 2026)
V43 = "2026-12-06"  # entries added or re-checked in the 2026-12-06 daily ops pass
V44 = "2026-12-07"  # entries added or re-checked in the 2026-12-07 daily ops pass
V45 = "2026-12-08"  # entries added or re-checked in the 2026-12-08 daily ops pass
V46 = "2026-12-09"  # entries added or re-checked in the 2026-12-09 daily ops pass
V47 = "2026-12-10"  # entries added or re-checked in the 2026-12-10 daily ops pass
V48 = "2026-12-11"  # entries added or re-checked in the 2026-12-11 daily ops pass
V49 = "2026-12-12"  # entries added or re-checked in the 2026-12-12 daily ops pass
V50 = "2026-12-13"  # entries added or re-checked in the 2026-12-13 daily ops pass
V51 = "2026-12-14"  # entries added or re-checked in the 2026-12-14 daily ops pass
V52 = "2026-12-15"  # entries re-checked in the 2026-12-15 daily ops pass (Swapstack verdict changed after five days offline)
V53 = "2026-12-16"  # entries added or re-checked in the 2026-12-16 daily ops pass
V54 = "2026-12-17"  # entries re-checked in the 2026-12-17 daily ops pass
V55 = "2026-12-18"  # entries added or re-checked in the 2026-12-18 daily ops pass
V56 = "2026-12-19"  # entries added or re-checked in the 2026-12-19 daily ops pass
V57 = "2026-12-20"  # entries added or re-checked in the 2026-12-20 daily ops pass
V58 = "2026-12-21"  # entries added or re-checked in the 2026-12-21 daily ops pass
V59 = "2026-12-22"  # entries added or re-checked in the 2026-12-22 daily ops pass
V60 = "2026-12-23"  # entries added or re-checked in the 2026-12-23 daily ops pass
V61 = "2026-12-24"  # entries added or re-checked in the 2026-12-24 daily ops pass
V62 = "2026-12-25"  # entries added or re-checked in the 2026-12-25 daily ops pass
V63 = "2026-12-26"  # entries added or re-checked in the 2026-12-26 daily ops pass
V64 = "2026-12-27"  # entries added or re-checked in the 2026-12-27 daily ops pass
V65 = "2026-12-28"  # entries added or re-checked in the 2026-12-28 daily ops pass
V66 = "2026-12-29"  # entries added or re-checked in the 2026-12-29 daily ops pass
V67 = "2026-12-30"  # entries added or re-checked in the 2026-12-30 daily ops pass
V68 = "2026-12-31"  # entries added or re-checked in the 2026-12-31 daily ops pass
V69 = "2027-01-01"  # entries added or re-checked in the 2027-01-01 daily ops pass
V70 = "2027-01-02"  # entries added or re-checked in the 2027-01-02 daily ops pass
UPDATED = V70
def slug(n): return re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
T = []
def add(name,url,cat,pricing,best_for,verdict,aff=None,aff_url=None,substack_specific=False,pricing_source="official site",notes=None,free_plan=None,verified=None):
    T.append(dict(slug=slug(name),name=name,url=url,category=cat,pricing=pricing,free_plan=free_plan,
      pricing_source=pricing_source,best_for=best_for,verdict=verdict,
      affiliate_program=("yes" if aff else "not verified"),affiliate_url=aff_url,
      substack_specific=substack_specific,verified_on=verified or V,notes=notes))

# ---------- Growth & Notes ----------
add("SparkLoop","https://sparkloop.app/","growth",
 "Free to join the Partner Network and Upscribe recommendation widget (SparkLoop takes a share of paid-recommendation earnings). Paying other newsletters to recommend you is a separate paid program.",
 "Getting paid recommendations and buying cross-newsletter referrals",
 "The best-known newsletter recommendation network. Earning from recommendations is low-risk; paying for referrals only makes sense once you know what a subscriber is worth to you.",
 free_plan=True, pricing_source="official site (sparkloop.app/pricing: Paid Recommendations, Partner Programs and Free Recommendations all listed as included free; referral programs are a $2,000/yr add-on) + SparkLoop help center; re-checked 2026-11-14", verified=V22)
add("Supascribe","https://supascribe.com/","growth",
 "Free (2 basic embeds, first 1,000 views, first 100 new subscribers); Starter $9/mo, Growth $20/mo, Pro $240/mo, billed as $2,880/yr (all paid plans billed yearly); paid plans add $2 per extra 10,000 views or 100 subscribers.",
 "Writers with their own website who want on-brand Substack signup forms, popups and landing pages",
 "Fills a real gap: Substack's native embed is fixed-width and unstyled. Independent (not affiliated with Substack), and only useful if you drive traffic from a site you control.",
 substack_specific=True, free_plan=True, verified=V68, pricing_source="official site (supascribe.com pricing section; yearly-billed prices shown; re-checked 2026-12-31: Pro now $240/mo, or $2,880/yr, down from $249/mo on 2026-11-27; other plans unchanged)")
add("WriteStack","https://www.writestack.io/","growth",
 "Standard $29/mo or $23/mo billed yearly ($276/yr); Pro $39/mo or $32/mo billed yearly ($384/yr); Enterprise $99/mo or $79/mo billed yearly ($948/yr). Every plan has a 7-day free trial; no free plan.",
 "Writers who live on Substack Notes and want batch scheduling, research and Notes-to-subscriber analytics",
 "The most complete Substack-only Notes suite: batch scheduling, voice-matched Note drafts, analytics on which Notes bring subscribers, a filtered notification inbox, an in-app writing coach (Quill) and a Claude MCP. The cheapest plan (Standard) queues 20 Notes at a time; advanced Notes statistics, the Activity Center, cross-posting and the MCP start on Pro. Every plan now includes auto-DMs to new subscribers (10 to 50 a day by plan); if you turn them on, write the message yourself and keep it short. Pricey for a beginner, and publishing still runs through its browser extension acting in your logged-in session (you click Sync to send scheduled Notes to Substack's native scheduler).",
 aff=True, aff_url="https://www.writestack.io/affiliates", substack_specific=True, free_plan=False, verified=V46,
 pricing_source="official site (writestack.io homepage pricing section, re-checked 2026-12-09: plans renamed Standard/Pro/Enterprise at $29/$39/$99 monthly or $23/$32/$79 a month billed yearly ($276/$384/$948); Standard 50 AI credits/mo and 20 Notes queued, Pro 150 credits and 100 queued, Enterprise unlimited; schema offers list the monthly prices; Chrome Web Store v1.5.44, updated Dec 7, 2026, 2K users; re-checked 2026-12-14: homepage schema still $29/$39/$99 and yearly $276/$384/$948, unchanged; Chrome Web Store v1.5.45, updated Dec 12, 2026, 2K users, 7 ratings)",
 notes="Independent; not affiliated with Substack. Also offers free standalone tools (posting-time heatmap, Notes roast, Note generator).")
add("Narrareach","https://www.narrareach.com/","growth",
 "Audience Builder $19.99/mo ($199/yr); Revenue Writer $39/mo ($390/yr); Full Agentic Mode $89/mo ($890/yr). Every plan starts with a 7-day free trial, no card required.",
 "Turning long-form posts into Notes and cross-posting to LinkedIn, X, Bluesky, Threads and Medium",
 "Good if distribution beyond Substack is your bottleneck. Hands Notes to Substack's native scheduler rather than posting from a stored session.",
 substack_specific=True, free_plan=False, verified=V70, pricing_source='official site (narrareach.com pricing section: monthly prices, yearly totals and 7-day no-card trial; re-checked 2026-11-18); re-checked 2027-01-02 (narrareach.com: $19.99/$39/$89 monthly or $199/$390/$890 yearly unchanged)')
add("Quick Viral Notes","https://quickviralnotes.xyz/","growth",
 "Free trial: 10 credits, one-time, no card. Monthly $7/mo (70 credits a month, no rollover); Yearly $65/yr (600 credits a year, adds MCP access, CSV bulk upload and email delivery of Notes). One credit = one generation job; one article typically yields 6-12 Notes.",
 "Writers who want a cheap way to turn each published post into a batch of draft Notes",
 "Inexpensive and focused: paste a Substack post URL, it pulls out the ideas and drafts Notes from named formulas, and keeps every idea in a reusable Knowledge Bank. A small tool from Jenny Ouyang of the Build to Launch newsletter, newly promoted on launch directories in Nov 2026 (its scheduler extension has a single Chrome Web Store rating). Formula-driven Notes can read alike, so edit them into your own voice. Its scheduler is a separate Chrome extension that posts through your logged-in Substack session, and your browser must be running at the scheduled time.",
 substack_specific=True, free_plan=False, verified=V25,
 pricing_source="official site (quickviralnotes.xyz homepage and /pricing) + its Chrome Web Store listing (Substack Note Scheduler) for how scheduling works",
 notes="Independent; not affiliated with Substack. MCP access (Claude, Cursor) is listed on the yearly plan.")
add("StackBuddy","https://stackbuddy.io/","growth",
 "Free plan (scheduling and creator network free forever; up to 30 scheduled Notes a month); Pro $12.50/mo billed yearly ($150) or $15/mo month-to-month. Every account starts with 14 days of Pro, no card.",
 "Batch-scheduling Notes into posting slots and finding other writers to cross-promote with",
 "A Notes scheduler with a free plan that keeps scheduling, and its Chrome extension hands each Note to Substack's own scheduler, so Notes publish from Substack's servers with your computer off. Pro adds voice-matching AI drafts, analytics and LinkedIn cross-posting. Small one-developer tool; the extension acts in your logged-in Substack session and syncs your existing Notes to StackBuddy's dashboard, so read its privacy page first.",
 substack_specific=True, free_plan=True, verified=V46,
 pricing_source="official site (stackbuddy.io FAQ and pricing section; re-checked 2026-12-09, unchanged since 2026-11-21: Free $0 with 30 scheduled Notes/mo and 10 AI credits/mo after the 14-day Pro trial; Pro $12.50/mo billed yearly ($150) or $15 month-to-month) + stackbuddy.io/terms and /privacy; Chrome Web Store listing (offered by Patrick God)",
 notes="Independent, not affiliated with Substack. Chrome needs to be open only while a Note syncs to Substack, not at publish time.")
add("StackSweller","https://stacksweller.com/","growth",
 "Pro $39/mo, or $25/mo billed yearly ($250/yr). 7-day free trial.",
 "A simple cloud queue for batch-scheduling Substack Notes",
 "Does one job (a Notes queue that runs with your laptop closed). Be aware it works by holding your Substack session, and Substack now schedules single Notes natively.",
 substack_specific=True, free_plan=False, verified=V33, pricing_source="official site (stacksweller.com pricing section, re-checked 2026-11-26: Pro $39/mo or $250/yr, unchanged)")
add("Dispatchrly","https://dispatchrly.com/","growth",
 "7-day free trial with full features, then $39 one-time for lifetime access (no subscription). 30-day refund on request.",
 "Not recommended while its website is down; it was a one-time-price Notes calendar and queue",
 "Not recommended while its website is down. Dispatchrly's website has failed to load every morning from Dec 17, 2026 to Jan 2, 2027 (17th consecutive morning, DNS resolution failure), so don't pay for it until it's back. When working, it offered a calendar, a posting-time queue, templates and a vault for saving other writers' Notes for $39 once. Its own user guide says Chrome and a Substack tab must stay open for scheduled Notes to post; Substack's free built-in scheduler and several other tools here publish without your laptop open. Its Chrome Web Store listing was last updated December 22, 2025, with 18 users and no ratings when we checked on Dec 22, 2026.",
 substack_specific=True, free_plan=False, verified=V44,
 pricing_source="official site (dispatchrly.com FAQ: 7-day trial, then $39 one-time; 30-day refund) + dispatchrly.com/dispatchrly-user-guide (Keep Google Chrome open; keep a Substack tab open) + Chrome Web Store listing (v4.3, updated Dec 22, 2025, 18 users, no ratings, data stored locally); checked 2026-12-07",
 notes="Made by Frank Elda (Dispatchrly, Edinburgh, UK); independent, not affiliated with Substack. Chrome only. On 2026-12-17 (about 5:56 AM CT) dispatchrly.com and www.dispatchrly.com did not load: the domain is registered until Aug 2027, but its GreenGeeks name servers refused DNS queries. On 2026-12-18 (about 5:54 AM CT) dispatchrly.com failed to load a second morning in a row (HTTPS returned an SSL unexpected EOF / broken pipe and HTTP returned an empty reply). The Chrome Web Store listing is still live (v4.3, updated Dec 22, 2025, 18 users, no ratings). On 2026-12-20 (about 5:52 AM CT) dispatchrly.com and www.dispatchrly.com failed to load a fourth morning in a row (HTTPS TLS handshake failure). On 2026-12-21 (about 5:53 AM CT) it failed a fifth morning in a row: HTTPS on dispatchrly.com and www returned a broken pipe during the TLS handshake, HTTP returned an empty reply, and public DNS (Google) reported that the domain's name servers refused the query. The Chrome Web Store listing is still live (v4.3, updated Dec 22, 2025, 19 users, no ratings). On 2026-12-22 (about 5:47 AM CT) it failed a sixth morning in a row: HTTPS on dispatchrly.com and www returned a broken pipe during the TLS handshake, HTTP returned an empty reply, and public DNS (Google and Cloudflare) reported that the domain's name servers refused the query. The Chrome Web Store listing is still live (v4.3, updated Dec 22, 2025, 18 users, no ratings). On 2026-12-23 (about 5:50 AM CT) it failed a seventh morning in a row (DNS resolution failed for dispatchrly.com). We're re-checking daily; if the site stays down, don't pay for it until it's back. On 2026-12-27 (about 5:52 AM CT) it failed an 11th morning in a row: HTTPS on dispatchrly.com and www failed during the TLS handshake, HTTP returned an empty reply, and Google public DNS reported that the domain's name servers refused the query. On 2026-12-28 (about 5:55 AM CT) it failed a 12th morning in a row: HTTPS on dispatchrly.com and www failed during the TLS handshake, HTTP returned an empty reply, and Google public DNS reported that the domain's name servers refused the query. On 2026-12-29 (about 5:52 AM CT) it failed a 13th morning in a row: HTTPS on dispatchrly.com and www failed during the TLS handshake, HTTP returned an empty reply, and Google public DNS reported that the domain's name servers refused the query. On 2026-12-30 (about 5:55 AM CT) it failed a 14th morning in a row: HTTPS on dispatchrly.com and www failed during the TLS handshake, HTTP returned an empty reply, and Google public DNS reported that the domain's name servers refused the query. On 2026-12-31 (about 5:51 AM CT) it failed a 15th morning in a row: HTTPS on dispatchrly.com and www failed during the TLS handshake, HTTP returned an empty reply, and Google and Cloudflare public DNS reported that the domain's name servers refused the query. On 2027-01-01 (about 5:58 AM CT) it failed a 16th morning in a row: HTTPS on dispatchrly.com and www failed during the TLS handshake, and Google public DNS reported that the domain's name servers refused the query. On 2027-01-02 (about 5:47 AM CT) it failed a 17th morning in a row: HTTPS on dispatchrly.com failed during the TLS handshake, and Google public DNS reported that the domain's name servers refused the query.")

add("Substack Autopilot","https://substack-autopilot.vercel.app/","growth",
 "Free: scheduling Notes, analytics, history and a Bestsellers leaderboard, with a 14-day trial of paid features. Monthly $9.99/mo or Annual $99.99/yr (Growth Radar, an unreplied-comments inbox, AI drafting with your own OpenAI, Gemini or Claude key); Prime $239.99/yr adds built-in AI with no key.",
 "Writers who want to batch-schedule Notes for free and don't need anything else",
 "One of the few Notes schedulers whose free plan keeps batch scheduling with no monthly cap listed: its Chrome Web Store listing says Notes are queued in Substack's own scheduler, so they publish with your browser closed. The paid plans add AI drafting, a 'Growth Radar' that surfaces Notes gaining traction in your niche, and an inbox of unreplied comments: extras you don't need for scheduling, and we'd rewrite any AI draft before it goes out. It's a one-developer project with about 15 users and no ratings yet (v1.1.5, last updated Oct 12, 2026), it works through your logged-in Substack session, and registering sends your name, email and Substack username to its account database, so read its privacy policy first. StackBuddy's free plan (30 scheduled Notes a month) is the more established free option.",
 substack_specific=True, free_plan=True, verified=V47,
 pricing_source="official site (substack-autopilot.vercel.app pricing section and FAQ, checked 2026-12-10: Free $0 'Scheduling, analytics, history and bestsellers are free, forever'; Monthly $9.99/mo; Annual $99.99/yr; Prime Member $239.99/yr) + privacy policy (substack-autopilot.vercel.app/privacy, last updated Oct 3, 2026) + Chrome Web Store listing (Substack Autopilot — Designed for Writers, v1.1.5, updated Oct 12, 2026, 15 users, no ratings; 'queued in Substack's native scheduler, so they publish even when your browser is closed')",
 notes="Made by Recep Taylanhan; independent, its listing says it is not affiliated with Substack Inc. Chromium browsers only (Chrome, Brave, Edge, Arc). Drafts, queue, analytics and API keys stay in your browser; Pro AI requests go through its server to Anthropic.")
add("Substack Pro Studio","https://finntropy.gumroad.com/l/substack_pro_studio","growth",
 "$79 one-time (Chrome extension; lifetime updates; 30-day money-back). A Growth Bundle with Substack Control Center is $89 one-time on Gumroad (save $15 vs buying both).",
 "Writers who want a one-time-purchase Notes calendar with server-side scheduling, AI drafting templates and Note performance views",
 "A mature Substack-only Notes Chrome extension (364 Gumroad sales, 5.0 from 33 ratings on its product page): visual weekly calendar, bulk upload, drip mode, engagement heatmap and AI Note templates, with Notes handed to Substack's native scheduler so they publish with your laptop closed. Honest limits: it is a one-developer Chrome extension working through your logged-in Substack session, reply threads still need the browser near publish time on many Substack tools, and Cross-platform posting isn't the point. Skip it if Substack's free one-at-a-time scheduler is enough.",
 substack_specific=True, free_plan=False, verified=V16,
 pricing_source="official Gumroad product page (finntropy.gumroad.com/l/substack_pro_studio, $79, 33 ratings, 364 sales) + maker's Apr 17, 2026 post (finntropy.substack.com/p/22-months-26752-721-customers-the) for server-side scheduling and bundle pricing",
 notes="Made by Finn Tropy (Finn'sights), independent, not affiliated with Substack. Separate from StackContacts Studio (already listed). Bundle with Control Center: finntropy.gumroad.com/l/prostudio_controlcenter_bundle.")

# ---------- Analytics ----------
add("SubflowAI","https://www.genaiunplugged.com/subflowai/","growth",
 "Pro Monthly $9.97/mo; Pro 5-Year $69.97 one-time; Premium $99.97 (5 years, includes Agent Mode for Claude/ChatGPT). Agent Mode is a $30 one-time add-on on the Monthly and 5-Year plans. 5-day free trial, no card; 14-day money-back guarantee on the 5-Year plans and the add-on.",
 "Batch-scheduling a week or month of Notes cheaply, with a visual calendar and AI Note drafts from your articles",
 "The cheapest serious batch Notes scheduler we've found (the 5-year plan works out to about $1.17/mo), and Notes are queued on Substack's own scheduler so they publish with your laptop closed. It's a one-person product that works through your logged-in Substack session (its Claude/ChatGPT Agent Mode, formerly called Connect, runs through the maker's unofficial Substack connector), and the AI-in-your-voice features are optional: edit anything it drafts before it goes out. Its site now also advertises automatic welcome DMs to every new subscriber and follower; if you turn that on, keep the message short and personal, because a canned DM can read as spam. Version 4.0 (Dec 8, 2026) reorganized the extension into Today, Create, Inbox, Audience, Automations and Analytics pages; the site says to keep Chrome open while the AI assistant works, though Notes already scheduled publish with it closed.",
 substack_specific=True, free_plan=False, verified=V48,
 pricing_source="official site (genaiunplugged.com/subflowai pricing section and FAQ, re-checked 2026-12-06: prices unchanged, Connect renamed Agent Mode, welcome DMs added); Chrome Web Store listing v3.14.0, updated Dec 5, 2026, 5.0 from 10 ratings; re-checked 2026-12-11 after the 4.0 update: prices, 5-day trial and 14-day money-back guarantee unchanged; Chrome Web Store v4.0.0, updated Dec 8, 2026, 10 ratings, 186 users",
 notes="Made by Dheeraj Sharma (GenAI Unplugged); independent, not affiliated with Substack.")
add("Byline OS","https://bylineos.com/","analytics",
 "Starter free (CSV import, 30-day retention); Growth $19/mo; Scale $49/mo. 14-day trial. Currently in private beta.",
 "Paid-newsletter writers who want MRR, churn, cohort and revenue-per-post analytics",
 "Promising revenue-first analytics built specifically for Substack. It is a beta product; live sync uses your Substack session cookie and undocumented internal APIs, so the CSV-upload mode is the safer start.",
 substack_specific=True, free_plan=True, verified=V53)
add("Substack Engagement Plugin","https://thrivewithcarrie.substack.com/p/the-substack-engagement-plugin","growth",
 "$67 one-time for the Claude and ChatGPT versions, with updates included. A $97 bundle adds the maker's 35-page Substack Engagement Playbook. No free plan or trial listed.",
 "Writers who know commenting and replying grows their list but can't give it an hour a day, and want AI drafts in their own voice that they approve one by one",
 "A plugin for Claude or ChatGPT desktop that drafts replies to your comments, comments on other writers' Notes, Notes of your own, restack lines and recommendation-swap pitches, plus a weekly scorecard ranked by subscribers. Every draft waits in an approval list; if you choose, it posts approved drafts one at a time up to a daily limit, and it never sends cold DMs. The upside is speed; the risk is sounding like everyone else using AI, so edit before you approve. The maker's own results (replies up 212% in a month) are self-reported and, as she says, not typical. It works best with the Claude in Chrome extension or ChatGPT's browser tools reading your Substack; otherwise you paste or screenshot.",
 substack_specific=True, free_plan=False, verified=V23,
 pricing_source="maker's sales page (thrivewithcarrie.substack.com/p/the-substack-engagement-plugin, published Nov 1, 2026) + checkout page (shop.carrieloranger.com/l/substack-engagement-plugin, $67), checked 2026-11-15",
 notes="Made by Carrie Loranger (9-To-Thrive); independent, not affiliated with Substack. Needs the Claude desktop app with plugins or the ChatGPT desktop app. Never asks for your Substack password.")
add("Google Analytics","https://analytics.google.com/","analytics",
 "Free.",
 "Seeing where your Substack traffic comes from (Substack lets you add a GA measurement ID)",
 "Free and worth connecting on day one for referral sources. Overkill for most writers beyond the acquisition reports.",
 free_plan=True, verified=V10)
add("Google Search Console","https://search.google.com/search-console/about","analytics",
 "Free.",
 "Seeing which Google searches bring readers to your Substack and whether your posts are indexed",
 "The only way to see the actual search queries that find your posts. Free, but Substack says Search Console verification becomes available as your publication grows, so newer publications may not see the option in settings yet.",
 free_plan=True, verified=V29, pricing_source="official site (Google Search Console Help: \"a free service offered by Google\")",
 notes="Substack's SEO help article (updated Sep 14, 2026) says sitemaps and Google Search Console verification unlock as a publication grows.")
add("Data Studio","https://datastudio.google.com/","analytics",
 "Free for individual reports and dashboards. Data Studio Pro (team management and Google Cloud support) is $9 per user per project per month.",
 "Writers who want one dashboard combining Google Analytics, Search Console and a Google Sheet of Substack CSV exports",
 "Google's free report builder (called Looker Studio until April 2026; old lookerstudio.google.com links redirect). It connects directly to Google Analytics, Search Console and Google Sheets, so you can chart traffic, search queries and your own exported Substack numbers on one page. Most writers don't need it: Substack's Stats and Sources pages cover the basics. It earns its place once you've connected Google Analytics and want a monthly view without clicking through three dashboards.",
 free_plan=True, verified=V39,
 pricing_source="official site (cloud.google.com/data-studio pricing section: 'available at no charge for creators and report viewers', Data Studio Pro $9 per user per project per month; docs.cloud.google.com/data-studio/welcome: Looker Studio renamed Data Studio in April 2026, lookerstudio.google.com redirects; checked 2026-12-02)",
 notes="Made by Google. To chart Substack's own numbers, download the posts table from Stats or a subscriber export as CSV, paste it into a Google Sheet and connect the Sheet.")
add("Subshack","https://www.subshack.pro/","analytics",
 "Free ($0: profile audit, Notes stats, audience and campaigns; 1 publication, 2 active campaigns, 3 custom segments); Growth $19/mo (more campaigns and conversion testing); Pro $49/mo (multiple publications from one account). As of Dec 30, 2026, its homepage says paid plans will open soon and Subshack stays free until then, with nothing charged.",
 "Finding out which Notes and posts actually bring subscribers, and auditing your profile",
 "A measurement-first browser extension (Chrome and Firefox) plus a no-signup public profile audit out of 100. It ranks Notes by subscribers gained, tracks opens and clicks as people counts, and never posts Notes or articles for you. Optional welcome-message campaigns stay off unless you turn them on, with daily limits. Its homepage now shows Growth ($19/mo) and Pro ($49/mo) plans above the free tier, but says those paid plans will open soon and nothing is charged until then; also note that its private cloud backup is on by default for new users (you can turn it off in Settings).",
 substack_specific=True, free_plan=True, verified=V67,
 pricing_source="official site (subshack.pro pricing cards and FAQ, checked 2026-12-18: Free $0 (1 publication, 2 active campaigns, 3 custom segments), Growth $19/month, Pro $49/month; FAQ still says Subshack 1.0 is free); re-checked 2026-12-30: same prices, homepage says paid plans open soon and Subshack stays free until then")
add("Bitly","https://bitly.com/","analytics",
 "Free (with ads; 5 links and 2 QR Codes a month); Core $10/mo (annual only, $120/yr); Growth $29/mo ($348/yr); Premium $199/mo ($2,388/yr).",
 "Tracking clicks on links you share to social, podcasts and print",
 "Handy for knowing which channel sends readers. The free tier is limited; many writers can get by with UTM tags plus Google Analytics.",
 free_plan=True, verified=V70, pricing_source='official site (bitly.com/pages/pricing; re-checked 2026-11-19); re-checked 2027-01-02 (bitly.com/pages/pricing: Core $10/mo annual only, Growth $29/mo, Premium $199/mo unchanged)')
add("Plausible","https://plausible.io/","analytics",
 "From $9/mo (Starter, 10k monthly pageviews); Growth $14/mo; Business $19/mo. Free trial.",
 "Privacy-friendly analytics for your own website or landing page",
 "Excellent lightweight analytics, but you can't install it on a substack.com publication. Use it on a personal site that funnels readers to Substack.",
 free_plan=False, verified=V26, pricing_source="official site (plausible.io pricing section; re-checked 2026-11-19)")

add("StackStats","https://stackstats.app/","analytics",
 "1-year license $39 (renew updates for $29/yr; the app keeps working if you don't); Lifetime $79 early-adopter price (listed down from $129). One-time payments, no subscription; 14-day refund.",
 "Writers who want churn risk, cohort retention, superfan and growth-source analysis from their own Substack exports",
 "Digs far deeper than Substack's dashboard and keeps your subscriber data on your own computer (Mac or Windows). It's a new one-developer app: installers aren't code-signed yet, and the optional Auto-Sync (beta) logs in to Substack for you, so manual CSV exports are the cautious route.",
 substack_specific=True, free_plan=False, verified=V70, pricing_source='official site (stackstats.app pricing section and FAQ, re-checked 2026-11-23); re-checked 2027-01-02 (stackstats.app: $39 license, $29/yr renewal and $79 lifetime unchanged)',
 notes="Independent; not affiliated with Substack. A read-only live demo is on its site.")
add("Circles","https://github.com/cucoleadan/circles-app","analytics",
 "Free and open source (MIT license). You host it yourself; any server or database costs are yours. The Circles Companion Chrome extension is free on the Chrome Web Store.",
 "Technical writers who want a private, self-hosted CRM of everyone they talk to on Substack, with reply queues, timelines and an MCP server for Claude",
 "A genuinely free alternative to paid relationship trackers like Orbit, built by writer Dan Cucolea: it merges likes, restacks, comments, follows and subscriptions into one record per person and flags who is waiting on a reply. It's brand new (repo created Sep 2026, a handful of GitHub stars) and you must self-host it (Bun, PostgreSQL), so it's only practical if you're comfortable running a web app. It reads Substack through an unofficial API with your own session cookie, which its README says may conflict with Substack's terms.",
 substack_specific=True, free_plan=True, verified=V17,
 pricing_source="official GitHub repo (github.com/cucoleadan/circles-app README and MIT license) + maker's Nov 3, 2026 post (allagentsconsidered.substack.com/p/i-built-a-substack-crm-so-claude)",
 notes="Independent; not affiliated with Substack. Companion extension: chromewebstore.google.com/detail/circles-companion/bkflpfcomkiclmnllggooedkfcbmflnn. Also schedules Notes as Substack drafts that Substack itself publishes.")
add("Orbit","https://seeyourorbit.com/","analytics",
 "$12/mo or $120/yr, included with a paid subscription to creator Rebecca Spitzer's Substack (What's Working Right Now on Substack). No free plan or trial.",
 "Writers growing through relationships who want to remember who they've talked to across Notes, comments and DMs",
 "A thoughtful relationship tracker for Substack that never writes or replies for you, and you can ask it questions from Claude or ChatGPT. It works through a Chrome extension running alongside your logged-in Substack session (DMs off by default), and there's no way to try it before paying.",
 substack_specific=True, free_plan=False, verified=V23, pricing_source="official site (seeyourorbit.com FAQ, \"As of October 2026\", re-checked 2026-11-15)",
 notes="Independent; not affiliated with Substack. Access comes via a paid subscription to the creator's Substack.")
add("StackContacts Studio","https://finntropy.gumroad.com/l/stackcontacts_studio","analytics",
 "$99 one-time, including 12 months of updates and email support (it keeps working after that; renewing for new versions is optional). Refund within 30 days if it can't sync your publication or connect to Claude Desktop after following the install guide.",
 "Writers who also sell on Gumroad, keep a Kit list or run a Skool community and want to see who their readers, buyers and members are in one place",
 "A local audience database for Substack: a Chrome extension copies your subscribers, Notes, posts, comments, DMs and (optionally) Gumroad sales, Kit list, Buffer/Blotato posts and Skool community to your own computer, matches people across them by email, and shows who's waiting on a reply, who's drifting and which Notes bring subscribers. Claude Desktop drafts replies, DMs and scheduled Notes, and nothing posts until you approve the exact preview. Strong if your readers and buyers live in different places; overkill if you only use Substack. It needs an Apple Silicon Mac or Windows 11 PC plus Claude Desktop (paid plan recommended), works through your logged-in Substack session, and is a one-developer tool that's only weeks old, so expect frequent updates.",
 substack_specific=True, free_plan=False, verified=V34,
 pricing_source="official Gumroad product page (finntropy.gumroad.com/l/stackcontacts_studio, v1.24.0, 4 ratings; $99 one-time re-checked 2026-11-27, unchanged) + maker's Nov 1, 2026 post (finntropy.substack.com/p/every-creator-needs-a-scotty)",
 notes="Made by Finn Tropy (Finn'sights), an independent developer; not affiliated with Substack. Error reports and feature usage go to PostHog (not your content), and you can turn that off. Gumroad, Kit, Buffer and Blotato connections are read-only. Intel Macs aren't supported.")
add("Substack Control Center","https://finntropy.gumroad.com/l/substack_control_center","analytics",
 "$25 one-time (Chrome extension; lifetime updates; 30-day money-back). Also available in a $89 Growth Bundle with Substack Pro Studio.",
 "Writers who want a cheap, one-tab dashboard for net adds, churn, MRR and which posts or Notes drive signups, without a monthly subscription",
 "A focused analytics Chrome extension (170+ writers have bought it, per its Gumroad page on Dec 22, 2026; 165 sales when we checked on Nov 6): net-adds heatmap, MRR/ARR cards, a hit list for posts and Notes, acquisition by channel and CSV export, including custom-domain publications. It is a one-developer tool that reads through your logged-in Substack session, so treat it as a dashboard on top of Substack's own stats rather than a second source of truth, and prefer CSV export when you need numbers you can keep.",
 substack_specific=True, free_plan=False, verified=V16,
 pricing_source="official Gumroad product page (finntropy.gumroad.com/l/substack_control_center, $25, 11 ratings, 165 sales; re-checked 2026-12-22: $25 unchanged, page now says '170+ Substack writers have bought it', download version 1.2.0)",
 notes="Made by Finn Tropy (Finn'sights), independent, not affiliated with Substack. Separate from StackContacts Studio and Substack Pro Studio.")

add("Substack Insights","https://chromewebstore.google.com/detail/substack-insights-unoffic/bmeapnigmgnaccpcfgpmifahhddhhihc","analytics",
 "Free for publications under 1,000 subscribers. Above that, the price is unclear: its Chrome Web Store listing says Pro $19.99/month, while its website said $9.99 one-time when we last loaded it (2026-10-31). Confirm in the extension before paying.",
 "Not recommended for new installs: its maker's expired domain no longer resolves; PlotStack is the alternative",
 "Not recommended for new installs. Substack Insights' website has been unreachable since Nov 24, 2026 (40th day on Jan 2, 2027). From Nov 28 its domain showed a Namecheap page saying the registration expired; on Dec 28, Dec 29, Dec 30 and Dec 31, 2026 and Jan 1 and Jan 2, 2027 the domain no longer resolved, and the domain registry listed it in a redemption period. The maker's support email is on that expired domain. The Chrome extension is still listed and installable (v1.0.0, not updated since March 10, 2026, 2 ratings, 40 users on Jan 1, 2027): it ranks your posts and Notes and exports a CSV, analyzing data in your browser without posting anything. It's free under 1,000 subscribers, and its two price listings for larger publications disagree. Don't pay for Pro. Use PlotStack, a free alternative, instead. We keep this listing for readers who already have the extension installed.",
 substack_specific=True, free_plan=True, verified=V55, pricing_source="Chrome Web Store listing (checked 2026-11-25 through 2026-12-18, unchanged: 'Free for publications under 1,000 subscribers', 'Pro plan ($19.99/month) for publications with 1,000+ subscribers', offers in-app purchases) + substackinsights.com pricing section (last loaded 2026-10-31: $9.99 one-time)",
 notes="Independent; its Chrome Web Store listing says it is not affiliated with Substack. substackinsights.com did not load on 2026-11-24, 2026-11-25, 2026-11-26 or 2026-11-27 (its DNS name servers were not responding). On 2026-11-28 the bare domain still did not load and www.substackinsights.com showed a Namecheap page saying the domain registration has expired, so the maker's site looks abandoned for now. Because of that, this listing now points to the extension's Chrome Web Store page (Substack Insights (Unofficial), v1.0.0, updated Mar 10, 2026, 5.0 from 2 ratings, 52 users), which is still live (re-checked 2026-11-29: same version, price text and 2 ratings; 49 users, down from 52; re-checked 2026-11-30: unchanged except 48 users; site still on the expired-domain page, seventh day; re-checked 2026-12-02: same version, price text and 2 ratings, 48 users; site still on the expired-domain page, ninth day; re-checked 2026-12-03: same version, price text and 2 ratings, 49 users; www and the bare domain both show the Namecheap expired-registration page, tenth day of the site being down; re-checked 2026-12-04: same version, price text and 2 ratings, 50 users; both addresses still on the expired-registration page, 11th day; re-checked 2026-12-06: same version 1.0.0, updated March 10, 2026, same price text and 2 ratings, 49 users; www and the bare domain still show the Namecheap expired-registration page, 13th day; re-checked 2026-12-08: same version 1.0.0, updated March 10, 2026, same price text and 2 ratings, 48 users; www and the bare domain still on the Namecheap expired-registration page, 15th day; re-checked 2026-12-10: same version 1.0.0, updated March 10, 2026, same price text and 2 ratings, 48 users; www and the bare domain still on the Namecheap expired-registration page, 17th day; re-checked 2026-12-11: same version 1.0.0, updated March 10, 2026, same price text and 2 ratings, 49 users; www and the bare domain still on the Namecheap expired-registration page, 18th day; re-checked 2026-12-12: same version 1.0.0, updated March 10, 2026, same price text and 2 ratings, 48 users; www and the bare domain still on the Namecheap expired-registration page, 19th day; re-checked 2026-12-13: same version 1.0.0, updated March 10, 2026, same price text and 2 ratings, 48 users; www and the bare domain still on the Namecheap expired-registration page, 20th day; re-checked 2026-12-14: same version 1.0.0, updated March 10, 2026, 2 ratings, 48 users; www and the bare domain still on the Namecheap expired-registration page, 21st day; re-checked 2026-12-15: same version 1.0.0, same price text and 2 ratings, 48 users, extension still installable; www and the bare domain still on the Namecheap expired-registration page, 22nd day; re-checked 2026-12-17: same version 1.0.0, updated March 10, 2026, 2 ratings, 48 users; 24th day; re-checked 2026-12-18: same version 1.0.0, updated March 10, 2026, 2 ratings, 46 users; substackinsights.com still serves the Namecheap parked/expired-domain page, 25th day; re-checked 2026-12-21 (about 5:53 AM CT): Chrome Web Store same version 1.0.0, updated March 10, 2026, 2 ratings, 48 users; substackinsights.com and www.substackinsights.com both return 200 but show the Namecheap 'Domain registration has expired' page, 28th day; re-checked 2026-12-22 (about 5:47 AM CT): Chrome Web Store same version 1.0.0, updated March 10, 2026, 2 ratings, 48 users; substackinsights.com and www both still show the Namecheap 'Domain registration has expired' page, 29th day. We keep it listed because the extension itself is still live in the Chrome Web Store, but we steer readers to PlotStack). The listing's support email is on the expired substackinsights.com domain, so support may not reach the maker. Re-checked 2026-12-27 (about 5:52 AM CT): substackinsights.com and www both still show the Namecheap 'Domain registration has expired' page, 34th day. Chrome Web Store still lists the extension as installable, updated March 10, 2026, 2 ratings, 41 users. Re-checked 2026-12-28 (about 5:55 AM CT): substackinsights.com and www no longer show the Namecheap expired-registration page and don't load; Google and Cloudflare public DNS returned NXDOMAIN, and Verisign's registry record showed the domain in redemption period (last changed Dec 27, 2026, about 2:14 PM CT), 35th day. Chrome Web Store still lists the extension as installable, updated March 10, 2026, 2 ratings, 41 users. Re-checked 2026-12-29 (about 5:52 AM CT): substackinsights.com and www still don't load; Google and Cloudflare public DNS returned NXDOMAIN, and Verisign's registry record still showed the domain in redemption period, 36th day. Chrome Web Store still lists the extension as installable, updated March 10, 2026, 2 ratings, 41 users. Re-checked 2026-12-30 (about 5:55 AM CT): substackinsights.com and www still don't load; Google and Cloudflare public DNS returned NXDOMAIN, and Verisign's registry record still showed the domain in redemption period, 37th day. Chrome Web Store still lists the extension as installable, updated March 10, 2026, 2 ratings, 42 users. Re-checked 2026-12-31 (about 5:51 AM CT): substackinsights.com and www still don't load; Google and Cloudflare public DNS returned NXDOMAIN, and Verisign's registry record still showed the domain in redemption period, 38th day. Chrome Web Store still lists the extension as installable, updated March 10, 2026, 2 ratings, 39 users. Re-checked 2027-01-01 (about 5:58 AM CT): Google public DNS returned NXDOMAIN for substackinsights.com, and Verisign's registry record still showed the domain in redemption period, 39th day. Chrome Web Store still lists the extension as installable, 2 ratings, 40 users. Re-checked 2027-01-02 (about 5:48 AM CT): Google public DNS returned NXDOMAIN for substackinsights.com, and Verisign's registry record still showed the domain in redemption period, 40th day. Chrome Web Store URL returned HTTP 200.")
add("PlotStack","https://chromewebstore.google.com/detail/plotstack-%E2%80%94-newsletter-an/odcgiilenioilmnaimbcaamocnmhhaib","analytics",
 "Free. No paid tier or in-app purchases listed; its maker says his newsletter tools are free and will stay free.",
 "Writers who want Substack's stats, growth, posts and Notes numbers in one local dashboard, with CSV and PNG exports",
 "A free, read-only Chrome dashboard that pulls together what Substack spreads across several screens (subscribers, open rate, acquisition sources, cohort retention, per-post and per-Note stats, attributed signups) and points out what stands out compared with your own past numbers. No account and no server: data stays in your browser, and paid and revenue figures are hidden by default. It reads Substack's undocumented internal endpoints through your logged-in session and syncs once a day in the background, it doesn't support custom domains yet, and it's a very new one-person project with no Chrome Web Store ratings yet, so expect breakage when Substack changes things.",
 substack_specific=True, free_plan=True, verified=V55,
 pricing_source="Chrome Web Store listing (v1.6.0, updated Oct 24, 2026, 17 users; no in-app purchases listed; re-checked 2026-12-18, unchanged) + privacy policy (sotoplatero.github.io/plotstack/privacy/) + public source at github.com/sotoplatero/plotstack + maker's Sept 18, 2026 post (sotoplatero.substack.com/p/sistema-operativo: 'Las cuatro son gratis y van a seguir siéndolo')",
 notes="Made by Damian Soto (Objeto Brillante); independent, not affiliated with Substack. Interface in English or Spanish; *.substack.com publications only. Source is public on GitHub (no license file at time of checking).")
add("Substack Enhanced Stats","https://chromewebstore.google.com/detail/substack-enhanced-stats/dcakclmjodnmmpmchlpfmggkoopfabda","analytics",
 "Free (no in-app purchases listed on its Chrome Web Store page).",
 "Writers who want to know whether their last post reached more people than usual, without another dashboard",
 "A tiny free, read-only Chrome extension that answers one question: did your last post reach more people than your own recent baseline? It compares openers and clickers, as counts of people, with the median of the ten posts before it, and also shows your last 90 days against the 90 before and the six posts that beat their baseline most in the past year. Counts are a fair fix for open rate, which can slide as a list grows even when more people are reading. It has no account and no server: its listing says it makes two read-only requests to Substack's own API using your logged-in session and writes nothing to Substack. It is small (v2.0, updated September 8, 2026, 41 users, one rating when we checked), so treat it as a quick second opinion next to Substack's own Stats; PlotStack is the free pick if you want a fuller dashboard.",
 substack_specific=True, free_plan=True, verified=V48,
 pricing_source="Chrome Web Store listing (Substack Enhanced Stats, v2.0, updated Sep 8, 2026, 41 users, 5.0 from 1 rating; no in-app purchases listed; developer discloses it will not collect or use your data), checked 2026-12-11",
 notes="Developer contact on the listing is at infusedata.io (the site showed a bot-check page when we tried to load it); independent, not affiliated with Substack. Chrome extension. Works for every publication you administer, including custom domains; results are cached in your browser for six hours.")
add("NoteStack","https://notestack.stacktreelabs.com/","analytics",
 "Free with every install: Notes analytics (every Note ranked by the subscribers it brought, best-time heatmap, Note types, trends, insights, CSV export) plus 11 free tools, no plan or trial needed. Starter $8/mo or $60/yr (7-day free trial; adds Subscriber Sources, scheduler capped at 7 new Notes/mo, Spy Mode 30 profiles/mo, media kit); Pro $12/mo or $99/yr (no caps, adds AI Ghostwriter and Post Coach).",
 "Notes-first writers who want subscriber-conversion rankings, best-time heatmaps and a scheduler in one extension",
 "Now the easiest Notes analytics to try: the ranking-by-subscribers dashboard and heatmap are free, with data kept in your browser. Pay for Starter only if you want the free and paid split per Note (Subscriber Sources) or its scheduler, which hands queued Notes to Substack's own scheduler. The AI features send your Notes text to its server and Anthropic. Skip the Ghostwriter if your voice is the product.",
 substack_specific=True, free_plan=True, verified=V33, pricing_source="official site (notestack.stacktreelabs.com/pricing and home page FAQ, re-checked 2026-11-26: new free tier 'Free with every install. No plan and no trial needed'; Starter $8/mo or $60/yr, Pro $12/mo or $99/yr unchanged)",
 notes="Made by StackTree Labs; independent, not affiliated with Substack. Changed since 2026-11-01: the Notes analytics moved to a free tier, and its FAQ now says scheduled Notes are handed to Substack's own scheduler so they post with Chrome closed.")
add("NotesIQ","https://www.notesiq.app/","analytics",
 "$4.99 one-time for lifetime access (analytics, scheduler, competitor lookups); 7-day money-back guarantee.",
 "Writers who want a cheap, one-time-payment Notes dashboard with a best-time heatmap and a weekly queue",
 "The cheapest Notes analytics extension we've found, and it keeps data in your browser with no account. Very new (v1.0.3, launched Sept 2026, no Chrome Web Store ratings yet) from a solo developer, and its price has already changed since launch, so treat it as an inexpensive experiment. Scheduling publishes through Substack's own composer in your logged-in session.",
 substack_specific=True, free_plan=False, verified=V33, pricing_source="official site (notesiq.app pricing section and FAQ, re-checked 2026-11-26: $4.99 lifetime, unchanged; matches its Chrome Web Store listing)",
 notes="Independent; its site says it is not affiliated with Substack. Launch listings in Sept 2026 quoted $19 lifetime plus a $9/mo AI add-on; the current site and store listing say $4.99 lifetime.")

# ---------- Cross-posting & social ----------
add("Typefully","https://typefully.com/","social",
 "Free (10 posts/mo, 1 social set; Substack Notes included); Creator $99/yr (annual billing only); Business $18 per social set/mo billed yearly.",
 "X-first writers who also want to post to LinkedIn, Threads, Bluesky and Substack Notes",
 "A polished writing-first scheduler that now publishes and schedules Substack Notes on every plan, including free. It handles Notes only (no long-form posts, no video in Notes), and its paid analytics are for X, so it suits writers who start on X or LinkedIn more than Notes-first writers.",
 pricing_source="official site (typefully.com/pricing, rendered page; Substack support per typefully.com/changelog/substack-notes and Typefully Help Center \"Publish and Cross-Post to Substack Notes\"; free plan (10 posts/mo, 1 social set) and Substack on the platform list re-checked 2026-11-17, paid prices render client-side and weren't readable that day)", free_plan=True, verified=V24)
add("Buffer","https://buffer.com/","social",
 "Free (up to 3 channels, 10 scheduled posts per channel at a time); Essentials $5/channel/mo billed yearly ($6 monthly); Team $10/channel/mo billed yearly ($12 monthly).",
 "Scheduling Notes alongside every other social channel from one calendar",
 "Reliable and affordable, and its free plan includes Substack Notes scheduling. The best default if you post to several networks.",
 free_plan=True, verified=V57, pricing_source="official site (buffer.com/pricing.md re-checked 2026-12-15: Free up to 3 channels, 10 scheduled posts per channel; Essentials $6/mo monthly or $5/mo yearly per channel, Team $12 or $10, unchanged; re-checked 2026-11-27: 1-10 channels unchanged, volume discounts from 11 channels; buffer.com/pricing re-checked 2026-11-11 for free plan and yearly per-channel prices; earlier also its machine-readable buffer.com/pricing.md; Substack Notes support per buffer.com/substack)")
add("Eden","https://eden.so/","social",
 "Free forever (100 saved items, no social scheduling). Creator Starter $25/mo billed yearly ($299/yr) or about $29/mo month-to-month; Pro $66/mo billed yearly ($790/yr) or about $79/mo month-to-month; Max $167/mo billed yearly ($1,999/yr) or about $199/mo month-to-month. Separate Personal library plans from $7.50/mo billed yearly. Social scheduling (including Substack) starts on Starter.",
 "Writers who want one queue for Substack Notes and articles plus X, LinkedIn, Threads and other networks, with research and AI in the same workspace",
 "The rare cross-platform scheduler that treats Substack as first-class: it hands most Notes and articles to Substack's native scheduler so they publish with your devices off (reply threads still post live and need Chrome or the Eden Mac app near the slot). Useful if Notes are one channel among several and you also want research/AI. Overkill and pricey if you only need Substack Notes — Substack's free built-in scheduler, Buffer's free plan, or a Substack-only batch tool will do more for less.",
 free_plan=True, verified=V53, substack_specific=False,
 pricing_source="official site (eden.so/pricing annual and monthly figures; schema offers list monthly Starter $29 / Pro $79 / Max $199; re-checked 2026-12-16: Personal $7.50/mo billed $90/yr, Starter $299/yr, Pro $790/yr, Max $1,999/yr and free plan with 100 saved items unchanged; the page still shows a Black Friday sale banner) + Eden Help: Schedule Substack notes and articles (eden.so/help/scheduling/substack-scheduling/)",
 notes="Independent; not affiliated with Substack. Free plan does not include social scheduling per the pricing comparison table.")
add("Hypefury","https://hypefury.com/","social",
 "Flexible $6/mo per platform ($60/yr each); Creator $19/mo ($190/yr) for all 6 platforms; Pro $39/mo ($390/yr) adds team seats and social listening. Every plan starts with a 7-day Creator trial, no card. No free plan.",
 "Scheduling and cross-posting to Bluesky, Threads, LinkedIn, Instagram, Facebook and TikTok",
 "Hypefury no longer supports X, so it's now a scheduler for six platforms (Instagram, Facebook, Threads, LinkedIn, TikTok and Bluesky), with auto first comments (Autoplugs), Instagram auto-DMs and an engagement builder. Creator is the cheapest flat price once you post to 4 or more platforms. Substack Notes isn't on its platform list, so pair it with Substack's own scheduler.",
 aff=True, aff_url="https://hypefury.com/affiliate", free_plan=False, verified=V54, pricing_source="official site (hypefury.com/pricing on 2026-11-11, re-checked 2026-12-17 unchanged: Flexible $6/platform ($60/yr), Creator $19 ($190/yr), Pro $39 ($390/yr), prices in USD excluding VAT, 7-day Creator trial, 'No card needed'; platforms Instagram, Facebook, Threads, LinkedIn, TikTok and Bluesky)")
add("Taplio","https://taplio.com/","social",
 "Starter $39/mo monthly or $32/mo billed yearly ($384/yr); Growth $69/mo or $49/mo billed yearly ($588/yr); Pro $199/mo or $149/mo billed yearly ($1,788/yr). 7-day free trial with every Pro feature and limited AI use; the paid plan starts when the trial ends or as soon as you hit the AI limit. No free plan; its Chrome extension for LinkedIn works without a plan.",
 "Writers growing a professional audience on LinkedIn",
 "Effective for LinkedIn but expensive. Only worth it if LinkedIn is a primary acquisition channel; if you share a post or two a week, LinkedIn's own free scheduler (up to 3 months ahead) does the job. Its automation features (auto-DMs, automated connection requests) are best left off: LinkedIn's User Agreement bans bots and unauthorized automated methods for adding contacts and sending messages, and you want your LinkedIn presence to sound like you.",
 aff=True, aff_url="https://taplio.com/affiliates", free_plan=False, verified=V54, pricing_source="official site (taplio.com/pricing plan cards and FAQ, re-checked 2026-12-17: Starter $39 monthly, yearly card '$32' with '$384 billed yearly'; Growth $69 / $49 '$588 billed yearly'; Pro $199 / $149 '$1,788 billed yearly'; trial 'Every Pro feature during the free trial, with limited AI usage'. The 30-day money-back guarantee listed on 2026-11-11 no longer appears on the page, so it was removed)")
add("Repurpose.io","https://repurpose.io/","social",
 "Free plan ($0, no card: 1 connected account per platform, 10 posts repurposed free, 30 days of analytics, a link-in-bio page); Starter $35/mo or $350/yr; Pro $79/mo or $790/yr; Agency from $179/mo or $1,790/yr (25 clients, custom pricing above that). Prices in USD.",
 "Automatically distributing video and podcast clips across platforms",
 "Saves real time if you make video or audio and post clips to several networks. Pure text writers don't need it, and it doesn't post to Substack itself. The new free plan is enough to test whether automatic cross-posting fits your routine before paying.",
 aff=True, aff_url="https://repurpose.io/become-an-affiliate/", free_plan=True, verified=V50,
 pricing_source="official site (repurpose.io/pricing, re-checked 2026-11-27: new Free plan card; Starter yearly now $350; Pro and Agency unchanged; re-checked 2026-11-28, 2026-11-29 and 2026-11-30, unchanged; re-checked 2026-12-01: Free plan card now says 10 posts, paid prices unchanged; re-checked 2026-12-02, 2026-12-03, 2026-12-04 and 2026-12-06, unchanged; re-checked 2026-12-13 and 2026-12-14: Free 10 posts, Starter $350/yr, Pro $790/yr, Agency $1,790/yr, unchanged, no banner)",
 notes="Changed 2026-11-27: the pricing page now shows a Free plan; on 2026-12-01 its card says 10 posts repurposed free (it said 20 earlier). Its Black Friday $7 first-month offer was advertised to end Monday night (Nov 30, 2026); on 2026-12-01 the banner showed a Cyber Monday deal of $3 for the first month, still saying it ends Monday night (unchanged on 2026-12-02). On 2026-12-03 the banner was gone and no first-month discount was shown; still none on 2026-12-04 or 2026-12-06, so assume the prices above. The page's FAQ text still mentions a 14-day free trial and a $349 Starter yearly price, while the plan card says $350.")
add("Metricool","https://metricool.com/","social",
 "Free: 1 brand, up to 20 scheduled posts a month, 30 days of analytics, all networks except LinkedIn and X. Starter from $20/mo billed yearly or $25 monthly (5 brands, unlimited publishing, LinkedIn, analytics history); Advanced from $53/mo yearly ($67 monthly). X is a paid add-on on every plan. USD prices; euro prices shown in Europe.",
 "Writers who share each post to Bluesky, Threads, Instagram or Facebook and want a free scheduler with analytics",
 "A solid free option if your readers are on Bluesky, Threads, Instagram or Facebook: 20 scheduled posts a month covers sharing a weekly post to four or five networks, with analytics for each. Buffer's free plan (3 channels, 10 queued posts each) is the closest alternative. The limits matter: the free plan leaves out LinkedIn, X needs a paid add-on, and Substack isn't among its networks, so Notes still go through Substack's own scheduler. If LinkedIn or X is your main channel, Buffer or Typefully fits better.",
 free_plan=True, verified=V40,
 pricing_source="official site (metricool.com/pricing, USD toggle, annual and monthly, checked 2026-12-03: Free $0 with 1 brand, 20 posts/mo, 30 days of analytics, networks except LinkedIn and Twitter; Starter from $20/mo yearly or $25/mo monthly for up to 5 brands, $36/$45 for 10; Advanced from $53/$67; footnotes: Twitter/X add-on required)",
 notes="Made by Metricool (Spain). Its pricing page's network table lists Facebook, Instagram, Threads, Bluesky, Pinterest, TikTok, YouTube, Twitch, Google Business Profile and a web/blog connection on the free plan, LinkedIn from Starter and X as an add-on; Substack isn't listed.")

# ---------- Design ----------
add("Canva","https://www.canva.com/","design",
 "Free; Pro US$144/yr for one person (before tax).",
 "Header images, social graphics, Notes images and simple brand kits",
 "The default design tool for newsletter writers. The free plan covers most needs.",
 aff=True, aff_url="https://www.canva.com/affiliates/", free_plan=True, verified=V54, pricing_source="official site (canva.com/pricing, re-checked 2026-12-17: Pro yearly price data USD 144 for one person, unchanged)",
 notes="Affiliate: Canva Help Center page 'Become a Canva affiliate through the Canvassador Program'.")
add("Figma","https://www.figma.com/","design",
 "Free Starter; Professional full seat $16/mo.",
 "Custom visual systems, templates and detailed design work",
 "More power than most writers need. Pick it if you already know it or want pixel-level control.",
 free_plan=True, verified=V54, pricing_source="official site (figma.com/pricing, re-checked 2026-12-17: Starter free; Professional full seat $16/mo, unchanged)")
add("Kittl","https://www.kittl.com/","design",
 "Free plan; Pro $19/mo or $168/yr ($14/mo billed yearly); Expert $49/mo or $468/yr ($39/mo billed yearly); Max $85/mo or $780/yr ($65/mo billed yearly) (USD, US prices as shown on Kittl's live pricing cards). Prices vary by country; confirm at checkout.",
 "Typography-heavy graphics and AI-assisted illustrations",
 "A stylish Canva alternative with great type tools. Kittl's site is inconsistent on the free plan's license: the pricing FAQ says free is for personal use only (no commercial rights), while the live Free card lists a 'Full commercial license'. Check Kittl's license terms before any commercial use; if your Substack earns money, assume you need Pro (which includes a commercial license) until Kittl clarifies.",
 free_plan=True, verified=V21, pricing_source="official site (kittl.com/pricing live cards for US visitors, and the FAQ license section, re-checked 2026-11-13)")
add("Coolors","https://coolors.co/","design",
 "Free forever (with ads): palettes up to 5 colors, 10K+ ready color schemes, save up to 10 palettes, 1 project and 1 collection. Pro from $3/mo (per Coolors' own upgrade prompt) adds no ads, up to 10 colors, unlimited saves, palette contrast checks and Coolors AI (3,000 credits/mo).",
 "Picking one consistent color palette for headers, Notes images and your site",
 "A fast, free way to stop re-deciding colors every week: generate or browse a palette, then reuse the hex codes in Canva, Kittl or Substack's new website editor. The free plan is enough for one newsletter brand; Pro is mostly about removing ads and saving more.",
 free_plan=True, verified=V25,
 pricing_source="official site (coolors.co/pricing plan features and FAQ; the card's monthly price renders client-side, so the Pro price is from the page's own '$3/mo' upgrade prompt; third-party trackers list $3/mo billed yearly)")
add("Squoosh","https://squoosh.app/","design",
 "Free. Open-source (Apache 2.0) web app from Google Chrome Labs; no account or paid plan.",
 "Shrinking header and in-post images before you upload them",
 "A quick, free last step for multi-megabyte screenshots and photos: drop an image in, compare before and after with a slider, pick a format and quality, then save. Compression runs in your browser, so images aren't uploaded to a server (the app does use Google Analytics for basic visit data and file-size numbers). One image at a time, so it's not for bulk jobs.",
 free_plan=True, verified=V26,
 pricing_source="official site (squoosh.app: 'Images never leave your device since Squoosh does all the work locally') + github.com/GoogleChromeLabs/squoosh README (privacy section) and LICENSE (Apache 2.0), checked 2026-11-19")
add("Unsplash","https://unsplash.com/","design",
 "Free to use under the Unsplash License (commercial use allowed, no attribution required). Optional paid Unsplash+ subscription for exclusive images under a separate license.",
 "Free, high-quality photos for post headers",
 "The go-to free photo library. Popular images show up everywhere, so crop or edit them to stand out. Credit the photographer anyway: it's appreciated, though not required.",
 free_plan=True, verified=V27, pricing_source="official site (unsplash.com/license re-checked 2026-11-20: free, commercial use allowed, attribution appreciated but not required; unsplash.com/plus/license; Unsplash Help Center license articles re-checked 2026-12-05, unchanged)",
 notes="The license doesn't allow selling images without significant modification. Unsplash+ images have their own license (for example, no use in AI or machine-learning training).")
add("Pexels","https://www.pexels.com/","design",
 "Free. Every photo and video on Pexels can be downloaded and used for free under the Pexels License; no paid plan.",
 "Free stock photos and short videos for post headers and social previews, as an alternative to Unsplash",
 "A second free photo library worth checking when Unsplash's popular shots feel overused. The license explicitly lists newsletters as an allowed use, you can edit the images, and credit is appreciated but not required. The rules to remember: don't show identifiable people in a bad or offensive light, don't imply that people or brands in a photo endorse you, and don't use a photo as part of your logo or business name.",
 free_plan=True, verified=V27,
 pricing_source="official site (pexels.com/license, checked 2026-11-20: allowed and not-allowed uses, 'newsletter' listed among online use cases)",
 notes="Pexels also doesn't allow selling unaltered copies (for example as prints) or redistributing its images on other stock or wallpaper sites.")
add("Photopea","https://www.photopea.com/","design",
 "Free to use for any purpose, with ads. Optional Premium removes ads: a one-time payment for a set period (for example 90 days) that doesn't auto-renew; current prices are shown in the Account window after you log in.",
 "Editing a header or social image in a Photoshop-style editor in your browser, including opening PSD files",
 "The closest free thing to Photoshop for fixing one image: layers, masks, text, adjustments and PSD support, all in a browser tab. Files are processed on your own device and aren't uploaded. The interface assumes some Photoshop know-how, so if you just want a template, Canva is quicker. The free version shows ads; Premium only removes them.",
 free_plan=True, verified=V28,
 pricing_source="official site (photopea.com, photopea.com/privacy.html terms of use, photopea.com/api/accounts; checked 2026-11-21. Premium price is only shown inside the editor's Account window, so not listed here)",
 notes="Photopea's terms say your work belongs to you and you don't have to credit Photopea.")
add("Excalidraw","https://excalidraw.com/","design",
 "Free and open source (MIT license), including 10 AI text-to-diagram requests a day; optional Excalidraw+ at $6/user/mo (14% off billed annually) with a 14-day free trial and 100 AI requests a day.",
 "Quick hand-drawn-style diagrams and process sketches to drop into posts",
 "The fastest way to turn a paragraph of explanation into a simple diagram: draw boxes and arrows, export a PNG, and add it to your post like any image. The free web app saves drawings in your browser's storage, which can be cleared, so save a file of anything you'll want to edit later.",
 free_plan=True, verified=V43, pricing_source="official site (plus.excalidraw.com/pricing, re-checked 2026-12-06: Plus $6/user/mo, annual saves 14%, AI requests 10 a day free / 100 a day Plus) + github.com/excalidraw/excalidraw README",
 notes="Exports PNG, SVG and an open .excalidraw file. For Substack, add the exported PNG to your post as an image.")
add("Napkin AI","https://www.napkin.ai/","design",
 "Free forever (500 AI credits a week, about 1 credit per word you turn into a visual; PNG and PDF export; Napkin branding on visuals). Plus $9/person/mo billed yearly or $12 monthly (10,000 credits a month, SVG and PPT export, removes branding); Pro $22 yearly or $30 monthly (30,000 credits). Prices in USD.",
 "Turning a paragraph or list into a clean diagram, flowchart or chart for a post without drawing it yourself",
 "Paste a passage, select it, and Napkin suggests diagrams you can edit and export as a PNG to add to your post like any image. Faster than drawing boxes by hand when you mostly need a tidy visual of an idea you've already written. The free plan's weekly credits cover a few visuals per post, but its images carry Napkin branding; Plus removes it. Self-serve accounts may have anonymized interaction data used to improve its AI unless you opt out in Account Settings. For hand-drawn sketches you control fully, Excalidraw is free.",
 free_plan=True, verified=V43, pricing_source="official site (napkin.ai/pricing plan cards, yearly and monthly prices, and FAQ, checked 2026-12-06)",
 notes="No Substack integration; export a PNG and upload it to your post. Napkin's pricing FAQ says annual billing saves 25% and that you can opt out of AI training in Account Settings.")
# remove.bg removed 2026-12-05: closed Dec 1, 2026; www.remove.bg now 301-redirects to Canva's Background Remover (utm_campaign=remove_bg_sunsetting), /api to Leonardo.ai docs.
add("Grammarly","https://www.grammarly.com/","editing",
 "Free (includes 100 AI prompts/mo); Pro from $12/mo with a free trial (2,000 AI prompts/mo, full-sentence rewrites, tone adjustments, plagiarism and AI-text detection).",
 "Catching typos and clarity issues everywhere you write, including the Substack editor",
 "The free browser extension is worth installing. Pro's rewrites can flatten your voice, so accept suggestions selectively.",
 aff=True, aff_url="https://www.grammarly.com/affiliates", free_plan=True, verified=V50, pricing_source="official site (grammarly.com/plans, re-checked 2026-11-26 and 2026-12-13 in USD: Free 100 AI prompts/mo, Pro $12 with 2,000 prompts/mo and a 14-day free trial, unchanged) + grammarly.com/browser + grammarly.com/ai-detector (free AI detector, checked 2026-12-13)")
add("Pangram","https://www.pangram.com/","editing",
 "Free plan: 20 checks a day after signing up. Individual $20/mo (7-day free trial; Pangram says you save $60 a year billed annually): up to 300,000 words a month, similarity detection, browser extension, Google Docs and Gmail add-ons, $10 of API credits. Professional $65/mo (5x the scans, $200 of API credits). Prices plus tax.",
 "Checking a draft, guest post or pitch for AI-written text with the same detector Substack uses",
 "Substack's Scan for AI text runs on Pangram, so this is the score your readers see. You don't need to pay to check your own posts: the Publish page of every Substack draft can scan it for free, and Pangram's free plan covers 20 checks a day. The $20 plan only makes sense if you edit guest posts or screen a lot of pitches. Treat any score as an estimate, not proof, and if a post you wrote yourself gets flagged, report it as a detection error.",
 free_plan=True, verified=V50,
 pricing_source="official site (pangram.com/pricing, Individual and Professional cards, and the pangram.com FAQ 'Is Pangram's AI detector free?', checked 2026-12-13) + Substack Help Center 'How can I detect AI on Substack?' (updated Oct 26, 2026)",
 notes="Independent company; not affiliated with StackKit. Substack's Scan for AI text (launched July 21, 2026) uses Pangram on posts and Notes published on or after that date, in the Substack Reader on the web and the iOS app (Android coming soon), and not on emails, custom domains, audio or video. Writers can add a 'How I make this' statement in Settings and disable detection per post or Note.")
add("Hemingway Editor","https://hemingwayapp.com/","editing",
 "Free web editor; Editor Plus (AI rewrites) Individual 5K $8.33/mo billed annually ($100/yr) or Individual 10K $12.50/mo billed annually ($150/yr); desktop app $19.99 one-time (no AI features). Editor Plus has a 2-week free trial, no card required.",
 "Making dense posts easier to read",
 "The free web version does the core job (highlighting long and passive sentences). Most writers don't need Plus.",
 free_plan=True, verified=V33, pricing_source="official site (hemingwayapp.com/hemingway-editor-plus and /desktop, re-checked 2026-11-26: $100/yr and $150/yr plans, desktop $19.99, unchanged; the old /pricing page now returns 404)")
add("ProWritingAid","https://prowritingaid.com/","editing",
 "Free (500 words at a time, 2 runs per report a day, 10 Rephrases a day); Premium $10/mo billed yearly ($120) or $30/mo monthly; Premium Pro $12/mo billed yearly ($144) or $36/mo monthly. Lifetime Premium $399 or Premium Pro $699 (one-time). 3-day money-back guarantee on yearly and lifetime plans.",
 "Deep style reports for long-form and fiction writers",
 "More thorough reports than Grammarly. Worth trying if you write long essays or serialized fiction.",
 aff=True, aff_url="https://prowritingaid.com/affiliates", free_plan=True, verified=V50, pricing_source="official site (prowritingaid.com/pricing, re-checked 2026-11-21, 2026-11-25, 2026-11-27, 2026-11-28, 2026-11-29, 2026-11-30 and 2026-12-01: regular prices unchanged; Black Friday sale shown, renamed Cyber Monday sale on 2026-11-30 and Cyber Week sale on 2026-12-01; re-checked 2026-12-02: same, now with a countdown to Thu Dec 3 23:59 PT; re-checked 2026-12-03 morning: sale prices still shown, same end time; re-checked 2026-12-04: sale gone, regular prices shown: yearly $120/$144, monthly $30/$36, lifetime $399/$699; re-checked 2026-12-06: unchanged, no sale banner; re-checked 2026-12-13 and 2026-12-14: yearly $120/$144, monthly $30/$36, lifetime $399/$699, unchanged; the og:title still says 'Sale Now On' but no sale prices are shown) + prowritingaid.com/integrations",
 notes="Its Black Friday / Cyber Week sale (yearly Premium $60, Premium Pro $72, lifetime $199.50 / $349.50) ended Thu Dec 3, 2026 at 23:59 PT; on 2026-12-04 the pricing page showed regular prices only, with no sale banner or countdown.")
add("Headline Studio","https://coschedule.com/headline-studio","editing",
 "Free Basic plan with 10 credits a month (headline scoring and idea generation). Premium from $4/mo or $29/yr for 25 credits, up to $34/mo or $299/yr for unlimited; unused credits don't carry over.",
 "Scoring and brainstorming post titles, which on Substack double as your email subject line",
 "A quick second opinion on a title: it scores word balance and sentiment, and has an email subject line mode. The score rewards formula (power words, emotional words), so treat it as a prompt to write a few more options, not a rule, and keep your own voice. The free 10 credits a month cover a few posts, since the maker says most creators use 2 to 4 credits per piece.",
 free_plan=True, verified=V52,
 pricing_source="official site (coschedule.com/headline-studio/pricing, checked 2026-11-21: plan card plus the page's credit-slider price table; re-checked 2026-12-15: Basic 10 credits free, slider table unchanged from 25 credits $4/mo or $29/yr up to Unlimited $34/mo or $299/yr)",
 notes="Made by CoSchedule. Its browser extension lists Gmail, Medium, WordPress and Google Docs among supported sites; Substack isn't named, so you may need to paste titles into the web app.")
add("LanguageTool","https://languagetool.org/","editing",
 "Free (up to 2,000 characters per text field); Premium $24.90/mo monthly, $49.90/quarter, $69.90/yr or $119.80 for 2 years.",
 "Multilingual writers and anyone who wants a Grammarly alternative",
 "Strong grammar checking across many languages, and much cheaper per year than monthly billing.",
 pricing_source="official site (languagetool.org/premium, rendered page, USD incl. VAT)", free_plan=True, verified=V32,
 notes="Free plan re-checked 2026-11-16 on languagetool.org/premium: 2,000 characters per text field (150,000 on Premium), 3 AI sentence rephrasings a day, browser add-ons for Chrome, Edge, Firefox and Safari. Premium prices re-checked 2026-11-25 on languagetool.org/premium: unchanged.")
add("QuillBot","https://quillbot.com/","editing",
 "Free (paraphrase up to 125 words at a time, 2 modes); Premium $19.95 monthly, $39.95 every 3 months, or $99.95/yr ($8.33/mo). Prices may vary by region.",
 "Paraphrasing, summarizing and quick rewrites",
 "Useful for tightening a stubborn paragraph. Don't lean on it for whole posts, because readers subscribe for your voice.",
 pricing_source="official site (quillbot.com Premium page and QuillBot FAQ \"How much is QuillBot Premium?\") + QuillBot help center (prices vary by region)", free_plan=True, verified=V11)
add("iA Writer","https://ia.net/writer","editing",
 "One-time purchase per platform: Mac $49.99, Windows $39.99, iPhone and iPad $49.99 (one App Store purchase covers both). 7-day free trial on Mac and Windows, no card. Android is sold as a subscription through Google Play. No Linux version.",
 "Writers who want a distraction-free place to draft before pasting into Substack",
 "A calm, well-made Markdown editor: Focus Mode fades everything but the sentence you're on, and Style Check flags fillers and clichés on your device without rewriting anything for you. You pay once instead of monthly, but per platform, and iA says major updates may cost extra. On Mac it can publish straight to WordPress, Ghost and Micro.blog, but not to Substack, so you'll still copy each draft into Substack's editor and check the formatting there. Free tools like Google Docs do the drafting job if you don't care about the writing environment.",
 free_plan=False, verified=V31,
 pricing_source="official site (ia.net/writer/pricing, USD, checked 2026-11-24) + ia.net/writer features page + iA Writer support page Blog Publishing (Mac): WordPress, Ghost, Micro.blog, Micropub; no Substack",
 notes="Made by iA (Information Architects), a small bootstrapped company. Refunds within 30 days on direct purchases.")

add("Ulysses","https://ulysses.app/","editing",
 "Subscription only: $39.99/yr or $5.99/mo (U.S. prices; local App Store prices may differ). Free, fully functional trial; reduced pricing for students. Mac, iPad and iPhone only.",
 "Apple users who want one writing app for drafts, long projects and copy-ready Substack posts",
 "A polished Markdown editor with a library that syncs across Mac, iPad and iPhone, writing goals, and a built-in grammar and style check in 20+ languages. Since Nov 2025 it can copy a draft formatted for Substack (Quick Export, Services, Substack), keeping most formatting and footnotes; tables and videos become placeholder images and only images with URLs come across, so check the paste in Substack's editor. Direct publishing is for WordPress, Ghost and Micro.blog (its home page also lists Medium), not Substack. No Windows or Android version, and it's a subscription, so iA Writer's one-time price is cheaper over a few years.",
 free_plan=False, verified=V70,
 pricing_source="official site (ulysses.app/pricing, U.S. prices, checked 2026-11-25) + ulysses.app home page (free trial on all devices; publishing to WordPress, Ghost, Medium, Micro.blog) + Ulysses Help 'Quick Export' (Publishing to Substack and Basecamp) + Mac App Store listing (requires macOS 15.4 or later; copy-paste publishing to Substack); re-checked 2027-01-02 (ulysses.app/pricing: $39.99/yr or $5.99/mo unchanged)",
 notes="Made by Ulysses GmbH & Co. KG (Germany), developed since 2003. Copy for Substack arrived in version 39 (Nov 17, 2025 release notes). Also included in the Setapp app bundle.")
add("Scrivener","https://www.literatureandlatte.com/scrivener/overview","editing",
 "One-time licence: $59.99 for macOS or $59.99 for Windows (sold separately; a second desktop platform is at most $37.95 as a cross-grade), $23.99 for iPhone/iPad on the App Store. No subscription. Free 30-day trial on Mac and Windows that counts days of use, not calendar days.",
 "Writers working on a book, a long serialized series or a big research piece they'll publish on Substack in parts",
 "The classic long-project writing app: a binder of sections you can reorder, a corkboard and outline view, and research kept next to the draft. Paid once, it's cheaper than subscription editors over a few years, and the trial only counts days you actually open it. It's overkill for a weekly newsletter, and it doesn't publish to Substack, so you copy finished sections into Substack's editor and check the formatting there. Weekly essayists are better served by iA Writer or Ulysses.",
 free_plan=False, verified=V39,
 pricing_source="official site (literatureandlatte.com 'Why Can't You Pay Once for Everything and Forever?': $59.99 Mac, $59.99 Windows, $23.99 iOS, cross-grade at most $37.95; literatureandlatte.com/scrivener/download: 30-day trial of the full version on macOS and Windows, counted by days of use; literatureandlatte.com/store/scrivener: separate Standard, Educational and macOS + Windows bundle licences; checked 2026-12-02)",
 notes="Made by Literature & Latte. Current versions on its download page (2026-12-02): Scrivener 3.5.2 for macOS (macOS 11+), 3.1.6 for Windows (64-bit Windows 10+). Students and academics can buy an Educational licence. There's no trial of the iOS version.")

# ---------- Planning, research & automation ----------
add("Notion","https://www.notion.com/","planning",
 "Free; Plus $10/seat/mo billed yearly ($120/yr) or $12 month to month; Business $20/seat/mo billed yearly or $24 month to month (USD).",
 "Editorial calendars, idea banks and sponsor CRMs",
 "The most flexible planning hub for newsletter writers. The free plan covers solo use.",
 aff=True, aff_url="https://www.notion.com/affiliates", free_plan=True, verified=V35,
 pricing_source="official site (notion.com/pricing, re-checked 2026-11-28: yearly view shows Plus $10 and Business $20 per seat/mo; the page's plan data lists Plus $12 and Business $24 per seat billed monthly)",
 notes="Changed 2026-11-28: the listing used to show only Plus at $10/seat/mo; that is the yearly-billing price, so the month-to-month price ($12) is now listed too.")
add("Trello","https://trello.com/","planning",
 "Free (up to 10 collaborators and 10 boards per Workspace); Standard $5/user/mo billed annually ($6 monthly); Premium $10/user/mo billed annually ($12.50 monthly).",
 "A simple kanban for drafts moving from idea to published",
 "Simpler than Notion if you only need a board. Free is plenty for one writer.",
 free_plan=True, verified=V35, pricing_source="official site (trello.com/pricing, re-checked 2026-11-28, unchanged)")
add("Toggl","https://toggl.com/","planning",
 "Free plan $0, free forever for up to 3 users (manual and real-time timers, focus mode, calendar integrations, tasks and boards, personal reports). Starter $9/user/mo billed yearly or $12 monthly; Premium $16/user/mo yearly or $24 monthly (30-day trials).",
 "Timing how long each post takes, from draft to scheduling, so you know what to batch or template",
 "A long-running time tracker (formerly sold as Toggl Track, which existing users can keep using). For a solo writer the free plan is all you need: run a timer for drafting, another for editing and another for images and formatting, and after a few posts you'll see where the hours really go. Paid plans add billable rates and team reports, which matter only if you freelance or run a team.",
 free_plan=True, verified=V49, pricing_source="official site (toggl.com/pricing, checked 2026-12-12: 'Free $0', 'Free for a limited number of users', FAQ 'Is Toggl free for teams? Yes, up to 3 users', 'Toggl's Free plan is free forever'; Starter $9 yearly / $12 monthly, Premium $16 / $24 per user per month)",
 notes="toggl.com/track/ now redirects to toggl.com; the site says Toggl Track and Toggl Plan 'both remain available and supported for existing users'. Apps for web, Windows, Mac, iOS and Android.")
add("Obsidian","https://obsidian.md/","planning",
 "Free, no sign-up required; optional Sync $4/user/mo and Publish $8/site/mo (billed annually).",
 "Building a personal knowledge base of notes, quotes and ideas",
 "Great for writers who think in linked notes. Your files stay local in Markdown.",
 free_plan=True, pricing_source="official site (obsidian.md/pricing, re-checked 2026-12-17: Sync $4/user/mo yearly or $5 monthly, Publish $8/site/mo yearly or $10 monthly, unchanged)", verified=V54)
add("TK","https://tk.xyz/","planning",
 "Free with a Medium account. No paid tier or usage limits published yet.",
 "Capturing ideas and drafting with AI feedback on hand, without letting AI write for you",
 "Medium's new private notebook (opened to all Medium accounts Nov 9, 2026): type @TK mid-sentence to ask a question or pull in an old note, get editorial and headline feedback, and import Bear or Obsidian vaults. It can also connect to your own AI agent through its MCP server or a Claude skill. Brand new, web and mobile only for now (no desktop app), notes are cloud-stored and not encrypted, Medium hasn't said which AI model it uses, and it has no Substack integration. Export to Markdown if you try it.",
 free_plan=True, pricing_source="tk.xyz (loads, JS-rendered) + Medium launch post by Tony Stubblebine; 'free for those with a Medium account' and MCP server/Claude skill per TechCrunch (Nov 9, 2026) and The Verge", verified=V19)
add("Persistwise","https://persistwise.com/","planning",
 "Free on Linux (open source, MIT license). A paid Windows edition through the Microsoft Store is planned but not available yet; no price is listed. No macOS or mobile version.",
 "Linux users who want a local archive of Substack posts and other web pages",
 "Persistwise is now a free desktop web archive for Linux, replacing the hosted backup service we listed before ($40/yr after a 30-day trial, when we last saw it on Nov 21, 2026). It follows RSS feeds and saves each new post as an offline copy on your computer, with optional Wayback Machine and IPFS copies. The site no longer mentions the old hosted service. It's an early release (v0.1.3): pages behind a login are saved as a logged-out visitor sees them, and video and audio are linked rather than embedded. Keep using Substack's own export for a full backup.",
 free_plan=True, verified=V65,
 pricing_source="official site (persistwise.com, re-checked 2026-12-28: free on Linux, MIT licensed, v0.1.3; paid Windows edition planned, no macOS version)",
 notes="Made by Nine Point Labs. No account or Nine Point Labs server is needed. The current homepage doesn't say what happened to archives saved with the earlier hosted service. Wayback and IPFS copies can be public, so only turn those on for writing you're happy to keep public.")
add("newsletterapi","https://www.newsletterapi.io/","planning",
 "Free (1 publication, recent posts from your public feed, limited API/MCP calls); Writer $9/mo (full archive from your export, MCP archive search, automatic backups); Pro $29/mo; Agency/Developer $79/mo. Priced per publication.",
 "Letting Claude or ChatGPT search your whole Substack archive, and backing up every post with images to your own storage",
 "A read-only API and MCP server built from your public RSS feed and the export you download yourself: no password, session cookie or browser extension. The Writer plan adds full-archive search for AI assistants and automatic Markdown/HTML backups (with images) to GitHub, Google Drive, Dropbox or S3. It's new and run by an unnamed independent team, and access is set up by email invite rather than instant signup, so try the free tier first.",
 substack_specific=True, free_plan=True, verified=V34,
 pricing_source="official site (newsletterapi.io and newsletterapi.io/pricing; \"You are never charged without confirming by email first\"; re-checked 2026-11-27, unchanged)",
 notes="Independent; not affiliated with Substack. Read-only by design: it can't publish posts or Notes.")
add("Readwise","https://readwise.io/","planning",
 "Full Readwise (Reader + Highlights) $9.99/mo billed yearly; Highlights only or Reader only $7.99/mo; Highlights Lite $5.59/mo billed yearly. Free for the first 30 days.",
 "Collecting highlights from books and articles to feed your writing",
 "A strong research engine for essayists and curators. Its Reader app is included with Full.",
 free_plan=False, verified=V70, pricing_source='official site (readwise.io/pricing, yearly billing view; re-checked 2026-11-23); re-checked 2027-01-02 (readwise.io/pricing: Full $9.99/mo, Highlights only and Reader only $7.99/mo, Highlights Lite $5.59/mo, all billed yearly; unchanged)')
add("Raindrop.io","https://raindrop.io/","planning",
 "Free forever: unlimited bookmarks, collections, tags, devices and collaborators, highlights (up to 100 per bookmark), 100 MB of file uploads a month. Pro $28/yr billed yearly (monthly billing also offered; yearly is about 20% cheaper) adds full-text search, permanent web-archive copies, an AI assistant, reminders, annotations, duplicate and broken-link finders, daily backups and 10 GB uploads a month. 30-day money-back guarantee.",
 "Keeping a swipe file of headlines, post structures and research links you want to come back to",
 "A bookmark manager with a free plan that most writers will never outgrow: make one collection per purpose (headlines, structures, sources for the next issue) and save from the browser extension or phone. The catch: searching the full text of saved pages is a Pro feature, so add a quick note to each bookmark about why you saved it.",
 free_plan=True, verified=V41, pricing_source="official site (raindrop.io/pro/buy pricing in USD, raindrop.io/pro FAQ, help.raindrop.io/limitations Free vs Pro table; re-checked 2026-12-04: Pro yearly $28, Free and Pro limits unchanged)",
 notes="Apps for Mac, iOS, Android, Chrome, Safari, Firefox and Edge. Pro adds an MCP connector so Claude, ChatGPT and other AI apps can search and save bookmarks.")
add("Inoreader","https://www.inoreader.com/","planning",
 "Free forever (no card): follow up to 150 RSS feeds, search your feeds, Google News alerts, read-later list, ad-free. Pro $7.50/mo billed annually or $9.99 billed monthly: 2,500 feeds plus newsletter feeds, rules, filters, AI article summaries and more. Holiday offer seen Dec 27, 2026: 50% off a year of Pro, shown as $3.75/mo billed annually. 15-day trial. Prices in USD.",
 "Following the blogs, newsletters and news sources you research and curate from, in one reader",
 "A solid feed reader if your posts start from what you read: roundups, link posts, curated news. Every Substack publication has an RSS feed at its address plus /feed, so the free plan's 150 feeds cover a lot of Substacks and blogs without touching your inbox. Getting email newsletters as feeds, rules and filters, and AI summaries are Pro features. If you only read Substacks, the Substack app already does this for free, and if you want highlights resurfaced while you write, Readwise is the better fit.",
 free_plan=True, verified=V64, pricing_source="official site (inoreader.com/pricing plan cards and Free vs Pro feature table, checked 2026-11-28) + Substack Help: Is there an RSS feed for my publication?; re-checked 2026-12-27: regular prices unchanged, holiday offer 50% off a year of Pro ($3.75/mo billed annually)",
 notes="Feature table (2026-11-28): Free includes saved web pages, read later, Google News alerts, search in feeds, load full content, send to email, PDF export, saving to other platforms (Evernote, OneNote, Raindrop.io, Instapaper, Google Drive, Dropbox, Readwise), and an ad-free view; translations 10 and text-to-speech 5 articles a day. Newsletter feeds (20), web feeds for sites without RSS (20), rules (30), filters (50), article summaries, Zapier/IFTTT/n8n and offline reading are Pro only.")
add("Zotero","https://www.zotero.org/","planning",
 "Free and open source (Mac, Windows, Linux, iOS, Android, plus browser connectors). Library data syncing is free and unlimited; 300 MB of file storage (PDFs, snapshots) is free, then 2 GB $20/yr, 6 GB $60/yr, unlimited $120/yr. Prices in USD.",
 "Writers who cite a lot of sources (history, policy, science, faith, essays) and want every article, book and PDF saved with its citation details",
 "A free, nonprofit reference manager: one click in the browser connector saves an article, book page or PDF with its author, date and title, and it formats references in over 9,000 citation styles, with plugins for Word, LibreOffice and Google Docs. It doesn't connect to Substack, so you copy the formatted reference into a footnote or a sources list. Overkill if you rarely cite anything; for link-saving alone, Raindrop.io's free plan is simpler.",
 free_plan=True, verified=V41, pricing_source="official site (zotero.org homepage and download page; zotero.org/storage individual pricing; zotero.org/support/sync: 'Data syncing is free and unlimited'; zotero.org/support/google_docs; all checked 2026-12-04)",
 notes="Made by Digital Scholar (Corporation for Digital Scholarship), a nonprofit; not affiliated with Substack. Current desktop version on the download page: Zotero 10. ZoteroBib (zbib.org) is its free no-install bibliography maker for one-off reference lists. File syncing can also use your own WebDAV server instead of Zotero Storage.")
add("Calendly","https://calendly.com/","planning",
 "Free forever (one event type, one calendar connection, unlimited one-on-one meetings, customizable booking page); Standard $10/seat/mo billed yearly or $12 monthly (unlimited event types, up to 6 calendars, automated reminders, Stripe/PayPal payments); Teams $16/seat/mo yearly or $20 monthly. Only the host needs a seat.",
 "Booking interview calls, guest chats and paid consults without email back-and-forth",
 "If you interview other writers or experts for your posts, a free Calendly link with one \"20-minute interview\" event type saves the scheduling emails, and guests don't need an account. The free plan is enough for that. Pay for Standard only if you want automatic reminders, more than one type of call, or to take payment for consults. Substack has no booking feature of its own.",
 free_plan=True, verified=V37, pricing_source="official site (calendly.com/pricing plan cards, USD price data and feature comparison table; checked 2026-11-30)")
add("Cal.com","https://cal.com/","planning",
 "Free forever for one user (unlimited booking links and calendar connections, unlimited meetings, email and SMS notifications, Stripe and PayPal payments, no credit card). Teams $12 per user/mo billed yearly (Cal.com says yearly saves 25%), adds round-robin, recurring events and removes Cal.com branding; Organizations $28 per user/mo yearly; Enterprise custom.",
 "A free booking link with several call types (interviews, collab chats, paid consults) for a solo writer",
 "The free alternative to Calendly when you need more than one kind of call: Calendly's free plan allows one event type, while Cal.com's free plan has unlimited links and can take Stripe or PayPal payment for a consult. Its booking page shows Cal.com branding unless you pay for Teams. If one \"20-minute interview\" link is all you need, either free plan works.",
 free_plan=True, verified=V38, pricing_source="official site (cal.com/pricing plan cards and feature breakdown; checked 2026-12-01; only yearly per-user prices are shown)")
add("Google Trends","https://trends.google.com/","planning",
 "Free.",
 "Checking whether a topic is rising before you write about it",
 "A quick, free sanity check for timely topics and post titles.",
 free_plan=True, verified=V10)
add("AnswerThePublic","https://answerthepublic.com/","planning",
 "Paid plans: Starter $20/mo or $160/yr, Growth $99/mo or $792/yr, Business $199/mo or $1,592/yr (USD; prices are localized by region).",
 "Finding the questions people type into search engines around a topic, to shape post titles and sections",
 "Turns one keyword into a map of the questions, comparisons and related searches people use, which is handy for an evergreen how-to post or an SEO title. It is priced for content marketers, so most Substack writers should start with free Google Trends and Search Console and only pay for a month when planning a batch of search-focused posts.",
 free_plan=None, verified=V69, pricing_source="official site (answerthepublic.com/pricing, USD); re-checked 2027-01-01: annual prices unchanged, previous lifetime offer no longer advertised",
 notes="Plans bundle the Composeo AI writing suite (articles, WordPress publishing), which Substack writers won't need. Substack isn't a named integration. The pricing page doesn't list a free plan, so the listing doesn't claim one.")
add("Zapier","https://zapier.com/","planning",
 "Free (100 tasks/mo, two-step Zaps); Professional from $19.99/mo billed annually (750 tasks); Team from $69/mo billed annually (2,000 tasks).",
 "Automating busywork such as logging new posts to a spreadsheet or sending sponsor reminders",
 "Powerful glue between apps. Substack has no official public API, so automations usually start from its RSS feed or email.",
 free_plan=True, verified=V65, pricing_source="official site (zapier.com/pricing, USD; re-checked 2026-12-28: Professional from $19.99/mo and Team from $69/mo, both billed annually)")

# ---------- AI writing & research ----------
add("ChatGPT","https://chatgpt.com/","ai",
 "Free; Go $8/mo (may include ads); Plus $20/mo; Pro from $100/mo. Monthly billing only for individual plans.",
 "Brainstorming angles, outlines, headlines and research summaries",
 "A versatile thinking partner. Use it for ideas and edits rather than finished prose your readers will recognize as generic.",
 pricing_source="chatgpt.com/pricing (plans and features; individual plans billed monthly; re-checked 2026-12-16: Free $0, Go $8/mo with possible ads, Plus $20/mo, Pro from $100/mo, unchanged) + OpenAI Help Center (Plus $20/mo) + OpenAI Go launch post (US $8/mo)", free_plan=True, verified=V53)
add("Claude","https://claude.ai/","ai",
 "Free; Pro $20/mo or $17/mo billed annually ($200 up front); Max $100/mo; Ultra $200/mo.",
 "Long-document feedback, structural edits and drafting help",
 "Particularly good at critiquing long drafts. The same caution about voice applies.",
 pricing_source="claude.com/pricing (Pro: $17/mo with annual billing, $200 billed up front; $20 billed monthly; Max $100/mo; new Ultra plan $200/mo; re-checked 2026-11-30)", free_plan=True, verified=V37)
add("Perplexity","https://www.perplexity.ai/","ai",
 "Free; Pro $20/mo, or $17/mo billed annually ($200/yr); Max $200/mo or $167/mo billed annually.",
 "Quick research with cited sources",
 "Faster than a search engine for background research. Always click through and verify the citations.",
 pricing_source="perplexity.ai/hub/pricing and /pro (annual prices) + Perplexity Help Center (monthly and yearly prices)", free_plan=True, verified=V10)
add("Gemini Notebook (NotebookLM)","https://notebook.google/","ai",
 "Free (standard usage limits, up to 50 sources per notebook). Higher limits and more sources per notebook (100, 300 or 600) come with Google AI Plus, Pro or Ultra subscriptions; prices aren't shown on the Notebook plans page, and those plans are only sold in some regions.",
 "Research and recall grounded in your own sources: past posts, PDFs, Google Docs and YouTube links",
 "Google's NotebookLM, renamed Gemini Notebook in July 2026. You add sources (web URLs such as your own public Substack posts, PDFs, Google Docs, YouTube videos, pasted text) and its answers are grounded in them, which makes it good for finding what you've already said and pulling research together before a post. It can still misread a source, so check the original before you quote anything. For individual users, Google says your data isn't used for training unless you send feedback.",
 free_plan=True, verified=V66, pricing_source="official site (notebook.google and notebook.google/plans re-checked 2026-12-29, limits unchanged; notebooklm.google now redirects to notebook.google) + Gemini Notebook Help: Add or discover new sources (source types; 50 sources for free users)",
 notes="Formerly NotebookLM; same product and existing notebooks carried over (per Google's FAQ). Can also turn sources into an Audio Overview, a podcast-style summary.")
add("Sudowrite","https://sudowrite.com/","ai",
 "Hobby & Student $10/mo (300,000 credits); Professional $22/mo (1,500,000 credits, 6-month rollover); Max $75/mo (credit-based; yearly billing advertised as up to 50% off). Free trial, no credit card.",
 "Fiction writers publishing serialized stories",
 "Purpose-built for fiction, with tools for matching your style and keeping continuity across a series. Not the right tool for essays or news-style newsletters.",
 free_plan=False, verified=V55, pricing_source="official site (sudowrite.com/pricing, re-checked 2026-12-18: Hobby & Student $10/mo, Professional $22/mo, Max $75/mo — up from $44/mo in Nov 2026)")

# ---------- Audio, podcast & video ----------
add("Descript","https://www.descript.com/","audio",
 "Free (60 media minutes a month, 720p export); Hobbyist $16/mo billed annually ($24 monthly, 10 media hours a month); Creator $24/mo annually ($35 monthly, 30 hours); Business $50/mo annually ($65 monthly, 40 hours).",
 "Editing podcast and video by editing the transcript",
 "The easiest way for writers to edit audio and video. A natural fit for Substack podcasts.",
 aff=True, aff_url="https://www.descript.com/affiliate", free_plan=True, verified=V52, pricing_source="official site (descript.com/pricing, re-checked 2026-11-24: prices unchanged; media-hour limits added from the plan comparison table; re-checked 2026-12-15: Hobbyist $16/$24, Creator $24/$35, Business $50/$65, Free 60 media minutes and 720p export, unchanged; Rooms remote recording: 2 hours on Free, 5/15/25 hours a month on paid plans, up to 10 participants)")
add("Loom","https://www.loom.com/","audio",
 "Free Starter plan (25 videos per person, 5-minute recordings, up to 720p); Business $18 per user/mo; Business + AI $24 per user/mo (monthly prices; paying yearly saves up to 17%); Enterprise on request.",
 "Quick screen-and-camera walkthroughs you link to from a post or send to a reader",
 "Fast for a short how-to or a walkthrough of a tool you're writing about: record your screen with your face in a bubble and share a link. For a video that lives on Substack, start with Substack's own free Recording Studio (it records your screen too). On Loom's free plan recordings stop at 5 minutes and its pricing page lists uploading and downloading videos as a Business feature, so on the free plan you share a link rather than a video file for Substack.",
 free_plan=True, verified=V34, pricing_source="official site (loom.com/pricing, checked 2026-11-27: Starter $0, Business $18 and Business + AI $24 per user per month on monthly billing; FAQ: save 17% paying annually)",
 notes="Loom is owned by Atlassian. Substack's help center (How do I add a video to a Substack post?) describes its own Recording Studio with screen sharing, and video uploads up to a recommended 20 GB.")
add("Otter.ai","https://otter.ai/","audio",
 "Free Basic plan (300 transcription minutes a month, up to 30 minutes per conversation, 3 audio/video file imports in total); Pro $16.99/mo monthly or $8.33/mo billed annually (1,200 minutes a month, up to 90 minutes per conversation, 10 file imports a month); Business and Enterprise plans for teams. On Dec 27, 2026, the pricing page advertised a 2027 Head Start Sale with 40% off Pro annual and Business annual, subject to Otter's promotional terms.",
 "Transcribing interviews and spoken first drafts so you can quote and edit from text",
 "Good at one job a writer actually has: turning a recorded interview or a voice memo into searchable text with speakers labeled. The free plan's 30-minute cap per conversation and 3 lifetime file imports make it a trial for anything longer than short calls; record live in the Otter app to avoid the import limit. Much of the product now centers on AI meeting notes, which most writers can ignore. Check quotes against the audio before you publish them.",
 free_plan=True, verified=V64,
 pricing_source="official site (otter.ai/pricing, USD, checked 2026-11-24: monthly and annual toggles plus the plan comparison table; student pricing in the page FAQ); re-checked 2026-12-27: regular Free and Pro prices unchanged; banner advertises 2027 Head Start Sale, 40% off Pro annual and Business annual",
 notes="Transcription languages listed on the pricing page: English, Spanish, French, German, Japanese and Chinese. Free plan exports are mp3 and txt; Pro adds pdf, docx and srt.")
add("ElevenLabs","https://elevenlabs.io/","audio",
 "Free (10k credits/mo, no commercial license); Starter $6/mo (30k credits, commercial license); Creator $22/mo (121k credits); Pro $99/mo; higher business tiers. Yearly billing costs 10x the monthly price (two months free).",
 "Producing audio versions of posts with natural-sounding AI voices",
 "Best-in-class AI voice. Tell listeners when a voice is synthetic.",
 aff=True, aff_url="https://elevenlabs.io/affiliates", free_plan=True, verified=V50, pricing_source="official site (elevenlabs.io/pricing plans and FAQ; first-month promo prices not included; re-checked 2026-12-13: unchanged, with a first-month promo of $1 for Starter and $11 for Creator on monthly billing)")
add("Riverside","https://riverside.com/","audio",
 "No free plan: a 14-day free trial of any plan (card required, billed when the trial ends). Pro $24/mo billed annually ($288/yr) or $35 monthly (15 hours of separate-track downloads); Grow $34/mo billed annually ($408/yr) or $45 monthly; Webinar $79/mo billed annually ($948/yr) or $99 monthly; Business on request.",
 "Recording remote interviews in high quality",
 "Records each guest locally, so remote interviews sound studio-grade. Worth it for interview-driven newsletters that record every week. There's no free plan anymore, so if you record a guest now and then, start the trial when a real interview is booked, or record with Descript's free plan instead.",
 aff=True, aff_url="https://riverside.com/affiliate-program", free_plan=False, verified=V67,
 pricing_source="official site (riverside.com/pricing, re-checked 2026-12-15 unchanged: Pro $24/mo billed $288 annually or $29 monthly with 15 hrs of separate-track downloads, Grow $34 ($408/yr) or $39 with 20 hrs; checked 2026-12-13: Pro, Grow, Webinar and Business cards, 'Start yours with a free trial', FAQ 'Pro drops from $29 to $24/month, Grow from $39 to $34, and Webinar from $99 to $79') + Riverside Help Center 'Can I try Riverside for free?' (updated Oct 11, 2026: 14-day free trial, card required); re-checked 2026-12-30: pricing cards and FAQ show Pro $35 and Grow $45 monthly; annual prices unchanged; Webinar now billed $948 annually",
 notes="Changed 2026-12-13: Riverside's pricing page no longer shows a Free plan (we last listed one on 2026-11-02: 720p, watermark, 2 one-off hours of separate-track recording); new accounts now start with a 14-day trial of a paid plan. Third-party reviews date the change to around September 2026. Changed 2026-12-30: monthly billing rose from $29 to $35 for Pro and from $39 to $45 for Grow since our Dec 15 check; annual prices stayed the same. The Webinar card now correctly shows $948 billed annually (it previously showed $408, which looked like a page error).")
add("Audacity","https://www.audacityteam.org/","audio",
 "Free and open source.",
 "Recording and cleaning up voiceovers on a zero budget",
 "Dated interface but free and capable for simple narration edits.",
 free_plan=True, verified=V10)
add("Adobe Podcast","https://podcast.adobe.com/","audio",
 "Free (Enhance Speech: audio only, one file at a time, up to 30 minutes and 500 MB per file, 1 hour a day; Studio: 2 project downloads a day). Since Aug 30, 2026 Adobe no longer sells Podcast Premium on its own: new customers get the premium features through Adobe's Firefly Pro plan (see Adobe for the current price).",
 "Making laptop-mic recordings sound clean (Enhance Speech), for example a voiceover on a Substack post",
 "Enhance Speech is impressive on the free tier and enough for reading a weekly post aloud. Premium features (video, bulk uploads, adjustable strength, 4 hours a day) now come bundled in Adobe's broader Firefly Pro plan, so most writers should stick with the free plan.",
 pricing_source="official site (podcast.adobe.com/en/features) + Adobe Podcast Premium plan change FAQ (helpx.adobe.com, updated Jul 30, 2026)", free_plan=True, verified=V11)
add("OpusClip","https://www.opus.pro/","audio",
 "Free (60 credits/mo); Starter $15/mo (monthly only, 150 credits); Pro $29/mo or $14.50/mo billed annually.",
 "Turning long videos or podcast episodes into short social clips",
 "Fast way to get shorts from long recordings. Review the AI's clip choices before posting.",
 aff=True, aff_url="https://www.opus.pro/affiliate", free_plan=True, verified=V25, pricing_source="official site (opus.pro/pricing, US prices; re-checked 2026-11-18)")

# ---------- Embeds & interactive ----------
add("Tally","https://tally.so/","embeds",
 "Free (unlimited forms and submissions, within fair use); Pro $29/mo or $290/yr; Business $89/mo or $890/yr (USD; Tally shows euro prices to EU visitors).",
 "Reader surveys, sponsor inquiry forms and feedback forms",
 "The most generous free form builder. Substack posts can't host forms directly, so link to it from your post or About page.",
 free_plan=True, verified=V50, pricing_source="official site (tally.so/pricing; USD amounts from the page's plan data, the visible price depends on your location and monthly/yearly toggle; re-checked 2026-12-13: plan data PRO month 29 / year 290, BUSINESS 89 / 890, unchanged)")
add("Datawrapper","https://www.datawrapper.de/","embeds",
 'Free (unlimited charts, maps and tables, with a "Created with Datawrapper" credit); Pro $21/user/mo excl. VAT (removes the credit); Business $39/user/mo excl. VAT. Optional custom theme add-on: $499/mo excl. VAT, plus $299/mo for each additional theme.',
 "Clean, accurate charts, maps and tables for data-driven posts",
 "Newsroom-quality charts for free, and the one chart tool Substack embeds natively: paste the chart's share link into your draft. Interactive on the web and in the app; static in the email version.",
 free_plan=True, verified=V70, pricing_source='official site (datawrapper.de/pricing, re-checked 2026-11-25: unchanged, prices excl. VAT); re-checked 2027-01-02: Pro and Business unchanged, optional custom theme add-on recorded', notes="Substack's help center documents native Datawrapper embeds (paste the share link into a draft).")
add("Flourish","https://flourish.studio/","embeds",
 "Free (public publishing with attribution); paid Presenter (via Canva Business) and Publisher/Enterprise plans on contract.",
 "Animated and interactive charts and scrollytelling",
 "More dramatic visuals than Datawrapper, but Substack doesn't list Flourish among its supported embeds and pasted embed code doesn't work, so plan on a static image linked to the interactive version.",
 free_plan=True, verified=V54, pricing_source="official site (flourish.studio/pricing, re-checked 2026-12-17: Free with public publishing and embedding with attribution; Presenter via a Canva Business or Enterprise plan; Publisher and Enterprise 'Get in touch', unchanged)")
add("Substack Table Injector","https://chromewebstore.google.com/detail/substack-table-injector/pgpkmibpnlkchapapalpojdgpkkolbfi","embeds",
 "Free (no in-app purchases listed on its Chrome Web Store page).",
 "Adding a simple comparison or pricing table to a Substack post without a screenshot",
 "Substack's post editor has no table block, and this free Chrome extension fills the gap: it adds a Table button to the editor toolbar, lets you type into a grid or paste a Markdown table (from Notion, ChatGPT or Claude), pick a theme and font, and inserts the result at your cursor as a sharp image. Because the table is an image, it looks the same in email and on the web, but readers can't select or copy the numbers, screen readers can't read the cells, and fixing a typo means inserting it again; add alt text that sums up the table. It runs in your browser with no external calls, per its listing. Small but actively updated (v1.7.0, updated November 21, 2026, 330 users, 3.3 from 3 ratings). For data you want readers to explore on the web, Datawrapper's free tables are the better choice.",
 substack_specific=True, free_plan=True, verified=V48,
 pricing_source="Chrome Web Store listing (Substack Table Injector, v1.7.0, updated Nov 21, 2026, 330 users, 3.3 from 3 ratings; no in-app purchases listed; developer discloses it will not collect or use your data), checked 2026-12-11 + the maker's guide vedhas.substack.com/p/how-to-insert-a-table-in-substack (Jul 14, 2026)",
 notes="Made by Vedhas Deshpande; independent, not affiliated with Substack. Chrome extension that runs in the Substack editor.")
add("Linktree","https://linktr.ee/","embeds",
 "Free (unlimited basic links, email and phone sign-ups; Linktree calls it free with restrictions); Starter $7/mo billed annually ($9 monthly) adds basic analytics and unlimited featured links; Pro $14/mo billed annually ($17 monthly) removes Linktree branding and adds mailing list integrations; Premium $30/mo billed annually ($35 monthly). US prices; Linktree shows local prices by region.",
 "A link-in-bio page that points social followers to your Substack",
 "Fine for bios, but your Substack's /subscribe link can often serve as the link on its own. Click analytics start with Starter ($7/mo billed annually), so only pay if you'll actually check them.",
 free_plan=True, verified=V53, pricing_source="official site (linktr.ee/s/pricing, US prices, re-checked 2026-11-25, 2026-12-03 and 2026-12-16: prices unchanged; on 2026-12-03 the plan cards list basic analytics under Starter, not Free, so our free-plan description was corrected; removing Linktree branding and mailing list integrations start at Pro)")
add("Carrd","https://carrd.com/","embeds",
 "Free: up to 3 one-page sites with Carrd's core features and \"Made with Carrd\" branding. Pro is billed yearly: Pro Lite from $9/yr (no branding, no custom domain), Pro Standard from $19/yr (custom domain, forms, embeds, analytics; 10 sites), Pro Plus $49/yr. Pay with card or PayPal; 7-day Pro trial.",
 "A cheap one-page home for your writing on your own domain, with a link or signup form pointing to your Substack",
 "The cheapest way to put your newsletter on a domain you own: Pro Standard is $19 a year. To show Substack's signup embed (or a Supascribe form) you need Pro Standard, because Carrd's Embed element requires it. The free plan works if a big Subscribe button linking to your Substack is enough. Skip it if your Substack page already does the job; most writers don't need a second site.",
 free_plan=True, verified=V57, pricing_source="official site (carrd.co home page + carrd.co/pro plan comparison + Carrd docs 'Embedding Custom Code': Embed element requires Pro Standard or higher; checked 2026-12-01; carrd.com/pro and the Embed doc re-checked 2026-12-03: unchanged; carrd.com/pro re-checked 2026-12-16: Pro Lite $9/yr and 'Go Pro from just $19 / year' unchanged)",
 notes="Since at least 2026-12-03, carrd.co addresses redirect (301) to carrd.com, so links here now use carrd.com.")
add("own.page","https://own.page/","embeds",
 "No free live plan: building a page is free, and going live needs a paid plan after a 7-day free trial. Creator $3/mo billed yearly ($36/yr; yearly only); Pro $9/mo billed yearly ($108/yr) or $12 monthly (own domain, up to 5 pages, full stats, no own.page badge); Business $19/mo billed yearly ($228/yr) or $25 monthly.",
 "Writers who want a link-in-bio page that looks more like a small website, with their latest Substack posts shown automatically",
 "A tile-based link-in-bio page: links, images and 50+ widgets (contact form, Calendly and Cal.com, services) instead of a plain list, and an AI builder that drafts the page from your Instagram, Linktree or website link. For Substack writers the useful part is the Latest Posts tile, which pulls new posts from your Substack feed. The catch is price: unlike Linktree or Carrd there is no free live page, and your own domain starts at Pro ($108/yr). Its built-in email sign-ups collect a separate list (200 on Pro), so point the Subscribe tile at your Substack instead. Most writers can use their Substack /subscribe link or Linktree's free plan; pick own.page if you want a nicer-looking hub and will pay for it.",
 free_plan=False, verified=V53, pricing_source="official site (own.page/pricing plan cards, checked 2026-12-16: Creator $3/mo 'Billed yearly at $36/yr · yearly plan only', 'Free to build · 7 days free when you go live'; Pro $9/mo 'Billed yearly at $108/yr · $12 monthly'; Business $19/mo 'Billed yearly at $228/yr · $25 monthly'; own.page/for/writers: Latest Posts tile shows new posts from your blog, Substack or newsletter feed; FAQ 'Can I show articles from Medium or Substack? Yes. Link them, or use Latest Posts with your feed URL.')",
 notes="Independent; not affiliated with Substack. own.page 2.0 launched on Product Hunt on Dec 16, 2026 (top launch that day per ProductList Daily).")

# ---------- Sponsorships & monetization ----------
add("Paved","https://www.paved.com/","monetization",
 "Free publisher account, no subscription. Flat-fee scheduled ads need at least 50k subscribers; pay-per-click native ads need at least 1M monthly impressions.",
 "Established newsletters looking for sponsor demand",
 "A large newsletter ad network (3,000+ newsletters, per Paved). Its stated minimums of 50k subscribers or 1M monthly impressions rule out most smaller Substacks; start with Hecto or Passionfroot until you're there.",
 free_plan=True, verified=V55, pricing_source="official site (paved.com/publishers; minimums re-checked 2026-12-18, unchanged: 50k subscribers for flat-fee scheduled ads, 1M monthly impressions for PPC native ads)")
add("Hecto","https://hecto.io/","monetization",
 "Free for newsletter creators (no monthly fee; shown as £0/month); Hecto takes 5% of successful sponsorship sales, plus Stripe's payment fees.",
 "Selling sponsorship slots with transparent, upfront prices",
 "A straightforward sponsorship marketplace: you publish ad packages with upfront prices and a checkout link. Listing is free, but demand varies by niche. Main site and pricing page were offline with a hosting error on Oct 31, 2026; both returned HTTP 200 again on Nov 6, 2026 with the same 5% / £0 monthly fee.",
 free_plan=True, verified=V49, pricing_source="official site (hecto.io/pricing, re-checked 2026-11-13; '5% Hecto Fee', 'No Monthly Fee', '£0 / month'; re-checked 2026-12-12: 'Free to list. 5% when you sell. No monthly fee.', example 'Sponsor pays $300 − Hecto fee (5%) $15 = You receive $285' before Stripe's card charges)",
 notes="2026-10-31 outage cleared by 2026-11-06: hecto.io, www.hecto.io and hecto.io/pricing all returned 200. Listing URL restored to hecto.io.")
add("Swapstack","https://www.swapstack.co/","monetization",
 "Last listed (Nov 13, 2026) as free for publishers, with Swapstack taking 10% on invite-only campaigns from its managed service; paid publisher plans (Professional $30/mo, Enterprise $200/mo) were shown as coming soon. The site, pricing page included, has been unreachable since Dec 11, 2026.",
 "Not recommended: its website has been down since Dec 11, 2026; use Hecto or Passionfroot to find sponsors",
 "Not recommended: Swapstack has been offline for more than two weeks. Swapstack was one of the original newsletter sponsorship marketplaces (flat-rate sponsorships, pay-per-click and affiliate deals), but its website has failed to load (Cloudflare 522 errors or connection timeouts) every morning we checked from Dec 11, 2026 to Jan 2, 2027 (23rd consecutive morning, timeout). Its co-founder's January 2025 account of the beehiiv acquisition says the deal was to move Swapstack users over to beehiiv as Swapstack's own platform wound down, and the paid publisher plans had shown 'coming soon' for years. Use Hecto or Passionfroot instead; if you publish on beehiiv, its own Ad Network is the successor. We'll restore the old verdict if the site comes back with live deals.",
 free_plan=True, verified=V52, pricing_source="official site (swapstack.co/pricing, last loaded 2026-11-13; unreachable since 2026-12-11)", notes="On 2026-12-11 (about 5:50 to 6:15 AM CT) and again on 2026-12-12 (about 5:48 to 5:51 AM CT) www.swapstack.co, swapstack.co and /pricing returned a Cloudflare 522 error (its server was not responding) on repeated tries, again on 2026-12-13 (about 5:46 AM CT) again on 2026-12-14 (about 5:52 AM CT) and again on 2026-12-15 (about 5:51 AM CT; HTTP 522 from Cloudflare on www, the bare domain and /pricing), 2026-12-16 (about 5:55 AM CT) 2026-12-17 (about 5:56 AM CT, all 522) and 2026-12-18 (about 5:55 AM CT, www, bare domain and /pricing all 522), so the site has been unreachable eight mornings in a row. On 2026-12-21 (about 5:53 AM CT) www.swapstack.co, swapstack.co and /pricing all returned Cloudflare 522 again after about 19 seconds, the 11th morning in a row (Dec 11-21). On 2026-12-22 (about 5:47 AM CT) www.swapstack.co, swapstack.co and /pricing all returned Cloudflare 522 again after about 19 seconds, the 12th morning in a row (Dec 11-22). Its owner beehiiv has not announced a shutdown that we could find, but co-founder Jake Schonberger's January 26, 2025 account of the sale (opensourceceo.com/p/acquisition-beehiiv-swapstack) says beehiiv agreed to 'gradually move Swapstack users over to their platform as we wound ours down'. On 2026-12-15 we changed the verdict to not recommended; the prices shown are as last loaded on 2026-11-13. Hecto and Passionfroot are free alternatives; we're re-checking daily. On 2026-12-27 (about 5:52 AM CT) www.swapstack.co, swapstack.co and /pricing all returned Cloudflare 522 again, the 17th morning in a row (Dec 11-27). On 2026-12-28 (about 5:55 AM CT) www.swapstack.co, swapstack.co and /pricing all returned Cloudflare 522 again, the 18th morning in a row (Dec 11-28). On 2026-12-29 (about 5:52 AM CT) www.swapstack.co, swapstack.co and /pricing all returned Cloudflare 522 again, the 19th morning in a row (Dec 11-29). On 2026-12-30 (about 5:55 AM CT) www.swapstack.co, swapstack.co and /pricing all returned Cloudflare 522 again, the 20th morning in a row (Dec 11-30). On 2026-12-31 (about 5:51 AM CT) www.swapstack.co, swapstack.co and /pricing all returned Cloudflare 522 again, the 21st morning in a row (Dec 11-31). On 2027-01-01 (about 5:58 AM CT) www.swapstack.co, swapstack.co and /pricing all timed out again, the 22nd morning in a row. On 2027-01-02 (about 5:47 AM CT) www.swapstack.co returned Cloudflare 522 at first, and a re-check of www.swapstack.co, swapstack.co and /pricing timed out; the 23rd morning in a row.")
add("Passionfroot","https://www.passionfroot.me/creators","monetization",
 "Free for creators, no upfront cost. Passionfroot adds a 2% fee to every transaction, paid by the brand; when Passionfroot matches you with a brand, it takes 15% (including payment fees).",
 "Newsletters with a business, tech, AI or productivity audience that want inbound B2B sponsors and one place to book and get paid",
 "A sponsorship platform aimed at B2B brands, used by large newsletters such as ByteByteGo and Superhuman. You get a free media kit with live audience stats, rates and a booking form, plus scheduling, invoicing and payments, and you can apply to brands' Live Campaigns. Deals you bring in yourself cost you nothing (the brand pays the 2%), but deals Passionfroot finds for you cost 15%. Its FAQ says new creators join a waitlist (with access right away). Best if your readers are founders, marketers or tech workers; a lifestyle or faith newsletter will see few matches.",
 free_plan=True, verified=V49, pricing_source="official site (passionfroot.me/creator-pricing plan card + FAQ, and passionfroot.me/creators, checked 2026-12-12: 'Free $0', 'free for creators to sign up and use', '2% fee on every transaction, which the brand covers', '15% fee (incl. payment fees)' on matched deals)",
 notes="No Substack-specific integration; you share your Passionfroot media-kit link on your Substack sponsor page. The creator pricing page footer still reads © 2025.")
add("Talks.co","https://talks.co/","growth",
 "Free plan: 1 connection request every 30 days. Pro $32/mo, or $224 billed annually ($18.67/mo): 30 connections a month. Agency (5 profiles) $90/mo, or $636.80 billed annually ($53.07/mo).",
 "Writers who want to be a guest on podcasts, or find guests for their own Substack podcast or live videos",
 "A matchmaking directory for podcast hosts and guests: you build a profile with your topics, it suggests matches, and you message people who accept. Useful for growth outside Substack, since a podcast guest spot puts your name in front of a new audience, and the free profile is enough to be found. The catch is the free plan's limit of one connection request a month, which makes outreach slow; Pro at $32 a month only pays off if you'll actually pitch several shows a month. For collaborations with other Substack writers, start with Substack's free creator match in your dashboard.",
 free_plan=True, verified=V51, pricing_source="official site (talks.co/pricing plan cards, checked 2026-12-14: 'Free 1 connection request every 30 days'; Pro data-monthly-price $32, annual '$18.67 /month, $224 billed annually', 30 connections a month; Agency (5 Profiles) monthly $90, annual '$53.07 /month, $636.8 billed annually'; homepage: 'Free to join · No credit card')",
 notes="No Substack integration; it has a Substack filter for finding hosts who also publish on Substack (per Talks.co's own comparison page). The pricing page labels the annual discount 'Limited Time Only'.")
add("Gumroad","https://gumroad.com/","monetization",
 "No monthly fee; 10% + $0.50 per transaction on direct sales (profile or direct links), plus card processing (2.9% + $0.30) or PayPal fees on top; 30% on sales through Gumroad Discover (processing included). Direct sales drop to 5% + $0.50 for the rest of any month in which your paid sales pass $20,000.",
 "Selling ebooks, templates and guides alongside your newsletter",
 "The simplest way to sell a digital product to your readers. Fees are high per sale (on a $10 ebook you keep about $7.91 after the 10% + $0.50 fee and card processing) but there's no fixed cost, and Gumroad acts as merchant of record, collecting and remitting sales tax for you. If you expect steady sales, Payhip's free plan (5% plus processing) keeps more per sale.",
 free_plan=True, verified=V37, pricing_source="official site (gumroad.com/pricing, re-checked 2026-11-30: unchanged) + Gumroad Help Center 'Gumroad's fees' (checked 2026-11-30)",
 notes="Corrected 2026-11-30: Gumroad's help center says the 10% + $0.50 direct-sale fee does not include credit card processing (2.9% + $0.30) or PayPal fees; earlier versions of this listing and our Gumroad vs Ko-fi page implied processing was included. Discover marketplace sales (30%) do include processing.")
add("Payhip","https://payhip.com/","monetization",
 "Free Forever: $0/mo + 5% transaction fee; Plus $29/mo + 2%; Pro $99/mo, no transaction fee. Every plan has the same features, unlimited products and revenue. PayPal/Stripe processing fees apply on top on all plans.",
 "Selling ebooks, templates, courses or a small membership with a lower per-sale fee than Gumroad",
 "A cheaper way to sell a digital product to your readers: the free plan takes 5% per sale (plus PayPal or Stripe fees) against Gumroad's 10% + $0.50, so on a $10 ebook you keep about $8.91 instead of $7.91. Payhip says it calculates, collects and remits US, Canadian, UK and EU sales tax/VAT for you, and money lands in your PayPal or Stripe account right after each sale. The paid plans only pay off at volume: Plus beats Free above about $967 a month in sales. Don't use its memberships to compete with your own Substack paid tier.",
 free_plan=True, verified=V37, pricing_source="official site (payhip.com/pricing plans and FAQ + payhip.com/features; checked 2026-11-30)",
 notes="Payhip's pricing FAQ says sales are deposited to you immediately after each transaction and that PayPal and Stripe charge their standard rates on every plan. Fee example assumes Stripe's standard US card rate (2.9% + $0.30, stripe.com/pricing).")
add("Ko-fi","https://ko-fi.com/","monetization",
 "Free to join, no monthly cost. Ko-fi Free: 0% on one-off tips and Goals, 5% on monthly tips, memberships, shop and commissions. Standard: 5% on everything, plus extras like supporter-only content and scheduled posts. PayPal/Stripe fees (usually around 3% + $0.30) apply on top. Ko-fi Gold (0% on everything for a fixed monthly fee) is still offered; price not listed on its page.",
 "One-off tips from readers who won't commit to a paid subscription",
 "A low-friction tip jar that complements paid subscriptions. One-off tips are fee-free on Ko-fi Free, but new accounts start in Standard mode (5% on tips), so switch it off in Settings > Payment if tips are all you need.",
 free_plan=True, verified=V36, pricing_source="official site (help.ko-fi.com: Does Ko-fi take a fee?, re-checked 2026-11-23 and 2026-11-29, unchanged + ko-fi.com/gold)")
add("Buy Me a Coffee","https://buymeacoffee.com/","monetization",
 "Free to join, no monthly fee. 5% platform fee on every payment (tips, memberships and shop sales). Stripe processing on top: 2.9% + $0.30 per payment plus 0.5% for payouts, +1% for payments from outside the US and +0.5% on subscription payments. You can pass the card fee to supporters instead.",
 "A tip jar, small membership or digital product shop with one simple 5% fee",
 "A polished tip page that also does memberships and a shop for downloads. It charges 5% on everything, including one-off tips, so Ko-fi Free (0% on one-off tips) keeps more if tips are all you want. On Substack, don't use its memberships to compete with your own paid tier; use it as the thank-you option for readers who won't subscribe. Taxes are yours to handle.",
 free_plan=True, verified=V36, pricing_source="official site (buymeacoffee.com/faq, help.buymeacoffee.com 'How to calculate charges on your payment?' and 'What is Buy Me a Coffee and how does it work?' (both updated Mar 18, 2026), buymeacoffee.com/terms (updated Nov 3, 2026); checked 2026-11-29)",
 notes="Payouts: once your account reaches $10 it is reviewed, then payouts go to your Stripe account every Wednesday (help center, checked 2026-11-29). Its terms say you are responsible for your own taxes. Its FAQ says creators in 44 countries can be paid while a help article says 110+ countries, so check its Supported Countries for Payouts article for yours.")

# ---------- added 2026-12-08 ----------
add("Stack Recap","https://chromewebstore.google.com/detail/stack-recap-your-substack/iooljoicefmmgdefcmjldbfaojfndagc","growth",
 "Free (no in-app purchases listed on its Chrome Web Store page).",
 "A year-end look back at your own Substack year, with share images for Notes and thank-you notes for the readers who showed up",
 "A small free year-in-review extension. It reads your own posts, Notes, likes, replies and restacks through your logged-in Substack session and turns your year into a short deck of cards, ending with one of eight character cards judged on the shape of your year rather than the size of your numbers. The useful part for writers is the thank-you letters for the people who engaged with you most, ready to copy and send, plus share images sized for Notes. Nothing is posted unless you press Post. It is brand new (v1.0.1, updated November 30, 2026, 14 users and one rating when we checked) and seasonal, so treat it as a December Note idea, not a stats tool; Substack's own stats are better for numbers.",
 substack_specific=True, free_plan=True, verified=V45,
 pricing_source="Chrome Web Store listing (v1.0.1, updated Nov 30, 2026, 14 users, 1 rating; no in-app purchases listed) + maker's launch post productinprogressnotes.substack.com/p/stack-recap (Dec 1, 2026: runs in your browser, no server or account); checked 2026-12-08",
 notes="Made by Darshana (Product In Progress on Substack); independent, not affiliated with Substack. Chrome extension. Its Chrome Web Store privacy section says it handles personally identifiable information, personal communications, user activity and website content, not sold or used for unrelated purposes; the maker says your year is saved only in your browser and 'Delete my data' or uninstalling removes it.")
add("Substack Press","https://chromewebstore.google.com/detail/substack-press/egnglokocbjadbmecmohjaachbbacabi","planning",
 "Free (no in-app purchases listed on its Chrome Web Store page).",
 "Printing a Substack post, or a whole newsletter with a cover and table of contents, in clean book, magazine or classic layouts (or saving it as a PDF)",
 "A tiny free extension for reading Substack on paper. It turns any post into a print-ready page with subscribe boxes and buttons removed, or binds the issues you pick from a newsletter into one document with a cover and a table of contents, in an A5 book, two-column A4 magazine or one-column A4 classic layout; Save as PDF works too. For writers it's a quick way to proofread a long post on paper or make a PDF of your own free archive. Paid posts print in full only if you're subscribed; otherwise you get the free preview. It is still very small (v1.1.0, updated December 15, 2026, 12 users, no ratings when we checked; works on substack.com, *.substack.com and custom domains) and it isn't a book-publishing tool: check you have the rights before sharing a bound copy of anyone else's newsletter.",
 substack_specific=True, free_plan=True, verified=V56,
 pricing_source="Chrome Web Store listing (v1.1.0, updated Dec 15, 2026, 12 users, no ratings, no in-app purchases listed; developer declares it collects no data); re-checked 2026-12-19",
 notes="Made by Niklas Weber; independent, not affiliated with Substack. Chrome extension. Its listing says it needs no account, does no tracking and talks only to Substack to load the posts you choose; it works on substack.com, *.substack.com and newsletters on their own domain.")

# ---------- added 2026-12-18 ----------
add("Substack Archive Search","https://chromewebstore.google.com/detail/substack-archive-search-o/nfilihaooibglgilhcnipnifjjoeaenb","planning",
 "Free (5 daily publication scans of headlines, dates and metrics, plus optional bonus credits). Deep Pro Tier: $1.99/wk, $3.99/mo or $34.99/yr via a 16-character license key (unlimited scans and full-text indexing of free and signed-in paid posts).",
 "Writers who research across their own backlist or dozens of Substack archives without slow scrolling",
 "A fast browser sidebar (Chrome and Firefox) that builds an offline IndexedDB index of any Substack publication, including custom domains, so you can filter posts by title, date, likes, comments or full-text prose in milliseconds. Full-text search and subscriber-only posts (read through your signed-in session) require Deep Pro ($3.99/mo or $34.99/yr); the free tier covers 5 daily scans of headlines and metrics. Worth noting before installing: it asks for broad <all_urls> host access to detect Substack newsletters on custom domains, and while stored articles stay locally in your browser, daily quota checks, Stripe licensing and stripped interaction metrics talk to its Google Cloud Run backend. Small (v1.1.1, updated Dec 13, 2026, 166 users, 5.0 from 19 ratings). If you only search your own archive occasionally, Substack's built-in search is free.",
 substack_specific=True, free_plan=True, verified=V55,
 pricing_source="Chrome Web Store listing (Substack Archive Search - Offline Post Indexer, v1.1.1, updated Dec 13, 2026, 166 users, 5.0 from 19 ratings; Free 5 daily publication scans; Deep Pro Tier $1.99/wk, $3.99/mo, $34.99/yr), checked 2026-12-18",
 notes="Made by Neo Cortex LLC (Sheridan, WY); independent, not affiliated with Substack. Works in Chromium browsers and Firefox on *.substack.com and custom writer domains.")

add("Substack PDF Downloader","https://chromewebstore.google.com/detail/substack-pdf-downloader-e/nmdgbflelkmbjonflhecblchpglckegk","planning",
 "Free (up to 10 downloads per day); Pro plans (in-extension upgrade; price not listed on its Chrome Web Store page or website) add higher limits, batch archive downloads with smart duplicate skipping, and automatic Google Drive, Dropbox or Yandex Disk sync.",
 "Exporting your own posts, paid archive or Substack Notes to clean PDF, Markdown, JSON or plain text for backups, Obsidian/Notion or NotebookLM",
 "One of the most used Substack export extensions (3,000 users, 4.9 from 78 ratings, v1.5.0 updated Dec 18, 2026). Unlike print-only tools, it exports to Markdown, JSON and plain text alongside PDF, and it also downloads Substack Notes with attachments and replies intact, which makes it practical for backing up your own archive or feeding past posts into Obsidian, Notion or NotebookLM. Paid posts export in full if you have access in your logged-in browser, and the developer declares it collects no user data. The catch is pricing transparency: the free tier caps you at 10 downloads a day, and Pro plan prices are not published on its store listing or website, so you only see the cost after installing. If you just want a free bound PDF or paper print of posts with no daily limit, Substack Press is completely free.",
 substack_specific=True, free_plan=True, verified=V56,
 pricing_source="Chrome Web Store listing (Substack PDF Downloader - Export Substack to PDF, Markdown, JSON, Text, v1.5.0, updated Dec 18, 2026, 3K users, 4.9 from 78 ratings; 'Free users get 10 downloads per day', 'Pro plans offer higher limits and batch downloading and cloud sync') + neocortexai.in/substack-pdf-downloader, checked 2026-12-19",
 notes="Made by Neo Cortex LLC (Sheridan, WY; same studio behind Substack Archive Search); independent, not affiliated with Substack. Chrome extension (5.49 MiB). Developer is D-U-N-S verified and declares no data collection.")

CATS = [
 dict(slug="growth",name="Growth & Notes",desc="Referral networks, recommendation swaps, signup embeds and Substack Notes tools that bring in new subscribers."),
 dict(slug="analytics",name="Analytics",desc="See which posts, Notes and channels actually turn readers into free and paid subscribers."),
 dict(slug="social",name="Cross-posting & Social",desc="Schedule and repurpose your writing for X, LinkedIn, Threads, Bluesky and Notes."),
 dict(slug="design",name="Design",desc="Header images, social cards and brand visuals without hiring a designer."),
 dict(slug="editing",name="Editing & Proofreading",desc="Catch typos, tighten sentences and keep your voice."),
 dict(slug="planning",name="Planning, Research & Automation",desc="Editorial calendars, idea capture, research and automations."),
 dict(slug="ai",name="AI Writing & Research",desc="AI assistants for brainstorming, outlining, critique and research. Use with care."),
 dict(slug="audio",name="Audio, Podcast & Video",desc="Record, edit and repurpose audio and video for Substack podcasts and social clips."),
 dict(slug="embeds",name="Embeds & Interactive",desc="Forms, charts and link pages that add interactivity around your newsletter."),
 dict(slug="monetization",name="Sponsorships & Monetization",desc="Sponsor marketplaces, digital product sales and tips beyond paid subscriptions."),
]
slugs=[t['slug'] for t in T]; assert len(slugs)==len(set(slugs))
add("Substack Exporter","https://store.rxliuli.com/extensions/substack-exporter/","planning",
 "Free ($0: Markdown, HTML and CSV exports up to 100 records per task, one export at a time, including paid posts you subscribe to). Pro $19.99 one-time lifetime license (unlimited records per task, EPUB export for Kindle/Kobo, PDF export, offline image/media bundling, unlimited concurrent tasks).",
 "Writers who want an Obsidian/Notion-ready Markdown archive with YAML frontmatter, an EPUB of their publication, or CSV backups of comments, chat threads and Notes",
 "A local-only browser extension (Chrome, Edge and Firefox, including Edge on Android; no Safari) that exports Substack posts, paid subscriber posts you have access to, comment trees, chat threads, Notes and subscriptions to Markdown, HTML, EPUB, PDF or CSV, with automatic rate-limit pausing and resume. The $19.99 one-time Pro price is clear and avoids another subscription. It is still early (Chrome Web Store v0.0.19, updated Dec 18, 2026, 124 users on Dec 22, 2026 (122 on Dec 21, 118 on Dec 20), 5.0 from 2 ratings), so test the free 100-record tier on your own publication before buying Pro.",
 substack_specific=True, free_plan=True, verified=V57,
 pricing_source="official site (store.rxliuli.com/extensions/substack-exporter/ pricing cards: Free $0 up to 100 records/task, Pro $19.99 one-time lifetime license) + Chrome Web Store listing (v0.0.19, updated Dec 18, 2026, 118 users, 5.0 from 2 ratings, developer rxliuli.com, discloses no data collection; Chrome Web Store re-checked 2026-12-21: v0.0.19, 122 users, 2 ratings, pricing unchanged); checked 2026-12-20",
 notes="Chrome Web Store: https://chromewebstore.google.com/detail/substack-exporter-posts-t/kdjgakdlfmnannlinagjaegihjbfehom. Runs 100% locally in your browser using your existing session; does not bypass paywalls. Independent, not affiliated with Substack.")

add("Stackscraper","https://stackscraper.com/","planning",
 "Free ($0: 10 exports per month, with full reply depth, JSON, CSV and Markdown and clean output mode). Pro 'launch price' $5.99/month billed monthly, or $39 billed annually ($3.25/month), for unlimited exports and resume-from-last-export. License key by email, cancel anytime.",
 "Saving Substack chat threads, with replies and nested sub-replies, as JSON, CSV or Markdown",
 "A Chrome extension (listed as 'Substack Chat Exporter by Stackscraper') that saves a Substack chat thread from the page you're on, keeping replies and nested sub-replies in order, as JSON, CSV or Markdown. It runs locally in your logged-in browser, needs no account, and Pro can pick up from your last export instead of starting over. That makes it useful if you run a busy subscriber chat and want a searchable archive of the questions readers ask, or if you want to feed chat discussions into an AI tool. The catches: it is small and unrated (v1.5.7, updated Dec 18, 2026, 137 users, no ratings), and the free tier stops at 10 exports a month. Substack Exporter also saves subscriber chat threads to CSV as part of a wider archive backup, so if you already use it you may not need a separate chat tool. Try Stackscraper's free tier on one thread first.",
 substack_specific=True, free_plan=True, verified=V58,
 pricing_source="official site (stackscraper.com pricing section: Free $0, 10 exports per month; Pro launch price $5.99/month billed monthly or $3.25/month, $39 billed annually) + Chrome Web Store listing (Substack Chat Exporter by Stackscraper, v1.5.7, updated Dec 18, 2026, 137 users, no ratings, offers in-app purchases, developer in Oslo, Norway); checked 2026-12-21",
 notes="Chrome Web Store: https://chromewebstore.google.com/detail/substack-chat-exporter-by/niaopkogimfnghfknokmogppepoaefld. Chrome only. Its terms of service (updated Dec 16, 2026) say the extension reads Substack pages visible in your current browser session and writes exports to your device without sending content to a Stackscraper server. Uses your existing session, so it can export chats you already have access to; it does not unlock chats you can't see. Independent, not affiliated with Substack.")

add("Vurro","https://vurro.net/","growth",
 "Free: the Chrome and Firefox extension and the iOS and Android apps. Vurro Premium is an optional subscription bought inside the mobile app (the app store shows the price; vurro.net does not list it) and adds Advanced Search across chats, extra alerts and read-position sync.",
 "Writers who run busy Substack chats and lose track of unread threads, replies and mentions",
 "A free browser extension and mobile app that add chat tools Substack doesn't have: threads open at the first message you haven't actually seen (Substack marks a whole thread read when you open it), you can mark messages unread, and you get bookmarks, watched users, filters for unread or bookmarked threads, search inside a thread, and direct links to any message. For a writer with an active subscriber chat, that makes it easier to find the replies waiting on you and the questions worth turning into posts. It's a young, small project (Chrome Web Store v2.5.0, updated Dec 15, 2026, 108 users, 5.0 from 2 ratings), and Premium's price is only shown in the mobile app. The free extension is enough to try; if your chat is quiet, Substack's own chat is fine.",
 substack_specific=True, free_plan=True, verified=V58,
 pricing_source="official site (vurro.net: 'Free. Runs entirely on your device'; 'The browser extension and the mobile app are both free. Vurro Premium is an optional subscription you buy in the mobile app. The store shows the price') + Chrome Web Store listing (Vurro for Substack, v2.5.0, updated Dec 15, 2026, 108 users, 5.0 from 2 ratings); checked 2026-12-21",
 notes="Chrome Web Store: https://chromewebstore.google.com/detail/vurro-for-substack/iiikcncocbihjgghlcmdbimdnkjbemdc; also on Firefox Add-ons, the App Store and Google Play. Works inside Substack's own chat pages with the account you're signed in to; bookmarks, watched users and settings are stored in your browser. Chat owners and editors can also manage chats, lock threads and ban members from it. Independent third-party client, not affiliated with Substack.")

add("SubStat","https://escribirycobrar.com/substat/en/","analytics",
 "Free: 7 days with the full dashboard (no card); after that, the report on your latest post plus one more full report a week, plus Momentum cards, \"Today\", alerts and the daily AI prompt stay free. Full: $49 one-time (taxes included), no subscription, 12 months of new versions included (it keeps working after that), on up to 3 browsers. No refunds.",
 "Writers who send regularly and want to see which emails lose subscribers, which free readers look ready to pay, and which paid subscribers are about to cancel",
 "A Chrome extension (desktop Chrome, Edge or Brave; English and Spanish) that adds six views inside your own Substack dashboard: a Cockpit comparing the last 30 days with the 30 before, a report on every post against your usual email (who read to the end, who unsubscribed within 24 hours, who it brought in), reader segments it can create in your Substack (upgrade candidates, dormant readers, people about to leave), a Money view on paid retention and cancellations, Momentum cards that open Notes prefilled for you to post, and prompts that package your numbers for ChatGPT, Claude or Gemini. Its focus on unsubscribes after each email and on readers ready to upgrade is more specific than most analytics extensions here. The $49 one-time price avoids a subscription, but it's new and small (Chrome Web Store v1.0.2, updated Dec 19, 2026, 39 users, 5.0 from 3 ratings), there are no refunds, and after the trial the free tier is limited. Use the 7 full days to see whether its reports change what you send before paying.",
 substack_specific=True, free_plan=True, verified=V59,
 pricing_source="official site (escribirycobrar.com/substat/en/ pricing cards: Free $0, 7 days full dashboard, then latest-post report plus one more full report a week; One-time Full $49 once, no subscription, 12 months of new versions, up to 3 browsers; 'No refunds'; 'Taxes included'; payment by Whop) + Chrome Web Store listing (SubStat, v1.0.2, updated Dec 19, 2026, 39 users, 5.0 from 3 ratings, offers in-app purchases, developer Iván López Fernández, Spain); checked 2026-12-22",
 notes="Chrome Web Store: https://chromewebstore.google.com/detail/substat-%C2%B7-substack-analyt/gnffigeekbpggkdfodbbaaofkhfmeoii. By Escribir y cobrar; independent, not affiliated with Substack. Its listing says it reads your stats in your browser with your own Substack session and never sends them anywhere, its only server checks license keys, and it only writes to Substack when you create a segment. Desktop only; not Safari or Firefox.")

add("Substack Video Downloader","https://chromewebstore.google.com/detail/substack-video-downloader/ciplbnnhcnnbihlmohbkncnpbanfoodg","planning",
 "Listed as Free on the Chrome Web Store, which does not list in-app purchases. The feature list says downloads up to 1080p are a Pro feature, but no Pro price is published on the store listing or the developer's site.",
 "Writers who publish video posts or podcast episodes on Substack and want their own MP4 or MP3 files saved locally or synced to Google Drive or Dropbox",
 "A Chrome extension from Neo Cortex LLC (the studio behind Substack PDF Downloader) that detects the video and audio players on a Substack post and saves videos as MP4 and audio posts or podcast episodes as MP3, one at a time from a button on the player or all at once from the extension popup. It can name files by post title, sort them by publication and date, and upload downloads to Google Drive, Dropbox or Yandex Disk. For a writer who publishes video or audio, it's a practical way to keep local copies of your own episodes alongside a text backup. It is the most widely used Substack extension we've added recently (v1.2.0, updated Dec 19, 2026, 2,000 users, 4.9 from 33 ratings). Two caveats: the listing says 1080p is a Pro feature without listing a Pro price or in-app purchases, and it only saves media you can already view while logged in, so use it for your own work or content you're allowed to keep.",
 substack_specific=True, free_plan=True, verified=V59,
 pricing_source="Chrome Web Store listing (Substack Video Downloader, v1.2.0, updated Dec 19, 2026, 2K users, 4.9 from 33 ratings, no in-app purchases listed, developer Neo Cortex LLC; summary ends 'Free.'; feature list: 'Supports high-quality downloads up to 1080p (Pro)'); checked 2026-12-22",
 notes="Made by Neo Cortex LLC (Sheridan, WY); independent, not affiliated with Substack. Chrome extension. The listing says detection and downloads happen in your browser, and that paid posts can be downloaded only if you are logged in and have access to view them. Works on substack.com and custom Substack domains. The developer's site (neocortexai.in) has no page for this extension.")


add("SubStoke","https://substoke.com/","growth",
 "30-day free trial with all features (no card required). Debut (Free) forever: take-home pay, year/custom recap, manual reader emails, top 10 customers, 5 collaborator matches/mo, 10 auto-sent emails per action/mo. Paid tiers scale automatically with monthly paying customers (billed at month-end): Rising $19/mo (up to 1,000), Headliner $49/mo (1,001–5,000), Marquee $99/mo (5,001–10,000).",
 "Paid-tier Substack writers who want collaborator matches, net take-home pay after Stripe/Substack fees, and personal retention emails",
 "Built specifically for Substack writers, with a genuinely useful free tier and a fair billing model: paid plans scale up or down at month-end based on your actual paying customers in Stripe, and the 30-day trial needs no card. Its four parts — collaborator matching based on your writing, a shareable recap of your posts and streak, net take-home pay after Substack and Stripe fees, and personal emails for failing cards, upgrades and anniversaries sent from your own address — cover real paid-newsletter jobs. Most of the value kicks in once you have paid subscribers and connect Stripe; if you're still free-only, stick to the Debut free plan for the recap and five monthly collaborator matches.",
 substack_specific=True, free_plan=True, verified=V60,
 pricing_source="official site (substoke.com and substoke.com/pricing: 30-day full trial no card; Debut Free; Rising $19/mo up to 1,000 paying customers/mo, Headliner $49/mo 1,001–5,000, Marquee $99/mo 5,001–10,000, billed at month-end; checked 2026-12-23)",
 notes="Independent, not affiliated with Substack. Connects to Stripe for paying-customer counts and net take-home pay; also accepts a Substack subscriber export to rank free readers. Manual thank-you, upgrade and win-back emails send from your own email address.")

add("Auphonic","https://auphonic.com/","audio",
 "Free: 2 hours/month of processed audio (adds an Auphonic jingle to free productions; unused hours don't roll over). Recurring credits: S $13/mo or $11/mo billed yearly (9 hrs/mo), M $30/mo or $25/mo yearly (21 hrs/mo), L $64/mo or $52/mo yearly (45 hrs/mo). One-time credits (never expire): 5 hrs $12, 10 hrs $23, 25 hrs $55. Minimum 3 minutes billed per production.",
 "Substack podcasters and writers recording voiceovers who want automatic leveling, noise removal, loudness specs and multitrack mixdown",
 "A dependable, no-fuss audio post-production engine used by podcasters for years. Upload a raw recording and it handles noise and reverb reduction, speaker leveling, de-essing, filler-word and silence cutting, loudness standards and multitrack ducking without needing DAW skills. The 2-hour free tier is enough for a weekly voiceover if you can live with the jingle; otherwise a $12 five-hour one-time credit pack removes the jingle and never expires, which beats another monthly subscription for occasional episodes.",
 free_plan=True, verified=V60,
 pricing_source="official site (auphonic.com/pricing USD table and auphonic.com/help/web/pricing_faq.html: Free 2h/mo with jingle; S $13/mo or $11/mo yearly for 9h, M $30/$25 for 21h, L $64/$52 for 45h; one-time 5h $12, 10h $23, 25h $55; 3-min minimum per production; checked 2026-12-23)",
 notes="Web app; processes single-track and multitrack audio/video files and outputs MP3, AAC and other podcast formats. Loyalty Rewards add extra monthly hours on recurring plans after 6, 12 and 24 months.")

add("Letterstats","https://letterstats.com/","analytics",
 "Free forever (search 507K Substack newsletters, 30 days of growth history, category leaderboards, watch 1 newsletter or brand, 3 full views/mo). 14-day free trial of paid plans (no credit card). Creator $15/mo ($150/yr), Sponsor Seller $49/mo ($490/yr), Pro $149/mo ($1,490/yr), Agency $299/mo ($2,990/yr), Enterprise custom. USD, tax included; 14-day full refund.",
 "Benchmarking your newsletter against Substack peers, finding recommendation partners, and spotting brands that sponsor newsletters like yours",
 "A public Substack market-intelligence database tracking over 500,000 newsletters, 1.6M recommendation links, and 4,800+ sponsor brands — no Chrome extension or Substack login needed. It answers the outside-in questions your own dashboard cannot: how your growth and cadence compare to newsletters in your size band, who recommends whom (and who is likely to recommend you back), and which brands already buy ads in similar publications (with the post, promo code, ad copy, and a suggested rate on Sponsor Seller). Revenue figures are public estimates shown as low/mid/high ranges rather than exact Stripe totals. The Free forever tier and 14-day no-card trial make it easy to test before paying $15/mo for Creator or $49/mo for Sponsor Seller.",
 substack_specific=True, free_plan=True, verified=V61,
 pricing_source="official site (letterstats.com and letterstats.com/pricing: Free $0/mo, 14-day no-card trial, Creator $15/mo or $150/yr, Sponsor Seller $49/mo or $490/yr, Pro $149/mo or $1,490/yr, Agency $299/mo or $2,990/yr, Enterprise custom; USD tax included, 14-day full refund; checked 2026-12-24)",
 notes="Web app using public Substack data (507K newsletters tracked, 27M posts indexed, 1.6M recommendation links, 4,800+ sponsor brands as of Dec 24, 2026). Independent, not affiliated with Substack.")

add("Wispr Flow","https://wisprflow.ai/","ai",
 "Free: $0 (no credit card; dictation in any app with a weekly word allowance, plus Notetaker with 30-day history and MCP access). Pro: $15/mo or $12/mo billed annually (unlimited dictation, unlimited Notetaker history, Gmail/Slack/Notion connectors). Growth: $23–$33/mo ($18–$26/mo annual); Enterprise custom.",
 "Writers who think faster out loud and want clean first drafts, Notes, and replies typed straight into Substack or any editor",
 "A genuinely fast voice-to-text dictation app (Mac, Windows, Linux, iPhone, iPad, Android) that cleans up filler words, self-corrections, and repetition as you speak, rather than dumping raw transcript text into your draft. It also bundles a meeting and voice-memo Notetaker with speaker ID and MCP access for Claude or ChatGPT. The free tier requires no card and is enough to test whether dictating first drafts fits your rhythm before paying $12/mo billed annually for Pro. The catch: dictation still needs a real editing pass so your posts keep your written voice, and daily writers will hit the free weekly word allowance quickly.",
 free_plan=True, verified=V62,
 pricing_source="official site (wisprflow.ai/pricing: Free $0 with weekly dictation allowance and 30-day Notetaker history; Pro $15/mo or $12/mo billed annually for unlimited dictation and Notetaker history; Growth $23 limited / $33 full monthly or $18 / $26 annual; Enterprise custom; checked 2026-12-25)",
 notes="Works system-wide in any app (including the Substack editor, Notes, Notion, and Google Docs) across Mac, Windows, Linux, iPhone, iPad, and Android. SOC 2 Type II and ISO 27001 certified; users can opt out of model training in settings.")

add("Book a Sponsor","https://bookasponsor.com/","monetization",
 "$1 card check unlocks 200 sponsor emails sent for you; after that, 10¢ per email sent (initial pitches and follow-ups both count), invoiced weekly in blocks ($20 first block, then $50), or optional non-expiring credit packs ($37 for 500 emails up to $599 for 10,000). 0% commission when you close deals yourself, or 15% only when a sponsor pays if you turn on Close-for-You. 30-day first-reply money-back guarantee.",
 "Niche newsletters ready to pitch brands that already sponsor similar publications, without paying a monthly retainer",
 "A transparent outbound alternative to passive sponsorship marketplaces: paste your publication link to see brands that sponsored similar newsletters, podcasts, or YouTube channels in the last 90 days, then pay 10¢ per automated pitch instead of a monthly subscription. Includes a hosted media kit and booking page, 0% commission if you close replies yourself, and a 30-day first-reply guarantee. Its own live 30-day numbers (through Dec 25, 2026) set realistic expectations: 2.6 brand yeses per 1,000 pitches sent and an average booked sponsorship of $486. The catch: cold outreach works best once your niche has active sponsors and enough opens to justify $300–$500+ placements; smaller or general-interest Substacks can burn through pitch credits faster than deals close.",
 free_plan=False, verified=V62,
 pricing_source="official site (bookasponsor.com/pricing: $1 card check for 200 emails, then 10¢/email in weekly $20/$50 blocks; optional non-expiring credit packs $37/500, $79/1,000, $299/4,000, $599/10,000; 0% commission self-closed or 15% Close-for-You; 30-day first-reply guarantee; live 30-day stats through Dec 25, 2026: 50,628 pitches, 132 brand yeses, 8 booked sponsorships averaging $486; checked 2026-12-25)",
 notes="Works for newsletters, podcasts, and YouTube channels. Independent third-party service, not affiliated with Substack. Daily sending defaults to 50 new brands/day (adjustable 10–100 on the dashboard); pause or cancel anytime with nothing owed for unsent emails.")


add("Superwhisper","https://superwhisper.com/","ai",
 "Free: $0 (unlimited local Whisper models in 100+ languages, works in any app on Mac, Windows, Linux, iOS and Android, custom prompt control, plus 3,000 free words to test Pro features). Pro: $8.49/mo, $84.99/yr (2 months free), or $249.99 one-time lifetime license on superwhisper.com (App Store and Google Play prices are higher; 14-day refund; 40% student discount; one license covers all your devices). Enterprise custom.",
 "Writers who want offline-capable voice-to-text drafting, custom AI formatting modes, or a lifetime license instead of a monthly dictation subscription",
 "A fast, flexible AI dictation app that works inside Substack's editor, Notes, Notion, Gmail, or any other app across Mac, Windows, Linux, iOS, and Android. Unlike cloud-only dictation tools, its free tier gives you unlimited local Whisper transcription, and Pro ($8.49/mo, $84.99/yr, or $249.99 once) adds cloud and advanced local models, audio/video file transcription, custom AI formatting modes, and the option to bring your own API keys. If you dictate regularly, the $249.99 lifetime license pays for itself in under two years compared with Wispr Flow's $144/yr Pro plan. The catch: local offline models only run smoothly on Apple Silicon Macs (Intel Macs rely on cloud models), and spoken drafts still need a human editing pass before you hit publish.",
 free_plan=True, verified=V63,
 pricing_source="official site (superwhisper.com, superwhisper.com/checkout, superwhisper.com/llms-full.txt: Free $0 with unlimited Whisper models and 3,000-word Pro trial; Pro $8.49/mo, $84.99/yr, or $249.99 one-time lifetime on web; 14-day refund; 40% student discount; checked 2026-12-26)",
 notes="Available on macOS, Windows, Linux, iOS, and Android; one Pro license activates across all your devices. SOC 2 Type II certified and HIPAA compliant. Offline models require Apple Silicon on Mac for best speed.")

add("SponsorGap","https://sponsorgap.com/","monetization",
 "7-day full-access free trial (no credit card required); after the trial, you keep a free account with limited data. Starter $39/mo (browse 1,000+ sponsors, basic contact info, export up to 1,000 sponsors/week); Growth $89/mo (5,000 exports/week, funding round intelligence, limited API, MCP); Enterprise $199/mo (5,000 exports/week, full API); Managed $999/mo + 10% success fee; Managed Premium $2,999/mo (no success fee). SponsorGap's homepage and pricing page list different team limits, so confirm seat counts with the company.",
 "Niche Substack writers who want a searchable database of active newsletter sponsors and contact info to run their own outbound pitches",
 "Tracks over 90,000 newsletter, podcast, and YouTube sponsorships (adding roughly 2,200+ placements a week) so you can see which brands already buy ads in publications like yours, where they ran, and who to contact. Useful if you prefer building your own sponsor pipeline rather than waiting on passive marketplaces—especially while Swapstack stays offline. The 7-day no-card trial lets you check whether your niche actually has active advertisers before paying; afterward, the account switches to a free version with limited data. The catch: at $39/mo minimum, it only pays for itself if you consistently send pitches and have enough opens to book $300–$500+ placements; if you'd rather pay per pitch sent with no monthly fee, compare Book a Sponsor first.",
 free_plan=True, verified=V69,
 pricing_source="official site (sponsorgap.com and sponsorgap.com/pricing: 7-day full access, no card needed; Starter $39/mo, Growth $89/mo, Enterprise $199/mo, Managed $999/mo + 10% success fee, Managed Premium $2,999/mo; tracks 90,401 sponsorships, +2,285/week as of 2026-12-26); re-checked 2027-01-01: prices unchanged; pricing page lists 5,000 weekly exports for Enterprise; homepage FAQ describes a free account with limited data after the trial; homepage and pricing page differ on team limits",
 notes="Covers newsletters, podcasts, and YouTube channels. Independent third-party database, not affiliated with Substack.")

add("To Substack for Obsidian","https://github.com/tcrouzet/obsidian-to-substack","editing",
 "Free, open-source (MIT license); the developer accepts optional donations.",
 "Obsidian users who want to send local Markdown notes to Substack as article drafts or Notes",
 "A free Obsidian community plugin that turns a note into a Substack article draft or publishes it straight to Notes, images included. You sign in to Substack from Obsidian on desktop, and credentials stay in Obsidian's secret storage. It's an early release (v0.0.31, with 245 downloads on Obsidian Stats when we checked on Dec 27, 2026) and uses Substack's undocumented API, which may change. Tables, PDFs, audio, video and embedded notes aren't supported, and the developer says the mobile workflow hasn't been validated.",
 substack_specific=True, free_plan=True, verified=V64,
 pricing_source="GitHub repository (tcrouzet/obsidian-to-substack: MIT license, README and manifest.json v0.0.31) + Obsidian Stats (245 downloads); checked 2026-12-27",
 notes="Independent, unofficial plugin by Thierry Crouzet. Requires Obsidian 1.14 or later. Optional features include language editions and mirroring published Notes to Mastodon.")

add("Substack Sovereign","https://www.substacksovereign.com/","editing",
 "Free $0/mo (1 connected repo, 100 syncs per month, Substack import, email support); Pro $5/mo (unlimited repos and syncs, Substack import, live support).",
 "Writers who keep Markdown posts in GitHub and want each push to create or update a Substack draft",
 "Connect a GitHub repository and push Markdown files with front matter to the default branch; Substack Sovereign converts them into Substack drafts that you review and publish yourself. The free plan is enough for one publication, and Pro is cheap. The tradeoff is access: you give the service your Substack browser session cookies, which it says are encrypted and stored. Those cookies expire periodically, and syncing stops until you paste fresh ones. It supports common Markdown formatting and images via hosted URLs.",
 substack_specific=True, free_plan=True, verified=V64,
 pricing_source="official site (substacksovereign.com pricing section and FAQ); checked 2026-12-27",
 notes="Built by Kevin Today (Today Endeavors). Stores sync metadata, such as Substack draft IDs, in a separate .substack-sovereign/ directory in your repository.")

add("Quiet for Substack","https://chromewebstore.google.com/detail/quiet-for-substack/aodcefnebkdilkehfbmbnfhkcaojmiid","growth",
 "Free and open source (GPL-3.0). No account required.",
 "Writers who get distracted by the Substack feed and want to plan Notes without paying for a scheduler",
 "Hides the Substack home feed behind a switch and widens the Notes editor, with panels for embedding your earlier Notes and quoting passages from posts. You can set daily Note slots, see the hours when your Notes get the most engagement, and move or edit scheduled Notes on a 15-day calendar. Its maker says everything stays in your browser and the extension only talks to Substack using your own login. It's a small, new project (v1.4.0, 12 users and no ratings on the Chrome Web Store when we checked on Dec 28, 2026), and its README warns that Substack's frequent layout changes can break features.",
 substack_specific=True, free_plan=True, verified=V65,
 pricing_source="Chrome Web Store listing (Quiet for Substack, v1.4.0, updated Nov 27, 2026) + GitHub repository (manon-vbk-design/quiet-substack README, GPL-3.0); checked 2026-12-28",
 notes="Independent, not affiliated with Substack. Chrome extension, available in English and French.")

add("NoStack","https://nostack.space/","planning",
 "Free to add to Chrome, according to its official site; no paid plan is listed there. Requires a Notion account.",
 "Writers who collect research and ideas from other Substack posts in a Notion database",
 "Saves a full Substack article or Note into Notion in one click, keeping headings, images, quotes and formatting, along with the author, publication and source link. An optional auto-save mode saves any article you read for more than 30 seconds, and an optional public reading list shares the titles and summaries of what you've saved. It's useful if your editorial calendar already lives in Notion. The listing says its content scripts run on substack.com, so check it works if you read publications on custom domains. It's a small tool (15 users and 1 rating on the Chrome Web Store on Dec 28, 2026, last updated June 29, 2026).",
 substack_specific=True, free_plan=True, verified=V65,
 pricing_source="official site (nostack.space: 'Add to Chrome — Free') + Chrome Web Store listing (NoStack, v1.2.3, updated June 29, 2026); checked 2026-12-28",
 notes="Built by Gabe Fletcher (Compounded Content). Connects to Notion through OAuth. Works in Chromium browsers including Chrome, Edge, Brave, Arc and Vivaldi.")

add("Pulso","https://aspulido.com/pulso","editing",
 "Free, no ads; the maker accepts optional coffee donations.",
 "Fiction writers serializing stories on Substack who want to check rhythm, repetition and dialogue",
 "Highlights repeated words, same-length sentences, named emotions, clichés and long speeches, and charts the rhythm of your prose directly in the Substack editor. Its maker describes it as a tool for fiction writers, so it's a better fit for serialized stories than for general newsletters. Analysis runs in your browser, and the maker says your text isn't sent anywhere. It's a very small project: the Chrome Web Store showed 10 users and no ratings on Dec 29, 2026, and the maker's site is mostly in Spanish, though the tool works in English.",
 free_plan=True, verified=V66,
 pricing_source="official site (aspulido.com/pulso: 'Free', 'Pulso is free and has no ads') + Chrome Web Store (v0.2.0) + Firefox Add-ons (v0.2.0); checked 2026-12-29",
 notes="Made by A.S. Pulido. Available for Chrome and Firefox and as a Google Docs add-on; Opera is awaiting approval. Cliché and filter-word checks were added in version 0.2.0.")

add("Substack Comments Exporter","https://chromewebstore.google.com/detail/substack-comments-exporte/facnlnnhabogngbdblmidcnmfomepolj","planning",
 "Free version with in-app purchases. A paid subscription raises the limit to 20,000 comments at a time and adds premium support; the listing doesn't show the price, which it says appears inside the extension.",
 "Reviewing the reader comments on a Substack article in a spreadsheet",
 "Adds a download button next to the comment count on a Substack article and saves the discussion as CSV, Excel or JSON. The maker says collection and file generation happen locally in your browser, while its Chrome Web Store disclosure says it handles personally identifiable information. It's useful for sorting through a long discussion for recurring questions, but the listing doesn't state the free version's limit or the subscription price. Only 11 users and 2 ratings on the Chrome Web Store on Dec 29, 2026. Substack Exporter, also listed here, exports comments along with posts and Notes if you need a fuller backup.",
 substack_specific=True, free_plan=True, verified=V66,
 pricing_source="Chrome Web Store listing (Substack Comments Exporter, v1.0.1, updated Nov 12, 2026); checked 2026-12-29",
 notes="Independent, offered by foheklor; not affiliated with Substack. Keep readers' personal details private when sharing exported comments.")

add("VocaScript","https://vocascript.com/transcribe/substack","audio",
 "Free (120 minutes/mo, up to 25 minutes per transcription, 15 transcriptions a day, text export, files kept 7 days); Plus $10/mo (30 hours/mo, up to 4 hours per transcription, all export formats); Pro $25/mo (80 hours/mo); Max $100/mo (320 hours/mo). Monthly billing, plus applicable taxes; annual billing is advertised as 2 months free.",
 "Turning recorded interviews, podcast episodes or Substack audio and video into text",
 "Paste a Substack post link or upload a recording, and VocaScript returns a transcript with speaker labels and timestamps in 100+ languages. You can try it without an account, and its free plan allows 15 transcriptions a day within the monthly limit, whereas Otter.ai's free plan allows only 3 file imports in total. The catch: free transcriptions stop at 25 minutes each, and the page says most Substack links need its browser extension; for your own posts it recommends uploading the original file. Check names and quotes against the recording before publishing them.",
 free_plan=True, verified=V67, pricing_source="official site (vocascript.com/transcribe/substack and vocascript.com/pricing plan cards, comparison table and FAQ); checked 2026-12-30", notes="Independent third-party service; not affiliated with Substack. Free plan exports text only; Word, PDF, SRT, VTT and JSON exports need a paid plan.")

add("Castmagic","https://www.castmagic.io/","audio",
 "Paid. Billed annually: Hobby $239/yr (shown as $19/mo; 30 transcribed hours, library total), Starter $579/yr (shown as $48/mo; 100 hours), Team $1,669/yr (shown as $139/mo; 400 hours, 5 seats). Business from $699/mo. Extra transcription hours can be bought.",
 "Podcast and video creators who want every episode turned into a written Substack draft",
 "Transcribes a podcast, video or interview and drafts a long-form newsletter post, plus show notes, quotes and clips. Its Substack page explains that you paste the formatted draft into the Substack editor, since there's no direct integration. Castmagic said it was loved by 200K+ podcasters and creators on that page on Dec 30, 2026 (its own figure). The catch is cost and hours: Hobby is billed yearly up front and lists 30 transcribed hours as a library total, so check how that allowance works before subscribing. If you only need a transcript, a cheaper transcription tool is enough, and any AI draft still needs editing into your own words.",
 free_plan=False, verified=V67, pricing_source="official site (castmagic.io/pricing annual plan cards and castmagic.io/tools/podcast-to-substack-newsletter FAQ, which calls Castmagic a paid tool); checked 2026-12-30", notes="No direct Substack integration; you copy the draft into Substack and add images, footnotes and the paywall yourself.")

add("Staple","https://victorshammas.com/staple/","planning",
 "Free; the maker accepts optional coffee donations.",
 "Writers who want to read a week of other Substack essays offline as one PDF, EPUB or HTML file",
 "Combines essays from several Substack publications into a single PDF, EPUB or HTML file, removing subscribe buttons and share widgets while keeping footnotes and a link back to each original post. That's handy for reading other writers on a Kindle or catching up before writing a roundup. Its maker says everything runs in the browser and nothing is sent to a Staple server. By default it leaves out short posts (under 400 words), Notes, podcasts and threads, so it's a poor choice for backing up your own full archive. It's a very small project: 11 Chrome Web Store users on Dec 31, 2026.",
 substack_specific=True, free_plan=True, verified=V68, pricing_source="official site (victorshammas.com/staple/: 'Staple is free') + Chrome Web Store listing; checked 2026-12-31", notes="Independent; not affiliated with Substack. Requires desktop Chrome 131 or later.")

add("Substack Assistant Word Basket","https://chromewebstore.google.com/detail/substack-assistant-word-b/kmpaagpmgnljbdgnhekloapcblimcgop","growth",
 "Free, with all features included and no ads.",
 "Writers who want free private notes on Substack readers, commenters and potential collaborators",
 "Adds a private memo area to Substack profiles, with tags and a history of saved comments, and bookmarks posts and phrases so you can search them later. Useful if you keep forgetting who commented last week or which writer you meant to invite as a guest. The listing says data stays in Chrome's sync storage and can be exported as JSON. Only 8 Chrome Web Store users and no ratings on Dec 31, 2026, and the extension hasn't been updated since May 25, 2026, so export backups if you rely on it. Orbit and StackContacts Studio are paid alternatives for tracking Substack relationships.",
 substack_specific=True, free_plan=True, verified=V68, pricing_source="official Chrome Web Store listing (Substack Assistant - Word Basket, which states it is completely free with no feature limits or ads); checked 2026-12-31", notes="Independent third-party Chrome extension. Interface available in English and Japanese.")

add("Substack Signup Kit","https://oakstudios.github.io/substack-signup-kit/","embeds",
 "Free and open source (MIT license). No backend, API keys or additional subscription required.",
 "Writers with their own website who can edit HTML and CSS and want a free custom Substack signup form",
 "Oakstudios announced this kit on Dec 21, 2026. Enter your publication in its generator and copy the embed code, then style the form with your own HTML and CSS. It's a good free alternative to Supascribe if you only need a simple signup form and are comfortable editing code; Supascribe also offers no-code landing pages and popups. Substack doesn't officially support this kit: it uses an undocumented Substack endpoint that could change, and the browser can't always confirm that a signup succeeded. The makers recommend testing it with your publication before putting it on a live site.",
 substack_specific=True, free_plan=True, verified=V69, pricing_source="official GitHub README (oakstudios/substack-signup-kit, MIT license) + oakstudios launch post (Dec 21, 2026): no backend, no API keys, no additional subscriptions; checked 2027-01-01", notes="Independent project by oakstudios, not affiliated with Substack. Load the embed from jsDelivr or host signup.js yourself.")

add("StackSignal","https://stacksignal.app/","growth",
 "Hobbyist $14/mo or $140/yr; Pro $29/mo or $290/yr; Business $69/mo or $690/yr. 7-day free trial on every plan, card required; 30-day money-back guarantee on the first payment. Chrome extension is free to install but requires a plan.",
 "Writers who publish on Substack alongside LinkedIn and Instagram and want stats, messages and welcome DMs in one workspace",
 "Combines Substack, LinkedIn and Instagram stats with Notes scheduling, an inbox for messages and comments, and welcome DMs for new subscribers. The welcome feature, advertised in its Chrome extension update on Dec 31, 2026, lets you approve each message or send automatically from your browser; automatic messages stop when the reader replies or says stop. Worth considering if you want one paid dashboard across several platforms. If you only write on Substack, the free built-in welcome email and Notes scheduler cover the basics. The extension had 7 Chrome Web Store users and no ratings on Jan 1, 2027. Automatic Notes post only while Chrome is open, and the extension handles subscriber and message data, so review its permissions before connecting.",
 free_plan=False, verified=V69, aff=True, aff_url="https://stacksignal.app/pricing", pricing_source="official site (stacksignal.app/pricing: Hobbyist $14/mo or $140/yr, Pro $29/mo or $290/yr, Business $69/mo or $690/yr; 7-day trial, card required) + Chrome Web Store listing (StackSignal for Chrome, v0.5.50, updated Dec 31, 2026); checked 2027-01-01", notes="Made by A Roll Media. Independent; not affiliated with Substack.")

add("Navid.me Post Image Generator","https://navid.me/free-tools/post-image-generator","design",
 "Free; no sign-up, watermark or trial.",
 "Writers who want to turn a Substack Note into a quote card or carousel without opening a design app",
 "Paste a Substack link and the generator draws a quote card, carousel or thread image in your browser. From a Note it reads the text, name, photo and date; from a full post it reads only the title and subtitle, so paste an excerpt yourself if you want to share a longer passage. Exports include PNG, JPG, WebP, carousel PDF and typing video, in eight sizes. A quick free option for one-off cards; use Canva if you need full control over a consistent brand template.",
 free_plan=True, verified=V70, pricing_source="official site (navid.me/free-tools/substack and navid.me/free-tools/post-image-generator); checked 2027-01-02", notes="Made by Navid Moazzez. Independent; not affiliated with Substack.")

add("Substack ToC","https://chromewebstore.google.com/detail/substack-toc/gppehidldaogdcnmnkjhdknlkmaigdph","editing",
 "No price or paid plan is listed on its Chrome Web Store listing. No account required.",
 "Writers of long, sectioned Substack posts who want a clickable table of contents",
 "Adds a ToC button to the Substack editor that scans headings H1 through H4 and inserts a table of contents with links to each section. The developer says it works entirely in the browser and collects no data. Useful for long guides and roundups, and unnecessary for a short essay. It is a small extension (72 users, one rating on Jan 2, 2027) and was last updated January 22, 2026, so check that the links work in a published post before relying on it.",
 free_plan=None, substack_specific=True, verified=V70, pricing_source="Chrome Web Store listing (Substack ToC, v1.0.4, updated Jan 22, 2026); checked 2027-01-02", notes="Offered by Olshansky. Independent; not affiliated with Substack.")

add("Poetrystack","https://chromewebstore.google.com/detail/poetrystack/gkfcmgfihkhakdkgmijjhlbhcjajamla","design",
 "No price or paid plan is listed on its Chrome Web Store listing.",
 "Poets and readers who share poetry from Substack in Notes",
 "Select a poetry block on a Substack post and Poetrystack turns the selected lines into an image card with one of nine backgrounds, then places it in the Notes composer with a link to the original post. It can also copy the selected words as text. Handy if most of what you publish or restack is poetry, and too narrow for most prose newsletters. Very small project: 17 Chrome Web Store users and no ratings on Jan 2, 2027; last updated September 11, 2026.",
 free_plan=None, substack_specific=True, verified=V70, pricing_source="Chrome Web Store listing (Poetrystack, v1.1.0, updated Sep 11, 2026); checked 2027-01-02", notes="Offered by nocturneletters. Independent; not affiliated with Substack.")

json.dump(dict(generated=UPDATED,categories=CATS,tools=T),open('data/tools.json','w'),indent=2,ensure_ascii=False)
from collections import Counter; print(len(T),Counter(t['category'] for t in T))
