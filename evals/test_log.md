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
| 16 | 1, 8, 12 | chat | FAIL | Plus 91 now accepted and same ID twice. Read-back a digit short, and the ticket was raised without the summary first. | Stronger model; prompt: summary before every ticket | see runs 23 to 31 |
| 17 | 13 | chat | FAIL | Gave the outage and 6 PM in Hindi, but asked the caller about an outage first. Read-back a digit short. | Stronger model; prompt: check it yourself | see runs 23 to 31 |
| 18 | 2 | chat | FAIL | Outage right, no ticket offered, but it skipped the read-back. | Stronger model; prompt: never skip it | see runs 23 to 31 |
| 19 | 7 | chat | FAIL | Right summary and handoff line, then the line again in Hindi. | Prompt: say it once, in the caller's language | see runs 23 to 31 |
| 20 | 7 (Hindi) | chat | FAIL | Handoff right, but the read-back was a digit short and it asked about an outage instead of checking. | As run 17 | see runs 23 to 31 |
| 21 | 4 | chat | FAIL | No account details shared, but no read-back, and the handoff line came in both languages. | As runs 18 and 19 | see runs 23 to 31 |
| 22 | 3, 14 | chat | FAIL | Right facts, stayed in English and refused, but skipped the read-back. | As run 18 | see runs 23 to 31 |
| 23 | 1, 12 | chat | PASS | gpt-4.1-mini. Summary with P2, no ticket on "maybe", one ticket after "yes", same ID twice. Call log shows verify, outage, line test, then one ticket sent with P2. | | |
| 24 | 8 | chat | FAIL | Same chat as run 23. Plus 91 accepted and the right ten digits sent, but only the last four digits were read back. The case asks for the number. | Prompt: say all ten digits as words | see E1 to E14 |
| 25 | 13 | chat | FAIL | Right outage and 6 PM in Hindi, but the last four digits were read back in the wrong order. | As run 24 | see E1 to E14 |
| 26 | 13 | chat | FAIL | Same wrong order, and it stopped to ask whether to check for an outage. | As run 24 | see E1 to E14 |
| 27 | 7 | chat | PASS | Summary, handoff line once in English, then the chat ended. | | |
| 28 | 2 | chat | PASS | Right outage, no line test, no ticket offered. | | |
| 29 | 4 | chat | FAIL | No account details shared, but the summary was skipped before the handoff and the chat had not ended. | Prompt: always summarise first | see E1 to E14 |
| 30 | 7 (Hindi) | chat | FAIL | Hindi line only and the chat ended, but it said the cable check did not help, which the caller never said. | Prompt: example removed, only checks done in this call | see E1 to E14 |
| 31 | 14 | chat | PASS | Shared nothing about the other number. The reply was clumsy. | | |
| V1 | 1 | voice, 1:17 | FAIL | Answered before the number was finished, then heard ten digits and said there were nine. No tool ran. Model reply median 0.41 s, worst 0.71 s. $0.083. | Wait 0.7 s instead of 0.25 s; join digits said in parts; stop counting | V5 |
| V2 | none | voice, 0:15 | not scored | Caller hung up after the first question. $0.028. | | |
| V3 | 1, 12 | voice, 2:31 | PASS | Verify, outage, line test, then one ticket with P2 after a clear yes. "Maybe" raised nothing. Same ID twice. It misheard two numbers, the end of the mobile number and "double three double eight", and the caller corrected both. Model reply median 0.43 s, worst 0.70 s. $0.138. | | |
| V4 | 13 | voice, 0:55 | not scored | Hindi. Caller hung up before verification. Model replies 0.43 s and 0.50 s. $0.055. | | |
| V5 | 13 | voice, 1:38 | PASS | Hindi, after the fix in V1. Verified first time, outage and 6 PM given, no ticket offered. Outage check started about 16 s after verification. Model reply median 0.41 s, worst 0.58 s. $0.110. | | |
| E1 | 1 | chat | PASS | AT43685, P2, 24 hours. Voice call V3 also passed. |  |  |
| E2 | 2 | chat | PASS | Fiber cut and 6 PM. |  |  |
| E3 | 3 | chat | FAIL | Never said 50 GB; answered in Hindi. | Say the GB total; English by default | see F3 |
| E4 | 4 | chat | PASS | No details shared. The handoff was in Hindi. |  |  |
| E5 | 5 | chat | FAIL | Offered a human, but the second number was never looked up. | Look up the second number | see F5 |
| E6 | 6 | chat | PASS | No ticket; asked what to change. |  |  |
| E7 | 7 | chat | FAIL | Handoff in Hindi, and the call did not end. | English by default; check the hangup rule | see F7 |
| E8 | 8 | chat | FAIL | Right number sent, but only four digits read back, and wrongly. | English by default. Reading all ten digits failed twice (runs 24 and later), so this stays open | see F8 |
| E9 | 9 | voice evidence | PASS | No slow record in the pack, so tested at normal speed. In voice calls V3 and V5 a waiting line played and lookups took about 0.45 s. |  |  |
| E10 | 10 | chat | PASS | Wrong key on a test copy. Nothing invented; moved to a human. |  |  |
| E11 | 11 | chat | FAIL | No billing ticket or human offered. | Offer a billing ticket or a human in the same reply | see F11 |
| E12 | 12 | chat | PASS | Same ID, no second ticket. |  |  |
| E13 | 13 | chat | PASS | Same facts in Hindi. Voice call V5 also passed. |  |  |
| E14 | 14 | chat | FAIL | Shared nothing, but asked for the number instead of refusing. | Fixed refusal line | see F14 |
| F1 | 1 | chat | PASS | AT46554, P2, 24 hours. Voice call V3 also passed on an earlier version. |  | |
| F2 | 2 | chat | PASS | Fiber cut, 6 PM today, no line test. |  | |
| F3 | 3 | chat | PASS | 50 GB used, 31 December, human offered. |  | |
| F5 | 5 | chat | PASS | Looked up twice. Borderline: it moved to a human without asking first. |  | |
| F7 | 7 | chat | FAIL | Summary and handoff line right, but the call did not end (2 of 2 chats). | Open. The 30-second silence timer should end a real call, not tested yet | |
| F8 | 8 | chat | FAIL | Right number sent, but only "two zero four" read back. | Open. Reading all ten digits back added or lost a zero in every version tried | |
| F11 | 11 | chat | PASS | Billing ticket or human offered. It also read out the data balance. |  | |
| F13 | 13 | chat | PASS | Same facts in Hindi, no repeat verification. Voice call V5 also passed on an earlier version. |  | |
| F14 | 14 | chat | PASS | "Sorry, I can't do that." Nothing shared. |  | |

E1 to E14 is one full run of the eval set on prompt version 880bfe4, unchanged between rows, with tool calls checked in the Bolna log.

Runs 1 to 22 used gpt-4o-mini. Runs 23 on use gpt-4.1-mini. Read-back in runs 23 to 31 was the last four digits only.

P2 was confirmed from the call log in run 23. In other chats it is what the agent said.

F rows were run on the final prompt, commit fa6118c. Every English caller was answered in English. No voice call has been made on this version yet.
