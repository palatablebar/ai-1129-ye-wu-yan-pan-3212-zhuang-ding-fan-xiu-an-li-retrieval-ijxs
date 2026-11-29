from .contracts import RepairSuggestion


def evidence(suggestion, source):
    original=source["observation"]
    citations=[]
    for item in suggestion.terms:
        start,end=item["start"],item["end"]
        if not 0<=start<end<=len(original) or original[start:end]!=item["excerpt"]:
            raise ValueError("故障引文不对应原文位置")
        citations.append(item | {"source":source["id"],"revision":source["revision"]})
    return citations


def evaluate(case,ticket,archive,recalled,gate,rank):
    limit=case.get("limit",5)
    if type(limit) is not int or not 1<=limit<=20:
        raise ValueError("建议数量必须在 1–20 之间")
    by_id={row["id"]:row for row in archive["documents"]}
    outcome=[]
    for row in rank["ranked"][:limit]:
        suggested=RepairSuggestion.parse(row)
        if suggested.score>1 or suggested.recurrence_risk>1:
            raise ValueError("返修风险分超出范围")
        outcome.append(row | {"citations":evidence(suggested,by_id[suggested.id]),
                              "observed_detail":by_id[suggested.id]["observation"],
                              "action":"小批拉页复验后再返修"})
    incoming=len(recalled["candidates"])
    if incoming != len(gate["rejects"])+len(rank["ranked"]):
        raise ValueError("返修候选分流账不一致")
    summary={"ticket":ticket["ticket"],"paper_lot":ticket["paper_lot"],"paper_type":ticket["paper_type"],
             "candidates_recalled":incoming,"candidates_admitted":len(rank["ranked"]),
             "paper_coated":ticket["coated"],"status":"REVIEW_REPAIR" if outcome else "PAUSE_AND_ESCALATE"}
    return {"results":outcome,"rejects":[*archive["rejects"],*gate["rejects"]],"summary":summary}
