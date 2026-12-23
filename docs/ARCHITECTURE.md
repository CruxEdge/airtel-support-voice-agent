# Architecture

![Components map](components-map.png)

| Actor | Trigger | Input | Context | Processing | AI | Output |
|---|---|---|---|---|---|---|
| Caller | Internet stops working | Speaks in English or Hindi | Mobile number, last 4 digits | | | Hears one next step |
| Bolna | Web call or phone call starts | Speech to text: Deepgram (EN), Sarvam (HI) | Prompt and this call's history | Turn-taking, tool runner, silence checks | gpt-4.1-mini picks the next tool or reply | Text to speech: ElevenLabs (EN), Sarvam (HI) |
| Mesa sandbox API | Tool call | Mobile, last 4, pincode, summary | Mock accounts, outages, line results | verify_account, check_outage, run_line_test, raise_ticket | | One JSON result with a sentence to say |
| **Human (gate)** | Caller asks, or the agent cannot help | Two-line spoken summary | | Simulated here; Transfer Call in production | | Resolves the case |

## Why it is built this way
- **No custom server.** Bolna calls the API directly, so there is one less part to fail.
- **The API is the only source of facts.** The prompt allows the agent to say only what a tool returned.
- **Order saves calls.** Data comes back with verification, so used-up data ends the check early. An outage skips the line test.
- **Soft errors.** The `X-Mesa-Soft-Errors` header returns errors as readable JSON, so the agent can tell an unknown number from a broken tool.
- **One write.** Only `raise_ticket` changes anything. It needs a clear yes and is never retried.

## At 10,000 calls a day
Enforce verification and consent in the API, not only in the prompt. Send an idempotency key with each ticket. Configure backup speech and language providers. None of these is built here.
