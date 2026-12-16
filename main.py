import os

ENTRY = """FILL IN: [trigger], [pain], [peer + result] — everything else sends as-is.

SUBJECT (pick one):
1. [Company] + [pain in 3 words]?
2. Saw [trigger] — quick idea for [team]
3. How [peer company] cut [pain] by [result]
4. Worth a look, [First name]?

Hi [First name],

Saw [trigger: your launch / new hire / post on topic] — congrats. Teams at that stage usually tell us [pain] starts eating [time/cost] before anyone notices.

[Product] helps [team type] [outcome] by [one plain-English mechanism], without [common hassle]. [Peer company] used it to [specific result] in [timeframe].

Worth seeing if it fits [Company]? Reply "send" and I'll share a 3-minute teardown made for [team] — no call needed.

— [Your name], [title]
P.S. Wrong person? Point me to whoever owns [pain] and I'll leave you alone.

FOLLOW-UP (3 days later, same thread):
[First name], floating this up with one useful bit: [one tip or data point about pain]. Want the 3-minute teardown, or should I close the loop?
"""

def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)

if __name__ == "__main__":
    main()
