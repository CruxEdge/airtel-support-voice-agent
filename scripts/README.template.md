# Airtel internet support voice agent

A voice agent that answers "my internet is not working" calls in English and Hindi. It verifies the caller, finds the cause, and gives one clear next step. Student case study with a mock API and mock data, not affiliated with or endorsed by Airtel.

- **Call it:** https://airtel-support-voice-agent.vercel.app/
- **Pitch deck:** https://airtel-support-voice-agent.vercel.app/deck.html
- **Bolna agent ID:** `690c1e5d-4f2e-453a-91f8-e52c732968b8`

## Try it in 60 seconds
1. Open the link, press the call button and allow the microphone.
2. Say "No internet since morning."
3. Give mobile 9100000204, then last four digits 3388.
4. When asked about the cable, say it did not help. Say yes to the ticket.

## Tools
| Tool | Type | When it runs | Waiting line |
|---|---|---|---|
| `verify_account` | Read | First, with mobile and last 4 digits | Thank you. One moment while I check your account. |
| `check_outage` | Read | Caller verified and data left | Let me check for any network issue in your area. |
| `run_line_test` | Read | No outage, still not working | I am running a quick test on your line. |
| `raise_ticket` | Write | Only after a clear yes | I am raising your ticket now. |

If a tool fails, the agent says "Sorry, I can't check that right now", tries a check once more, then offers a person. For a handoff, it says a two-line summary and "I am transferring your call to a human for a better resolution experience."

## Components map
![Components map](docs/components-map.png)

More in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Tests and numbers
[Eval set](evals/eval_set.md) · [Test log](evals/test_log.md) · [One-pager](docs/ONE_PAGER.md)

| Measure | Result | Where it comes from |
|---|---|---|
| Scenarios passed | 12 of 14 | Latest result per row, text chat plus voice evidence for row 9 |
| Model reply time | 0.4 s median, 0.7 s worst | 3 voice calls in Bolna Call History. The agent also waits 0.7 s after the caller stops, and voice adds about 0.13 s |
| Cost per completed call | $0.11 and $0.14 | 1 min 38 s Hindi call and 2 min 31 s English call |

**Still open:** the agent does not hang up by itself after the handoff line in chat, and it reads back only the end of the mobile number, not all ten digits.

## Set it up
1. In Bolna, create an inbound agent using [docs/BOLNA_SETTINGS.md](docs/BOLNA_SETTINGS.md).
2. Paste the prompt below.
3. In Tools, add each JSON below with **Write manually**, and replace `<SANDBOX_KEY>` in Bolna only.
4. Create a web widget key for your domain, set it in `site/config.js`, and host the `site` folder.

## Known limits
- The prompt guides verification and consent. The API does not enforce them.
- Mock data: tickets are not saved.
- Human handoff is simulated. The agent gives a two-line summary, says it is transferring, and ends the call. The exam team confirmed no live transfer is needed. [tools/transfer_call.md](tools/transfer_call.md) has the setup for a real one.
- The case pack has no Telegram, email or handoff-summary endpoint, so the summary is spoken only.

## Prompt
```text
[[PROMPT]]
```

## Tool JSON
[[TOOLS]]
