# EarningsLens
**What changed in the earnings commentary that the revenue number might hide?**

A research prototype by Sai Uppala for buy-side analysts. All data is fictional. No trading or investment recommendations.

**[Download the interactive replay](https://raw.githubusercontent.com/sai67899/Tutorial/main/EarningsLens/replay.html)** and open the saved HTML file locally. No login or API key required. If your browser displays source, save the page as replay.html.

Choose **July · Renewals**, then **October · Renewals**. Revenue growth flips from +10% to −2.27% while management reports a recovery in renewals. Try **Missing topic** to see how the tool handles an unsupported question. Export the selected review as JSON to inspect its inputs and evidence.

The six scenarios are precomputed from fictional reports. Follow-up questions are written by hand. The replay includes all six snapshots locally and illustrates date filtering, not a data access boundary. Regenerate with `python dashboard.py`.

### A 30-second analyst walkthrough
On July 31, an analyst reviewing Aster sees revenue climb from $120M to $132M **(+10%)**. The analyst checks renewals before a portfolio review.

| Available on | Source | Verified excerpt |
| --- | --- | --- |
| April 15 | A1 | Renewals held steady. |
| July 15 | A2 | Renewals slowed in Europe. |

**Follow-up for management** — How much of the slowdown came from fewer contracts versus smaller renewals? Neither report answers that question. An October recovery is deliberately excluded from the July view.

### Run locally
Download the repository and enter the EarningsLens folder. Python 3.10+ works offline with no dependencies.

```sh
python lens.py
python lens.py --issuer Birch --topic orders
python lens.py --as-of 2026-07-14
python lens.py --topic dividends
python -m unittest -v
```

The last two scenarios demonstrate insufficient history and missing topic evidence. Inspect [the data and retrieval logic](lens.py) or [the tests](test_lens.py).

### Architecture
1. Filter by issuer and publication date before selecting the latest two reports. This sample assumes one report per quarter and end-of-day availability.
2. Calculate revenue change in Python. The model never supplies the percentage.
3. Select evidence by literal topic match offline. Optional Claude mode supports semantic selection. Install the anthropic Python package, set ANTHROPIC_API_KEY and ANTHROPIC_MODEL in your environment, then run `python lens.py --claude`. This sends the topic and selected synthetic reports to Anthropic and may incur charges. Live integration is untested.
4. Require both document IDs and exact sentences. Withhold invalid selections. Matching text proves provenance only. Analysts still assess relevance and context.

### Proposed pilot with a hedge fund research team
Start with a single sector and 30 historical questions curated by two analysts. Compare manual review, keyword matching and Claude-assisted selection on the same reports. Include missing disclosures and later corrections. Measure median review time, analyst-rated relevance, unsupported quotes and future-data leakage. Require zero future documents and zero fabricated quotations in the evaluation before widening access.

For institutional use, enforce user entitlements before retrieval, version filings with precise release timestamps, and retain source IDs, model version, latency and rejection reasons in restricted audit logs. A Splunk dashboard could highlight sudden changes in rejection rates. Keep human review before any research note is distributed.
