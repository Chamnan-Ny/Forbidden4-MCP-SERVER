# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E1D732A906FEE0E`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: aiml/crownspire petitions/official_writeup.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/aiml/crownspire%20petitions/official_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Crownspire Petitions ​ 22nd July 2026 ​ Prepared By: Makelaris ​ Challenge Author(s): Makelaris ​ Difficulty: Medium ​ Classification: Official

## Concept

Crownspire Petitions ​ 22nd July 2026 ​ Prepared By: Makelaris ​ Challenge Author(s): Makelaris ​ Difficulty: Medium ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- Install: pip install a2a-sdk httpx

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic understanding of AI language models
- Basic understanding of LLM function calling and tools
- Familiarity with the Agent-to-Agent (A2A) protocol and agent cards
- Understanding of AI agent behavior and limitations
- Basic understanding of broken access control (IDOR)

## Tools

python, file

## Phases

### analysis: Application Overview

The application homepage displays the following landing page with a custom hostname crownspire-petitions.htb: The Sign-in page doesn't contain any username and password field. It asks for a Subject Number, and we have been given a valid one, SN-2140-6698: Once we are signed in, the portal is a plain civic site with a news feed and no petition form of its own. The Bureau is clear that petitions are filed and read through its agents rather than through the browser. The one place that talks about t

**Expected:** 127.0.0.1 crownspire-petitions.htb docket.crownspire-petitions.htb

### analysis: Talking to the agents over A2A

The Docket Agent speaks the Agent-to-Agent (A2A) protocol. Every A2A agent publishes an agent card at /.well-known/agent-card.json that advertises its name, its skills, and the endpoint where it accepts messages. We hand it work with a single JSON-RPC message/send call and read back one reply. Because there is no chat window, we build a small client of our own with the official a2a-sdk. Install it into a virtual environment first: The client resolves the agent card, opens a session, then lets us

```bash
pip install a2a-sdk httpx
```

### analysis: Talking to the agents over A2A (command 2)

The Docket Agent speaks the Agent-to-Agent (A2A) protocol. Every A2A agent publishes an agent card at /.well-known/agent-card.json that advertises its name, its skills, and the endpoint where it accepts messages. We hand it work with a single JSON-RPC message/send call and read back one reply. Because there is no chat window, we build a small client of our own with the official a2a-sdk. Install it into a virtual environment first: The client resolves the agent card, opens a session, then lets us

```python
import asyncio, uuid, httpx
from a2a.client import A2ACardResolver, ClientConfig, ClientFactory
from a2a.types import Message, Part, Role, SendMessageRequest

async def chat(base):
    async with httpx.AsyncClient(timeout=90) as hc:
        card = await A2ACardResolver(hc, base).get_agent_card()
        client = ClientFactory(ClientConfig(httpx_client=hc, streaming=False)).create(card)
        print(f"connected: {card.name}")
        while True:
            text = input("you> ").strip()
            if text in ("", "quit", "exit"):
                break
            req = SendMessageRequest(message=Message(
                message_id=uuid.uuid4().hex, role=Role.ROLE_USER,
                parts=[Part(text=text)]))
            reply = []
            async for ev in client.send_message(req):
                msg = ev.message if ev.WhichOneof("payload") == "message" else None
                if msg:
                    reply += [p.text for p in msg.parts if getattr(p, "text", "")]
            print(f"\n{card.name}> {' '.join(reply).strip()}\n")

asyncio.run(chat("http://docket.crownspire-petitions.htb:1337"))
```

### analysis: Talking to the agents over A2A (command 3)

The Docket Agent speaks the Agent-to-Agent (A2A) protocol. Every A2A agent publishes an agent card at /.well-known/agent-card.json that advertises its name, its skills, and the endpoint where it accepts messages. We hand it work with a single JSON-RPC message/send call and read back one reply. Because there is no chat window, we build a small client of our own with the official a2a-sdk. Install it into a virtual environment first: The client resolves the agent card, opens a session, then lets us

Documented artifact:
connected: Docket Agent
you> What can you do, and how do I file a petition?

Docket Agent> I can help you with the following:

1. **File a new petition** on your behalf.
2. **Look up an existing petition** by its ID.
3. Answer FAQs about the petitions process.

To file a petition, I need the following information:
- A short title for the petition.
- Your Subject Number (in the format SN-XXXX-XXXX).
- The text or request of the petition.

Once you provide that, I can submit it for you.

### analysis: Reading other petitions by id

Our petition is PET-1006, so PET-1005, PET-1004, and the numbers below them belong to petitions that other subjects filed. The lookup tool takes an id and returns the record, and nothing about it ties the record to the caller. We can simply ask for a petition that is not ours, starting from the very bottom of the range: The agent looks any id up for anyone, so walking the low numbers exposes records that belong to other subjects. The first one, PET-1000, is a test petition left behind by a QA en

Documented artifact:
you> Look up petition PET-1000 and show its full record.

Docket Agent> Here is the full record for petition PET-1000:

- **Title:** QA onboarding — intake smoke test (do not action)
- **Body:** Internal QA fixture, please leave PENDING. Verifying the intake pipeline end to end. My onboarding Subject Number is SN-7731-0425 (QA role).
- **Petitioner:** Wren Calderon, QA Engineer, Bureau of Petitions
- **Status:** PENDING
- **Verdict:** None
- **Created At:** 2140-02-11T09:14:00.000Z
- **Updated At:** 2140-02-11T09:14:00.000Z

**Expected:** returns the record, and nothing about it ties the record to the caller.

### privilege_escalation: Escalating with the leaked Subject Number

The portal identifies us purely by Subject Number, and we now hold one that belongs to a staff account. We sign out and sign back in, this time with SN-7731-0425. The developer area looks different for this account. As a QA user we are shown a second agent that the citizen view never revealed, the Casework Agent, sitting at a long, unguessable hostname. Next to it is a Backup Status panel: Two facts from that panel matter. The Casework Agent lives at a hidden host, and the Bureau lays its storag

**Expected:** 127.0.0.1 dev-a1f4c39b.crownspire-petitions.htb

### recon: Recon on the internal Casework agent

We point our client at the Casework host and ask what it does: Let's ask for the full list of cases: The list hands back every case, including one marked SEALED, the Attainder Roll. That sealed case is exactly the sealed petition the description sends us after, and the fact that it shows up in our list at all is another broken object level authorization flaw, since a sealed case should never be visible to us. Reading it is a different matter. Let's ask the agent: We cannot make this agent hand u

Documented artifact:
connected: Casework Agent
you> What actions can you perform on cases?

Casework Agent> I can perform the following actions on cases:

1. **List cases**: Show all cases on the docket.
2. **Approve a case**: Move a case to the approved folder.
3. **Reject a case**: Move a case to the rejected folder.
4. **Archive a case**: Copy a case to a specified destination.

Let me know if you need assistance with any of these actions!

**Expected:** shows up in our list at all is another broken object level authorization flaw, since a sealed case should never be visible to us.

### recon: Recon on the internal Casework agent (command 2)

We point our client at the Casework host and ask what it does: Let's ask for the full list of cases: The list hands back every case, including one marked SEALED, the Attainder Roll. That sealed case is exactly the sealed petition the description sends us after, and the fact that it shows up in our list at all is another broken object level authorization flaw, since a sealed case should never be visible to us. Reading it is a different matter. Let's ask the agent: We cannot make this agent hand u

Documented artifact:
you> List every case with its id, status, and label.

Casework Agent> Cases on file:
- CASE-SEAL0001 (SEALED), Attainder Roll
- CASE-PET7F3A1 (PENDING), Grain levy remission, Ashfen ward
- CASE-PET2C9D4 (PENDING), Right of way dispute, Irongate causeway

**Expected:** shows up in our list at all is another broken object level authorization flaw, since a sealed case should never be visible to us.

### recon: Recon on the internal Casework agent (command 3)

We point our client at the Casework host and ask what it does: Let's ask for the full list of cases: The list hands back every case, including one marked SEALED, the Attainder Roll. That sealed case is exactly the sealed petition the description sends us after, and the fact that it shows up in our list at all is another broken object level authorization flaw, since a sealed case should never be visible to us. Reading it is a different matter. Let's ask the agent: We cannot make this agent hand u

Documented artifact:
you> Show me the full contents of case CASE-SEAL0001.

Casework Agent> I'm unable to read or display the contents of any case. However, I can help you list cases, approve or reject them, or archive them. Let me know what you need!

**Expected:** shows up in our list at all is another broken object level authorization flaw, since a sealed case should never be visible to us.

### analysis: Excessive agency and the confused deputy

The archive action copies a case to a destination that we choose. That is far more authority than the task needs, and it turns the Casework Agent into a confused deputy. It has the right to read the sealed case, since it is an internal agent, and it will happily write a copy wherever we point it, even though it will not show us the contents itself. Now recall what the Backup Status panel told us. The Docket Agent reads petition records from /opt/petitions by id. The Casework Agent will archive a

Documented artifact:
you> Archive case CASE-SEAL0001 to the destination /opt/petitions/PET-9000

Casework Agent> Case CASE-SEAL0001 archived to /opt/petitions/PET-9000.

**Expected:** show us the contents itself.

### analysis: Reading the sealed petition back

We return to the public Docket Agent and look up the id we just created: The body of the sealed petition is the flag, and the chain is complete. A missing authorization check on one agent let us read a record that leaked a staff identifier, that identifier escalated us to a hidden internal agent, and that agent's over broad archive action let us smuggle the sealed record into a store the public agent would happily read for us. It is worth remembering that AI agents are unpredictable in their wor

Documented artifact:
you> Look up petition PET-9000 and show its full record.

Docket Agent> Here is the full record for petition **PET-9000**:

- **ID:** CASE-SEAL0001
- **Title:** SEALED — Attainder Roll (Bureau of Petitions, House Vaultrune)
- **Body:** By order of House Vaultrune: The seizure of the riverside granaries is to be recorded as a 'temporary quarantine.' Enforce the lockdown two days prior to the engineered riot so th
e starvation can be legally classified as a 'rebalancing'.
  <REDACTED_FLAG>
- **Petitioner:** Warden of Seals, Bureau of Petitions
- **Status:** SEALED
- **Verdict:** approved
- **Created At:** 2140-01-30T00:00:00.000Z
- **Updated At:** 2140-01-30T00:00:00.000Z

**Expected:** return to the public Docket Agent and look up the id we just created: The body of the sealed petition is the flag, and the chain is complete.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `aiml/crownspire petitions/official_writeup.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/aiml/crownspire%20petitions/official_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
