# One-pager: internet support voice agent

**In this folder:** [Prompt](agent_prompt.md) · [Tool JSON](tools) · [Test log](test_log.md) · [Eval set](eval_set.md)

**Buyer:** Airtel's head of customer support.
**Pain:** "My internet is not working" calls often have a simple cause, but a person still verifies, checks and logs each one.
**Offer:** An agent that verifies the caller, finds the cause and gives a fix time, a self-fix, a ticket or a person.

| Number | Value | Source |
|---|---|---|
| Home broadband customers | 1.54 crore | [TelecomLead, Q2 FY27](https://telecomlead.com/4g-lte/bharti-airtel-q2-fy2027-revenue-rises-17-to-%E2%82%B960878-crore-arpu-hits-%E2%82%B9271-subscribers-reach-692-6-million-128569) |
| Broadband faults per 100 subscribers | 4.26 | [TelecomLead, citing TRAI](https://telecomlead.com/4g-lte/telecom-complaints-in-india-rise-63-how-airtel-jio-vi-and-bsnl-customers-can-escalate-network-billing-and-broadband-issues-128620) |
| Faults a month | about 6.5 lakh | Estimate: the two rows above, read as a monthly rate |
| Human cost per call | ₹67 | Estimate: 8 minutes (assumed) at ₹500 an hour ([MyOperator](https://myoperator.com/blog/ai-support-agent-vs-call-center-india-cost-2026)) |
| Bolna rate for this agent | $0.06 a minute | Bolna dashboard, 23 December 2026 |
| Cost per completed call | $0.11 and $0.14 (about ₹10 and ₹13) | Bolna Call History, two voice calls |
| Model reply time, median and worst | 0.4 s and 0.7 s | Bolna Call History, three voice calls. Excludes the 0.7 s wait after the caller stops |
| Scenarios passed | 12 of 14 | [Test log](test_log.md) |

**Pilot:** 4 weeks, one city, 10% of "no internet" calls.
**Go only if:** at least 40% of calls end without a person or a repeat call in 24 hours, no details are shared before verification, and no ticket is raised without a clear yes.
**Next fixes:** hang up after the handoff, read back the full number, and enforce verification and consent in the API, not only in the prompt.
