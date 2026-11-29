# 装订返修案例检索深度登记

- 领域：AI/ML - 搜索与推荐
- 规模：小型
- 使用者与场景：图书装订质检员按开胶部位与纸张批次检索可复用返修工艺。

## 功能模块

| 模块 | 使用者动作 | 入口 | 核心文件 | 测试 |
|---|---|---|---|---|
| M1 开胶工单 | 记录底材、缺陷部位、胶型和故障观测 | `GET /api/module/spine_symptoms` | `src/book_bindery/spine_symptoms/symptoms.py` `src/book_bindery/spine_symptoms/service.py` `src/book_bindery/spine_symptoms/contracts.py` | `tests/test_spine_symptoms.py` |
| M2 纸材返修历史快照 | 隔离未结工单和复测冲突的历史返修单 | `GET /api/module/edition_lots` | `src/book_bindery/edition_lots/freeze.py` `src/book_bindery/edition_lots/service.py` `src/book_bindery/edition_lots/contracts.py` | `tests/test_edition_lots.py` |
| M3 缺陷词和原文索引 | 使用字符偏移取回实际故障证据 | `GET /api/module/defect_terms` | `src/book_bindery/defect_terms/index.py` `src/book_bindery/defect_terms/service.py` `src/book_bindery/defect_terms/contracts.py` | `tests/test_defect_terms.py` |
| M4 纸张与胶型准入 | 查验胶型、涂层、设备和拉页适用边界 | `GET /api/module/material_exclusions` | `src/book_bindery/material_exclusions/admission.py` `src/book_bindery/material_exclusions/service.py` `src/book_bindery/material_exclusions/contracts.py` | `tests/test_material_exclusions.py` |
| M5 返修复发先验与相似度 | 冻结返修回访，平滑复发风险并融合三项证据 | `GET /api/module/repair_similarity` | `src/book_bindery/repair_similarity/ranking.py` `src/book_bindery/repair_similarity/service.py` `src/book_bindery/repair_similarity/contracts.py` | `tests/test_repair_similarity.py` |
| M6 返修建议和复核证据 | 输出工艺推荐、复发估计和引文位置 | `GET /api/module/bindery_record` | `src/book_bindery/bindery_record/recording.py` `src/book_bindery/bindery_record/service.py` `src/book_bindery/bindery_record/contracts.py` | `tests/test_bindery_record.py` |

## 陷阱登记

| TRAP | 现象 | 朴素实现会怎样 | 本项目处理 | 处理位置 | 测试 |
|---|---|---|---|---|---|
| TRAP-42 | 晚录入样本借用了评审后返修记录 | 仅按完成日会穿越 | 冻结验收和登记两个时点 | `src/book_bindery/edition_lots/freeze.py` | `tests/test_edition_lots.py::test_future_repair_document_cannot_leak_into_archive` |
| TRAP-25 | 两条同版返修日志内容冲突 | 不同导入顺序会改变证据 | 发现冲突后隔离此案例 | `src/book_bindery/edition_lots/freeze.py` | `tests/test_edition_lots.py::test_conflicting_latest_repair_is_quarantined` |
| TRAP-45 | 全角字母、尖音字和表情混排 | 直接用检索索引切片造成证据错位 | 把归一化索引映射回原字符串 | `src/book_bindery/defect_terms/index.py` | `tests/test_defect_terms.py::test_compatibility_expansion_keeps_original_span` |
| TRAP-50 | 词项分与纸料布尔匹配的尺度不同 | 词项放大吞没同纸批优先 | 在每路独立排名并加权倒数秩 | `src/book_bindery/repair_similarity/ranking.py` | `tests/test_repair_similarity.py::test_text_score_scaling_does_not_change_evidence_order` |
| TRAP-43 | 无已成熟有效回访 | 用复发次数除样本量导致空分母 | Beta(1,3) 先验平滑 | `src/book_bindery/repair_similarity/ranking.py` | `tests/test_repair_similarity.py::test_posterior_when_no_follow_up_is_defined` |
| TRAP-53 | 同一书脊开胶单与其他单混批 | 共享统计量导致复发率及排名漂移 | 回访窗口和同期语料以当前单计算 | `src/book_bindery/bindery_record/recording.py` | `tests/test_bindery_record.py::test_case_batch_invariance` |
