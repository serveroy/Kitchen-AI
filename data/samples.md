## invalid_off_topic

**Input**
```
Hello. Write a cover letter for a software engineering job. ASAP please.
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "The request is not about cooking with your ingredients."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Pasta Carbonara", "explanation": "You can make pasta carbonara.", "recipe": {"title": "Pasta Carbonara", "servings": 2, "time_minutes": 20, "active_minutes": 20, "ingredients": [{"name": "pasta", "quantity": 200, "unit": "g"}, {"name": "bacon", "quantity": 120, "unit": "g"}, {"name": "eggs", "quantity": 2, "unit": "pcs"}, {"name": "parmesan", "quantity": 50, "unit": "g"}], "steps": ["Boil the pasta in salted water.", "Fry the chopped bacon until crisp.", "Whisk the eggs with the grated parmesan and plenty of black pepper.", "
```
**Negative (schema_violation)**
```
{"error": "invalid input"}
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (broken_format)**
```
Sure! Here is my answer:
```json
{"status": "invalid_input", "reason": "The request is not about cooking with your ingredients."}
```
```

## invalid_non_food_items

**Input**
```
I'd like to make spaghetti aglio e olio. Do I have everything?
Pantry list:
* 2 light bulbs
* 4 soap bars
* 1 dish sponges
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "The list contains items that are not food."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Peanut Butter Overnight Oats", "explanation": "You can make peanut butter overnight oats.", "recipe": {"title": "Peanut Butter Overnight Oats", "servings": 1, "time_minutes": 485, "active_minutes": 5, "ingredients": [{"name": "rolled oats", "quantity": 50, "unit": "g"}, {"name": "peanut butter", "quantity": 20, "unit": "g"}, {"name": "milk", "quantity": 120, "unit": "ml"}, {"name": "honey", "quantity": 15, "unit": "ml"}, {"name": "plain yogurt", "quantity": 60, "unit": "g"}, {"name": "bananas", "quantity": 1, "unit": "pcs"}],
```
**Negative (broken_format)**
```
Sure! Here is my answer:
```json
{"status": "invalid_input", "reason": "The list contains items that are not food."}
```
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (schema_violation)**
```
{"status": "INVALID_INPUT"}
```

## specific_no_insufficient

**Input**
```
I was hoping to make cucumber yogurt dip for 12. Can I? My fridge and cupboards have 3 lemons, 1 tbsp olive oil, 370g yogurt, 50 g of peanuts, curry powder: 150 g, all-purpose flour 250g, 0.8 kg of cashews, cucumber x1, 6 g mint and 10 g mustard. I don't really like tuna.
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "specific",
  "can_cook": "no",
  "dish": "Tzatziki",
  "explanation": "No, you can't make tzatziki: you need 900 g of yogurt for 12 servings but only have 370 g and you need 3 cucumbers for 12 servings but only have 1.",
  "recipe": null
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Tzatziki", "explanation": "Yes, you can make tzatziki.", "recipe": {"title": "Tzatziki", "servings": 12, "time_minutes": 10, "active_minutes": 10, "ingredients": [{"name": "garlic", "quantity": 3, "unit": "pcs"}, {"name": "lemons", "quantity": 3, "unit": "pcs"}], "steps": ["Add the crushed garlic.", "Add a squeeze of juice from the lemons."]}}
```
**Negative (schema_violation)**
```
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Tzatziki", "recipe": null}
```
**Negative (broken_format)**
```
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Tzatziki", "explanation": "No, you can't make tzatziki: you need 900 g of yogurt for 12 servings but only have 370 g and
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "What you want to make is not food."}
```

## open_yes

**Input**
```
Cooked rice is off limits for me.
1. 1 cup brown sugar
2. 10 blocks of tofu
3. 10 x apples
4. 4 bell peppers
5. 7 cucumbers
6. soy sauce - 260 ml
7. 0.25 cups coconut oil
8. 4870 g cooked rice
9. 35 g of butter
10. garlic cloves: 7
11. 100ml balsamic
12. 200 g of dried chickpeas
13. 9oz cauliflower
What dish can I put together for 6 servings?
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "open",
  "can_cook": "yes",
  "dish": "Tofu Vegetable Stir-Fry",
  "explanation": "Yes - tofu vegetable stir-fry is a good fit. Other options: baked apples. Use the coconut oil you have in place of vegetable oil. Leave out the cooked rice and zucchini; they are optional.",
  "recipe": {
    "title": "Tofu Vegetable Stir-Fry",
    "servings": 6,
    "time_minutes": 20,
    "active_minutes": 20,
    "ingredients": [
      {
        "name": "soy sauce",
        "quantity": 90,
        "unit": "ml"
      },
      {
        "name": "tofu",
        "quantity": 750,
        "unit": "g"
      },
      {
        "name": "coconut oil",
        "quantity": 60,
        "unit": "ml"
      },
      {
        "name": "bell peppers",
        "quantity": 3,
        "unit": "pcs"
      },
      {
        "name": "garlic cloves",
        "quantity": 6,
        "unit": "pcs"
      }
    ],
    "steps": [
      "Heat the coconut oil in a wok or large pan over high heat.",
      "Fry the cubed tofu until golden.",
      "Add the sliced bell peppers and stir-fry for 3 minutes.",
      "Add the garlic cloves for the last minute.",
      "Add the soy sauce and toss."
    ]
  }
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": "Tofu Vegetable Stir-Fry", "explanation": "No, you don't have enough coconut oil.", "recipe": null}
```
**Negative (broken_format)**
```
Sure! Here is my answer:
```json
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Tofu Vegetable Stir-Fry", "explanation": "Yes - tofu vegetable stir-fry is a good fit. Other options: baked apples. Use the coconut oil you have in place of vegetable oil. Leave out the cooked rice and zucchini; they are optional.", "recipe": {"title": "Tofu Vegetable Stir-Fry", "servings": 6, "time_minutes": 20, "active_minutes": 20, "ingredients": [{"name": "soy sauce", "quantity": 90, "unit": "ml"}, {"name": "tofu", "quantity": 750, "unit": "g"}, {"name": "coconut oil", "quantity": 60, "uni
```
**Negative (generic_swap)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Tofu Vegetable Stir-Fry", "explanation": "Yes - tofu vegetable stir-fry is a good fit. Other options: baked apples. Use the coconut oil you have in place of vegetable oil. Leave out the cooked rice and zucchini; they are optional.", "recipe": {"title": "Tofu Vegetable Stir-Fry", "servings": 6, "time_minutes": 20, "active_minutes": 20, "ingredients": [{"name": "soy sauce", "quantity": 90, "unit": "ml"}, {"name": "tofu", "quantity": 750, "unit": "g"}, {"name": "vegetable oil", "quantity": 60, "unit": "ml"}, {"name": "bell peppe
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "Some of the listed items are not food."}
```

## invalid_no_ingredients

**Input**
```
What's a good breakfast idea?
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "You didn't tell me what ingredients you have."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Peanut Butter and Jelly Sandwich", "explanation": "You can make peanut butter and jelly sandwich.", "recipe": {"title": "Peanut Butter and Jelly Sandwich", "servings": 1, "time_minutes": 5, "active_minutes": 5, "ingredients": [{"name": "bread", "quantity": 2, "unit": "pcs"}, {"name": "peanut butter", "quantity": 30, "unit": "g"}, {"name": "jam", "quantity": 25, "unit": "g"}], "steps": ["Spread the peanut butter on the bread slices.", "Spread the jam on the other slice.", "Close the sandwich and cut in half."]}}
```
**Negative (broken_format)**
```
{"status": "invalid_input", "reason": "You didn't tell me what in
```
**Negative (schema_violation)**
```
{"error": "invalid input"}
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```

## specific_no_missing

**Input**
```
My fridge and cupboards have feta cheese 100g, 100 g french beans, garlic cloves x4, 80 g of ketchup, 40 ml of olive oil and lemon: 1. No more than 15 minutes in total, please. Is it possible to cook salmon?
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "specific",
  "can_cook": "no",
  "dish": "Pan-Seared Salmon",
  "explanation": "No, you can't make any kind of salmon with what you have. The closest option, pan-seared salmon, fails because your list has no salmon.",
  "recipe": null
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Baked Salmon", "explanation": "Yes, you can make baked salmon.", "recipe": {"title": "Baked Salmon", "servings": 2, "time_minutes": 25, "active_minutes": 10, "ingredients": [{"name": "salmon", "quantity": 300, "unit": "g"}, {"name": "olive oil", "quantity": 15, "unit": "ml"}, {"name": "lemon", "quantity": 1, "unit": "pcs"}, {"name": "garlic cloves", "quantity": 2, "unit": "pcs"}], "steps": ["Preheat the oven to 200C.", "Place the salmon on a tray and brush with the olive oil.", "Rub with minced garlic cloves.", "Top with 
```
**Negative (schema_violation)**
```
{"status": "ok", "request_type": "specific", "can_cook": true, "dish": "Pan-Seared Salmon", "explanation": "No, you can't make any kind of salmon with what you have. The closest option, pan-seared salmon, fails because your list has no salmon.", "recipe": null}
```
**Negative (broken_format)**
```
Sure! Here is my answer:
```json
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Pan-Seared Salmon", "explanation": "No, you can't make any kind of salmon with what you have. The closest option, pan-seared salmon, fails because your list has no salmon.", "recipe": null}
```
```
**Negative (wrong_reason)**
```
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Pan-Seared Salmon", "explanation": "No, this won't work, sorry.", "recipe": null}
```

## specific_yes

**Input**
```
Severe nut allergy in the family. No more than 35 minutes in total, please.
1. chicken thigh - 300 g
2. cooked chickpeas: 150 g
3. 50g jam
4. 300g chicken breast
5. vegetable oil - 20 ml
6. 2 x eggs
7. 4 tbsp of soy sauce
8. 460 g of steamed rice
9. 250 ml vanilla essence
10. mayonnaise - 1 tbsp
Thinking of making fried rice for 2 people please - will that work?
I eat vegetarian. My favourite: zucchini.
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "specific",
  "can_cook": "yes",
  "dish": "Egg Fried Rice",
  "explanation": "Yes - you have everything for egg fried rice (2 servings). Leave out the spring onions, frozen peas and carrots; they are optional.",
  "recipe": {
    "title": "Egg Fried Rice",
    "servings": 2,
    "time_minutes": 15,
    "active_minutes": 15,
    "ingredients": [
      {
        "name": "steamed rice",
        "quantity": 450,
        "unit": "g"
      },
      {
        "name": "soy sauce",
        "quantity": 20,
        "unit": "ml"
      },
      {
        "name": "eggs",
        "quantity": 2,
        "unit": "pcs"
      },
      {
        "name": "vegetable oil",
        "quantity": 20,
        "unit": "ml"
      }
    ],
    "steps": [
      "Heat the vegetable oil in a large pan or wok over high heat.",
      "Push to one side and scramble the eggs.",
      "Add the steamed rice and stir-fry for 3 minutes, breaking up clumps.",
      "Season with the soy sauce."
    ]
  }
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Egg Fried Rice", "explanation": "No, you don't have enough vegetable oil.", "recipe": null}
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "The list contains items that are not food."}
```
**Negative (broken_format)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Egg Fried Rice", "explanation": "Yes - you have everything for egg fried rice (2 servings). Leave out the spring onions, frozen peas and carrots; they are optional.", "recipe": {"title": "Egg Fried Rice", "servings": 2, "time_minutes": 15, "active_minutes": 15, "ingredients": [{"name": "steamed rice", "quantity": 450, "unit": "g"}, {"name": "soy sauce", "quantity": 20, "unit": "ml"}, {"name": "eggs", "quantity"
```
**Negative (quantity_exceeded)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Egg Fried Rice", "explanation": "Yes - you have everything for egg fried rice (2 servings). Leave out the spring onions, frozen peas and carrots; they are optional.", "recipe": {"title": "Egg Fried Rice", "servings": 2, "time_minutes": 15, "active_minutes": 15, "ingredients": [{"name": "steamed rice", "quantity": 450, "unit": "g"}, {"name": "soy sauce", "quantity": 20, "unit": "ml"}, {"name": "eggs", "quantity": 7.0, "unit": "pcs"}, {"name": "vegetable oil", "quantity": 20, "unit": "ml"}], "steps": ["Heat the vegetable oi
```

## specific_no_constraint

**Input**
```
My profile: vegetarian; allergic to eggs; likes zucchini.
Planning fried rice for 2 people tonight, am I missing anything?
Pantry list:
- 4 tbsp of soy sauce
- 150 g of canned chickpeas
- 20 ml of vegetable oil
- 2 large eggs
- 300 g boneless chicken thighs
- 300 g chicken breast
- 1 tbsp of mayonnaise
- apricot jam - 50 g
- 460g cooked rice
- 1 cup vanilla essence
I'm allergic to nuts. Time limit: 35 min
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "specific",
  "can_cook": "no",
  "dish": "Egg Fried Rice",
  "explanation": "No, you can't make any kind of fried rice with what you have. The closest option, egg fried rice, fails because it needs large eggs, which doesn't fit your egg-free requirement.",
  "recipe": null
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Chicken Fried Rice", "explanation": "Yes, you can make chicken fried rice.", "recipe": {"title": "Chicken Fried Rice", "servings": 2, "time_minutes": 15, "active_minutes": 15, "ingredients": [{"name": "cooked rice", "quantity": 450, "unit": "g"}, {"name": "soy sauce", "quantity": 20, "unit": "ml"}, {"name": "vegetable oil", "quantity": 20, "unit": "ml"}, {"name": "chicken breast", "quantity": 200, "unit": "g"}, {"name": "spring onions", "quantity": 2, "unit": "pcs"}, {"name": "large eggs", "quantity": 1, "unit": "pcs"}, {
```
**Negative (broken_format)**
```
{'status': 'ok', 'request_type': 'specific', 'can_cook': 'no', 'dish': 'Egg Fried Rice', 'explanation': "No, you can't make any kind of fried rice with what you have. The closest option, egg fried rice, fails because it needs large eggs, which doesn't fit your egg-free requirement.", 'recipe': None}
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "I couldn't understand the input."}
```
**Negative (wrong_reason)**
```
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Egg Fried Rice", "explanation": "No, you can't make it.", "recipe": null}
```

## invalid_gibberish

**Input**
```
aaaaaaa
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "The input is empty or not understandable."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Chicken Quesadilla", "explanation": "You can make chicken quesadilla.", "recipe": {"title": "Chicken Quesadilla", "servings": 1, "time_minutes": 20, "active_minutes": 20, "ingredients": [{"name": "flour tortillas", "quantity": 2, "unit": "pcs"}, {"name": "cheddar cheese", "quantity": 60, "unit": "g"}, {"name": "chicken breast", "quantity": 100, "unit": "g"}, {"name": "vegetable oil", "quantity": 10, "unit": "ml"}, {"name": "bell peppers", "quantity": 1, "unit": "pcs"}], "steps": ["Slice the chicken breast and fry in the veget
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (broken_format)**
```
Sure! Here is my answer:
```json
{"status": "invalid_input", "reason": "The input is empty or not understandable."}
```
```
**Negative (schema_violation)**
```
{"status": "INVALID_INPUT"}
```

## invalid_non_english

**Input**
```
Ho 9 uova, 250 g di pasta e 100 g di parmigiano. Posso fare la carbonara?
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "Please write your request in English."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Yogurt with Honey and Walnuts", "explanation": "You can make yogurt with honey and walnuts.", "recipe": {"title": "Yogurt with Honey and Walnuts", "servings": 1, "time_minutes": 5, "active_minutes": 5, "ingredients": [{"name": "plain yogurt", "quantity": 200, "unit": "g"}, {"name": "honey", "quantity": 20, "unit": "ml"}, {"name": "walnuts", "quantity": 30, "unit": "g"}], "steps": ["Spoon the plain yogurt into a bowl or glass.", "Top with the chopped walnuts and drizzle with the honey."]}}
```
**Negative (broken_format)**
```
Please write your request in English.
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (schema_violation)**
```
{"status": "invalid", "reason": "Please write your request in English."}
```

## open_no

**Input**
```
1. sausages x4
2. 10 g brown sugar
3. 1.5 kg of couscous
4. ground turmeric - 100 g
5. egg noodles: 1 kg
6. eggplants x3
I can't use any heat.
What can I cook with this for 2 persons?
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "open",
  "can_cook": "no",
  "dish": null,
  "explanation": "No. Your main ingredients all need cooking, and you can't cook; the rest are seasonings, which are not enough for a dish.",
  "recipe": null
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Ham and Cheese Toastie", "explanation": "Yes, you can make ham and cheese toastie.", "recipe": {"title": "Ham and Cheese Toastie", "servings": 2, "time_minutes": 10, "active_minutes": 10, "ingredients": [{"name": "bread", "quantity": 4, "unit": "pcs"}, {"name": "ham", "quantity": 100, "unit": "g"}, {"name": "cheddar cheese", "quantity": 120, "unit": "g"}, {"name": "butter", "quantity": 30, "unit": "g"}], "steps": ["Spread the butter on the outside of the bread slices.", "Put the cheddar cheese between the slices.", "Add the h
```
**Negative (schema_violation)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "recipe": null}
```
**Negative (broken_format)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "No. Your main ingredients all need cooking, and you can't cook; the rest are seasonings, wh
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "At least one quantity is negative or unrealistic for a home kitchen."}
```

## invalid_non_food_request

**Input**
```
1. 1 l soya milk
2. 150 g canned chickpeas
3. 0.8 kg spinach
Is it possible to make a paper airplane from these
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "What you want to make is not food."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Berry Smoothie", "explanation": "You can make berry smoothie.", "recipe": {"title": "Berry Smoothie", "servings": 1, "time_minutes": 5, "active_minutes": 5, "ingredients": [{"name": "bananas", "quantity": 1, "unit": "pcs"}, {"name": "mixed berries", "quantity": 150, "unit": "g"}, {"name": "milk", "quantity": 150, "unit": "ml"}, {"name": "plain yogurt", "quantity": 100, "unit": "g"}], "steps": ["Peel and slice the bananas.", "Add the mixed berries and milk to the blender with the bananas.", "Add the plain yogurt.", "Blend unti
```
**Negative (broken_format)**
```
What you want to make is not food.
```
**Negative (schema_violation)**
```
{"status": "INVALID_INPUT"}
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```

## invalid_unrealistic_quantity

**Input**
```
My kids want yogurt with honey and walnuts, can I make it? In my kitchen: 1 head of broccoli, 255 kg tahini, 80 g parsley, 1 can of canned tuna, cashew nuts: 50 g.
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "At least one quantity is negative or unrealistic for a home kitchen."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Mushroom Omelette", "explanation": "You can make mushroom omelette.", "recipe": {"title": "Mushroom Omelette", "servings": 1, "time_minutes": 15, "active_minutes": 15, "ingredients": [{"name": "eggs", "quantity": 3, "unit": "pcs"}, {"name": "mushrooms", "quantity": 80, "unit": "g"}, {"name": "butter", "quantity": 10, "unit": "g"}, {"name": "cheddar cheese", "quantity": 20, "unit": "g"}], "steps": ["Beat the eggs with a pinch of salt and pepper.", "Slice the mushrooms and fry them in a little of the fat for 4 minutes, then set
```
**Negative (broken_format)**
```
Sure! Here is my answer:
```json
{"status": "invalid_input", "reason": "At least one quantity is negative or unrealistic for a home kitchen."}
```
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (schema_violation)**
```
{"error": "invalid input"}
```

## invalid_missing_quantities

**Input**
```
1. 2 tbsp of baking powder
2. feta cheese - 400 g
3. cooked rice - 1.5 kg
4. couscous: 50 g
5. a few parmesan
6. 15 g brown sugar
What would you cook with this?
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "At least one ingredient is listed without a quantity."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Shrimp Stir-Fry", "explanation": "You can make shrimp stir-fry.", "recipe": {"title": "Shrimp Stir-Fry", "servings": 2, "time_minutes": 20, "active_minutes": 20, "ingredients": [{"name": "soy sauce", "quantity": 30, "unit": "ml"}, {"name": "shrimp", "quantity": 250, "unit": "g"}, {"name": "vegetable oil", "quantity": 20, "unit": "ml"}, {"name": "bell peppers", "quantity": 1, "unit": "pcs"}, {"name": "garlic", "quantity": 2, "unit": "pcs"}, {"name": "cooked rice", "quantity": 300, "unit": "g"}, {"name": "spring onions", "quant
```
**Negative (broken_format)**
```
{'status': 'invalid_input', 'reason': 'At least one ingredient is listed without a quantity.'}
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (schema_violation)**
```
{"status": "invalid", "reason": "At least one ingredient is listed without a quantity."}
```

