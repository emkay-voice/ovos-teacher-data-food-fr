# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-teacher-data-food-fr/main/icon.png' card_color='#37474F' width='50' height='50' style='vertical-align:bottom'/> ovos-teacher-data-food-fr

What is in the food – energy, protein, fat, carbohydrate, fibre, sugar,
vitamins and minerals per 100 g – from **Ciqual** (France), packed
as a data package for Emkay's
[Cooking Teacher](https://github.com/emkay-voice/ovos-skill-cooking-teacher).


The data is not ours. It keeps its own licence (Licence Ouverte / Open Licence 2.0 (etalab-2.0)), so it lives
here, apart from the Apache-2.0 teacher code. See
[LICENSE-NOTES.md](LICENSE-NOTES.md) for what we know about the licence.

## Credit

Valeurs nutritionnelles : Anses, Table Ciqual 2025 (Licence Ouverte 2.0). Nutrient values from the Anses Ciqual 2025 food composition table (Etalab Open Licence 2.0).

Source: Anses. Table de composition nutritionnelle des aliments Ciqual 2025 (doi:10.57745/RDMHWY) – <https://ciqual.anses.fr>

## How the teacher finds it

```toml
[project.entry-points."ovos.teacher.data"]
food-fr = "ovos_teacher_data_food_fr:DATA"
```

`ovos_teacher_core.data.get("food-fr")` gives `path`, `file`, `license`,
`credit`, `name` and `langs` (fr). The Cooking Teacher picks
the numbers for the language it speaks, and says where they are from.

## Building the data

`tools/build.py` fetches the source and writes
`ovos_teacher_data_food_fr/data/food.json`; the docstring says how. Each food the teacher knows
is one chosen food in the source (its code is kept), so every number can be
traced back.

## Licence

The code (tools, package) is Apache-2.0 – see [LICENSE](LICENSE). The data
in `ovos_teacher_data_food_fr/data/` is Licence Ouverte / Open Licence 2.0 (etalab-2.0).
