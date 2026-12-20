"""Run the two public PalletTuck examples. Requires Python 3.8+."""
import csv
import json
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://pallettuck.vercel.app/api/v1/plan"
DECK = dict(length=48, width=40, height=6, tare=45, maxHeight=60, maxWeight=1800)


def calculate(row):
    payload = {
        "mode": "pallet", "unit": "in", "rotate": True, "pallet": DECK,
        "box": {
            "l": float(row["length"]), "w": float(row["width"]),
            "h": float(row["height"]), "weight": float(row["weight"]),
            "qty": int(row["quantity"]),
        },
    }
    request = Request(URL, data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json",
                               "User-Agent": "PalletTuck-Examples/1.0"})
    with urlopen(request, timeout=15) as response:
        return json.load(response)


if __name__ == "__main__":
    print("Scenario    TI   HI   Capacity   Pallets   Last pallet   Headroom (in)")
    with Path(__file__).with_name("carton-options.csv").open(encoding="utf8") as f:
        for row in csv.DictReader(f):
            result = calculate(row)
            clearance = DECK["maxHeight"] - result["fullHeight"]
            print(f'{row["sku"]:<10} {result["perLayer"]:>3} {result["layers"]:>4}'
                  f' {result["perPallet"]:>10} {result["pallets"]:>9}'
                  f' {result["last"]:>13} {clearance:>15.2f}')
