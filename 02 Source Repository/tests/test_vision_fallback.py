"""Vision-unavailable fallback: tabular model + policy rules, honestly labelled."""
from assurex_claim_engine.decision.fusion import DecisionFusionEngine

BASE = {
    'claim_id': 'FIXTURE-VISION-001', 'product_category': 'electronics',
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
UNAVAILABLE = {
    'predicted_class': 'Vision Unavailable', 'top_confidence': 0.0,
    'probabilities': {'Valid Claim': 0.0, 'Invalid Claim': 0.0, 'Manual Review': 0.0},
    'unavailable': True,
    'unavailable_reason': 'Vision model not installed (optional extra).',
}


def tabular(label, confidence=0.95):
    return {'predicted_class': label, 'top_confidence': confidence,
            'probabilities': {c: confidence if c == label else (1 - confidence) / 2
                              for c in ['Valid Claim', 'Invalid Claim', 'Manual Review']}}


def test_vision_absent_valid_uses_tabular_and_policy_only():
    d = DecisionFusionEngine().evaluate_full_claim(BASE, tabular('Valid Claim'), UNAVAILABLE)
    assert d['final_decision'] == 'Likely Valid'
    assert d['vision_available'] is False
    assert d['decision_basis'] == 'tabular_policy_fallback'
    assert d['comparison']['consistency_status'] == 'Vision Unavailable'
    assert d['comparison']['confidence_difference'] is None
    text = ' '.join(d['explanation']['supporting_factors']) + d['narrative_summary']
    assert 'Vision model not installed' in text
    assert 'both predict' not in text
    assert 'Valid Claim, 95.0% confidence' in d['narrative_summary']
    assert 'draft' not in d['narrative_summary'].lower()


def test_vision_absent_invalid_uses_tabular_and_policy_only():
    d = DecisionFusionEngine().evaluate_full_claim(BASE, tabular('Invalid Claim'), UNAVAILABLE)
    assert d['final_decision'] == 'Likely Invalid'
    assert d['decision_basis'] == 'tabular_policy_fallback'
    assert 'Vision model not installed' in ' '.join(d['explanation']['opposing_factors'])


def test_vision_absent_uncertain_tabular_goes_manual():
    d = DecisionFusionEngine().evaluate_full_claim(BASE, tabular('Valid Claim', 0.59), UNAVAILABLE)
    assert d['final_decision'] == 'Manual Review Required'


def test_vision_absent_expired_still_manual_review():
    claim = {**BASE, 'remaining_warranty_days': -16}
    d = DecisionFusionEngine().evaluate_full_claim(claim, tabular('Valid Claim'), UNAVAILABLE)
    assert d['final_decision'] == 'Manual Review Required'
    assert d['rule_evaluation']['hard_fail']


def test_vision_present_full_fusion_unchanged():
    d = DecisionFusionEngine().evaluate_full_claim(BASE, tabular('Valid Claim'), tabular('Valid Claim', 0.92))
    assert d['final_decision'] == 'Likely Valid'
    assert d['vision_available'] is True
    assert d['decision_basis'] == 'weighted_dual_model_fusion'
