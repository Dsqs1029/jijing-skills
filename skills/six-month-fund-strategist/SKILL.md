---
name: six-month-fund-strategist
description: Analyze mutual-fund and ETF portfolios for a roughly six-month tactical cycle by combining current global macroeconomics, geopolitics, rates, currencies, commodities, valuations, earnings, flows, and price trends. Use when Codex receives a fund-holdings screenshot or list, compares portfolio snapshots, explains daily gains and losses, ranks themes, forecasts the next 1-3 and 3-6 months with scenarios, proposes core/offense/defense weights, or defines rebalancing and drawdown controls for a six-month portfolio. Especially suited to mainland-China fund platforms, ETF feeder funds, QDII funds, commodity funds, and small portfolios where fees and duplicate exposure matter.
---

# Six-Month Fund Strategist

Build a six-month tactical fund plan that seeks high risk-adjusted return while explicitly controlling concentration, fees, liquidity, and drawdown. Treat “maximum profit” as an objective under uncertainty, never as a promise.

## Default mandate

Use these defaults only when the user has not supplied better constraints:

- Tactical horizon: about six months, followed by a major review.
- Review cadence: weekly risk check, monthly full review, event-driven risk override.
- Objective: maximize expected six-month return subject to an explicit drawdown budget.
- Portfolio architecture: core + offense + defense.
- Starting architecture: 50% core, 20% offense, 30% defense.
- Planning drawdown budget: 12%-15%; disclose that realized drawdown can be larger.

State every material assumption. Ask only for missing information that would materially change the recommendation; otherwise proceed with labeled assumptions.

## Required workflow

### 1. Establish the mandate

Identify:

- capital amount and whether it includes emergency money;
- six-month start/end dates;
- maximum tolerable loss or drawdown;
- planned contributions or withdrawals;
- locked holding periods and known redemption fees;
- whether the user values raw upside or smoother returns more.

If emergency money is mixed into the portfolio, separate it before constructing the tactical allocation.

### 2. Reconstruct the portfolio

From screenshots or text, extract each fund’s name, share class, value, weight, daily change, holding gain/loss, and any lock or pending transaction. Reconcile totals before drawing conclusions.

Classify underlying exposure rather than relying on fund count:

- China broad equity;
- China sector/theme equity;
- US/global broad equity;
- US/global growth or sector equity;
- gold;
- cyclical commodities such as silver or base metals;
- bonds/cash;
- mixed or opaque products.

Flag duplicate exposure, especially broad US equity + Nasdaq + active Nasdaq, or a broad China index plus several constituent-sector funds. Treat several narrow funds as concentration, not automatic diversification.

Use `scripts/portfolio_math.py` when structured values are available. It calculates weights, daily contribution, group exposure, and target trade gaps; it does not forecast markets.

### 3. Refresh the world-state data

Because finance is time-sensitive, browse current information before making a tactical recommendation. Prefer primary and authoritative sources: central banks, statistics agencies, regulators, exchanges, fund managers, index providers, and company filings. Use reputable financial reporting only to supplement primary sources.

Record an explicit data cutoff. Check at minimum:

- monetary policy, inflation, real yields, liquidity, and yield curves;
- China, US, and major-region growth and earnings direction;
- USD/CNY and other relevant currency trends;
- energy, gold, and industrial commodity regimes;
- wars, sanctions, tariffs, elections, and supply-chain disruptions;
- valuation, breadth, momentum, volatility, and fund flows;
- upcoming six-month catalysts such as policy meetings and earnings seasons.

Do not turn headlines directly into trades. Trace the mechanism:

`event -> growth/inflation/liquidity/FX/earnings -> asset exposure -> user fund`.

Read `references/market-and-portfolio-framework.md` for the full signal checklist, regime mapping, and scenario method.

### 4. Explain what already happened

Separate:

- investment return;
- deposits, withdrawals, and internal transfers;
- pending or delayed NAV updates;
- realized versus unrealized gains;
- QDII time-zone and valuation lag.

For daily attribution, calculate each holding’s contribution to the portfolio result. Do not infer a durable trend from one profitable day.

### 5. Form a forecast as scenarios

Produce:

- 1-3 month directional view;
- 3-6 month base case;
- upside and downside alternatives;
- catalysts that would confirm each view;
- invalidation signals that would overturn it.

Assign probability ranges only when evidence supports them. Clearly label facts, inference, and forecast. Never claim certainty or guaranteed outperformance.

### 6. Construct the tactical portfolio

Use three layers:

- **Core:** broad indexes expected to capture the dominant regional trend.
- **Offense:** a limited number of high-conviction growth or cyclical themes.
- **Defense:** cash, ultra-short bonds, gold, or another exposure with a defensible shock-absorption role.

Keep the number of positions proportional to portfolio size. For a small portfolio, prefer 5-7 functional positions rather than many tiny holdings.

Use the default 50/20/30 architecture only as a starting point. Change it based on the regime and risk budget. Count hidden technology exposure inside broad US indexes when setting Nasdaq and semiconductor limits.

Select at most one rotating tactical theme unless the user has a larger portfolio and a clear reason for more. A theme should normally satisfy:

- positive medium-term trend;
- price above the chosen long-term trend filter, commonly the 120-day moving average;
- stronger 3-month relative momentum than the alternatives;
- a six-month fundamental or policy catalyst;
- acceptable valuation, crowding, and downside asymmetry.

If no theme passes, hold the tactical allocation in defense rather than forcing a trade.

### 7. Convert analysis into an execution plan

Label every current holding as one of:

- add;
- hold;
- stop adding;
- trim when fees permit;
- exit after lock/fee threshold;
- watch pending confirmation.

Give target percentages first and rounded transaction amounts second. Avoid false precision. For very small portfolios, do not recommend trades whose likely benefit is smaller than fees, spread, NAV uncertainty, or minimum transaction size.

Before any redemption recommendation, check or instruct the user to check:

- purchase lots and holding days;
- estimated redemption fee on the sell page;
- A/C share-class cost structure;
- lock period;
- QDII confirmation and settlement delay.

Prefer staged reallocation over same-day all-in switching. Use new contributions to correct weights before selling when practical.

### 8. Install risk controls

Define portfolio-level rules using a cash-flow-adjusted high-water mark. A default ladder is:

- 5% drawdown: stop adding offense;
- 8% drawdown: cut offense roughly in half;
- 12% drawdown: remove offense and raise defense;
- 15% drawdown: reduce core exposure and stop discretionary dip-buying.

Adapt thresholds to the user’s stated tolerance. Explain that mutual-fund NAV delay means these thresholds cannot guarantee an exact stop price.

Require confirmation before re-risking, such as recovery inside the prior risk threshold plus two consecutive weekly closes above the relevant trend filter. Restore risk gradually.

### 9. Define the review loop

- Weekly: check portfolio drawdown and exceptional macro/geopolitical events.
- Monthly: review regime, trend, relative strength, target deviations, fees, and locks; ordinarily make at most one routine adjustment.
- Six-month endpoint: calculate return, maximum drawdown, and contribution by core/offense/defense; retire invalidated themes; then rebuild the next cycle rather than mechanically carrying positions forward.

## Output standard

Lead with the decision, not market narration. Include:

1. current diagnosis and data cutoff;
2. world-state transmission to the holdings;
3. base/upside/downside scenarios;
4. add/hold/trim/exit table;
5. rounded execution sequence;
6. drawdown triggers and next review date;
7. uncertainties and what would change the view.

Use `references/response-template.md` when preparing a full portfolio report.

## Guardrails

- Do not promise “maximum profit,” a fixed return, or a protected maximum loss.
- Do not treat past gains as a reason to add or losses as a reason to wait for breakeven.
- Do not call silver, base metals, or narrow sector funds defensive without evidence.
- Do not equate a large number of funds with diversification.
- Do not provide precise current-market claims without fresh sources and nearby citations.
- Do not hide currency, valuation, correlation, liquidity, or geopolitical risk.
- Do not recommend leverage or borrowing to improve six-month returns unless the user explicitly requests an advanced risk analysis; even then, emphasize loss amplification.
- When evidence is weak, reduce conviction and position size rather than inventing certainty.
