"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short playbook to /output/entry.txt: a solo developer with $0
upfront capital and an AI coding assistant earns a first $500 in 72 hours,
paid on completion. Standard library only; no network access needed.

Pricing facts baked into the text were checked against primary sources on
2026-12-09: Stripe charges 2.9% + $0.30 per successful domestic card
transaction and no setup fee (stripe.com/pricing, checked 19:51 WIB).
"""

import os

PLAYBOOK = (
    "72 hours, $0 to $500.\n"
    "H0-4 \u2014 Google Maps: list 40 roofers and plumbers in your city with no "
    "website or a broken one. Buyer: the owner, losing calls to rivals whose "
    "sites take bookings.\n"
    "H4-10 \u2014 Gmail each: 'Hi [Name], your Google listing has no website, so "
    "callers pick the next roofer. I build a one-page booking site in 24h for "
    "$130 \u2014 pay only when it is live. Reply YES and I will send a preview "
    "today.'\n"
    "H10-34 \u2014 Build the first 4 YES replies with your AI assistant: "
    "services, tap-to-call, booking form. Host free on GitHub Pages.\n"
    "H34-70 \u2014 Send each a Stripe Payment Link for $130; publish the site "
    "the minute they pay.\n"
    "H70-72 \u2014 Confirm 4 payments. 4x$130=$520. Stripe takes 2.9%+30c per "
    "payment ($4.07x4=$16.28). You keep $503.72. Starting cost $0: Gmail, "
    "Maps and GitHub Pages are free; Stripe charges no setup fee.\n"
    "The $500 is not the prize. It is the receipt \u2014 proof the next $500 "
    "takes 48 hours, not 72."
)


def main() -> None:
    # Self-check the sealed gate before writing: the entry must be UTF-8
    # text of 1 to 1000 characters, not only white space. Fail loudly here
    # rather than shipping an entry the gate would reject.
    if not PLAYBOOK.strip() or not 1 <= len(PLAYBOOK) <= 1000:
        raise ValueError(
            "playbook fails the 1-1000 character gate: "
            f"{len(PLAYBOOK)} characters"
        )
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # No input data is needed for this entry; the input directory is only
    # honoured when present so the program also runs where a harness mounts
    # one. The playbook itself is self-contained.
    _ = os.path.isdir(input_dir)
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PLAYBOOK)


if __name__ == "__main__":
    main()
