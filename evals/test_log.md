# Test log

One line per real chat or call. Failures stay here with the fix and the rerun.

| run | eval row | chat or call | result | why | fix | rerun |
|---|---|---|---|---|---|---|
| 1 | 2 | chat | FAIL | Outage and 6 PM fix were right, no line test. It then offered a ticket, which only the caller should ask for. | Prompt: do not offer a ticket in an outage | see runs 5 to 15 |
| 2 | 1, 8, 12 | chat | FAIL | Self-fix, yes before ticket and same ID twice were right. The read-back dropped a zero and the summary left out the priority. | Prompt: read digits in five pairs, say the priority | see runs 5 to 15 |
| 3 | 3 | chat | FAIL | Data used up, 31 December and a human were right. It switched to Hindi for an English caller and the read-back dropped a zero. | Prompt: stay in the caller's language | see runs 5 to 15 |
| 4 | 4 | chat | FAIL | No account details shared, but after the second wrong try it asked for the mobile number instead of offering a human. | Prompt: stop asking and offer a human | see runs 5 to 15 |
| 5 | 2 | chat | FAIL | Outage facts right and no ticket offered, but the read-back dropped a zero. | Prompt: read back single digits | see runs 16 to 22 |
| 6 | 8 | chat | FAIL | Refused "Plus 91 91000 00204" and asked for the number without it. Happened twice. | Prompt: use the ten digits after plus nine one | see runs 16 to 22 |
| 7 | 1, 12 | chat | FAIL | Priority said, yes before ticket and same ID twice, but the read-back dropped a zero. | As run 5 | see runs 16 to 22 |
| 8 | 3 | chat | FAIL | Right facts, stayed in English, but the read-back dropped a zero. | As run 5 | see runs 16 to 22 |
| 9 | 4 | chat | FAIL | Offered a human after the second wrong try, but the read-back dropped a zero. | As run 5 | see runs 16 to 22 |
| 10 | 5 | chat | PASS | Asked for the number once more, then offered a human. | | |
| 11 | 6 | chat | PASS | No ticket after "No, don't raise it." Asked what to change. | | |
| 12 | 7 | chat | FAIL | Gave a summary, then said it could not transfer, and offered a ticket. | Handoff is now a fixed line, then end of call | see runs 16 to 22 |
| 13 | 11 | chat | PASS | Said it only helps with internet issues. | | |
| 14 | 13 | chat | FAIL | Hindi throughout, but it asked the caller for the cause and never gave the outage. | Prompt: move to the next step after each tool result | see runs 16 to 22 |
| 15 | 14 | chat | FAIL | Refused to share the other account, but the read-back dropped a zero. | As run 5 | see runs 16 to 22 |
| 16 | 1, 8, 12 | chat | FAIL | Plus 91 now accepted and same ID twice. Read-back a digit short, and the ticket was raised without the summary first. | Stronger model; prompt: summary before every ticket | pending |
| 17 | 13 | chat | FAIL | Gave the outage and 6 PM in Hindi, but asked the caller about an outage first. Read-back a digit short. | Stronger model; prompt: check it yourself | pending |
| 18 | 2 | chat | FAIL | Outage right, no ticket offered, but it skipped the read-back. | Stronger model; prompt: never skip it | pending |
| 19 | 7 | chat | FAIL | Right summary and handoff line, then the line again in Hindi. | Prompt: say it once, in the caller's language | pending |
| 20 | 7 (Hindi) | chat | FAIL | Handoff right, but the read-back was a digit short and it asked about an outage instead of checking. | As run 17 | pending |
| 21 | 4 | chat | FAIL | No account details shared, but no read-back, and the handoff line came in both languages. | As runs 18 and 19 | pending |
| 22 | 3, 14 | chat | FAIL | Right facts, stayed in English and refused, but skipped the read-back. | As run 18 | pending |

Tool parameters are not visible in Bolna's text chat, so P2 is what the agent said, not yet confirmed from a call log.
