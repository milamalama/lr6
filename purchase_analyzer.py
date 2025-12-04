from typing import List, Dict, Any

def read_purchases(path: str) -> list:
    purchases = []
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for line in lines:
        line = line.strip()
        if not line:
            continue
        parts = line.split(';')
        if len(parts) != 5:
            continue
        date, category, name, price_str, qty_str = parts
        price_str = price_str.strip()
        qty_str = qty_str.strip()
        if price_str == '':
            continue
        try:
            price = float(price_str)
            qty = float(qty_str)
        except ValueError:
            continue
        if price < 0 or qty < 0:
            continue
        purchases.append({
            'date': date,
            'category': category,
            'name': name,
            'price': price,
            'qty': qty
        })
    return purchases

def count_errors(path: str) -> int:
    total_lines = 0
    valid_lines = 0
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            total_lines += 1
            line = line.strip()
            if not line:
                continue
            parts = line.split(';')
            if len(parts) != 5:
                continue

            date, category, name, price_str, qty_str = parts
            price_str = price_str.strip()
            qty_str = qty_str.strip()

            if price_str == '':
                continue

            try:
                price = float(price_str)
                qty = float(qty_str)
            except ValueError:
                continue

            if price < 0 or qty < 0:
                continue
            valid_lines += 1

    return total_lines - valid_lines

def total_spent(purchases: List[Dict[str, Any]]) -> float:
    return sum(p['price'] * p['qty'] for p in purchases)

def spent_by_category(purchases: List[Dict[str, Any]]) -> Dict[str, float]:
    result = {}
    for p in purchases:
        cat = p['category']
        result[cat] = result.get(cat, 0.0) + p['price'] * p['qty']
    return result

def top_n_expensive(purchases: List[Dict[str, Any]], n: int = 3) -> List[Dict[str, Any]]:
    sorted_p = sorted(purchases, key=lambda x: x['price'] * x['qty'], reverse=True)
    return sorted_p[:n]

def write_report(purchases, errors, out_path):
    total = total_spent(purchases)
    by_cat = spent_by_category(purchases)
    top3 = top_n_expensive(purchases, 3)

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f"Valid purchases: {len(purchases)}\n")
        f.write(f"Errored lines: {errors}\n")
        f.write(f"Total spent: {total:.2f}\n\n")

        f.write("Spent by category:\n")
        for cat, amount in sorted(by_cat.items()):
            f.write(f"  {cat}: {amount:.2f}\n")
        f.write("\n")

        f.write("Top 3 most expensive purchases:\n")
        for i, p in enumerate(top3, 1):
            f.write(f"  {i}. {p['name']} ({p['category']}) – "
                    f"{p['price'] * p['qty']:.2f} ({p['price']} x {p['qty']})\n")
