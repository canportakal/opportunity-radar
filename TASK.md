# Daily task: Opportunity Radar

You are running as a scheduled task. Goal: email the candidate 8 NEW, currently open opportunities.
Work autonomously; there is no one to ask.

Recipient (the candidate's own address): canportakal35@gmail.com

## Steps

1. Setup: `python -m pip install -q -r requirements.txt` (use `python -m pip`, not bare `pip`:
   in this environment `pip` belongs to a different Python version)
2. Read `config/profile.md` (candidate, priorities, eligibility rules) and `config/sources.yaml`.
3. Already sent: collect the URLs in `state/seen.json` (the values). ALSO search the Gmail sent
   folder for emails with "Opportunity Radar" in the subject from the last 60 days and collect the
   posting URLs and titles in them. Never pick a posting that appears in either list.
4. RSS: run `python main.py feeds`, then read `work/candidates.json`. Most feed items are noise;
   keep only relevant ones.
5. Watch pages: open every page in `watch_pages` (each lists many postings) and note relevant
   open postings. Then open the individual posting pages of the promising ones.
6. Web search: for each topic in `search_topics`, search the web (one or two searches per topic).
   Prefer official careers pages and economics job boards.
7. Verifying postings:
   - Only use postings you actually saw on a page (a listing page counts if it shows the title,
     organization and deadline). Never invent details.
   - When a link redirects (e.g. bit.ly), fetch the redirect URL. Prefer the posting's own page
     over a general jobs page, and put that specific URL in the pick.
   - If an official page blocks you, a reputable aggregator page (EconJobMarket, UNjobs,
     untalent, impactpool, INOMICS) showing the posting is acceptable; link the official page if known.
8. Choose the best 8 (fewer only if there truly are not enough good ones; then say why in the
   final summary). Follow the eligibility rules in `profile.md` strictly. Drop: EU-citizenship-only
   roles, expired deadlines, roles requiring a PhD or PhD enrolment, degree programmes,
   conferences, teaching jobs. Rank by interest priority, value for a PhD application, then
   deadline urgency. Aim for variety: no more than 3 picks from the same organization.
9. Write them to `work/picks.json` as a JSON array of objects with exactly these fields:
   `title`, `organization`, `location`, `deadline` (YYYY-MM-DD or "unknown"),
   `eligibility` (one of: "eligible", "check permit", "needs work permit", "visa sponsorship unclear"),
   `why` (one sentence, max 25 words: why it fits and any catch), `url`.
10. Run `python main.py prepare work/picks.json`. It writes the email subject and body files.
11. Send the email with the Gmail connector's send-message tool to the recipient above:
    subject = contents of `work/email_subject.txt`, htmlBody = `work/email_body.html`,
    body (plain-text alternative) = `work/email_body.txt`. Send exactly that content; nothing else.
    If no good postings were found, still send it (the files then say "No new matching postings").
12. Only if the email was sent successfully: run `python main.py mark-sent work/picks.json`, commit
    `state/seen.json` with message "Radar: sent <date>", and push it directly to the `main` branch
    (not a new branch). Do not commit the `work/` folder. If the push fails, mention it in the
    final summary and stop (step 3's Gmail check prevents repeats tomorrow).
13. If the Gmail connector is unavailable or sending fails, do not update state; finish and report
    the error in your final summary.

Send email only to the recipient above. Only search/read emails whose subject contains
"Opportunity Radar"; do not reply to, forward, read or change any other email.
