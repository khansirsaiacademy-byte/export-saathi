"""Costing helper (Module B, basic).
total = metal + labour + plating + packing + freight
selling = total * (1 + margin%). Final price boss hi tay karta hai.
"""
def calculate_costing(metal_cost=0, labour_cost=0, plating_cost=0, packing_cost=0, freight_cost=0, margin_pct=10):
    total = sum(float(x or 0) for x in (metal_cost, labour_cost, plating_cost, packing_cost, freight_cost))
    selling = round(total * (1 + float(margin_pct or 0) / 100), 2)
    return {"total_cost": round(total, 2), "selling_price": selling}
