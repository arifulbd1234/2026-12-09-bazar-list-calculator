# Day 64 - 2026-12-09 - Bazar List Calculator
# Bazar-er list baniye prottek jinisher daam hisheb kore — koto taka
# lagbe, budget-er moddhe ache kina, ar koto taka bachlo.
# CLI mode + interactive mode — dutoi ache.
# NOTE: bazar-er daam user er deya amount theke hisab hoy;
# kono fixed rate dhora hoy nai, tai ashol daam bosalei sothik fol pabe.

import argparse
import sys


def parse_items(spec):
    """'chal:2:65, tel:1:180' -> [(name, qty, unit_price), ...]."""
    items = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        bits = part.split(":")
        if len(bits) != 3:
            raise ValueError(f"'{part}' — format hobe name:qty:price, jemon chal:2:65")
        name = bits[0].strip()
        qty = float(bits[1])
        price = float(bits[2])
        if qty <= 0 or price < 0:
            raise ValueError(f"'{part}' — qty 0-er beshi, daam 0 ba beshi hote hobe.")
        items.append((name, qty, price))
    if not items:
        raise ValueError("Ekta item-o pelam na.")
    return items


def bazar_total(items, budget=None):
    """Protteker subtotal, moat khoroch, budget-er sathe tulona."""
    lines = []
    total = 0.0
    for name, qty, price in items:
        subtotal = qty * price
        total += subtotal
        lines.append({"name": name, "qty": qty, "price": price, "subtotal": subtotal})
    result = {"lines": lines, "total": total, "budget": budget}
    if budget is not None:
        result["remaining"] = budget - total
        result["within_budget"] = total <= budget
    return result


def show_result(result):
    print("\n--- Bazar List ---")
    for line in result["lines"]:
        print(f"{line['name']}: {line['qty']:g} x {line['price']:.2f} = {line['subtotal']:.2f} taka")
    print(f"Moat khoroch: {result['total']:.2f} taka")
    if result["budget"] is not None:
        print(f"Budget: {result['budget']:.2f} taka")
        if result["within_budget"]:
            print(f"Bachlo: {result['remaining']:.2f} taka ✅")
        else:
            print(f"Budget-er beshi: {-result['remaining']:.2f} taka ❌")


def interactive():
    print("=== Bazar List Calculator ===")
    print("Bazar-er prottek jinish ar daam din, moat khoroch ber kore dibo.\n")
    items = []
    while True:
        name = input("Jinisher naam (ses korte khali Enter): ").strip()
        if not name:
            break
        try:
            qty = float(input(f"  {name} — poriman koto? "))
            price = float(input("  Proti unit daam koto taka? "))
            if qty <= 0 or price < 0:
                print("  Poriman 0-er beshi, daam 0 ba beshi hote hobe.")
                continue
        except ValueError:
            print("  Sothik number din.")
            continue
        items.append((name, qty, price))
    if not items:
        print("Kono item dilen na.")
        return
    budget = None
    raw = input("Budget koto taka? (na thakle khali Enter): ").strip()
    if raw:
        try:
            budget = float(raw)
        except ValueError:
            print("Budget bujhlam na, budget chara hisheb korchi.")
    show_result(bazar_total(items, budget))


def run_tests():
    checks = [
        ("Chal 2kg x 65", bazar_total(parse_items("chal:2:65"))["total"], 130.0),
        ("Chal+tel+dim moat",
         bazar_total(parse_items("chal:2:65, tel:1:180, dim:12:12"))["total"], 454.0),
        ("Budget 1000 e bachlo",
         bazar_total(parse_items("chal:2:65, tel:1:180"), 1000)["remaining"], 690.0),
        ("Budget-er moddhe ache",
         bazar_total(parse_items("chal:2:65"), 1000)["within_budget"], True),
        ("Budget chariye geche",
         bazar_total(parse_items("chal:20:65"), 1000)["within_budget"], False),
        ("Budget chariye koto beshi",
         bazar_total(parse_items("chal:20:65"), 1000)["remaining"], -300.0),
        ("Ekta item-er subtotal",
         bazar_total(parse_items("dim:12:12"))["lines"][0]["subtotal"], 144.0),
    ]
    for name, got, want in checks:
        status = "OK" if got == want else "BHUL"
        print(f"[{status}] {name}: pelam {got}, chai {want}")
        assert got == want, f"{name} fail: {got} != {want}"
    print("✅ Sob test pass: 7 ta hisab milche.")


def main():
    parser = argparse.ArgumentParser(description="Bazar List Calculator")
    parser.add_argument("--items", help="jemon 'chal:2:65, tel:1:180, dim:12:12'")
    parser.add_argument("--budget", type=float, help="Budget (taka)")
    parser.add_argument("--test", action="store_true", help="nijer hisab nije check kore")
    args = parser.parse_args()

    if args.test:
        run_tests()
        return

    if args.items:
        try:
            items = parse_items(args.items)
            show_result(bazar_total(items, args.budget))
        except ValueError as err:
            print(f"Bhul: {err}")
            sys.exit(1)
    else:
        interactive()


if __name__ == "__main__":
    main()
