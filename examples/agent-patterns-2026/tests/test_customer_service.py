import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "type_safe_agents"))

from customer_service import CustomerQuery, CustomerResponse


def test_customer_query_validation():
    q = CustomerQuery(
        customer_id="CUST_1",
        query_type="billing",
        message="I was billed twice for my monthly subscription.",
        priority="high",
    )
    assert q.customer_id == "CUST_1"
    assert q.priority == "high"


def test_customer_response_bounds():
    r = CustomerResponse(
        response_text="We have initiated a refund for the duplicate charge.",
        confidence_score=0.92,
        suggested_actions=["Verify bank statement in 3-5 business days"],
        escalation_required=False,
        response_id="RESP_1",
    )
    assert 0.0 <= r.confidence_score <= 1.0
