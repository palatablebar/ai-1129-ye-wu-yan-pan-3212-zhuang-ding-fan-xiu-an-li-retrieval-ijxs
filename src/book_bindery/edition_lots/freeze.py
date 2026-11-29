from collections import defaultdict
from datetime import datetime
from json import dumps

from .contracts import RepairEntry


def pick(records):
    revision=max(record.revision for record,original in records)
    highest=[original for record,original in records if record.revision==revision]
    identities={dumps(value,sort_keys=True,ensure_ascii=False) for value in highest}
    if len(identities)>1:
        return None,"DIVERGENT_REPAIR_REPORT"
    if not highest[0]["applied"]:
        return None,"PROCESS_RETRACTED"
    return highest[0], None


def evaluate(case,ticket):
    cutoff=datetime.fromisoformat(ticket["known_at"])
    book=defaultdict(list)
    pending=[]
    for index,original in enumerate(case["repairs"]):
        try:
            record=RepairEntry.parse(original)
        except ValueError as reason:
            pending.append({"row":index,"status":"BAD_REPAIR_REPORT","detail":str(reason)})
            continue
        if max(record.completed, record.recorded) <= cutoff:
            book[record.id].append((record,original))
    rows=[]
    for ident,records in sorted(book.items()):
        current,reason=pick(records)
        if reason:
            pending.append({"id":ident,"status":reason})
        else:
            rows.append(current)
    return {"documents":rows,"rejects":pending,"eligible_revisions":sum(map(len,book.values())),"as_of":cutoff.isoformat()}
