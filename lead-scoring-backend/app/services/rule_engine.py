from typing import Dict, List, Tuple

DECISION_MAKER_KEYWORDS = ['head','cto','cxo','ceo','founder','director','vp']
INFLUENCER_KEYWORDS = ['manager','lead','senior']

def _role_score(role: str) -> Tuple[int, str]:
    if not role:
        return 0, 'role missing'
    r = role.lower()
    for kw in DECISION_MAKER_KEYWORDS:
        if kw in r:
            return 20, f"role relevance: decision maker matched '{kw}'"
    for kw in INFLUENCER_KEYWORDS:
        if kw in r:
            return 10, f"role relevance: influencer matched '{kw}'"
    return 0, 'role relevance: not matched'

def _industry_score(industry: str, offer: Dict) -> Tuple[int, str]:
    icp = [s.lower() for s in offer.get('ideal_use_cases', [])]
    if not industry:
        return 0, 'industry missing'
    ind = industry.lower()
    for i in icp:
        if ind == i:
            return 20, f"industry exact match '{industry}'"
        if i in ind or ind in i:
            return 10, f"industry adjacent match '{industry}'"
    return 0, 'industry not matched'

def _completeness_score(lead: Dict) -> Tuple[int, str]:
    required = ['name','role','company','industry','location']
    missing = [k for k in required if not lead.get(k)]
    if not missing:
        return 10, 'data completeness: all required fields present'
    return 0, 'data completeness: missing ' + ', '.join(missing)

def rule_score_for_lead(lead: Dict, offer: Dict) -> Tuple[int, List[str]]:
    total = 0
    reasons = []
    r, rr = _role_score(lead.get('role',''))
    total += r; reasons.append(rr)
    s, sr = _industry_score(lead.get('industry',''), offer)
    total += s; reasons.append(sr)
    c, cr = _completeness_score(lead)
    total += c; reasons.append(cr)
    if total > 50:
        total = 50
    return total, reasons
