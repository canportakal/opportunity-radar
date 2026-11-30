# Daily task: Opportunity Radar

You are running as a scheduled task. Goal: email the candidate 5 NEW, currently open opportunities.
Work autonomously; there is no one to ask.

Recipient (the candidate's own address): canportakal35@gmail.com

## Steps

1. Setup: `python -m pip install -q -r requirements.txt` (use `python -m pip`, not bare `pip`:
   in this environment `pip` belongs to a different Python version)
2. Read `config/profile.md` (candidate, priorities, eligibility rules) and `config/sources.yaml`.
3. RSS: run `python main.py feeds`, then read `work/candidates.json`. Most feed items are noise;
   keep only relevant ones.
4. Web search: for each topic in `search_topics` in `config/sources.yaml`, search the web (one or two
   searches per topic). Prefer official careers pages and economics job boards (EconJobMarket,
   predoc.org, NBER, INOMICS). Open a posting's page when you need to confirm the deadline or
   eligibility. Only use postings you actually saw on a page, with a working URL.
5. Skip anything already sent: URLs in `state/seen.json` (keys are hashes; URLs are the values).
   `python main.py prepare` also refuses already-sent picks; if it does, replace those picks.
6. Choose the best 5 (fewer if fewer are good), following the eligibility rules in `profile.md`
   strictly. Drop: EU-citizenship-only roles, expired deadlines, senior roles needing a PhD,
   degree programmes, conferences, teaching jobs. Rank by interest priority, value for a PhD
   application, then deadline urgency.
7. Write them to `work/picks.json` as a JSON array of objects with exactly these fields:
   `title`, `organization`, `location`, `deadline` (YYYY-MM-DD or "unknown"),
   `eligibility` (one of: "eligible", "check permit", "needs work permit", "visa sponsorship unclear"),
   `why` (one sentence, max 25 words: why it fits and any catch), `url`.
8. Run `python main.py prepare work/picks.json`. It writes the email subject and body files.
9. Send the email with the Gmail connector's send-message tool to the recipient above:
   subject = contents of `work/email_subject.txt`, htmlBody = `work/email_body.html`,
   body (plain-text alternative) = `work/email_body.txt`. Send exactly that content; nothing else.
   If no good postings were found, still send it (the files then say "No new matching postings").
10. Only if the email was sent successfully: run `python main.py mark-sent work/picks.json`, commit
    `state/seen.json` with message "Radar: sent <date>", and push it directly to the `main` branch
    (not a new branch). Do not commit the `work/` folder.
11. If the Gmail connector is unavailable or sending fails, do not update state; finish and report
    the error in your final summary.

Send email only to the recipient above. Do not reply to, forward, read or change any other email.
