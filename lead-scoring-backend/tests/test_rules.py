from app.services.rule_engine import rule_score_for_lead

def test_decision_maker_exact_icp_and_complete():
    lead = {
        "name": "A Test",
        "role": "Head of Growth",
        "company": "Example",
        "industry": "B2B SaaS mid-market",
        "location": "Remote",
        "linkedin_bio": ""
    }
    offer = {"ideal_use_cases": ["B2B SaaS mid-market"]}
    score, reasons = rule_score_for_lead(lead, offer)
    assert score == 50

def test_influencer_adjacent_industry_missing_field():
    lead = {
        "name": "B Test",
        "role": "Growth Manager",
        "company": "Example",
        "industry": "SaaS",
        "location": "",
        "linkedin_bio": ""
    }
    offer = {"ideal_use_cases": ["B2B SaaS mid-market"]}
    score, reasons = rule_score_for_lead(lead, offer)
    assert score == 20
