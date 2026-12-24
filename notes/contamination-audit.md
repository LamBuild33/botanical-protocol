<!-- SNAPSHOT: 2026-12-23 -->
> **Research snapshot, 2026-12-23.** Re-check any claim here about the page against
> `src/protocol-v2.html` before repeating it.

# Contamination, page-wide — open item 5 (2026-12-23)

**Three sources added (302–304), three Cautions entries, two shopping-list notes.**
Sources 301 → 304. No research cards touched, so chips are unchanged.

## Starting state

Turmeric's lead coverage was already **thorough and is the template**: a shopping-list
note, a Cautions entry, the withdrawn-weekly-intake position, the enforcement history,
and four sources (219–222). **Every other item on the list of twenty had nothing.**

## The headline: a live FDA alert on an ingredient this protocol uses

Ground cinnamon. The FDA has an **open public health alert** telling people to throw
the products away and not buy them:

- opened **6 March 2024**, after the FDA tested 75 retail samples
- widened **25 July 2024** (El Servidor) and **30 July 2024** (nine more products)
- **still being added to** — the page read "content current as of 12/14/2026"
- **23 products, 2.03 to 10.7 ppm of lead** at that date
- separate recalls continue: Durra (Oct 2025, California and Michigan), Galil's Lior
  (distribution running to September 2026)

### The species question — asked by the user, and I had it wrong

I first reported that "most alerted products are cassia rather than Ceylon." **I had
not checked, and it is not something the FDA says.** The user asked directly whether
I had looked at Ceylon specifically. Fetching the alert:

> The page does not specify a cinnamon species. It never mentions *Cinnamomum
> cassia*, *verum*, or *zeylanicum*, or "Ceylon" or "true cinnamon."

The only type words in it are **local names** — "Canela Molida" (Rio Grande) and
"dalchini" (Venzu Traders). Neither is a species.

**So the alert neither implicates nor exempts Ceylon cinnamon.** The page now says
exactly that, and labels the cassia guess as a guess about the market rather than an
FDA finding. Seventh near-miss this session, and the only one a user caught rather
than a check.

### An inconsistency inside the FDA page itself

Its summary gives the lead range as 2.03 to 7.68 ppm; its own table lists BaiLiFeng
at 10.7 ppm. Recorded in the Source 302 entry. The alert also **sets no lead
threshold of its own** — it says only "elevated levels".

## Thyme — the second direct hit

Consumer Reports, 126 products, 38 brands, 15 types, tested for arsenic, cadmium and
lead. **For thyme and oregano, every product tested came back in a concerning range.**
The protocol lists ground thyme.

Wider figures, now on the page: 40 of 126 held enough of the three combined to concern
their experts for children at normal servings; in 31, lead alone passed the most anyone
should have in a day; **no single predictor** of which products were worse; at least
one product of no concern in every type tested. **They did not test cinnamon or
nutmeg**, which is why the FDA alert carries that item and CR cannot.

Consumer Reports is a testing organisation's own report, not peer-reviewed. Stated in
the source entry.

## The framing change

The page had lead under **turmeric alone**, which reads as "turmeric is the odd one
out". The evidence says ground spices carry heavy metals as a class and turmeric is
simply the best-documented case. A third entry now says so, and makes the cumulative
argument that actually applies here: CR's worked example is a quarter teaspoon each of
three spices **in one dish**, and this protocol asks for several ground spices **every
day**.

## Deliberately not carded

- **Oregano.** CR found every dried oregano product concerning, but the protocol uses
  **oregano oil**, not the leaf. Heavy metals are not volatile, so a steam-distilled
  oil should not carry the leaf's load — but the named product is a carrier-oil
  dilution rather than pure distillate. **Not written either way**: warning or
  reassuring both need a check that has not been done. **Open.**
- **Ginger chromate.** A Canadian survey reportedly found 2 ginger samples positive
  for chromate — the same adulteration signature as turmeric. My only pointer is a
  **GitHub data repository**, which is not a citable source. Needs the agency survey
  itself. **Open.**
- **Black pepper arsenic.** Source 304 carries the measurement (1.7 mg/kg highest
  sample; 2.8 mg/kg reported in Pakistan) but no Cautions entry was written for it —
  the general entry covers the class, and a per-item entry needs a view on whether
  these levels matter at ¾ tsp a day. **Open.**
- Aflatoxins, pesticides and microbial contamination were **not searched at all.**

## Verification

FDA alert fetched directly from fda.gov, including the product table, after a GitHub
data repo was rejected as a source for it. Consumer Reports figures agree across the
CR article, its own advocacy one-pager and several independent write-ups. Source 304
from the publisher. Checks after build: live pages identical to 9cb3119; 304 listed /
304 cited; orphans unchanged (28, 97, 109); chips unchanged at ok 77, near 90, none 74,
as expected with no research cards touched; `<script>` byte-identical (sha e3cb37a7);
pre-render blocks 4 → 4.

## Scope correction, same day — the user set the line

The user said they **did not intend the page to talk about sourcing** for these
ingredients, and chose: **no sourcing on the shopping list, keep the research.**

Applied:

1. **Both shopping-list notes reverted.** Ceylon cinnamon is back to the species note
   alone ("the label must say Ceylon or true cinnamon"), which identifies the right
   plant and is not sourcing. Ground thyme is back to bare.
2. **The page-history sentence cut.** The general entry had opened *"this page used to
   flag lead under turmeric alone, which reads as though turmeric were the odd one
   out."* **That is the page narrating its own editorial history to a reader** who has
   no idea what it used to say. Notes content on a reader-facing page, the same class
   of leak as the `[aggregator]` one earlier the same day. **This was an error
   independent of the scope question and would have come off either way.**
3. **Buying advice reduced from three mentions to one**, at the close of the general
   entry. The cinnamon and thyme entries now carry facts only.

The three Cautions entries stay. The distinction that settled it: *every tested thyme
product was concerning* and *an open FDA alert exists* are *properties of the
ingredient the page tells you to take daily*, not advice about where to shop. A reader
can act on a fact without being instructed.

Worth recording for the next pass: **the sourcing precedent on this page was the
user's own, not introduced here.** Turmeric's entry already said "look for third-party
heavy-metal testing, or a certificate of analysis showing lead" in both the shopping
list and Cautions before this work. Following an existing pattern is why it did not
occur to me to ask first. **Ask before widening a pattern, even a pattern already on
the page.**

## Oregano oil — resolved, nothing added

The loose end from earlier the same day. **Consumer Reports' oregano finding does not
carry over to oregano oil, and no caution was written.**

Heavy metals are **not volatile**, so they stay in the spent plant material rather
than distilling over. One study analysed leaf tissue before and after distillation
specifically to check this and found the oils free of metal contaminants. Another
found 5–45% of the raw material's metals leached into water and 1–16% into alcohol
infusions **but did not accumulate in the distilled oils**, concluding the oil is safe
even for medical use.

**The one source claiming metals are "partially transferred and concentrated during
distillation" is a contract laboratory selling heavy-metal testing.** Discounted on
interest — the same judgement that rejected the GitHub repo and the supplement
retailer's annonacin figures.

Residual, not pursued: the product is a carrier-oil dilution rather than a pure
distillate, and carrier oils do carry measurable lead and cadmium, though below risk
thresholds in the samples found.
