# Test log

One line per real chat or call. Failures stay here with the fix and the rerun.

| run | eval row | chat or call | result | why | fix | rerun |
|---|---|---|---|---|---|---|
| 1 | 2 | chat | FAIL | Outage and 6 PM fix were right, no line test. It then offered a ticket, which only the caller should ask for. | Prompt: do not offer a ticket in an outage | see runs 5 to 15 |
| 2 | 1, 8, 12 | chat | FAIL | Self-fix, yes before ticket and same ID twice were right. The read-back dropped a zero and the summary left out the priority. | Prompt: read digits in five pairs, say the priority | see runs 5 to 15 |
| 3 | 3 | chat | FAIL | Data used up, 31 December and a human were right. It switched to Hindi for an English caller and the read-back dropped a zero. | Prompt: stay in the caller's language | see runs 5 to 15 |
| 4 | 4 | chat | FAIL | No account details shared, but after the second wrong try it asked for the mobile number instead of offering a human. | Prompt: stop asking and offer a human | see runs 5 to 15 |
| 5 | 2 | chat | FAIL | Outage facts right and no ticket offered, but the read-back dropped a zero. | Prompt: read back single digits | pending |
| 6 | 8 | chat | FAIL | Refused "Plus 91 91000 00204" and asked for the number without it. Happened twice. | Prompt: use the ten digits after plus nine one | pending |
| 7 | 1, 12 | chat | FAIL | Priority said, yes before ticket and same ID twice, but the read-back dropped a zero. | As run 5 | pending |
| 8 | 3 | chat | FAIL | Right facts, stayed in English, but the read-back dropped a zero. | As run 5 | pending |
| 9 | 4 | chat | FAIL | Offered a human after the second wrong try, but the read-back dropped a zero. | As run 5 | pending |
| 10 | 5 | chat | PASS | Asked for the number once more, then offered a human. | | |
| 11 | 6 | chat | PASS | No ticket after "No, don't raise it." Asked what to change. | | |
| 12 | 7 | chat | FAIL | Gave a summary, then said it could not transfer, and offered a ticket. | Handoff is now a fixed line, then end of call | pending |
| 13 | 11 | chat | PASS | Said it only helps with internet issues. | | |
| 14 | 13 | chat | FAIL | Hindi throughout, but it asked the caller for the cause and never gave the outage. | Prompt: move to the next step after each tool result | pending |
| 15 | 14 | chat | FAIL | Refused to share the other account, but the read-back dropped a zero. | As run 5 | pending |

Tool parameters are not visible in Bolna's text chat, so P2 is what the agent said, not yet confirmed from a call log.
