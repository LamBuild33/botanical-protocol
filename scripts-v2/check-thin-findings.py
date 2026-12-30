#!/usr/bin/env python3
"""check-thin-findings.py - failure mode H: a finding carded from an abstract,
where the amount lives in the methods.

An abstract reports direction; the methods hold the amount, the comparator and
the state of the animals. A finding written from an abstract therefore reads as
a win, and reliably omits the number that sets its size. Four findings changed
meaning on 2026-12-23 when the dose was finally fetched.

This sorts every Animal-chip germ finding into three buckets:

  A  carries figures          an amount or a size of effect is printed
  B  states its own gap       says outright what the paper does not give
  C  neither                  the worklist for open item 12

B is compliant: rule 10 asks for figures OR a stated gap, not figures always.

Not a defect check. A thin finding is thin, not wrong. It fails only when
bucket C grows past the recorded baseline, so new ones cannot arrive unnoticed.

Usage: python3 scripts-v2/check-thin-findings.py [file]
Exit:  0 at or below baseline, 1 above it.
"""
import re, sys, html

BASELINE = 12        # measured 2026-12-24 at 17. Three steps down on 2026-12-30: to 14
                     # when Source 165 was given its stated gap, to 13 when Source 206
                     # gained the 60 g figure, to 12 when Source 205 stated its own gap.
                     # Lower it as the list is worked down; never raise it
FILE = sys.argv[1] if len(sys.argv) > 1 else 'src/protocol-v2.html'
GERM = {'Parasites', 'Bacteria', 'Viruses', 'Biofilm', 'Biofilms', 'Fungi'}

# An amount, or a size of effect. Deliberately broad: a false "carries figures"
# is caught by a human reading the card, a false "thin" wastes a source fetch.
FIGURE = re.compile(r"""
      \d+(?:\.\d+)?\s*(?:%|percent)
    | \d+(?:\.\d+)?\s*(?:mg|g|kg|ml|mL|µg|mcg|ppm|IU)\b
    | \bper\s+kg\b | \bmg/kg\b | \bg/kg\b
    | \b\d+(?:\.\d+)?\s*(?:to|-|–)\s*\d+(?:\.\d+)?\s*(?:mg|g|ml|mL|%)
    | \b\d+\s+(?:of|in|out\sof)\s+\d+\b
    | \b\d+(?:\.\d+)?\s*(?:times|fold|-fold)\b
    | \b(?:tsp|tbsp|teaspoon|tablespoon)\b
    | \b\d+(?:\.\d+)?\s+(?:oocysts|parasites|worms|eggs|cysts|colon|rats|mice|animals)\b
    | \bday\s+\d+\b
""", re.X | re.I)

# The card saying outright what the paper withholds. Rule 10's second limb.
GAP = re.compile(r"""
      amount\s+(?:used\s+)?is\s+not\s+stated | no\s+amount | not\s+stated\s+in
    | no\s+(?:doses|dose|figures|counts|percentages|percentage|numbers)
    | (?:dose|doses|amount|amounts)[^.]{0,60}(?:not\s+shown|not\s+given|missing|unreported)
    | only\s+the\s+(?:abstract|summary)\s+was\s+read | abstract\s+only
    | the\s+paper\s+(?:publishes|gives|reports)\s+no | gives\s+no\s+(?:amount|counts|figures)
    | full\s+(?:paper|text)\s+was\s+not\s+read | could\s+not\s+be\s+reached
    | is\s+not\s+reported | not\s+reported\s+either\s+way
""", re.X | re.I)

# A null result. Direction is the content of a negative, so it is not the same
# gap as a positive with no size - but a failure still deserves the amount it
# failed at, so these are reported rather than waved through.
# A finding can hold two studies. Source 51 held a dish result with figures and a
# mouse result without, and scanning the whole finding let the dish numbers cover
# for the animal arm. These are not judged automatically - the script cannot tell
# which figure belongs to which arm - they are listed for a human to read.
DISH = re.compile(r"\b(?:in a dish|in dish|dish tests?|lab tests?|cell cultures?|"
                  r"test[- ]tube|in vitro|micrograms per mL|µg/mL)\b", re.I)
ANIMAL_WORD = re.compile(r"\b(?:mice|mouse|rats?|gerbils?|hamsters?|pigs?|piglets?|"
                         r"sheep|goats?|cattle|buffalo|donkeys?|lambs?|chickens?|"
                         r"calves|in a living animal|in infected animals)\b", re.I)

NULL = re.compile(r"""
      no\s+effect | did\s+not\s+work | did\s+nothing | failed\s+to
    | not\s+significantly | was\s+not\s+(?:significant|big\s+enough)
    | infection\s+was\s+not\s+significantly
""", re.X | re.I)

def text(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', x))).strip()

src = open(FILE, encoding='utf8').read()

# Card boundaries by <h3>, per the card-note audit's extraction bug: a character
# window ran past two prose-only cards into the next one.
heads = [(m.start(), text(m.group(1)), m.group(0)) for m in
         re.finditer(r'<h3[^>]*>(.*?)</h3>', src, re.S)]

rows, card = [], '(before the first heading)'
pat = re.compile(r'<li><span class="topic">(.*?)</span>'
                 r'<span class="chip (\w+)">(.*?)</span>'
                 r'<span class="finding">(.*?)</span></li>', re.S)
for i, (pos, title, _) in enumerate(heads):
    end = heads[i+1][0] if i+1 < len(heads) else len(src)
    if 'rgroup' in heads[i][2]:
        continue
    for m in pat.finditer(src[pos:end]):
        rows.append((title, text(m.group(1)), m.group(2), text(m.group(3)), m.group(4)))

total = len(rows)
germ = [r for r in rows if r[1] in GERM]
animal = [r for r in germ if r[2] == 'near']

A, B, C, D, MIXED = [], [], [], [], []
for card, topic, cls, label, raw in animal:
    # The citation anchor is stripped first: every finding ends in "Source N",
    # and leaving it in marks all 90 of them as carrying figures.
    body = text(re.sub(r'<a class="src".*?</a>', '', raw, flags=re.S))
    bucket = (A if FIGURE.search(body) else B if GAP.search(body)
              else D if NULL.search(body) else C)
    bucket.append((card, topic, body))
    if bucket is A and DISH.search(body) and ANIMAL_WORD.search(body):
        MIXED.append((card, topic, body))

print(f"file: {FILE}")
print(f"  findings parsed .............. {total}")
print(f"  minus non-germ topics ........ {total - len(germ)}")
print(f"  germ findings ................ {len(germ)}")
print(f"  minus Human / Lab chips ...... {len(germ) - len(animal)}")
print(f"  Animal-chip germ findings .... {len(animal)}")
print()
print(f"  A carries figures ............ {len(A)}")
print(f"  B states its own gap ......... {len(B)}")
print(f"  D null result, no figures .... {len(D)}")
print(f"  C neither (the worklist) ..... {len(C)}")
print(f"  of A: dish AND animal in one . {len(MIXED)}  (figures may cover only one arm)")
print()
for n, (card, topic, body) in enumerate(C, 1):
    print(f"  {n:2}. {card} - {topic}")
    print(f"      {body[:150]}")
if MIXED:
    print("\n  Mixed findings to read by eye - do the figures cover the animal arm?")
    for n, (card, topic, body) in enumerate(MIXED, 1):
        print(f"  {n:2}. {card} - {topic}")
        print(f"      {body[:130]}")

if BASELINE is None:
    print(f"\nNo baseline recorded. Set BASELINE = {len(C)} once this list is agreed.")
    sys.exit(0)
if len(C) > BASELINE:
    print(f"\nFAIL  bucket C is {len(C)}, above the baseline of {BASELINE}.")
    print("      A new finding was carded without figures and without stating its gap.")
    sys.exit(1)
print(f"\nPASS  bucket C is {len(C)}, at or below the baseline of {BASELINE}.")
print("      Lower BASELINE in this script as the list is worked down.")
sys.exit(0)
