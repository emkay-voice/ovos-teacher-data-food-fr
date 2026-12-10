"""Build food.json from Anses Ciqual 2025 (Licence Ouverte 2.0).

    curl -Lo ciqual.xlsx https://entrepot.recherche.data.gouv.fr/api/access/datafile/666260
    pip install openpyxl
    python tools/build.py ciqual.xlsx

Each food the teacher knows is one chosen Ciqual alim_code.
"""
import json
import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).parent))
from common import convert, write  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "ovos_teacher_data_food_fr" / "data" / "food.json"

FOODS = {
    "carrot": 20009, "broccoli": 20057, "cucumber": 20019, "lettuce": 20031, "onion": 20034,
    "tomato": 20385, "pepper": 20087, "apple": 13039, "banana": 13005, "orange": 13034,
    "strawberry": 13014, "pear": 13037, "bread": 7001, "rye_bread": 7125, "rice": 9104, "pasta": 9811,
    "oats": 32140, "potato": 4003, "chicken": 36018, "fish": 26025, "egg": 22000, "beans": 20503,
    "lentils": 20360, "milk": 19033, "cheese": 12726, "yoghurt": 19593, "butter": 16400, "oil": 17130,
    "sweets": 31060, "cake": 23000, "fizzy_drink": 18018, "salmon": 25996, "beef": 6259, "nuts": 15000,
    "peas": 20037, "spinach": 20059, "kiwi": 13021, "blueberries": 13028, "avocado": 13004,
    "chocolate": 31005, "milk_chocolate": 31004, "crisps": 4004, "orange_juice": 2070, "honey": 31008, "liver_paste": 8305,
    "peanut_butter": 15202,
}
#: start of the Ciqual column name -> the teacher's nutrient (units are in the name)
COLUMNS = [
    ("Energie, Règlement UE N° 1169 2011 (kcal", "energy_kcal", "kcal"),
    ("Energie, Règlement UE N° 1169 2011 (kJ", "energy_kj", "kJ"),
    ("Protéines, N x facteur de Jones", "protein", "g"), ("Glucides (", "carbohydrate", "g"),
    ("Lipides (", "fat", "g"), ("Sucres (", "sugar", "g"), ("Fibres alimentaires (", "fibre", "g"),
    ("Calcium (", "calcium", "mg"), ("Fer (", "iron", "mg"), ("Magnésium (", "magnesium", "mg"),
    ("Potassium (", "potassium", "mg"), ("Sodium (", "sodium", "mg"), ("Zinc (", "zinc", "mg"),
    ("Activité vitaminique A, équivalents rétinol", "vitamin_a", "µg"), ("Vitamine D (", "vitamin_d", "µg"),
    ("Vitamine C (", "vitamin_c", "mg"), ("Vitamine B12 (", "vitamin_b12", "µg"),
    ("Vitamine B9 ou Folates totaux, équivalents", "folate", "µg"), ("Vitamine B9 ou Folates totaux (", "folate_total", "µg"),
]


def number(v):
    if v is None:
        return None
    v = str(v).strip().replace(",", ".")
    if v in ("-", ""):
        return None
    if v.lower() == "traces" or v.startswith("<"):
        return 0.0
    try:
        return float(v)
    except ValueError:
        return None


def main(xlsx):
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    rows = list(wb[wb.sheetnames[0]].iter_rows(values_only=True))
    head = [" ".join(str(h or "").replace("/", " ").split()) for h in rows[0]]
    cols = {}
    for start, nutrient, unit in COLUMNS:
        hits = [i for i, h in enumerate(head) if h.startswith(start)]
        if not hits:
            raise SystemExit(f"no Ciqual column starting with {start!r}")
        cols[nutrient] = (hits[0], unit)
    code_col, name_col = head.index("alim_code"), head.index("alim_nom_fr")
    by_code = {str(r[code_col]).strip(): r for r in rows[1:] if r[code_col] is not None}
    foods = {}
    for food, code in FOODS.items():
        r = by_code[str(code)]
        values = {}
        for nutrient, (i, unit) in cols.items():
            v = number(r[i])
            if v is not None:
                values[nutrient] = v
        if "folate" not in values and "folate_total" in values:
            values["folate"] = values["folate_total"]
        values.pop("folate_total", None)
        values = {n: convert(v, dict((c[1], c[2]) for c in COLUMNS)[n], n) for n, v in values.items()}
        foods[food] = {"code": str(code), "name": " ".join(str(r[name_col]).split()), "per_100g": values}
    write(OUT, META, foods)


META = json.loads(Path(__file__).with_name("meta.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    main(sys.argv[1])
