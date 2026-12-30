#!/usr/bin/env python3
"""check-citation-hosts.py - no citation may point at an index service.

Written 2026-12-30. Rule 1 forbids citing a landing page that displays other
papers' abstracts beside the one meant; that is how the 2026-12-23 malaria
error happened. The rule was written down, a backlog recorded "three sources
sit on aggregator domains", and nobody ever re-ran the count.

There were ten. Five of the seven that remained had never been named in any
record, and one of them was read during the very session that missed it.

WHY check-notes.sh DID NOT CATCH THIS
-------------------------------------
check-notes.sh has an aggregator check, and it is a good one, but:

  * it reads the NOTES, not the page. Nothing had ever grepped the page's own
    citations for these hosts.
  * its host list holds six names, and one of them is scilit.net while the
    citation in question is on scilit.com.

So this script is deliberately the other half: it reads THE PAGE, and its host
list is the long one. A host here is an index, catalogue, reader app or
discovery layer - never a publisher, never PubMed/PMC/Europe PMC, never a
journal, never a repository that hosts the paper itself.

A FLAGGED SOURCE IS NOT A WRONG SOURCE. The paper may be real and correctly
summarised. What is wrong is the link: it sends a reader to a page that is not
the paper, and it is the shape of citation that let an abstract from a
different study be read as this one's.

Usage: python3 scripts-v2/check-citation-hosts.py [file]
Exit:  0 at or below baseline, 1 above it.
"""
import re, sys, html

# Defects, not debt. Opened at 7 on 2026-12-30 and cut to 2 the same day, when
# 121, 130, 190, 194, 218 and then 204 were repointed to DOI or PubMed records. The one
# left 210 may have no publisher record reachable, in which case the
# honest end is to say so in the entry or to stop carding them - NOT to invent
# a URL. LOWER TO 0 ONLY BY REPOINTING OR REMOVING, NEVER BY GUESSING.
BASELINE = 1

FILE = sys.argv[1] if len(sys.argv) > 1 else 'src/protocol-v2.html'

# Index services, reader apps, catalogues and discovery layers.
# Deliberately NOT here: pubmed, pmc, ncbi, europepmc, doi.org, publishers,
# journals, ema.europa.eu, and repositories that serve the paper itself.
INDEX_HOSTS = [
    'researchgate.net', 'semanticscholar.org', 'academia.edu',
    'scilit.com', 'scilit.net', 'agris.fao.org', 'read.qxmd.com',
    'sindex.sdl.edu.sa', 'sciencegate.app', 'worldwidescience.org',
    'altmetric.com', 'core.ac.uk', 'peeref.com', 'curehunter.com',
    'scite.ai', 'ouci.dntb.gov.ua', 'bohrium.dp.tech', 'eld.bl.uk',
    'buscaintegrada.ufrj.br', 'paperity.org', 'mendeley.com',
    'sigmaaldrich.com', 'b2bqws.sigmaaldrich.com', 'connectedpapers.com',
    'lens.org', 'dimensions.ai', 'x-mol.com', 'colab.ws', 'oa.mg',
]


def host_of(url):
    return re.sub(r'^https?://([^/]+).*', r'\1', url).lower()


def main():
    t = open(FILE, encoding='utf8').read()
    t = re.sub(r'data:image[^"]+', 'IMG', t)

    k = t.find('<summary>Sources (')
    if k == -1:
        print('FAIL  no sources list found')
        return 1
    o = t.index('<ol>', k)
    entries = re.findall(r'<li>(.*?)</li>', t[o:t.index('</ol>', o)], re.S)

    hits = {}
    for n, e in enumerate(entries, 1):
        for u in re.findall(r'href="([^"]+)"', e):
            h = host_of(u)
            for bad in INDEX_HOSTS:
                if h == bad or h.endswith('.' + bad):
                    desc = re.sub(r'\s+', ' ', html.unescape(
                        re.sub(r'<[^>]+>', '', e))).strip()
                    hits.setdefault(n, (h, desc))

    for n in sorted(hits):
        h, desc = hits[n]
        print(f'  Source {n:>3}  {h}')
        print(f'            {desc[:120]}')

    if len(hits) > BASELINE:
        print(f'\nFAIL  {len(hits)} sources cite an index service, '
              f'above the baseline of {BASELINE}.')
        return 1
    print(f'\nPASS  {len(hits)} sources cite an index service, '
          f'at or below the baseline of {BASELINE}.')
    if hits:
        print('      Repoint each to its publisher, PubMed or PMC record, then '
              'lower BASELINE. Never invent a URL for one that has none.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
