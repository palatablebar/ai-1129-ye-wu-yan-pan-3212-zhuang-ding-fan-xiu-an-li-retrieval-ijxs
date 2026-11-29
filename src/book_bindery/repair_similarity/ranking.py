from collections import defaultdict
from datetime import datetime

from .contracts import FollowUp


def ratios(records, instant, at_least):
    history=defaultdict(dict)
    conflicted=set()
    for item in records:
        row=FollowUp.parse(item)
        if row.observed>instant or not row.verified or row.window_days<at_least:
            continue
        ident=(row.technique,row.repair_id)
        former=history[row.technique].get(row.repair_id)
        if former is not None and former.recurrence != row.recurrence:
            conflicted.add(ident)
        history[row.technique][row.repair_id]=row
    return {tech:[row.recurrence for ident,row in outcomes.items() if (tech,ident) not in conflicted]
            for tech,outcomes in history.items()}


def ranks(candidates):
    metrics={"lexical":1,"zone_fraction":0.85,"same_lot":1.3}
    recall={row["id"]: 0.0 for row in candidates}
    for field, weight in metrics.items():
        descending=sorted({row[field] for row in candidates}, reverse=True)
        indexed={value:index for index,value in enumerate(descending, start=1)}
        for row in candidates:
            if row[field] > 0:
                recall[row["id"]] += weight/(indexed[row[field]]+8)
    return recall


def evaluate(case,ticket,gate):
    cutoff=datetime.fromisoformat(ticket["known_at"])
    prior=ratios(case["followups"],cutoff,case["review_window_days"])
    recalled=ranks(gate["admitted"])
    candidates=[]
    for row in gate["admitted"]:
        outcomes=prior.get(row["procedure"],[])
        risk=(sum(outcomes)+1)/(len(outcomes)+4)
        relevant=recalled[row["id"]] * (9/3.15)
        score=.72*relevant+.28*(1-risk)
        candidates.append(row | {"score":round(score,8),"recurrence_risk":round(risk,8),
                                 "known_followups":len(outcomes),"rel_score":round(relevant,8)})
    return {"ranked":sorted(candidates,key=lambda row:(-row["score"],row["id"])),
            "risk_cohorts":{name:len(values) for name,values in prior.items()}}
