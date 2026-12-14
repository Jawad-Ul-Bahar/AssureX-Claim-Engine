"""Weighted fusion: vision is a supporting signal, not a veto.

Thresholds (config/settings.yaml): tabular strong >= 0.75, tabular
uncertainty < 0.60, vision strong contradiction >= 0.80 opposite class.
Fixtures are explicit model outputs, never claimed as model accuracy.
"""
from assurex_claim_engine.decision.fusion import DecisionFusionEngine

BASE = {
    'claim_id': 'FIXTURE-FUSION-001', 'product_category': 'electronics',
    'brand': 'Sony', 'purchase_price': 800, 'warranty_duration_months': 24,
    'previous_repairs_count': 0, 'missing_documents_count': 0,
    'product_age_days': 300, 'remaining_warranty_days': 420,
    'reporting_delay_days': 2, 'has_receipt': True, 'has_warranty_card': True,
    'has_product_photo': True, 'has_serial_photo': True,
    'has_unauthorized_repairs': False, 'serial_match_status': 'Exact',
    'user_serial_number': 'DEMO123', 'ocr_serial_number': 'DEMO123',
    'purchase_date': '2026-01-01', 'fault_occurrence_date': '2026-09-20',
    'claim_submission_date': '2026-09-22', 'fault_category': 'motherboard_failure',
    'damage_type': 'none', 'contradiction_flag': False, 'duplicate_claim_flag': False,
}
CLASSES = ['Valid Claim', 'Invalid Claim', 'Manual Review']


def result(label, confidence):
    return {'predicted_class': label, 'top_confidence': confidence,
            'probabilities': {c: confidence if c == label else (1 - confidence) / 2
                              for c in CLASSES}}


def decide(tabular, vision, claim=None):
    return DecisionFusionEngine().evaluate_full_claim(claim or BASE, tabular, vision)


def test_strong_tabular_valid_not_vetoed_by_vision_manual_vote():
    # Live regression CLM-2026-0137 shape: tabular Valid 79.7%, vision Manual 64.0%.
    d = decide(result('Valid Claim', 0.797), result('Manual Review', 0.640))
    assert d['final_decision'] == 'Likely Valid'
    assert d['decision_basis'] == 'weighted_dual_model_fusion'
    text = ' '.join(d['explanation']['opposing_factors'])
    assert 'Vision disagreement recorded' in text
    assert 'supporting signal, not a veto' in text
    assert 'supporting signal, not a veto' in d['narrative_summary']


def test_strong_tabular_invalid_not_vetoed_by_vision_manual_vote():
    # Live regression CLM-2026-1281 shape: tabular Invalid 96.5%, vision Manual 68.5%.
    d = decide(result('Invalid Claim', 0.965), result('Manual Review', 0.685))
    assert d['final_decision'] == 'Likely Invalid'
    assert 'Vision disagreement recorded' in ' '.join(d['explanation']['opposing_factors'])


def test_strong_tabular_not_vetoed_by_weak_opposite_vision_vote():
    d = decide(result('Valid Claim', 0.80), result('Invalid Claim', 0.79))
    assert d['final_decision'] == 'Likely Valid'


def test_vision_strong_contradiction_routes_to_manual():
    d = decide(result('Valid Claim', 0.92), result('Invalid Claim', 0.90))
    assert d['final_decision'] == 'Manual Review Required'
    assert 'strongly contradicts' in ' '.join(d['explanation']['opposing_factors'])


def test_vision_strong_contradiction_boundary_is_inclusive():
    d = decide(result('Invalid Claim', 0.99), result('Valid Claim', 0.80))
    assert d['final_decision'] == 'Manual Review Required'


def test_moderate_tabular_with_vision_agreement_decides():
    assert decide(result('Valid Claim', 0.65),
                  result('Valid Claim', 0.55))['final_decision'] == 'Likely Valid'
    assert decide(result('Invalid Claim', 0.70),
                  result('Invalid Claim', 0.60))['final_decision'] == 'Likely Invalid'


def test_moderate_tabular_without_vision_agreement_goes_manual():
    assert decide(result('Valid Claim', 0.65),
                  result('Manual Review', 0.55))['final_decision'] == 'Manual Review Required'
    assert decide(result('Valid Claim', 0.65),
                  result('Invalid Claim', 0.55))['final_decision'] == 'Manual Review Required'


def test_uncertain_or_manual_tabular_goes_manual_even_if_vision_agrees():
    assert decide(result('Valid Claim', 0.59),
                  result('Valid Claim', 0.95))['final_decision'] == 'Manual Review Required'
    assert decide(result('Manual Review', 0.90),
                  result('Valid Claim', 0.95))['final_decision'] == 'Manual Review Required'


def test_strong_threshold_boundary_is_inclusive():
    d = decide(result('Valid Claim', 0.75), result('Manual Review', 0.50))
    assert d['final_decision'] == 'Likely Valid'
    d = decide(result('Valid Claim', 0.749), result('Manual Review', 0.50))
    assert d['final_decision'] == 'Manual Review Required'


def test_hard_policy_trigger_still_wins_over_strong_tabular():
    claim = {**BASE, 'remaining_warranty_days': -16}  # expired warranty
    d = decide(result('Valid Claim', 0.99), result('Valid Claim', 0.99), claim)
    assert d['final_decision'] == 'Manual Review Required'
    assert d['rule_evaluation']['hard_fail']


def test_manual_policy_trigger_still_wins_over_strong_tabular():
    claim = {**BASE, 'has_receipt': False, 'missing_documents_count': 1}
    d = decide(result('Valid Claim', 0.99), result('Valid Claim', 0.99), claim)
    assert d['final_decision'] == 'Manual Review Required'


def test_fusion_thresholds_recorded_on_dossier():
    d = decide(result('Valid Claim', 0.90), result('Valid Claim', 0.85))
    assert d['fusion_thresholds'] == {
        'uncertainty_threshold': 0.6,
        'tabular_strong_threshold': 0.75,
        'vision_strong_contradiction_threshold': 0.8,
        'vision_role': 'supporting signal, not a veto',
    }
