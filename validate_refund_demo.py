"""Illustrative validation and policy checks; no refund is executed.

Run from any directory after installing requirements.txt.
Trusted fixtures stand in for application-owned records and permissions.
"""
from pathlib import Path
import re

from pyshacl import validate
from rdflib import Graph, Namespace
from rdflib.namespace import RDF

ROOT = Path(__file__).resolve().parent
SHOP = Namespace("https://example.org/shop#")
SHAPES = Graph().parse(ROOT / "refund-shapes.ttl", format="turtle")
TRUSTED_ORDERS = {"order_981": "Delivered", "order_982": "Pending"}


def build_context(proposal):
    # Accept only the identifier. Status/type assertions cannot come from the LLM.
    if not isinstance(proposal, dict) or set(proposal) != {"order_id"}:
        raise ValueError("Exactly one supported field is required: order_id")
    order_id = proposal["order_id"]
    if not isinstance(order_id, str) or not re.fullmatch(r"order_[0-9]+", order_id):
        raise ValueError("Invalid order identifier")

    context = Graph()
    context.add((SHOP.request, RDF.type, SHOP.RefundRequest))
    context.add((SHOP.request, SHOP.forOrder, SHOP[order_id]))
    status = TRUSTED_ORDERS.get(order_id)
    if status is not None:
        context.add((SHOP[order_id], RDF.type, SHOP.Order))
        context.add((SHOP[order_id], SHOP.status, SHOP[status]))
    return context


def evaluate(proposal, *, trusted_user_can_refund):
    try:
        context = build_context(proposal)
    except ValueError:
        return "REJECTED_BY_PARSER"
    conforms, _, _ = validate(context, shacl_graph=SHAPES, inference="none")
    if not conforms:
        return "FAILED_VALIDATION"
    if not trusted_user_can_refund:
        return "BLOCKED_BY_POLICY"
    return "ALLOW_DEMO_ONLY"  # Deliberately performs no external action.


if __name__ == "__main__":
    cases = [
        ("Delivered order and authorized user", {"order_id": "order_981"}, True, "ALLOW_DEMO_ONLY"),
        ("Pending order", {"order_id": "order_982"}, True, "FAILED_VALIDATION"),
        ("Invented Delivered status", {"order_id": "order_982", "status": "Delivered"}, True, "REJECTED_BY_PARSER"),
        ("Unknown order", {"order_id": "order_999"}, True, "FAILED_VALIDATION"),
        ("User lacks permission", {"order_id": "order_981"}, False, "BLOCKED_BY_POLICY"),
        ("Missing order identifier", {}, True, "REJECTED_BY_PARSER"),
    ]
    for label, proposal, permitted, expected in cases:
        result = evaluate(proposal, trusted_user_can_refund=permitted)
        assert result == expected, (label, result, expected)
        print(f"{label}: {result}")

    # The fixed validation target prevents a missing type from skipping checks.
    missing_type = build_context({"order_id": "order_981"})
    missing_type.remove((SHOP.request, RDF.type, SHOP.RefundRequest))
    assert not validate(missing_type, shacl_graph=SHAPES, inference="none")[0]
    assert not validate(Graph(), shacl_graph=SHAPES, inference="none")[0]
    print("Missing request type and empty context: both fail validation")

    multiple_orders = build_context({"order_id": "order_981"})
    multiple_orders.add((SHOP.request, SHOP.forOrder, SHOP.order_983))
    multiple_orders.add((SHOP.order_983, RDF.type, SHOP.Order))
    multiple_orders.add((SHOP.order_983, SHOP.status, SHOP.Delivered))
    assert not validate(multiple_orders, shacl_graph=SHAPES, inference="none")[0]
    multiple_statuses = build_context({"order_id": "order_981"})
    multiple_statuses.add((SHOP.order_981, SHOP.status, SHOP.Pending))
    assert not validate(multiple_statuses, shacl_graph=SHAPES, inference="none")[0]
    print("Multiple orders and conflicting statuses: both fail validation")
