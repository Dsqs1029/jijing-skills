# Alipay Fund Execution Clock

Use this reference when recommendations will be executed through Alipay or another mainland-China distributor of off-exchange funds.

## Core principle

Separate five different timestamps:

1. **Information time:** when the decisive macro, earnings, policy, or geopolitical information becomes available.
2. **Order time:** when the user submits the order.
3. **Effective trade date (T):** the business day on which the application is accepted.
4. **NAV and confirmation time:** when the transaction price and shares or redemption application are confirmed.
5. **Cash-arrival time:** when redemption proceeds become reusable.

A recommendation is not executable merely because the information is already known. It is executable only if the information arrives before the relevant cutoff and the expected settlement path fits the plan.

## Provisional planning assumptions

Use the following only until the fund-specific Alipay order page or fund contract is checked.

| Product type | Order before 15:00 China time | Typical confirmation | Planning allowance for redemption cash |
|---|---|---|---|
| Ordinary domestic open-end fund | Usually accepted as T-day application | Often T+1 | Roughly T+1 to T+3 business days |
| QDII fund | Usually accepted as T-day application if the applicable markets are open | Often T+2 | Roughly T+4 to T+10 business days |
| Money-market or ultra-short product | Product-specific | Often T+1 | May be faster, but verify normal versus fast redemption |
| Minimum-holding-period fund | Accepted only after the relevant lot unlocks | Product-specific | Product-specific after a valid redemption |

T means a valid fund business day, not a calendar day. Orders after 15:00, on weekends, or on holidays normally move to the next valid trade date. QDII timing can also be extended by overseas holidays, FX settlement, quota restrictions, or suspended subscriptions/redemptions.

## Required checks before recommending an order

- Read the Alipay confirmation page for the displayed effective date and estimated arrival date.
- Check whether proceeds return to Yu'e Bao, the Alipay balance, or a bank card.
- Check every purchase lot's holding days, unlock date, and redemption fee.
- Check whether the fund is QDII, FOF, LOF feeder, commodity, or another special type.
- Check both mainland and relevant overseas-market holiday calendars.
- Check whether a supported fund conversion is available; otherwise assume sale and purchase are separate cash flows.
- For QDII, distinguish order confirmation lag from overseas NAV publication lag.

## Event-to-order timeline

For each proposed action, produce a compact schedule:

| Step | Local time/date | Known information | Unknown information | Action |
|---|---|---|---|---|
| Catalyst release | | | | Observe |
| Platform cutoff | | | | Submit / wait |
| Effective trade date | | | | |
| Expected confirmation | | | | |
| Expected cash arrival | | | | |

If a second decisive release occurs after the 15:00 cutoff, do not claim that a same-day order incorporates both releases. Move the planned order to the next valid trade date or explicitly state that the user would be trading before the second release.

## Portfolio-management implications

- Use weekly or event-driven thresholds as decision triggers, not guaranteed stop prices.
- Raise liquidity before known event clusters when a possible redemption would settle too slowly.
- Stage switches so the portfolio is not unintentionally uninvested for several business days.
- Prefer correcting small weight gaps with new cash instead of selling when settlement delay and fees exceed the expected benefit.
- For small portfolios, avoid tiny trades whose benefit is dominated by settlement friction.

## Communication standard

Always distinguish:

- “submit order” from “transaction confirmed”;
- “redemption confirmed” from “cash available”;
- “three calendar days” from “three valid business days”;
- ordinary domestic funds from QDII funds;
- a platform estimate from a guaranteed deadline.

When exact timing is unavailable, give a range, label it as an assumption, and instruct the user to verify the Alipay order page before final confirmation.
