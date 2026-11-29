CODE = '3212'
PROJECT = '装订返修案例检索'
ROLE = '图书装订质检员'
UI = True
MODULES = {'spine_symptoms': {'name': 'spine_symptoms',
                    'label': '开胶工单',
                    'purpose': '记录底材、缺陷部位、胶型和故障观测',
                    'core': 'symptoms.py'},
 'edition_lots': {'name': 'edition_lots',
                  'label': '纸材返修历史快照',
                  'purpose': '隔离未结工单和复测冲突的历史返修单',
                  'core': 'freeze.py'},
 'defect_terms': {'name': 'defect_terms',
                  'label': '缺陷词和原文索引',
                  'purpose': '使用字符偏移取回实际故障证据',
                  'core': 'index.py'},
 'material_exclusions': {'name': 'material_exclusions',
                         'label': '纸张与胶型准入',
                         'purpose': '查验胶型、涂层、设备和拉页适用边界',
                         'core': 'admission.py'},
 'repair_similarity': {'name': 'repair_similarity',
                       'label': '返修复发先验与相似度',
                       'purpose': '冻结返修回访，平滑复发风险并融合三项证据',
                       'core': 'ranking.py'},
 'bindery_record': {'name': 'bindery_record',
                    'label': '返修建议和复核证据',
                    'purpose': '输出工艺推荐、复发估计和引文位置',
                    'core': 'recording.py'}}
