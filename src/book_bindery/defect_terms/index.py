from collections import Counter
from math import log1p
from unicodedata import category, normalize

from .contracts import DefectDocument


def align(source):
    output=[]
    mapping=[]
    start = 0
    while start < len(source):
        end = start + 1
        while end < len(source) and category(source[end]).startswith("M"):
            end += 1
        canonical=normalize("NFKC",source[start:end]).casefold()
        output.append(canonical)
        mapping.extend([(start,end)]*len(canonical))
        start = end
    return "".join(output), mapping


def citation(term, source):
    searchable, offsets=align(source)
    match=searchable.find(term)
    if match<0:
        return None
    start=offsets[match][0]
    end=offsets[match+len(term)-1][1]
    return {"term":term,"start":start,"end":end,"excerpt":source[start:end]}


def evaluate(case,ticket,archive):
    alias=case.get("aliases",{})
    tokens=list(dict.fromkeys(expanded for token in ticket["tokens"] for expanded in [token,*alias.get(token, [])] if expanded))
    documents=[DefectDocument.parse(row) for row in archive["documents"]]
    hit_lists={doc.id:[piece for term in tokens if (piece:=citation(term,doc.observation))] for doc in documents}
    document_frequency=Counter(piece["term"] for hits in hit_lists.values() for piece in hits)
    requested=set(ticket["zones"])
    referrals=[]
    for doc in documents:
        hits=hit_lists[doc.id]
        zones=sorted(requested.intersection(doc.zones))
        if (tokens and not hits) or (not tokens and not zones):
            continue
        text_score=sum(log1p((len(documents)+1)/(document_frequency[piece["term"]]+1)) for piece in hits)
        referrals.append({"id":doc.id,"terms":hits,"zone_matches":zones,"lexical":text_score,
                          "zone_fraction":len(zones)/len(requested),"same_lot":doc.lot.casefold()==ticket["paper_lot"]})
    return {"candidates":referrals,"document_frequency":dict(document_frequency),"terms":tokens}
