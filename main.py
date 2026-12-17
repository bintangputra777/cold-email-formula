import os

TEXT = """SUBJECTS: {{first_name}}, quick idea for {{company}} / {{pain}} at {{company}}? / 15 min to cut {{metric}}?
Hi {{first_name}} — saw {{specific_trigger}} at {{company}}; teams like yours usually lose {{pain_cost}} to {{pain}}.
We help {{peer_type}} get {{outcome}} in {{timeframe}} without {{feared_cost}}: {{one_proof_line}}.
Worth a 15-minute look at how it'd map to {{company}}? Reply 'send' and I'll share a 3-line teardown first — no deck.
— {{sender}}, {{role}}
P.S. Wrong person? Point me to whoever owns {{pain}} and I'll owe you one.
FOLLOW-UP (day 3): {{first_name}}, floating this up — if {{pain}} isn't a priority, reply 'close' and I'll vanish. If it is, Tuesday 10:00 or Thursday 14:00 for 15 minutes?"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
