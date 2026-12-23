from src import tools

for name in ["get_order_details", "check_delay_compensation", "predict_refund_risk"]:
    for oid in ["ORD000266", "ORD999999", "ORD00026"]:
        print(name, oid, getattr(tools, name)(oid))
print([r["id"] for r in tools.search_policy("card refund time")["results"]])