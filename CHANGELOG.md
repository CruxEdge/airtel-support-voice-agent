# Changelog

## 23 December 2026
- First agent: English and Hindi, 4 API tools, outcome fields.
- Changed the pack's `raise_ticket` description, which also fired when a caller asked for a human. Those callers now go to Transfer Call.
- Added the `X-Mesa-Soft-Errors` header so the agent can read error results.
- Silence hangup set to 30 seconds so a caller can check a cable.
- Published the web-call page and the pitch deck.
- First 4 chats: tools worked, but all 4 broke at least one rule. Prompt changed for each cause (see the test log).
- Handoff is now simulated: summary, handoff line, end of call. The exam team confirmed no live transfer is needed.
