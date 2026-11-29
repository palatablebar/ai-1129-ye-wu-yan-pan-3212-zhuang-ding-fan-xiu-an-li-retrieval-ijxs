from .contracts import GlueProcess


def mismatches(ticket,rule,equipment):
    failures=[]
    if ticket["paper_type"] not in rule.materials:
        failures.append("PAPER_INCOMPATIBLE")
    if ticket["binding"] not in rule.binding:
        failures.append("BINDING_UNSUPPORTED")
    if ticket["coated"] and not rule.coated_ok:
        failures.append("COATING_BLOCKS_GLUE")
    if rule.max_pull < rule.min_pull:
        raise ValueError("拉页力度规则为反向区间")
    if not rule.min_pull <= ticket["pull_n"] <= rule.max_pull:
        failures.append("PULL_RANGE")
    absent=sorted(set(rule.equipment)-equipment)
    if absent:
        failures.append("EQUIPMENT_MISSING")
    return failures, absent


def evaluate(case,ticket,archive,recall):
    equipment=set(case["plant_tools"])
    docs={row["id"]:row for row in archive["documents"]}
    approved=[]
    rejected=[]
    procedures={row.technique:row for row in map(GlueProcess.parse,case["procedures"])}
    for item in recall["candidates"]:
        former=docs[item["id"]]
        rule=procedures.get(former["technique"])
        if rule is None:
            rejected.append({"id":item["id"],"reasons":["PROCESS_UNAPPROVED"]})
            continue
        failures,missing=mismatches(ticket,rule,equipment)
        if failures:
            rejected.append({"id":item["id"],"reasons":failures,"missing_equipment":missing})
        else:
            approved.append(item | {"procedure":rule.technique,"approval":rule.approval,"title":former["title"],
                                    "paper_lot":former["lot"],"revision":former["revision"]})
    return {"admitted":approved,"rejects":rejected,"rules_count":len(procedures)}
