"""Allow-list of trusted, non-paywalled maths/curriculum sources. The
research agent is restricted to these domains at two layers: (1) passed as
`allowed_domains` to the LLM's server-side web search tool, and (2) checked
again here in code before anything is stored, so a prompt-injected or
hallucinated URL can never reach the knowledge base even if the first layer
were bypassed.

Explicitly excluded: subscription question banks, paid textbook PDFs, and
mark-scheme repositories that require a licence to redistribute.
"""

APPROVED_DOMAINS: list[str] = [
    "ibo.org",
    "ibmathematics.org",
    "cambridgeinternational.org",
    "qualifications.pearson.com",
    "aqa.org.uk",
    "ocr.org.uk",
    "khanacademy.org",
    "openstax.org",
    "mathworld.wolfram.com",
    "tutorial.math.lamar.edu",
    "mathsisfun.com",
    "mit.edu",
    "ocw.mit.edu",
    "brilliant.org",
    "desmos.com",
    "support.casio.com",
    "geogebra.org",
    "nctm.org",
    "corbettmaths.com",
    "revisionmaths.com",
    "christosnikolaidis.com",
]


def is_approved_source(url: str) -> bool:
    from urllib.parse import urlparse

    try:
        host = urlparse(url).netloc.lower()
    except ValueError:
        return False
    host = host.split(":")[0]
    return any(host == domain or host.endswith(f".{domain}") for domain in APPROVED_DOMAINS)
