# Cold email formula: writes the 1-1000 char entry to $OUTPUT_DIR/entry.txt (default /output).
import os

ENTRY = """42-WORD COLD EMAIL (any product): 5 slots, Tue-Thu 8:47am, target 8-15% replies, <0.3% spam.
SUBJECT (2-4w): quick idea for {company} / {first}, {pain} fix? / saw {trigger} / {company} +{metric}%?
OPENER (<=18w, fact <30d): "{first} - saw {trigger} {date}; {size}-person teams lose {metric} to {pain}."
BODY (<=24w): "We help {peer type} cut {pain} {before}->{after} in {days}d; {peer} did it in {proof}. Fits {stack}."
CTA (1 ask): "Open to 12 min Thu 9:10?" or "Want the 1-page teardown?"
"-{name} P.S. Wrong person? Who owns {pain}?" (~30% of replies)
DAY3 8:47am: "Bumping once, {first}: {pain} at {metric}/mo makes 12 min pay. Reply 1=teardown 2=later 3=close."
DAY7: "Close your file, {first}? Reply 'keep' for teardown; silence, I stop. Congrats on {trigger}."
NEVER: >75w, 2+ links, attachments, 'just checking in', fake Re:, ALL-CAPS, 2 CTAs, <14d warmup (SPF/DKIM/DMARC).
QC: slots filled? dated? aloud <20s? 1 screen? Any no: don't send. 200>20 replies>6 calls>1 deal pays quarter."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)

out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
