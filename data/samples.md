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
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Black Bean Tacos", "explanation": "You can make black bean tacos.", "recipe": {"title": "Black Bean Tacos", "servings": 2, "time_minutes": 25, "active_minutes": 20, "ingredients": [{"name": "corn tortillas", "quantity": 4, "unit": "pcs"}, {"name": "black beans", "quantity": 300, "unit": "g"}, {"name": "onions", "quantity": 1, "unit": "pcs"}, {"name": "tomatoes", "quantity": 1, "unit": "pcs"}, {"name": "lettuce", "quantity": 1, "unit": "pcs"}, {"name": "limes", "quantity": 1, "unit": "pcs"}, {"name": "cilantro", "quantity": 5,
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
I'd like to make teriyaki salmon. Do I have everything?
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
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Jalapeno Poppers", "explanation": "You can make jalapeno poppers.", "recipe": {"title": "Jalapeno Poppers", "servings": 3, "time_minutes": 35, "active_minutes": 15, "ingredients": [{"name": "chili peppers", "quantity": 6, "unit": "pcs"}, {"name": "cream cheese", "quantity": 100, "unit": "g"}, {"name": "cheddar cheese", "quantity": 40, "unit": "g"}, {"name": "bacon", "quantity": 50, "unit": "g"}, {"name": "breadcrumbs", "quantity": 20, "unit": "g"}], "steps": ["Preheat the oven to 200C.", "Halve the chili peppers lengthwise an
```
**Negative (broken_format)**
```
{"status": "invalid_input", "reason": "The list contains i
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (schema_violation)**
```
{"status": "invalid", "reason": "The list contains items that are not food."}
```

## specific_no_constraint

**Input**
```
Is it possible to cook mexican street corn for 4?
Ingredients:
* 19 ml coconut oil
* two x chillies
* 500 ml of bbq sauce
* 1530 gr of sweetcorn
* almond extract: 60 ml
* 1 g of saffron
* 5 bread slices
* 50 g of garlic powder
* maybe 5 limes
* cilantro: 20 grams
* mayonnaise: 90 g
* 240 gr feta cheese
I don't own a crock pot. I only have a microwave.
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "specific",
  "can_cook": "no",
  "dish": "Mexican Street Corn",
  "explanation": "Mexican street corn requires a stove or oven to cook the corn properly, such as grilling or roasting it until the kernels are tender and slightly charred. A microwave cannot achieve the necessary heat and texture, so it's not suitable for making this dish.",
  "recipe": null
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Mexican Street Corn", "explanation": "Yes, you can make mexican street corn.", "recipe": {"title": "Mexican Street Corn", "servings": 4, "time_minutes": 15, "active_minutes": 10, "ingredients": [{"name": "sweetcorn", "quantity": 600, "unit": "g"}, {"name": "mayonnaise", "quantity": 40, "unit": "g"}, {"name": "feta cheese", "quantity": 80, "unit": "g"}, {"name": "chili flakes", "quantity": 2, "unit": "g"}, {"name": "butter", "quantity": 20, "unit": "g"}, {"name": "limes", "quantity": 2, "unit": "pcs"}, {"name": "cilantro",
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "Only English input is supported."}
```
**Negative (schema_violation)**
```
{"status": "ok", "request_type": "general", "can_cook": "no", "dish": "Mexican Street Corn", "explanation": "No, you can't make mexican street corn: it needs a stove or an oven, and you only have a microwave.", "recipe": null}
```
**Negative (broken_format)**
```
{'status': 'ok', 'request_type': 'specific', 'can_cook': 'no', 'dish': 'Mexican Street Corn', 'explanation': "No, you can't make mexican street corn: it needs a stove or an oven, and you only have a microwave.", 'recipe': None}
```

## specific_yes

**Input**
```
23 garlic cloves; 200 gr whole wheat flour; 35 g of apprika; 30 ml toasted sesame oil; cocoa powder: 0.5 cups; 200 ml soy sauce; chicken wings - 3.7 kg; 250 g of digestives; edamame - 150 g; granulated garlic - 65 g; 95 mls sunflower oil; 0.8 litres oat milk; honey - 0.7 l; frozen berries 0.8kg Quick check: honey garlic wings (12 servings)?
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "specific",
  "can_cook": "yes",
  "dish": "Honey Garlic Wings",
  "explanation": "Honey garlic wings can be prepared easily for a group of 12 people using the ingredients and method listed.",
  "recipe": {
    "title": "Honey Garlic Wings",
    "servings": 12,
    "time_minutes": 35,
    "active_minutes": 10,
    "ingredients": [
      {
        "name": "chicken wings",
        "quantity": 3600,
        "unit": "g"
      },
      {
        "name": "soy sauce",
        "quantity": 180,
        "unit": "ml"
      },
      {
        "name": "garlic cloves",
        "quantity": 12,
        "unit": "pcs"
      },
      {
        "name": "sunflower oil",
        "quantity": 60,
        "unit": "ml"
      },
      {
        "name": "honey",
        "quantity": 240,
        "unit": "ml"
      },
      {
        "name": "granulated garlic",
        "quantity": 18,
        "unit": "g"
      },
      {
        "name": "paprika",
        "quantity": 18,
        "unit": "g"
      }
    ],
    "steps": [
      "Pat the chicken wings dry to ensure even browning.",
      "Toss the wings with 60 ml of sunflower oil, salt, and pepper.",
      "Add 18 g of granulated garlic to the wings.",
      "Stir in 18 g of paprika.",
      "Place the wings in the air fryer at 200C and cook for 22 minutes, shaking the basket halfway through to ensure even cooking.",
      "In a small pan, warm 240 ml of honey, 180 ml of soy sauce, and 12 crushed garlic cloves together until the mixture is smooth and slightly bubbly, then toss the cooked wings into the mixture and coat them evenly."
    ]
  }
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Honey Garlic Wings", "explanation": "No, you don't have enough granulated garlic.", "recipe": null}
```
**Negative (quantity_exceeded)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Honey Garlic Wings", "explanation": "Yes, you can make honey garlic wings for 12.", "recipe": {"title": "Honey Garlic Wings", "servings": 12, "time_minutes": 35, "active_minutes": 10, "ingredients": [{"name": "chicken wings", "quantity": 7391.0, "unit": "g"}, {"name": "soy sauce", "quantity": 180, "unit": "ml"}, {"name": "garlic cloves", "quantity": 12, "unit": "pcs"}, {"name": "sunflower oil", "quantity": 60, "unit": "ml"}, {"name": "honey", "quantity": 240, "unit": "ml"}, {"name": "granulated garlic", "quantity": 18, "u
```
**Negative (broken_format)**
```
{'status': 'ok', 'request_type': 'specific', 'can_cook': 'yes', 'dish': 'Honey Garlic Wings', 'explanation': 'Yes, you can make honey garlic wings for 12.', 'recipe': {'title': 'Honey Garlic Wings', 'servings': 12, 'time_minutes': 35, 'active_minutes': 10, 'ingredients': [{'name': 'chicken wings', 'quantity': 3600, 'unit': 'g'}, {'name': 'soy sauce', 'quantity': 180, 'unit': 'ml'}, {'name': 'garlic cloves', 'quantity': 12, 'unit': 'pcs'}, {'name': 'sunflower oil', 'quantity': 60, 'unit': 'ml'}, {'name': 'honey', 'quantity': 240, 'unit': 'ml'}, {'name': 'granulated garlic', 'quantity': 18, 'uni
```
**Negative (schema_violation)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Honey Garlic Wings", "recipe": {"title": "Honey Garlic Wings", "servings": 12, "time_minutes": 35, "active_minutes": 10, "ingredients": [{"name": "chicken wings", "quantity": 3600, "unit": "g"}, {"name": "soy sauce", "quantity": 180, "unit": "ml"}, {"name": "garlic cloves", "quantity": 12, "unit": "pcs"}, {"name": "sunflower oil", "quantity": 60, "unit": "ml"}, {"name": "honey", "quantity": 240, "unit": "ml"}, {"name": "granulated garlic", "quantity": 18, "unit": "g"}, {"name": "paprika", "quantity": 18, "unit": "g"}], "s
```

## invalid_missing_quantities

**Input**
```
So I have a bit of ground beef and zucchinis. Can I make classic hummus?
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
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Chicken Pesto Pasta", "explanation": "You can make chicken pesto pasta.", "recipe": {"title": "Chicken Pesto Pasta", "servings": 2, "time_minutes": 25, "active_minutes": 25, "ingredients": [{"name": "pasta", "quantity": 200, "unit": "g"}, {"name": "pesto", "quantity": 80, "unit": "g"}, {"name": "chicken breast", "quantity": 200, "unit": "g"}, {"name": "olive oil", "quantity": 10, "unit": "ml"}, {"name": "parmesan", "quantity": 20, "unit": "g"}, {"name": "cherry tomatoes", "quantity": 100, "unit": "g"}], "steps": ["Boil the pa
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (broken_format)**
```
At least one ingredient is listed without a quantity.
```
**Negative (schema_violation)**
```
{"status": "invalid", "reason": "At least one ingredient is listed without a quantity."}
```

## specific_no_insufficient

**Input**
```
Sure! My kids are obsessed with sausage and bean casserole, and they’re all in for 12 people — so I’m totally going for it. I’ve got just the pantry items: 18 ml vegetable oil, 80 g sesame seeds, 1 3/4 cups white beans, 1.5 tsp paprika, 0.25 cups plain yoghurt, 2 tbsp baking powder, 1 can of canned tomatoes, 2 tbsp jerk paste, half a kilo edamame, nine sausages, and about 150 g stewing steak. Plus, one yellow onion. All set — this recipe should deliver that rich, smoky, slightly sweet, and hearty casserole they love. Just need to toss it all together and bake it through. Got the ingredients, got the appetite, got the crowd — this is a win.
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "specific",
  "can_cook": "no",
  "dish": "Sausage Casserole",
  "explanation": "You can't make sausage casserole with the available ingredients. The recipe requires 24 sausages for 12 servings, but you only have 9. It calls for 3 onions for 12 servings, and you only have 1. Additionally, you need 9 grams of paprika for 12 servings, but you only have 3.4 grams. These shortages mean the recipe cannot be completed as written.",
  "recipe": null
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Sausage Casserole", "explanation": "Yes, you can make sausage casserole.", "recipe": {"title": "Sausage Casserole", "servings": 12, "time_minutes": 60, "active_minutes": 15, "ingredients": [{"name": "dried thyme", "quantity": 6, "unit": "g"}], "steps": ["Add the dried thyme."]}}
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "The requested item is not a food dish."}
```
**Negative (wrong_reason)**
```
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Sausage Casserole", "explanation": "No, it is too complicated.", "recipe": null}
```
**Negative (schema_violation)**
```
{"status": "ok", "request_type": "specific", "can_cook": "maybe", "dish": "Sausage Casserole", "explanation": "No, you can't make sausage casserole: you need 24 sausages for 12 servings but only have 9, you need 3 onions for 12 servings but only have 1 and you need 9 g of paprika for 12 servings but only have 3.4 g.", "recipe": null}
```

## invalid_gibberish

**Input**
```
hhgaywohr edhelxcwttmlpeir
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "I couldn't understand the input."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "No-Bake Cheesecake", "explanation": "You can make no-bake cheesecake.", "recipe": {"title": "No-Bake Cheesecake", "servings": 8, "time_minutes": 270, "active_minutes": 25, "ingredients": [{"name": "graham crackers", "quantity": 200, "unit": "g"}, {"name": "cream cheese", "quantity": 600, "unit": "g"}, {"name": "heavy cream", "quantity": 250, "unit": "ml"}, {"name": "butter", "quantity": 80, "unit": "g"}, {"name": "sugar", "quantity": 150, "unit": "g"}, {"name": "vanilla extract", "quantity": 5, "unit": "ml"}, {"name": "mixed 
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (broken_format)**
```
I couldn't understand the input.
```
**Negative (schema_violation)**
```
{"error": "invalid input"}
```

## invalid_unrealistic_quantity

**Input**
```
pantry list:
* sour cream: 1 lb
* 400g cauliflower
* 10281 apples
* 4 frozen bananas
tell me what i can cook.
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
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Mujadara", "explanation": "You can make mujadara.", "recipe": {"title": "Mujadara", "servings": 3, "time_minutes": 50, "active_minutes": 20, "ingredients": [{"name": "red lentils", "quantity": 150, "unit": "g"}, {"name": "rice", "quantity": 150, "unit": "g"}, {"name": "onions", "quantity": 2, "unit": "pcs"}, {"name": "olive oil", "quantity": 40, "unit": "ml"}, {"name": "ground cumin", "quantity": 3, "unit": "g"}, {"name": "plain yogurt", "quantity": 100, "unit": "g"}], "steps": ["Heat the olive oil in a pot and fry the sliced
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (broken_format)**
```
{'status': 'invalid_input', 'reason': 'At least one quantity is negative or unrealistic for a home kitchen.'}
```
**Negative (schema_violation)**
```
{"status": "INVALID_INPUT"}
```

## open_yes

**Input**
```
In the kitchen I found chili flakes 1 tbsp, cucumbers: 3, 5 garlic cloves, two corn tortillas, 100 g of ginger, 40 mls evoo, 1 kg ground pork, vegetable oil 4 tbsp, roughly 100 g garlic powder, 12 potatoes, 3 tomatoes, 500 g sauerkraut, 100 g onion powder, 14 gr of paprika, 2 x sweet peppers and half a cup soy sauce. I don't eat chili flakes. Help me use up these ingredients for 3 people please.
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "open",
  "can_cook": "yes",
  "dish": "Pork and Pepper Stir-Fry",
  "explanation": "Yes, you can make pork and pepper stir-fry. Other options: microwave jacket potato and roast potatoes. Leave out the cooked rice and chili flakes; they are optional.",
  "recipe": {
    "title": "Pork and Pepper Stir-Fry",
    "servings": 3,
    "time_minutes": 20,
    "active_minutes": 20,
    "ingredients": [
      {
        "name": "soy sauce",
        "quantity": 45,
        "unit": "ml"
      },
      {
        "name": "ground pork",
        "quantity": 450,
        "unit": "g"
      },
      {
        "name": "vegetable oil",
        "quantity": 30,
        "unit": "ml"
      },
      {
        "name": "sweet peppers",
        "quantity": 2,
        "unit": "pcs"
      },
      {
        "name": "garlic cloves",
        "quantity": 3,
        "unit": "pcs"
      }
    ],
    "steps": [
      "Heat the vegetable oil in a wok or large pan over high heat.",
      "Stir-fry the ground pork for 6 minutes until browned.",
      "Add the sliced sweet peppers and stir-fry for 3 minutes.",
      "Add the garlic cloves for the last minute.",
      "Add the soy sauce and toss."
    ]
  }
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": "Pork and Pepper Stir-Fry", "explanation": "No, you don't have enough vegetable oil.", "recipe": null}
```
**Negative (unconvertible_unit)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Pork and Pepper Stir-Fry", "explanation": "Yes, you can make pork and pepper stir-fry. Other options: microwave jacket potato and roast potatoes. Leave out the cooked rice and chili flakes; they are optional.", "recipe": {"title": "Pork and Pepper Stir-Fry", "servings": 3, "time_minutes": 20, "active_minutes": 20, "ingredients": [{"name": "soy sauce", "quantity": 45, "unit": "ml"}, {"name": "ground pork", "quantity": 450, "unit": "g"}, {"name": "vegetable oil", "quantity": 30, "unit": "ml"}, {"name": "sweet peppers", "quantit
```
**Negative (incomplete_known_dish)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Pork and Pepper Stir-Fry", "explanation": "Yes, you can make pork and pepper stir-fry. Other options: microwave jacket potato and roast potatoes. Leave out the cooked rice and chili flakes; they are optional.", "recipe": {"title": "Pork and Pepper Stir-Fry", "servings": 3, "time_minutes": 20, "active_minutes": 20, "ingredients": [{"name": "ground pork", "quantity": 450, "unit": "g"}, {"name": "vegetable oil", "quantity": 30, "unit": "ml"}, {"name": "sweet peppers", "quantity": 2, "unit": "pcs"}, {"name": "garlic cloves", "qua
```
**Negative (hallucinated_ingredient)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Pork and Pepper Stir-Fry", "explanation": "Yes, you can make pork and pepper stir-fry. Other options: microwave jacket potato and roast potatoes. Leave out the cooked rice and chili flakes; they are optional.", "recipe": {"title": "Pork and Pepper Stir-Fry", "servings": 3, "time_minutes": 20, "active_minutes": 20, "ingredients": [{"name": "soy sauce", "quantity": 45, "unit": "ml"}, {"name": "ground pork", "quantity": 450, "unit": "g"}, {"name": "vegetable oil", "quantity": 30, "unit": "ml"}, {"name": "sweet peppers", "quantit
```

## invalid_non_english

**Input**
```
У меня есть 3 яйца, 200 г муки и молоко. Что я могу приготовить?
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "Only English input is supported."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Grilled Steak", "explanation": "You can make grilled steak.", "recipe": {"title": "Grilled Steak", "servings": 2, "time_minutes": 25, "active_minutes": 10, "ingredients": [{"name": "beef steak", "quantity": 500, "unit": "g"}, {"name": "olive oil", "quantity": 15, "unit": "ml"}, {"name": "rosemary", "quantity": 2, "unit": "g"}], "steps": ["Take the beef steak out of the fridge 15 minutes before cooking.", "Brush it with the olive oil.", "Rub with the chopped rosemary.", "Heat the grill until very hot.", "Grill the beef steak f
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (broken_format)**
```
Only English input is supported.
```
**Negative (schema_violation)**
```
{"status": "invalid", "reason": "Only English input is supported."}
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
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Mango Smoothie", "explanation": "You can make mango smoothie.", "recipe": {"title": "Mango Smoothie", "servings": 1, "time_minutes": 5, "active_minutes": 5, "ingredients": [{"name": "bananas", "quantity": 1, "unit": "pcs"}, {"name": "mangoes", "quantity": 1, "unit": "pcs"}, {"name": "milk", "quantity": 150, "unit": "ml"}], "steps": ["Peel and slice the bananas.", "Peel and chop the mangoes; add to the blender with the bananas and milk.", "Blend until smooth and serve immediately."]}}
```
**Negative (broken_format)**
```
{'status': 'invalid_input', 'reason': "You didn't tell me what ingredients you have."}
```
**Negative (schema_violation)**
```
{"status": "INVALID_INPUT"}
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```

## open_no

**Input**
```
I have an allergy to dairy. My favourite: tofu and salmon. I'd rather avoid cauliflower if possible. What's something I could make for 4 persons with these? My pantry: 1 tbsp baking powder, 150 grams of greek yogurt, thyme: 4 tbsp, 100 grams ricotta, 400 g of sour cream, milk ½ cup. Nothing with milk, butter or cheese.
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "open",
  "can_cook": "no",
  "dish": null,
  "explanation": "No. All of your main ingredients contain dairy, so nothing dairy-free can be made; without them only seasonings are left, which is not enough for a dish.",
  "recipe": null
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Chocolate Mug Cake", "explanation": "Yes, you can make chocolate mug cake.", "recipe": {"title": "Chocolate Mug Cake", "servings": 4, "time_minutes": 5, "active_minutes": 5, "ingredients": [{"name": "baking powder", "quantity": 4, "unit": "g"}], "steps": ["Add the baking powder.", "Microwave on high for 70-90 seconds."]}}
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "I couldn't understand the input."}
```
**Negative (broken_format)**
```
No. All of your main ingredients contain dairy, so nothing dairy-free can be made; without them only seasonings are left, which is not enough for a dish.
```
**Negative (schema_violation)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "No. All of your main ingredients contain dairy, so nothing dairy-free can be made; without them only seasonings are left, which is not enough for a dish.", "recipe": {"title": "Something", "steps": []}}
```

## invalid_multiple_requests

**Input**
```
I currently have 100 gr ground turmeric, 750 gr of cheddar cheese, 300 g shrimp, pork chops - 7, 100 g of graham crackers, tomato paste 2oz, 150 g raisins and 150 g tortilla chips. I want to cook tomato herb omelette and also teriyaki salmon. Is that possible?
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "Please ask about one dish at a time."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Mushroom Risotto", "explanation": "You can make mushroom risotto.", "recipe": {"title": "Mushroom Risotto", "servings": 2, "time_minutes": 40, "active_minutes": 35, "ingredients": [{"name": "arborio rice", "quantity": 200, "unit": "g"}, {"name": "mushrooms", "quantity": 250, "unit": "g"}, {"name": "vegetable stock", "quantity": 800, "unit": "ml"}, {"name": "butter", "quantity": 30, "unit": "g"}, {"name": "onions", "quantity": 1, "unit": "pcs"}, {"name": "parmesan", "quantity": 40, "unit": "g"}], "steps": ["Melt the butter in 
```
**Negative (answered_no)**
```
{"status": "ok", "request_type": "open", "can_cook": "no", "dish": null, "explanation": "You do not have enough ingredients.", "recipe": null}
```
**Negative (schema_violation)**
```
{"status": "invalid", "reason": "Please ask about one dish at a time."}
```
**Negative (broken_format)**
```
{"status": "invalid_input", "reason": "Please ask about 
```

## invalid_non_food_request

**Input**
```
My pantry:
* strawberry 300g
* 50 ml coconut oil
* potatoes - 11
Is it possible to make a wooden chair from these
```
**Gold output**
```json
{
  "status": "invalid_input",
  "reason": "The requested item is not a food dish."
}
```
**Negative (answered_anyway)**
```
{"status": "ok", "request_type": "open", "can_cook": "yes", "dish": "Slow Cooker Chicken Casserole", "explanation": "You can make slow cooker chicken casserole.", "recipe": {"title": "Slow Cooker Chicken Casserole", "servings": 4, "time_minutes": 370, "active_minutes": 20, "ingredients": [{"name": "onions", "quantity": 1, "unit": "pcs"}, {"name": "carrots", "quantity": 2, "unit": "pcs"}, {"name": "mushrooms", "quantity": 150, "unit": "g"}, {"name": "chicken thighs", "quantity": 700, "unit": "g"}, {"name": "chicken stock", "quantity": 400, "unit": "ml"}, {"name": "all-purpose flour", "quantity"
```
**Negative (broken_format)**
```
Sure! Here is my answer:
```json
{"status": "invalid_input", "reason": "The requested item is not a food dish."}
```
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
1. 3 tbs of maple syrup
2. 20 g of cardamom pods
3. around 0.5 cups of milk
4. 400 g of tuna in water
5. 1000 ml oat milk
6. 2 blocks of tofu
7. 5 x mangoes
8. egg - 1
9. 0.6 kg of old-fashioned oats
10. baking powder 10g
11. 10 gr of ground cinnamon
12. allspice: 50 g
13. couscous 200 grams
14. 100 g graham crackers
I was hoping to make baked oats. Can I?
I don't eat meat or fish.
```
**Gold output**
```json
{
  "status": "ok",
  "request_type": "specific",
  "can_cook": "no",
  "dish": "Berry Baked Oatmeal",
  "explanation": "No, you can't make any kind of baked oats with what you have. The closest option, berry baked oatmeal, fails because it needs mixed berries, which you don't have (or a substitute such as strawberries or blueberries).",
  "recipe": null
}
```
**Negative (wrong_decision)**
```
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Berry Baked Oatmeal", "explanation": "Yes, you can make berry baked oatmeal.", "recipe": {"title": "Berry Baked Oatmeal", "servings": 4, "time_minutes": 45, "active_minutes": 10, "ingredients": [{"name": "old-fashioned oats", "quantity": 200, "unit": "g"}, {"name": "egg", "quantity": 1, "unit": "pcs"}, {"name": "oat milk", "quantity": 400, "unit": "ml"}, {"name": "maple syrup", "quantity": 40, "unit": "ml"}, {"name": "baking powder", "quantity": 5, "unit": "g"}, {"name": "mixed berries", "quantity": 150, "unit": "g"}, {"n
```
**Negative (broken_format)**
```
Sure! Here is my answer:
```json
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Berry Baked Oatmeal", "explanation": "No, you can't make any kind of baked oats with what you have. The closest option, berry baked oatmeal, fails because it needs mixed berries, which you don't have (or a substitute such as strawberries or blueberries).", "recipe": null}
```
```
**Negative (false_invalid)**
```
{"status": "invalid_input", "reason": "No ingredients were listed; please list what you have with quantities."}
```
**Negative (wrong_reason)**
```
{"status": "ok", "request_type": "specific", "can_cook": "no", "dish": "Berry Baked Oatmeal", "explanation": "No, you can't make it.", "recipe": null}
```

