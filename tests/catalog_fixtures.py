from book_bindery.spine_symptoms import run as spine_symptoms
from book_bindery.edition_lots import run as edition_lots
from book_bindery.defect_terms import run as defect_terms
from book_bindery.material_exclusions import run as material_exclusions
from book_bindery.repair_similarity import run as repair_similarity
from book_bindery.bindery_record import run as bindery_record

STAGES = (spine_symptoms, edition_lots, defect_terms, material_exclusions, repair_similarity, bindery_record)
MODULES = ('spine_symptoms', 'edition_lots', 'defect_terms', 'material_exclusions', 'repair_similarity', 'bindery_record')


def through(sample, module):
    payload = {}
    for name, function in zip(MODULES, STAGES, strict=True):
        payload[name] = function(sample, payload)
        if name == module:
            return payload[name]
    raise KeyError(module)
