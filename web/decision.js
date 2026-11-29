function formatMetric(report) {
    return new Set(report.results.map(row => row.procedure || row.title)).size;
}
function renderCandidate(row) {
    const sheet = element('button', null, 'ticket candidate');
    sheet.type = 'button';
    const front = element('span', null, 'ticket-copy');
    const procedure = Array.isArray(row.procedure) ? row.procedure.join('、') : row.procedure;
    front.append(element('small', [row.id, row.paper_lot].filter(Boolean).join(' · ')), element('strong', row.title),
        element('span', text(procedure || row.observed_detail)));
    sheet.append(front, element('b', text(row.score), 'match-mark'));
    return sheet;
}
function describeCandidate(row) {
    const record = element('div', null, 'proof-document');
    if (row.observed_detail) record.append(element('blockquote', row.observed_detail, 'observed'));
    record.append(fieldTable({procedure:row.procedure, approval:row.approval, paper_lot:row.paper_lot,
        same_lot:row.same_lot, zone_matches:row.zone_matches, recurrence_risk:row.recurrence_risk,
        known_followups:row.known_followups}));
    if (Array.isArray(row.citations)) {
        const references = element('ul', null, 'paper-citations');
        for (const entry of row.citations) references.append(element('li', entry.excerpt || text(entry)));
        if (references.children.length) record.append(references);
    }
    return record;
}
