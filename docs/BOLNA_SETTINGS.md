# Bolna settings (planned values; confirm against the screen)

| Tab | Setting | Value |
|---|---|---|
| Agent | Name | Airtel Internet Support |
| Agent | Languages | English (default), Hindi |
| Agent | Welcome message | Hello, this is Tara, an AI assistant for Airtel internet support. What is the problem with your internet today? |
| Languages | English voice / transcriber | Named ElevenLabs voice, fastest turbo model listed / Deepgram nova-3 |
| Languages | Hindi voice / transcriber | Named Sarvam female voice / Sarvam |
| Languages | Switching | Requested or auto detected |
| Languages | Keywords | Airtel, Xstream, Fiber, Tara, Rohit Kumar, Sneha Patel, Kiran Rao, Koramangala, Powai, Saket, pincode, router |
| LLM | Model | Fast small model, temperature 0.2, 300 tokens |
| Engine | Endpointing / linear delay | 700 ms / 400 ms (250 ms cut callers off mid-number) |
| Engine | Words before interruption | 2 |
| Engine | User online check | After 8 seconds. EN: Are you still there? HI: क्या आप line पर हैं? |
| Call | Hang up on silence | 30 seconds, so a caller can check the cable |
| Call | Maximum call length | 600 seconds |
| Call | Noise cancellation | On |
| Call | Voicemail detection | Off (inbound) |
| Engine | Final call message | EN: Thank you for calling. Goodbye. HI: Call करने के लिए धन्यवाद। नमस्ते। |

## Extractions
| Name | Type | Values |
|---|---|---|
| call_outcome | choice | outage_informed, data_used_up, self_fix_worked, ticket_raised, transferred, unresolved |
| verified | choice | yes, no |
| root_cause | choice | outage, data_exhausted, line_fault, none_found, not_checked |
| ticket_id | text | exactly as the tool returned it, or none |
| caller_language | choice | english, hindi, mixed |

**Hangup rule:** end the call only after the caller says there is nothing else and you have said goodbye, or straight after you have said the line that you are transferring the call to a human.
