"""Solver and verifier behaviour for the constraint types added in dataset v3
(kosher / halal / pescatarian, soy / sesame / shellfish allergies, spicy / mild, cuisine,
no blender, microwave only)."""
from kitchen_ai.knowledge_base import RECIPES
from kitchen_ai.solver import choose_open_dish, resolve
from kitchen_ai.verifier import check_recipe


def exact(name, factor=1.0, **extra):
    p = {it.item: it.qty * factor for it in RECIPES[name].items}
    p.update(extra)
    return p


def kinds(plan):
    return {b.get("constraint") or b.get("forbidden") for b in plan.blockers}


# ----------------------------------------------------------------------------- diets
def test_kosher_blocks_meat_with_required_cheese():
    p = resolve("Ham and Cheese Omelette", exact("Ham and Cheese Omelette"), {"diet": ["kosher"]})
    assert not p.feasible and "kosher" in kinds(p)


def test_kosher_meat_dish_drops_optional_dairy():
    p = resolve("Chicken Fajitas", exact("Chicken Fajitas"), {"diet": ["kosher"]})
    assert p.feasible
    assert "sour cream" not in p.used_items
    assert {"item": "sour cream", "reason": "kosher"} in p.dropped


def test_kosher_meat_dish_swaps_butter_for_oil():
    pantry = exact("Pan-Seared Steak", **{"butter": 50})
    p = resolve("Pan-Seared Steak", pantry, {"diet": ["kosher"]})
    assert p.feasible and "butter" not in p.used_items


def test_kosher_dairy_without_meat_is_fine():
    assert resolve("Classic Grilled Cheese", exact("Classic Grilled Cheese"), {"diet": ["kosher"]}).feasible


def test_pork_breaks_halal_and_kosher_not_pescatarian_fish():
    for d in ("halal", "kosher"):
        assert not resolve("Pan-Fried Pork Chops", exact("Pan-Fried Pork Chops"), {"diet": [d]}).feasible
    assert resolve("Baked Salmon", exact("Baked Salmon"), {"diet": ["pescatarian"]}).feasible
    assert not resolve("Chicken Curry", exact("Chicken Curry"), {"diet": ["pescatarian"]}).feasible


def test_new_allergies():
    assert not resolve("Mapo Tofu", exact("Mapo Tofu"), {"diet": ["soy-free"]}).feasible
    assert not resolve("Classic Hummus", exact("Classic Hummus"), {"diet": ["sesame-free"]}).feasible
    assert not resolve("Shrimp Pad Thai", exact("Shrimp Pad Thai"), {"diet": ["shellfish-free"]}).feasible
    assert resolve("Chicken Pad Thai", exact("Chicken Pad Thai"), {"diet": ["shellfish-free"]}).feasible


# ----------------------------------------------------------------------------- spice, cuisine, equipment
def test_mild_blocks_required_chili_and_drops_optional_chili():
    assert "mild" in kinds(resolve("Penne Arrabbiata", exact("Penne Arrabbiata"), {"spice": "mild"}))
    p = resolve("Garlic Butter Shrimp", exact("Garlic Butter Shrimp"), {"spice": "mild"})
    assert p.feasible and "chili flakes" not in p.used_items


def test_spicy_needs_a_spicy_dish():
    assert RECIPES["Penne Arrabbiata"].spicy and not RECIPES["Pasta Pomodoro"].spicy
    assert resolve("Penne Arrabbiata", exact("Penne Arrabbiata"), {"spice": "spicy"}).feasible
    assert "spicy" in kinds(resolve("Pasta Pomodoro", exact("Pasta Pomodoro"), {"spice": "spicy"}))


def test_cuisine_filters_open_requests():
    pantry = {**exact("Pasta Pomodoro", 2), **exact("Beef Tacos", 2)}
    best, ok = choose_open_dish(pantry, {"cuisine": "mexican"})
    assert best is not None and RECIPES[best.recipe].cuisine == "mexican"
    assert all(RECIPES[p.recipe].cuisine == "mexican" for p in ok)


def test_equipment():
    assert "no_blender" in kinds(resolve("Mango Smoothie", exact("Mango Smoothie"), {"method": "no_blender"}))
    assert resolve("Mug Omelette", exact("Mug Omelette"), {"method": "microwave_only"}).feasible
    assert resolve("Guacamole", exact("Guacamole"), {"method": "microwave_only"}).feasible  # no cooking at all
    assert "microwave_only" in kinds(resolve("Plain Omelette", exact("Plain Omelette"), {"method": "microwave_only"}))


# ----------------------------------------------------------------------------- verifier
def _ex(cons, pantry):
    return {"pantry": pantry, "pantry_names": {k: k for k in pantry}, "constraints": cons, "servings": None,
            "request_type": "open", "requested_dish": None}


def _rec(title, ings, steps):
    return {"title": title, "servings": 1, "time_minutes": 10, "active_minutes": 10,
            "ingredients": [{"name": n, "quantity": q, "unit": u} for n, q, u in ings], "steps": steps}


def test_verifier_kosher_meat_with_dairy():
    pantry = {"ham": 100, "cheddar cheese": 100, "bread": 4}
    rec = _rec("Ham and cheese sandwich", [("ham", 50, "g"), ("cheddar cheese", 40, "g"), ("bread", 2, "pcs")],
               ["Layer the ham and cheddar cheese on the bread.", "Close the sandwich."])
    assert "kosher" in check_recipe(_ex({"diet": ["kosher"]}, pantry), rec)["constraint_violations"]


def test_verifier_mild_and_microwave_only():
    pantry = {"eggs": 4, "hot sauce": 100, "butter": 50}
    rec = _rec("Spicy eggs", [("eggs", 2, "pcs"), ("hot sauce", 10, "ml"), ("butter", 10, "g")],
               ["Fry the eggs in the butter in a frying pan.", "Drizzle with the hot sauce."])
    v = check_recipe(_ex({"spice": "mild", "method": "microwave_only"}, pantry), rec)["constraint_violations"]
    assert "mild" in v and "microwave_only" in v
    ok = _rec("Mug eggs", [("eggs", 2, "pcs"), ("butter", 5, "g")],
              ["Beat the eggs with the melted butter in a mug.", "Microwave for 90 seconds until set."])
    assert check_recipe(_ex({"spice": "mild", "method": "microwave_only"}, pantry), ok)["constraints_ok"]


def test_appliance_constraints():
    assert "no_air_fryer" in kinds(resolve("Air Fryer Chicken Wings", exact("Air Fryer Chicken Wings"), {"method": "no_air_fryer"}))
    assert resolve("Oven Baked Wings", exact("Oven Baked Wings"), {"method": "no_air_fryer"}).feasible
    assert "no_slow_cooker" in kinds(resolve("Slow Cooker Beef Stew", exact("Slow Cooker Beef Stew"), {"method": "no_slow_cooker"}))
    assert resolve("Beef Stew", exact("Beef Stew"), {"method": "no_slow_cooker"}).feasible
    assert "no_pressure_cooker" in kinds(resolve("Pressure Cooker Lamb Curry", exact("Pressure Cooker Lamb Curry"),
                                                 {"method": "no_pressure_cooker"}))
    assert "no_grill" in kinds(resolve("Grilled Steak", exact("Grilled Steak"), {"method": "no_grill"}))
    assert resolve("Classic Grilled Cheese", exact("Classic Grilled Cheese"), {"method": "no_grill"}).feasible
    assert "microwave_only" in kinds(resolve("Air Fryer Fries", exact("Air Fryer Fries"), {"method": "microwave_only"}))


def test_verifier_appliances():
    pantry = {"potatoes": 600, "vegetable oil": 50}
    rec = {"title": "Fries", "servings": 2, "time_minutes": 30,
           "ingredients": [{"name": "potatoes", "quantity": 3, "unit": "pcs"}, {"name": "vegetable oil", "quantity": 15, "unit": "ml"}],
           "steps": ["Cut the potatoes into sticks.", "Air-fry at 200C for 18 minutes."]}
    v = check_recipe(_ex({"method": "no_air_fryer"}, pantry), rec)["constraint_violations"]
    assert "no_air_fryer" in v
    assert check_recipe(_ex({"method": "no_grill"}, pantry), rec)["constraints_ok"]
