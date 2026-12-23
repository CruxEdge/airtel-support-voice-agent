# Test log

One line per real chat or call. Failures stay here with the fix and the rerun.

| run | eval row | chat or call | result | why | fix | rerun |
|---|---|---|---|---|---|---|
| 1 | 2 | chat | FAIL | Outage and 6 PM fix were right, no line test. It then offered a ticket, which only the caller should ask for. | Prompt: do not offer a ticket in an outage | pending |
| 2 | 1, 8, 12 | chat | FAIL | Self-fix, yes before ticket and same ID twice were right. The read-back dropped a zero and the summary left out the priority. | Prompt: read digits in five pairs, say the priority | pending |
| 3 | 3 | chat | FAIL | Data used up, 31 December and a human were right. It switched to Hindi for an English caller and the read-back dropped a zero. | Prompt: stay in the caller's language | pending |
| 4 | 4 | chat | FAIL | No account details shared, but after the second wrong try it asked for the mobile number instead of offering a human. | Prompt: stop asking and offer a human | pending |
