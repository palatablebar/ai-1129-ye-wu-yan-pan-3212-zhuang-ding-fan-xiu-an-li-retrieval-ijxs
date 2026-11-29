from re import finditer
from unicodedata import normalize

from .contracts import DefectTicket


def searchable(value):
    if not isinstance(value,str) or len(value)>400:
        raise ValueError("缺陷检索词不合法")
    return normalize("NFKC", value).casefold()


def key_words(query):
    tokens=[]
    for match in finditer(r"[\u3400-\u9fff]+|[a-z0-9]+(?:-[a-z0-9]+)*", searchable(query)):
        phrase=match.group(0)
        tokens.append(phrase)
        if not phrase.isascii():
            tokens.extend(phrase[index:index+2] for index in range(len(phrase)-1))
    return list(dict.fromkeys(tokens))


def evaluate(case):
    inputs=DefectTicket.parse(case["defect"])
    if not inputs.zones or len(inputs.zones)>8:
        raise ValueError("需要 1–8 个开胶部位")
    block=dict(case["defect"])
    block["zones"]=list(inputs.zones)
    block["tokens"]=key_words(case["query"])
    block["binding"]=searchable(inputs.binding)
    block["paper_type"]=searchable(inputs.paper_type)
    block["paper_lot"]=searchable(inputs.paper_lot)
    block["requires_review"]=inputs.pull_n==0
    return block
