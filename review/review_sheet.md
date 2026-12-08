# Manual review sheet

For each example: is the label right? is the explanation right? is the recipe sensible and does it use only what the user has?

## ex_02002 - invalid_gibberish 

```
374,2,.616509106;2022 097
```
**Gold:** invalid 

The input is empty or not understandable.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04207 - invalid_gibberish 

```
vyilexwjwayx
```
**Gold:** invalid 

I couldn't understand the input.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02475 - invalid_gibberish 

```
slk okaisnqnltqazajmjkpxmgajcimw
```
**Gold:** invalid 

The input is empty or not understandable.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05139 - invalid_missing_quantities 

```
1. a few butter
2. quinoa
3. limes
4. gouda
Any recipe ideas?
```
**Gold:** invalid 

Some ingredients have no quantity; please give an amount for each one.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02205 - invalid_missing_quantities 

```
1. a lot of red cabbage
2. 0.5 cups of vanilla extract
3. 50 g paprika
4. 400 g of kale
I'm hungry, what can I make?
```
**Gold:** invalid 

Some ingredients have no quantity; please give an amount for each one.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01008 - invalid_missing_quantities 

```
Quick check: pan-seared steak? Stuff at home: a bit of cauliflower florets, breadcrumbs 150g.
```
**Gold:** invalid 

Some ingredients have no quantity; please give an amount for each one.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00471 - invalid_no_ingredients 

```
Give me a recipe for peanut butter cookies.
```
**Gold:** invalid 

No ingredients were listed; please list what you have with quantities.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01004 - invalid_no_ingredients 

```
What can I bake this weekend?
```
**Gold:** invalid 

You didn't tell me what ingredients you have.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06341 - invalid_no_ingredients 

```
Do you think I could make scrambled eggs on toast?
```
**Gold:** invalid 

You didn't tell me what ingredients you have.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06946 - invalid_non_english 

```
Ich habe 5 Bananen und 100 g Haferflocken. Kann ich Pfannkuchen machen?
```
**Gold:** invalid 

Only English input is supported.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05940 - invalid_non_english 

```
Έχω 4 αυγά και 200 γραμμάρια αλεύρι. Τι μπορώ να μαγειρέψω;
```
**Gold:** invalid 

Only English input is supported.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05872 - invalid_non_english 

```
मेरे पास 3 अंडे और 200 ग्राम आटा है। मैं क्या बना सकता हूँ?
```
**Gold:** invalid 

Please write your request in English.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04343 - invalid_non_food_items 

```
What I have:
- 4 pencils
- coconut milk: 0.5 cups
- 2.75 cups of blueberries
- raw shrimp - 750 g
- 1 candles
I'm hungry, what can I make?
```
**Gold:** invalid 

Some of the listed items are not food.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05339 - invalid_non_food_items 

```
Pantry list:
- 2 toothpastes
- balsamic vinegar - 0.75 cups
- 2 sunscreens
I'd like to make egg salad sandwich. Do I have everything?
```
**Gold:** invalid 

The list contains items that are not food.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00743 - invalid_non_food_items 

```
2 coins; feta cheese (2.5 cups); 4 hand creams Would I be able to cook peanut butter cookies?
```
**Gold:** invalid 

Some of the listed items are not food.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04346 - invalid_non_food_request 

```
Can I cook a website?
Ingredients:
* whole milk: 1 cup
* 100 g beef steaks
* 1 frozen banana
* raisins 400g
* 200 ml white vinegar
* lime: 1
```
**Gold:** invalid 

The requested item is not a food dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05408 - invalid_non_food_request 

```
1. semi-skimmed milk, 1.5 l
2. sugar, 0.5 cups
3. dried garbanzo beans (200 g)
4. pasta (750 g)
5. gouda cheese, 1 kg
6. mangos 5
Is it possible to make a robot from these?
```
**Gold:** invalid 

The requested item is not a food dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04739 - invalid_non_food_request 

```
Inventory:
* cilantro (80 g)
* gouda (200 g)
Could I craft a robot?
```
**Gold:** invalid 

The requested item is not a food dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02411 - invalid_off_topic 

```
Who invented the sandwich? Thank you.
```
**Gold:** invalid 

This question is not about what you can cook from your ingredients.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05405 - invalid_off_topic 

```
Quick question: What is the speed of light? Cheers.
```
**Gold:** invalid 

This question is not about what you can cook from your ingredients.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06144 - invalid_off_topic 

```
Quick question: Write a haiku about autumn.
```
**Gold:** invalid 

The request is not about cooking with your ingredients.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04744 - invalid_unrealistic_quantity [negative]

```
Let me know if quinoa salad is possible.
Inventory:
- green beans (-500 g)
- baking soda, 1 tbsp
- fresh parsley, 80 g
```
**Gold:** invalid 

One of the quantities is not realistic for a home kitchen.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04409 - invalid_unrealistic_quantity 

```
What can I make?
Pantry list:
* 100 g raspberry jam
* 50 g of gouda cheese
* almonds 0.5kg
* sesame paste 969370g
```
**Gold:** invalid 

At least one quantity is negative or unrealistic for a home kitchen.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05069 - invalid_unrealistic_quantity 

```
Am I able to make classic pancakes? Fridge: soy sauce: 3 cups, canned tuna: 1058570 g, 400 g couscous, 300 g frozen peas.
```
**Gold:** invalid 

One of the quantities is not realistic for a home kitchen.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00843 - open_no [open_no_diet]

```
I follow a vegan diet. 20g active dry yeast; chicken thigh 150g; sesame oil - 250 ml; 500g cheddar cheese; cottage cheese - 250 g Is there anything I can make for 4 people?
```
**Gold:** no 

No. All of your main ingredients contain animal products, so nothing vegan can be made; without them only seasonings are left, which is not enough for a dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05921 - open_no [open_no_allergy,paraphrase]

```
i'm allergic to gluten. not big on mushrooms. bread slices x9; 8 pitas; 100 g yellow mustard; couscous: 250 g; brown sugar: 1 tbsp give me one recipe i can make.
```
**Gold:** no 

No. Everything substantial you have contains gluten, which you are allergic to; without those items only seasonings are left, which is not enough for a dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04054 - open_no [open_no_diet]

```
About me: dairy-free.
Any recipe ideas (4 servings)?
In my kitchen:
- 80 g ketchup
- vanilla extract 2 tbsp
- pesto 200g
- milk - 2 cups
- ground turmeric - 80 g
- 1.5 cups gouda
- 3.25 cups feta cheese
```
**Gold:** no 

No. All of your main ingredients contain dairy, so nothing dairy-free can be made; without them only seasonings are left, which is not enough for a dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02526 - open_no [open_no_diet,paraphrase]

```
Stuff at home:
* mozzarella 2.25 cups
* dried oregano: 20 g
* 250g white fish fillets
* 1000 g of ham
* slices of bacon - 2
* balsamic vinegar: 15 ml
* mustard 5g
* 200 g beef steak
Any recipe ideas for one?
It has to be vegan.
```
**Gold:** no 

No. All of your main ingredients contain animal products, so nothing vegan can be made; without them only seasonings are left, which is not enough for a dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06480 - open_no [open_no_diet,profile]

```
Not big on chili peppers.
Needs to be GF.
1. 50 g of ap flour
2. pitas x3
3. 150 g ginger
4. 150 g dry yeast
5. 750 ml vanilla extract
Any idea what I can prepare?
```
**Gold:** no 

No. All of your main ingredients contain gluten, so nothing gluten-free can be made; without them only seasonings are left, which is not enough for a dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06575 - open_no [open_no_no_cook]

```
Ideas for a meal for 4?
Ingredients:
* 100 ml balsamic vinegar
* beef steak: 150 g
* 2 cups hot sauce
* white fish fillets 100g
No cooking at all please, I have no kitchen.
```
**Gold:** no 

No. Your main ingredients all need cooking, and you can't cook; the rest are seasonings, which are not enough for a dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04373 - open_no [open_no_diet]

```
Surprise me with a dish for a group of 2.
Inventory:
- brown sugar (30 g)
- pasta (400 g)
- breadcrumbs (0.5 kg)
Nothing with wheat or gluten.
```
**Gold:** no 

No. All of your main ingredients contain gluten, so nothing gluten-free can be made; without them only seasonings are left, which is not enough for a dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04556 - open_no [open_no_allergy,paraphrase]

```
Allergic to gluten.
What dish can I put together?
1. 7oz sesame seeds
2. flour tortillas: 7
3. 50 g whole wheat flour
4. 12 bread slices
```
**Gold:** no 

No. Everything substantial you have contains gluten, which you are allergic to; without those items only seasonings are left, which is not enough for a dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00084 - open_yes [two_recipes]

```
Pantry list:
* vegetable oil - 1 tbsp
* ap flour - 290 g
* 35 g of breadcrumbs
* 15 g of parmesan
* 1 can of canned tomatoes
* mozzarella: 60 g
* medium eggs - 3
* beef mince: 230 g
* apples: 9
* 95 g of ham
* 25 g of salted butter
* soy milk - 0.5 cups
* cloves of garlic: 1
No nuts, please (peanuts included). Time limit: 55 min.
Can I make anything (1 serving)?
```
**Gold:** yes Scrambled Eggs

Yes - scrambled eggs is a good fit. Other options: plain omelette and meatballs in tomato sauce. Leave out the milk; it is optional.

Ingredients: 2 pcs medium eggs; 10 g salted butter

Steps:
1. Beat the medium eggs with salt and pepper.
2. Melt the salted butter in a pan over low heat.
3. Add the medium eggs and stir slowly until softly set.
4. Serve immediately.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00307 - open_yes [paraphrase]

```
It has to be on the table in 25 minutes. My oven is broken.
Here's my list:
- 80 g of baking powder
- 4 garlic cloves
- carrots: 7
- 50 g cod fillets
- 40 g of butter
- 320 g raw shrimp
What's something I could make for 2 people please with these?
```
**Gold:** yes Garlic Butter Shrimp

Yes, I suggest garlic butter shrimp. Skip the optional chili flakes, lemons and parsley.

Ingredients: 300 g raw shrimp; 4 pcs garlic cloves; 30 g butter

Steps:
1. Melt the butter in a pan over medium heat.
2. Add the sliced garlic cloves and cook for 1 minute.
3. Add the raw shrimp and cook for 2 minutes per side until pink.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00707 - open_yes [two_recipes]

```
6 bread slices; 400 g tuna in water; 1 tbsp of olive oil; 50g blueberries; 3 oz of mayonnaise; 4 tomatoes; lettuce: 4; 3 limes Any idea what I can prepare? I have no stove or oven, so nothing that needs cooking. I don't eat blueberries.
```
**Gold:** yes Tuna Mayo Sandwich

Yes, I suggest tuna mayo sandwich.

Ingredients: 120 g tuna in water; 2 pcs bread slices; 30 g mayonnaise; 1 pcs lettuce

Steps:
1. Drain the tuna in water.
2. Mix the tuna in water with the mayonnaise, salt and pepper.
3. Lay a few lettuce leaves on one slice.
4. Spread the tuna in water between the bread slices and cut in half.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05683 - open_yes [paraphrase]

```
Savory please. Don't use any tofu. Inventory: ginger (30 g), curry powder (60 g), potatoes 5, vegetable oil (40 ml), garlic cloves 14, cauliflower, 1.2 kg, firm tofu, 500 g, canned tomatoes, 570 g, 4 cans of canned chickpeas. Recommend something to cook for a group of 4.
```
**Gold:** yes Vegetable Curry

Yes, I suggest vegetable curry. Other options: chickpea curry and roasted chickpeas. Use the canned tomatoes you have in place of coconut milk. Leave out the onions, rice and frozen peas; they are optional.

Ingredients: 3 pcs potatoes; 13 g curry powder; 27 ml vegetable oil; 535 g canned tomatoes; 3 pcs garlic cloves; 13 g ginger; 400 g cauliflower

Steps:
1. Heat the vegetable oil in a pot.
2. Add the garlic cloves.
3. Add the grated ginger.
4. Stir in the curry powder for 1 minute.
5. Add the diced potatoes.
6. Add the cauliflower florets.
7. Pour in the canned tomatoes and simmer for 20 minutes until the potatoes are tender.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01854 - open_yes [two_recipes,counterfactual]

```
In my kitchen: 190 g walnuts, plain yoghurt 2260g, 0.5 kg strawberries, 340g crunchy peanut butter, honey 0.75 cups, jam: 200 g, bread slices: 13. Any idea what I can prepare for 4 servings? I'm craving something sweet. I have no stove or oven, so nothing that needs cooking. Profile: dislikes plain yogurt.
```
**Gold:** yes Peanut Butter and Jelly Sandwich

Yes - peanut butter and jelly sandwich is a good fit. Other options: yogurt with honey and walnuts and berry yogurt parfait.

Ingredients: 8 pcs bread slices; 120 g crunchy peanut butter; 100 g jam

Steps:
1. Spread the crunchy peanut butter on the bread slices.
2. Spread the jam on the other slice.
3. Close the sandwich and cut in half.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02314 - open_yes [two_recipes]

```
i currently have 200 g green beans, 70 g of butter, 100 ml soy sauce, cheddar cheese 220g, 5 garlic cloves, almond milk: 6 cups, 4 eggs, 1.5 cups of cocoa powder, soy milk: 0.75 cups, 150g raisins, vegetable oil: 80 ml, 340 g wheat flour, 300 g of pasta, 1150 g broccoli florets, 390 g of ham and 3 carrots. it's for 4 people. make it without eggs. leave out the soy milk.
```
**Gold:** yes Vegetable Stir-Fry

Yes, you can make vegetable stir-fry. Leave out the cooked rice, bell peppers and mushrooms; they are optional.

Ingredients: 60 ml soy sauce; 2 pcs carrots; 40 ml vegetable oil; 400 g broccoli florets; 4 pcs garlic cloves

Steps:
1. Heat the vegetable oil in a wok or large pan over high heat.
2. Stir-fry the broccoli florets and sliced carrots for 4 minutes.
3. Add the garlic cloves for the last minute.
4. Add the soy sauce and toss.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01411 - open_yes [two_recipes]

```
pure maple syrup 55ml; gouda - 100 g; bread slices: 6; 2.8 l milk; 95 g chia seeds; 4 x romaine lettuce; 400 g of canned tuna; 95 g mayonnaise It's for 3 people. I have at most 255 minutes to cook.
```
**Gold:** yes Tuna Mayo Sandwich

Yes, I suggest tuna mayo sandwich. Other options: chia pudding.

Ingredients: 360 g canned tuna; 6 pcs bread slices; 90 g mayonnaise; 3 pcs romaine lettuce

Steps:
1. Drain the canned tuna.
2. Mix the canned tuna with the mayonnaise, salt and pepper.
3. Lay a few romaine lettuce leaves on one slice.
4. Spread the canned tuna between the bread slices and cut in half.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03018 - open_yes [two_recipes]

```
What would you cook with this for 6 of us? I have potatoes: 13, 200 g couscous, 6 cups of corn kernels, cherry tomatoes 1.2kg, 3 tbsp of garam masala, 1 cup extra-virgin olive oil, 0.5 cups butter, ripe tomatoes x6, cucumbers: 6, limes: 15, 1.5 cups milk, 0.6 kg quinoa, 2 garlic cloves and 13 x sausages. Severe nut allergy in the family.
```
**Gold:** yes Sausages and Mash

Yes, you can make sausages and mash. Other options: quinoa salad and mashed potatoes. Leave out the onions; it is optional.

Ingredients: 12 pcs sausages; 12 pcs potatoes; 90 g butter; 240 ml milk

Steps:
1. Boil the peeled, chopped potatoes in salted water for 15 minutes until tender.
2. Meanwhile fry the sausages over medium heat for 15 minutes, turning, until cooked through.
3. Drain the potatoes and mash with the butter and milk.
4. Serve the sausages on the mash.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01882 - open_yes [two_recipes,profile,paraphrase]

```
What can I make for 4 people? We have 0.6 l of coconut milk, 1 avocado, 1500 g of strawberries, 930 g of chicken breasts, spring onions - 13, 6 x eggs, garam masala 20g, frozen bananas: 2, 7 potatoes, ginger - 35 g, soy sauce: 100 ml, 100 ml of cooking oil, 8 x onions, 2.3 kg of cooked rice, 470g rice, 10 x apples and 9 garlic cloves. No more than 25 minutes in total, please. Nothing sweet please, something savory. I eat dairy-free. I'd rather avoid feta cheese if possible.
```
**Gold:** yes Chicken Fried Rice

Yes, I suggest chicken fried rice. Other options: egg fried rice. Leave out the frozen peas; it is optional.

Ingredients: 900 g cooked rice; 40 ml soy sauce; 40 ml cooking oil; 400 g chicken breasts; 4 pcs spring onions; 2 pcs eggs

Steps:
1. Heat the cooking oil in a large pan or wok over high heat.
2. Stir-fry the diced chicken breasts for 6 minutes until cooked through.
3. Push to one side and scramble the eggs.
4. Add the cooked rice and stir-fry for 3 minutes, breaking up clumps.
5. Season with the soy sauce.
6. Scatter with sliced spring onions.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03911 - open_yes [two_recipes]

```
3 tbsp sugar; whole wheat flour 2oz; 40ml soy sauce; salmon fillets x2; 3 garlic cloves; 2 lemons; 1 g ground cinnamon; pasta - 1000 g; 1 tbsp of honey; unsalted butter 20g; 30 g of tomato ketchup; 30g rolled oats; 1 apple; 9 ml olive oil It's for 1 person. No nuts or peanuts.
```
**Gold:** yes Teriyaki Salmon

Yes, I suggest teriyaki salmon. Other options: pan-seared salmon and baked salmon. Skip the optional cooked rice.

Ingredients: 150 g salmon fillets; 15 ml soy sauce; 8 ml olive oil; 10 ml honey; 1 pcs lemons; 1 pcs garlic cloves

Steps:
1. Mix the soy sauce and honey.
2. Add the minced garlic cloves to the sauce.
3. Sear the salmon fillets in the olive oil for 4 minutes per side.
4. Pour in the sauce and let it bubble and glaze for 1 minute.
5. Serve with wedges of the lemons.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06787 - open_yes [two_recipes,paraphrase]

```
In my kitchen: 680 g steamed rice, chicken breast 0.8kg, 0.6 kg of plain yogurt, 5g baking powder, 1 x pear, 55 ml vegetable oil, 3.25 cups fresh blueberries, 3 sweet peppers, 1.75 cups of rolled oats, soy sauce - 60 ml, 0.25 cups honey. It's for 2 people. I'm allergic to honey. Something sweet would be nice.
```
**Gold:** yes Berry Yogurt Parfait

Yes - berry yogurt parfait is a good fit. Use the fresh blueberries you have in place of mixed berries. Leave out the honey; it is optional.

Ingredients: 400 g plain yogurt; 200 g fresh blueberries; 60 g rolled oats

Steps:
1. Spoon the plain yogurt into a bowl or glass.
2. Layer with the fresh blueberries.
3. Sprinkle with rolled oats.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03375 - open_yes [counterfactual]

```
Fridge:
* fresh tomatoes: 2
* spinach: 250 g
* 170g feta cheese
* 1 tbsp apple cider vinegar
* 2 x cucumbers
* 4 tbsp of extra-virgin olive oil
* fusilli 210g
* 2 tbsp dry yeast
What could I prepare for 2 of us from this?
Allergic to dairy.
```
**Gold:** yes Pasta Salad

Yes, you can make pasta salad. Use your fresh tomatoes instead of cherry tomatoes. Skip the optional feta cheese and bell peppers.

Ingredients: 135 g fusilli; 27 ml extra-virgin olive oil; 1 pcs fresh tomatoes; 10 ml apple cider vinegar; 1 pcs cucumbers

Steps:
1. Boil the fusilli in salted water until al dente, then rinse under cold water.
2. Halve the fresh tomatoes.
3. Dice the cucumbers.
4. Whisk the extra-virgin olive oil with the apple cider vinegar, salt and pepper.
5. Toss everything together.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05347 - open_yes [counterfactual]

```
avocados: 4; 3 tbsp rapeseed oil; spring onions - 2; carrots x5; soy sauce: 4 tbsp; 230 g green peas; 2 bell peppers; 6 x cucumbers; leftover cooked rice: 1010 g I need a proper meal for lunch. Nothing sweet please, something savory. It's for 2 people. Profile: dislikes cooked rice.
```
**Gold:** yes Vegetable Stir-Fry

Yes, I suggest vegetable stir-fry. Other options: vegetable fried rice. Use the bell peppers you have in place of broccoli. Skip the optional garlic, cooked rice and bell peppers.

Ingredients: 30 ml soy sauce; 1 pcs carrots; 20 ml rapeseed oil; 2 pcs bell peppers

Steps:
1. Heat the rapeseed oil in a wok or large pan over high heat.
2. Stir-fry the bell peppers and sliced carrots for 4 minutes.
3. Add the soy sauce and toss.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03392 - open_yes [profile]

```
Big fan of salmon and eggs. I'd rather avoid onions and cilantro if possible. At home I have 4.75 cups milk, potatoes: 11, 1 kg lean ground beef, 1 tbsp honey, 1 stick of butter, 30 ml of vegetable stock and 3 cans of tinned black beans. What dish can I put together for 6 people please? Nut allergy here. Stovetop only, no oven.
```
**Gold:** yes Mashed Potatoes

Yes - mashed potatoes is a good fit.

Ingredients: 10 pcs potatoes; 100 g butter; 300 ml milk

Steps:
1. Peel and chop the potatoes.
2. Boil in salted water until tender, about 15 minutes.
3. Drain and mash with the butter and warm milk; season.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06494 - open_yes [two_recipes]

```
It's for dinner tonight. Gluten-free please. macaroni: 300 g; limes: 2; 3 onions; 1 tbsp coconut oil; 3 potatoes; 8 flour tortillas; walnuts - 250 g; 410 g ground beef; cottage cheese 400g; maple syrup 750ml; tomatoes - 5; fresh cilantro 10g; 3 eggs; oranges: 9 What can I cook with this for 2 people please?
```
**Gold:** yes Potato Frittata

Yes - potato frittata is a good fit. Use the coconut oil you have in place of olive oil. Leave out the milk; it is optional.

Ingredients: 3 pcs eggs; 2 pcs potatoes; 8 ml coconut oil; 1 pcs onions

Steps:
1. Preheat the oven to 190C.
2. Beat the eggs with salt and pepper.
3. Slice the potatoes thinly and fry gently in the pan for 12 minutes until tender.
4. Add the sliced onions.
5. Grease an ovenproof pan with the coconut oil and pour in the eggs.
6. Bake for 15-20 minutes until set.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02649 - open_yes [paraphrase]

```
In my kitchen:
* 2 eggs
* 380 g of whole wheat flour
* 7oz jam
* 7 sweet potatoes
* 0.8 l maple syrup
* 2 cups soy milk
* cottage cheese 400g
* brown sugar 80g
* lemons: 2
* granulated sugar: 30 g
* 3 tbsp of olive oil
Without sweet potatoes, please. I want something sweet.
```
**Gold:** yes Sweet Crepes

Yes, you can make sweet crepes. Use the whole wheat flour you have in place of flour. Use the soy milk you have in place of milk. Use the olive oil you have in place of butter.

Ingredients: 2 pcs eggs; 100 g whole wheat flour; 250 ml soy milk; 17 ml olive oil; 20 g granulated sugar; 1 pcs lemons

Steps:
1. Whisk the whole wheat flour, eggs, soy milk and a pinch of salt into a thin batter.
2. Heat a little olive oil in a frying pan.
3. Pour in a thin layer of batter, swirl and cook 1 minute per side.
4. Sprinkle with the granulated sugar.
5. Squeeze over the lemons.
6. Fold and serve.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03154 - open_yes [two_recipes]

```
Recommend something to cook. Available: quinoa, 750 g, ground turmeric, 80 g, cucumbers 3, capsicum (1), cherry tomatoes, 250 g, butter, 65 g, frozen peas (300 g), pasta, 0.5 kg, whole wheat flour, 50 g, grated cheddar, 460 g, olive oil (2 tbsp), corn tortillas 12, dried oregano (1 g), tofu, 50 g, milk (320 ml) and feta cheese (290 g). I need it ready within 60 minutes, start to finish.
```
**Gold:** yes Greek Salad

Yes, you can make greek salad. Other options: stovetop mac and cheese and baked mac and cheese. Use the cherry tomatoes you have in place of tomatoes. Skip the optional onions.

Ingredients: 1 pcs cucumbers; 100 g feta cheese; 30 ml olive oil; 240 g cherry tomatoes; 1 pcs capsicum; 1 g dried oregano

Steps:
1. Chop the cherry tomatoes and cucumbers into chunks.
2. Slice the capsicum.
3. Place in a bowl and top with the feta cheese.
4. Sprinkle with dried oregano.
5. Dress with the olive oil, salt and pepper.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03682 - open_yes [two_recipes,counterfactual]

```
Please don't use the parsley.
Stuff at home:
- garlic cloves: 12
- chili flakes 1 tbsp
- 1.5 kg of canned chickpeas
- 2 tbsp of honey
- 1 lime
- salted butter: 30 g
- 6 apples
- cucumbers - 2
- ricotta 200g
- 840 g shrimp
- 5 g of parsley
What can I cook with this for 2 of us?
I don't really like garlic.
```
**Gold:** yes Baked Apples

Yes, you can make baked apples. Other options: garlic butter shrimp. Leave out the ground cinnamon and walnuts; they are optional.

Ingredients: 2 pcs apples; 20 ml honey; 10 g salted butter

Steps:
1. Preheat the oven to 180C.
2. Core the apples and place them in a dish.
3. Fill with the honey.
4. Top each with a little salted butter.
5. Bake for 35 minutes until soft.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05365 - open_yes [two_recipes]

```
I only have 50 minutes. Without ham, please. baking powder - 4 tbsp; 10 slices of ham; milk: 1.75 cups; 2.5 cups of blueberries; caster sugar - 480 g; 750g all-purpose flour; 11 eggs; 0.75 cups canola oil Is there anything I can make for one?
```
**Gold:** yes Blueberry Muffins

Yes, you can make blueberry muffins. Other options: scrambled eggs and blueberry pancakes. It is made as a whole batch, which gives 12 servings.

Ingredients: 2 pcs eggs; 10 g baking powder; 250 g all-purpose flour; 120 g caster sugar; 200 ml milk; 80 ml canola oil; 150 g blueberries

Steps:
1. Preheat the oven to 190C and line a muffin tin.
2. Mix the all-purpose flour, caster sugar and baking powder.
3. Whisk the eggs, milk and canola oil and stir into the dry ingredients until just combined.
4. Fold in the blueberries.
5. Divide between the cases and bake for 20-22 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02214 - open_yes [two_recipes]

```
1. cucumber: 1
2. onions - 2
3. 2 tomatoes
4. 0.7 kg canned tuna
5. garlic cloves: 5
6. cooked rice: 4.25 cups
7. 6 slices of bacon
8. olive oil 25ml
9. salmon fillets: 5
10. maple syrup 20ml
11. lemon: 1
12. 3 tbsp soy sauce
It's for 1 person.
```
**Gold:** yes Tuna Salad

Yes - tuna salad is a good fit. Other options: pan-seared salmon and baked salmon. Skip the optional lettuce.

Ingredients: 120 g canned tuna; 10 ml olive oil; 1 pcs tomatoes; 1 pcs lemon; 1 pcs cucumber; 1 pcs onions

Steps:
1. Drain the canned tuna.
2. Chop the tomatoes.
3. Chop the cucumber.
4. Finely slice the onions.
5. Combine everything with the canned tuna.
6. Dress with the olive oil, juice of the lemon, salt and pepper.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05490 - open_yes 

```
1. 0.5 cups of olive oil
2. 35 g of parmesan
3. 140g breadcrumbs
4. 2 eggs
5. ground meat - 1770 g
6. 2 red onions
7. 820g canned tomatoes
8. garlic cloves - 2
9. 10g jam
10. 50 g of beef steak
Nut allergy here. I only have 45 minutes.
```
**Gold:** yes Meatballs in Tomato Sauce

Yes, you can make meatballs in tomato sauce. Other options: scrambled eggs.

Ingredients: 500 g ground meat; 800 g canned tomatoes; 20 ml olive oil; 50 g breadcrumbs; 1 pcs eggs; 1 pcs red onions; 2 pcs garlic cloves; 30 g parmesan

Steps:
1. Mix the ground meat with salt and pepper.
2. Mix in the breadcrumbs.
3. Mix in the beaten eggs.
4. Mix in the grated parmesan.
5. Shape into walnut-sized balls.
6. Brown the meatballs in the olive oil and set aside.
7. Soften the chopped red onions in the same pan.
8. Add the garlic cloves.
9. Add the canned tomatoes, return the meatballs and simmer for 20 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03382 - open_yes 

```
2 oz peanut butter; 1 eggplant; 25 ml of maple syrup; rice vermicelli 790g; 0.5 cups coconut oil; 5 tbsp of soy sauce; spring onions: 4; limes - 2; 2 cans of canned chickpeas What could I prepare from this? I want something savory. Got 50 minutes tops.
```
**Gold:** yes Roasted Chickpeas

Yes, you can make roasted chickpeas. Use the coconut oil you have in place of olive oil. Leave out the paprika and ground cumin; they are optional.

Ingredients: 240 g canned chickpeas; 15 ml coconut oil

Steps:
1. Preheat the oven to 200C.
2. Drain the canned chickpeas and pat them very dry.
3. Toss with the coconut oil and salt.
4. Roast for 25-30 minutes, shaking the tray halfway, until crunchy.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03817 - open_yes 

```
My pantry:
- 640 g pasta
- flour tortillas: 2
- 15 eggs
- soya sauce: 500 ml
- quinoa: 300 g
- 0.5 kg of mushrooms
- 50 g of sesame seed
- 1.25 lb bacon
- cheddar cheese: 230 g
My oven is broken. It has to be on the table in 50 minutes.
Any recipe ideas for 6 of us?
```
**Gold:** yes Pasta Carbonara

Yes, I suggest pasta carbonara. Use the cheddar cheese you have in place of parmesan.

Ingredients: 600 g pasta; 360 g bacon; 6 pcs eggs; 180 g cheddar cheese

Steps:
1. Boil the pasta in salted water.
2. Fry the chopped bacon until crisp.
3. Whisk the eggs with the grated cheddar cheese and plenty of black pepper.
4. Off the heat, toss the drained pasta with the bacon and the egg mixture, adding a splash of the cooking water, until creamy.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00712 - open_yes 

```
Pantry list: cilantro 12g, chicken breast 250g, garlic cloves x2, onions: 2, 4g ground cumin, vegetable oil - 250 ml, 2 tbsp vegetable stock, 3.75 cups of dried garbanzo beans. No oven please. It's for 2 people. I'm allergic to chicken breast.
```
**Gold:** yes Falafel

Yes - falafel is a good fit. Use the cilantro you have in place of parsley. Plan ahead: it needs soak the dried chickpeas for 12 hours.

Ingredients: 125 g dried garbanzo beans; 1 pcs onions; 2 g ground cumin; 250 ml vegetable oil; 10 g cilantro; 2 pcs garlic cloves

Steps:
1. Soak the dried garbanzo beans in plenty of cold water for 12 hours, then drain well (do not cook them).
2. Blend the soaked dried garbanzo beans with the onions, cilantro, ground cumin and salt into a coarse paste.
3. Blend in the garlic cloves.
4. Shape into small balls.
5. Deep-fry in the vegetable oil at 175C for 3-4 minutes until deep golden.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01624 - open_yes 

```
I'm allergic to pasta. I don't have an oven.
What I have:
- 4 bread slices
- 1000 g pasta
- 95 g of cheddar cheese
- 30 g of butter
- fresh tomatoes - 2
- salmon: 1500 g
Give me one recipe I can make.
```
**Gold:** yes Tomato Grilled Cheese

Yes - tomato grilled cheese is a good fit. Other options: classic grilled cheese.

Ingredients: 2 pcs bread slices; 60 g cheddar cheese; 15 g butter; 1 pcs fresh tomatoes

Steps:
1. Spread the butter on the outside of the bread slices.
2. Put the cheddar cheese between the slices.
3. Add the sliced fresh tomatoes on top of the cheddar cheese.
4. Fry in a pan over medium heat for 3 minutes per side until golden and melted.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04127 - open_yes 

```
1. 290 g chicken breast
2. onions: 10
3. 25ml vegetable oil
4. 250 g of cheddar cheese
5. corn tortillas x6
I only have 25 minutes. Make it without eggs.
Can I make anything?
```
**Gold:** yes Chicken Quesadilla

Yes, you can make chicken quesadilla. Other options: chicken wrap and cheese quesadilla. Use the corn tortillas you have in place of flour tortillas. Skip the optional bell peppers.

Ingredients: 4 pcs corn tortillas; 60 g cheddar cheese; 100 g chicken breast; 10 ml vegetable oil

Steps:
1. Slice the chicken breast and fry in the vegetable oil until cooked through.
2. Lay half of the corn tortillas in a dry pan and cover with the cheddar cheese.
3. Scatter the chicken breast over the cheddar cheese.
4. Top with the remaining corn tortillas.
5. Cook over medium heat for 2-3 minutes per side until crisp and melted, then cut into wedges.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03532 - open_yes 

```
pantry list:
- cheddar cheese: 55 g
- coconut flakes: 100 g
- 1.25 cups dark chocolate
- 0.8 l of vinegar
- mayonnaise: 170 g
- 1 can of canned tuna
- bread slices: 4
- 35 ml vegetable oil
what can i make for one?
something small to snack on. it must be nut-free.
```
**Gold:** yes Tuna Mayo Sandwich

Yes - tuna mayo sandwich is a good fit. Other options: tuna melt. Skip the optional lettuce.

Ingredients: 120 g canned tuna; 2 pcs bread slices; 30 g mayonnaise

Steps:
1. Drain the canned tuna.
2. Mix the canned tuna with the mayonnaise, salt and pepper.
3. Spread the canned tuna between the bread slices and cut in half.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05224 - open_yes 

```
1. 1.1 kg pasta
2. canned chopped tomatoes 1790g
3. cilantro 15g
4. 5 tbsp extra-virgin olive oil
5. 1 tbsp chili flakes
6. 6 cups kidney beans
7. carrots x10
8. ground beef: 1.7 kg
9. 1 cup of vegetable broth
What can I cook with this for 6 people please?
Stovetop only, no oven. I only have 50 minutes.
```
**Gold:** yes Spaghetti Bolognese

Yes - spaghetti bolognese is a good fit. Other options: meatballs in tomato sauce. Skip the optional onions, garlic and tomato paste.

Ingredients: 600 g pasta; 600 g canned chopped tomatoes; 600 g ground beef; 30 ml extra-virgin olive oil; 2 pcs carrots

Steps:
1. Heat the extra-virgin olive oil in a large pan.
2. Add the grated carrots.
3. Add the ground beef and brown it, breaking it up.
4. Add the canned chopped tomatoes and simmer for 30 minutes.
5. Boil the pasta and serve with the sauce.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03884 - open_yes 

```
Pantry list: tomatoes: 6, 9 limes, 9 flour tortillas, 7 yellow onions, salmon 1000g, avocados: 8, chili peppers: 11. It's for 3 people. Something savory, not a dessert. I have no stove or oven, so nothing that needs cooking.
```
**Gold:** yes Guacamole

Yes, I suggest guacamole. Skip the optional cilantro.

Ingredients: 3 pcs avocados; 2 pcs limes; 2 pcs yellow onions; 2 pcs tomatoes; 2 pcs chili peppers

Steps:
1. Mash the avocados in a bowl.
2. Finely chop the yellow onions and add.
3. Dice the tomatoes and add.
4. Finely chop the chili peppers and add.
5. Season with the juice of the limes and salt.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04921 - open_yes 

```
I want something sweet. Looking for a breakfast idea.
1. bananas x2
2. rice - 500 g
3. 110 g rolled oats
4. smooth peanut butter: 30 g
5. cow milk 120ml
6. 2 tbsp honey
7. 0.5kg red lentils
Is there anything I can make for one?
```
**Gold:** yes Peanut Butter Overnight Oats

Yes, you can make peanut butter overnight oats. Other options: classic overnight oats. Skip the optional plain yogurt. Plan ahead: it needs overnight in the fridge (at least 8 hours).

Ingredients: 50 g rolled oats; 20 g smooth peanut butter; 120 ml cow milk; 15 ml honey; 1 pcs bananas

Steps:
1. Mix the rolled oats, cow milk and honey in a jar.
2. Swirl in the smooth peanut butter.
3. Cover and refrigerate overnight.
4. Stir and serve cold.
5. Top with sliced bananas.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03907 - open_yes 

```
Here's my list:
* 100 g ground turmeric
* 1 kg day-old rice
* 2 tbsp extra-virgin olive oil
* 5 potatoes
* 2 kg of boneless chicken thighs
* salmon - 250 g
* garlic cloves: 3
Can I make anything for 2 people?
Something savory, not a dessert. It must take under 65 minutes.
```
**Gold:** yes Roast Chicken and Potatoes

Yes, I suggest roast chicken and potatoes. Other options: roast potatoes. Leave out the paprika; it is optional.

Ingredients: 4 pcs potatoes; 500 g boneless chicken thighs; 30 ml extra-virgin olive oil; 3 pcs garlic cloves

Steps:
1. Preheat the oven to 200C.
2. Cut the potatoes into wedges and spread on a tray.
3. Rub the boneless chicken thighs with the extra-virgin olive oil, salt and pepper.
4. Add the whole garlic cloves to the tray.
5. Roast for 40-45 minutes until the boneless chicken thighs are cooked through.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06016 - open_yes 

```
Available ingredients:
- potatoes 2
- rapeseed oil (13 ml)
- peanut butter, 200 g
- ground nutmeg, 1.25 cups
- 1 ball of mozzarella
- ketchup (150 g)
- cottage cheese, 200 g
- eggs (4)
- skim milk (2 tbsp)
What should I cook to feed 2?
Main course, please. Total time under 45 minutes.
```
**Gold:** yes Potato Frittata

Yes - potato frittata is a good fit. Use your rapeseed oil instead of olive oil. Leave out the onions; it is optional.

Ingredients: 3 pcs eggs; 2 pcs potatoes; 8 ml rapeseed oil; 25 ml skim milk

Steps:
1. Preheat the oven to 190C.
2. Beat the eggs with salt and pepper.
3. Whisk in the skim milk.
4. Slice the potatoes thinly and fry gently in the pan for 12 minutes until tender.
5. Grease an ovenproof pan with the rapeseed oil and pour in the eggs.
6. Bake for 15-20 minutes until set.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05775 - open_yes 

```
Pantry list:
- 6 oz tahini
- zucchinis: 5
- rolled oats: 170 g
- 0.5 cups of runny honey
- dark chocolate 60g
Max 45 minutes.
What can I cook with this for 6 persons?
```
**Gold:** yes Peanut Butter Energy Balls

Yes, you can make peanut butter energy balls. Use the tahini you have in place of peanut butter.

Ingredients: 150 g rolled oats; 120 g tahini; 60 ml runny honey; 60 g dark chocolate

Steps:
1. Mix the rolled oats, tahini and runny honey.
2. Fold in the chopped dark chocolate.
3. Roll into small balls and chill for 10 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04307 - open_yes 

```
What I have:
- 5 pears
- eggs x43
- 0.75 cups cottage cheese
- olive oil 260ml
- kidney beans - 50 g
- 440 g of cheddar cheese
- 10 oranges
- almond milk: 1.75 cups
Can I make anything for 6 of us?
Time limit: 20 min. Something savory, not a dessert.
```
**Gold:** yes Cheese Omelette

Yes - cheese omelette is a good fit. Other options: scrambled eggs and plain omelette. Use the olive oil you have in place of butter.

Ingredients: 18 pcs eggs; 50 ml olive oil; 180 g cheddar cheese

Steps:
1. Beat the eggs with a pinch of salt and pepper.
2. Heat the olive oil in a non-stick pan over medium heat.
3. Pour in the eggs and cook gently, pulling the edges in, until almost set.
4. Sprinkle the cheddar cheese over one half.
5. Fold the omelette in half and serve.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06099 - open_yes 

```
i'm not in the mood for sweets. stovetop only, no oven. so i have tomato ketchup - 5 g, 1 lemon, 530 g of broccoli head, 55ml olive oil, 310g cooked rice, carrots: 2, 100 ml white vinegar, 200 g of mayonnaise, soy sauce - 0.5 cups and 3 garlic cloves. what dish can i put together?
```
**Gold:** yes Vegetable Stir-Fry

Yes, I suggest vegetable stir-fry. Use the olive oil you have in place of vegetable oil. Leave out the bell peppers and mushrooms; they are optional.

Ingredients: 30 ml soy sauce; 1 pcs carrots; 20 ml olive oil; 200 g broccoli head; 2 pcs garlic cloves; 300 g cooked rice

Steps:
1. Heat the olive oil in a wok or large pan over high heat.
2. Stir-fry the broccoli head and sliced carrots for 4 minutes.
3. Add the garlic cloves for the last minute.
4. Add the soy sauce and toss.
5. Serve over the warmed cooked rice.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04732 - open_yes 

```
tomatoes (8); kidney beans (50 g); fresh basil, 75 g; olive oil, 0.25 cups; chicken stock, 2 tbsp; 6 balls of mozzarella No kidney beans, please. Only a quick snack. Find me something to make for a group of 6.
```
**Gold:** yes Caprese Salad

Yes, I suggest caprese salad. Leave out the balsamic vinegar; it is optional.

Ingredients: 375 g mozzarella; 60 ml olive oil; 6 pcs tomatoes; 30 g fresh basil

Steps:
1. Slice the tomatoes and mozzarella.
2. Alternate them on a plate.
3. Tuck the fresh basil leaves between them.
4. Drizzle with the olive oil and season.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05401 - open_yes 

```
What I have: 410 g canned tomatoes, 30g cocoa powder, 1 x lettuce, aubergine x1, 150g tofu, 2 bell peppers, 40 ml of olive oil, chia seeds: 150 g, 2 zucchinis. Egg allergy, so nothing with eggs. It's for 4 people.
```
**Gold:** yes Ratatouille

Yes - ratatouille is a good fit. Skip the optional onions, garlic and basil.

Ingredients: 1 pcs aubergine; 2 pcs zucchinis; 1 pcs bell peppers; 40 ml olive oil; 400 g canned tomatoes

Steps:
1. Dice the aubergine, zucchinis and bell peppers.
2. Heat the olive oil in a large pan.
3. Add the vegetables and cook for 10 minutes.
4. Add the canned tomatoes and simmer for 30 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02157 - open_yes 

```
Help me use up these ingredients for 4 of us.
1. 280 g of mayonnaise
2. 28 bread slices
3. soy sauce 200ml
4. 50 ml of chicken stock
5. 1 stick of butter
6. 3lb canned tuna
7. 270 g cheddar cheese
I'm not in the mood for sweets. I need a main course for lunch.
```
**Gold:** yes Tuna Melt

Yes, you can make tuna melt. Other options: tuna mayo sandwich and classic grilled cheese.

Ingredients: 480 g canned tuna; 8 pcs bread slices; 120 g mayonnaise; 160 g cheddar cheese; 40 g butter

Steps:
1. Drain the canned tuna and mix with the mayonnaise.
2. Spread the canned tuna on half of the bread slices, top with the cheddar cheese and close with the remaining bread slices.
3. Spread the butter on the outside.
4. Fry over medium heat for 3-4 minutes per side until melted and golden.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03293 - open_yes 

```
Only a quick snack.
1. onions 3
2. cucumbers 5
3. parsley, 5 g
4. lemons (2)
5. plum tomatoes (5)
6. olive oil, 35 ml
7. arborio rice (100 g)
Surprise me with a dish to feed 2.
```
**Gold:** yes Israeli Salad

Yes, I suggest israeli salad.

Ingredients: 2 pcs cucumbers; 20 ml olive oil; 2 pcs plum tomatoes; 1 pcs lemons; 1 pcs onions; 5 g parsley

Steps:
1. Dice the plum tomatoes and cucumbers finely.
2. Finely chop the onions.
3. Chop the parsley.
4. Toss with the olive oil, juice of the lemons, salt and pepper.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01263 - open_yes 

```
grape tomatoes: 300 g; cabbage: 0.5 cups; flour tortillas: 4; 1 cup paprika; 2 x apples; cottage cheese: 100 g; bananas - 3; 2 x lemons; 8 oz of strawberry; 3 oranges Ideas for a meal? Just a snack. I want something sweet.
```
**Gold:** yes Classic Fruit Salad

Yes - classic fruit salad is a good fit.

Ingredients: 1 pcs apples; 1 pcs bananas; 150 g strawberry; 1 pcs oranges; 1 pcs lemons

Steps:
1. Chop the apples, bananas and strawberry.
2. Segment the oranges.
3. Toss with the juice of the lemons.
4. Serve chilled.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01572 - specific_no_constraint [profile]

```
No cheddar cheese, please. bread slices (9); macaroni (440 g); panko, 250 g; limes (6); garam masala (50 g); butter (40 g); all-purpose flour (35 g); cheddar cheese (330 g); milk, 400 ml Let me know if creamy mac and cheese for a group of 2 is possible. FYI I'm vegetarian. Note: dairy allergy. Please, no garlic and cilantro if you can avoid it.
```
**Gold:** no Stovetop Mac and Cheese

No, you can't make stovetop mac and cheese: it needs butter, which doesn't fit your dairy-free requirement, it needs cheddar cheese, which doesn't fit your dairy-free requirement and it needs milk, which doesn't fit your dairy-free requirement, and you have no allowed substitute (oat milk or soy milk or almond milk).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02949 - specific_no_constraint [counterfactual]

```
Profile: allergic to dairy. 2.75 lb arborio rice; 2.5 l of vegetable stock; 1 tbsp of white vinegar; 2 lettuce; 340g parmigiano; 1490 g of mushrooms; 5 red onions; 2 sticks of butter; dry yeast: 2 tbsp Time limit: 40 min. It must be egg-free. Can these ingredients make mushroom risotto (6 servings)
```
**Gold:** no Mushroom Risotto

No, you can't make mushroom risotto: it needs butter, which doesn't fit your dairy-free requirement, and you have no allowed substitute (vegetable oil or olive oil or coconut oil).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04109 - specific_no_constraint [profile,counterfactual]

```
About me: allergic to eggs; dislikes cilantro, feta cheese.
1. 9 x eggs
2. spinach: 250 g
3. 0.25 cups of vegetable oil
4. 400 g egg noodles
5. 250 ml coconut oil
Would these be enough for spinach omelet for 3 portions?
No nuts, please (peanuts included). Leave out the egg noodles.
```
**Gold:** no Spinach Omelette

No, you can't make spinach omelette: it needs eggs, which doesn't fit your egg-free requirement.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00586 - specific_no_constraint [counterfactual]

```
1. dates - 100 g
2. garlic cloves - 3
3. 2 tbsp tomato paste
4. cinnamon 50g
5. olive oil 1 tbsp
6. onions: 2
7. canned tomatoes 1lb
8. shredded coconut: 0.5 cups
9. 0.5 cups vegetable stock
10. 940g ground beef
11. carrot x1
12. dried pasta 1.5kg
Please don't use the dates.
Can pasta bolognese for 3 of us be made from this?
I'm allergic to gluten.
```
**Gold:** no Spaghetti Bolognese

No, you can't make any kind of pasta bolognese with what you have. The closest option, spaghetti bolognese, fails because it needs dried pasta, which doesn't fit your gluten-free requirement.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03562 - specific_no_constraint [counterfactual]

```
I have an allergy to gluten. In my kitchen: 3 cups of honey, 4 tbsp of coconut oil, 90g cocoa powder, ginger: 1 tbsp, 100g ground turmeric, 95 ml of soy milk, dates: 100 g, 95 g white flour, chili sauce: 200 ml, zucchinis - 4, sugar 150g. I can't eat dates. I only have 10 minutes. Would these be enough for chocolate mug cake for 2 persons?
```
**Gold:** no Chocolate Mug Cake

No, you can't make chocolate mug cake: it needs white flour, which doesn't fit your gluten-free requirement.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05515 - specific_no_constraint 

```
Could I prepare spinach shakshuka to feed 4 with this?
Available ingredients:
- sweetcorn (0.25 cups)
- kale leaves (850 g)
- eggs 18
- curry powder, 1 tbsp
- extra-virgin olive oil (45 ml)
- garlic cloves (7)
- white onions 2
- zucchinis 8
Nothing that needs heating.
```
**Gold:** no Green Shakshuka

No, you can't make green shakshuka: it has to be cooked, and you asked for a no-cook dish.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05411 - specific_no_constraint [counterfactual]

```
My profile: allergic to eggs.
My pantry:
- 4 tbsp baking powder
- 5 x oranges
- feta cheese - 1.5 cups
- 14 eggs
- 10 g of thyme
- 30 g butter
- 50 g of garam masala
- spinach: 160 g
- 3 onions
Is there any way I can make frittata?
It must be vegetarian.
```
**Gold:** no Spinach and Feta Frittata

No, you can't make any kind of frittata with what you have. The closest option, spinach and feta frittata, fails because it needs eggs, which doesn't fit your egg-free requirement.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05284 - specific_no_constraint [counterfactual]

```
User profile - allergic to dairy. Ingredients: milk - 340 ml, 120g rolled oats, ricotta - 50 g, plain yogurt: 0.25 cups, honey 16ml, mayonnaise: 30 g. I can't use any heat. I'm allergic to plain yogurt. Quick check: classic overnight oats just for me?
```
**Gold:** no Classic Overnight Oats

No, you can't make classic overnight oats: it needs milk, which doesn't fit your dairy-free requirement, and you have no allowed substitute (oat milk or soy milk or almond milk).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04798 - specific_no_constraint 

```
1. 1.25 cups almond milk
2. 2 cups soy sauce
3. 400 g of bacon
4. canned tuna 50g
5. 1 tbsp dried oregano
6. feta: 140 g
7. 1 tbsp olive oil
8. 250 g of basmati rice
9. 5 pitas
10. celery stalks x5
11. plum tomatoes: 2
12. 5 cucumbers
Can greek salad just for me be made from this?
I'm allergic to feta cheese.
```
**Gold:** no Greek Salad

No, you can't make greek salad: it needs feta, which you can't or won't eat.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02403 - specific_no_constraint [counterfactual]

```
Profile -> allergic to dairy. potatoes 9; soy milk, 55 ml; ap flour, 100 g; bell peppers 6; ground turmeric (0.75 cups); butter (17 g) Keep it meat-free (no fish either). Let me know if potatoes for myself is possible.
```
**Gold:** no Mashed Potatoes

No, you can't make any kind of potatoes with what you have. The closest option, mashed potatoes, fails because it needs butter, which doesn't fit your dairy-free requirement, and you have no allowed substitute (vegetable oil or olive oil or coconut oil).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05889 - specific_no_constraint [counterfactual]

```
Allergic to nuts. It has to be on the table in 10 minutes. I currently have 30 g garam masala, 0.5 cups sesame oil, 2 frozen bananas, bread slices: 8, 0.5 cups runny honey, dates: 200 g, bananas: 12, 5 g of ground turmeric, 30 g curry paste, 180g peanut butter and slices of ham: 10. Is it possible to cook peanut butter banana sandwich for 4?
```
**Gold:** no Peanut Butter Banana Sandwich

No, you can't make peanut butter banana sandwich: it needs peanut butter, which doesn't fit your nut-free requirement.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01747 - specific_no_insufficient [near_boundary]

```
Pantry list:
- medium eggs: 10
- 4 cans of tinned tuna
- 3 cucumbers
- 100 g of whole wheat flour
- 0.25 cups of white sugar
- salted butter 40g
- 0.6 kg of white flour
- milk: 1 cup
- 0.5kg lentils
- 0.8 kg blueberries
- 15 ml of olive oil
I'd like to make sweet crepes. Do I have everything?
```
**Gold:** no Sweet Crepes

No, you can't make sweet crepes: you need 250 ml of milk for 2 servings but only have 240 ml.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00591 - specific_no_insufficient [near_boundary]

```
1. 5 x medium eggs
2. 0.5 cups of butter
3. 3 cups of almond milk
4. 120 g of white sugar
5. 1 tbsp of baking powder
6. chicken bouillon: 50 ml
7. 3 x bananas
8. 300 g of chia seeds
9. 190 g of all-purpose flour
10. chopped walnuts: 210 g
11. limes x4
Can these ingredients make banana bread for 3 persons?
```
**Gold:** no Banana Bread

No, you can't make banana bread: you need 200 g of all-purpose flour for 8 servings but only have 190 g.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05315 - specific_no_insufficient [servings_scaling]

```
In my kitchen:
- 150 g pumpkin
- 17 ml extra-virgin olive oil
- 80g dried thyme
- 150 g of chicken thighs
- paprika 2g
- 100g salmon fillets
- 100g dry yeast
- canned chickpeas - 260 g
I was hoping to make roasted chickpeas for 4 of us. Can I?
```
**Gold:** no Roasted Chickpeas

No, you can't make roasted chickpeas: you need 480 g of canned chickpeas for 4 servings but only have 260 g and you need 30 ml of extra-virgin olive oil for 4 servings but only have 17 ml.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04297 - specific_no_insufficient [near_boundary]

```
Planning peanut noodles tonight, am I missing anything?
1. ripe banana x1
2. 4 tbsp of soy sauce
3. carrots - 5
4. mozzarella 1kg
5. eggs - 12
6. 2 spring onions
7. balsamic 3 tbsp
8. 180 g of rice noodles
9. 1 tbsp honey
10. 3 limes
11. 320 g smooth peanut butter
```
**Gold:** no Peanut Noodles

No, you can't make peanut noodles: you need 200 g of rice noodles for 2 servings but only have 180 g.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03898 - specific_no_insufficient [servings_scaling]

```
750 g of strawberries; skinless chicken breast 300g; 6 garlic cloves; beef steaks: 1500 g; 9 oz peas; lemon x1; 0.5kg egg noodles; olive oil - 3 tbsp; 50 ml oatmilk; 60 g of tahini; 2 cans of tinned chickpeas; sweet potatoes - 3 Want to cook classic hummus for 12. Possible?
```
**Gold:** no Classic Hummus

No, you can't make classic hummus: you need 1200 g of tinned chickpeas for 12 servings but only have 480 g, you need 180 g of tahini for 12 servings but only have 60 g and you need 3 lemons for 12 servings but only have 1.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02232 - specific_no_insufficient [servings_scaling]

```
1. 210 g of firm tofu
2. turmeric 1 tbsp
3. 250 g ham
4. spring onions: 2
5. 100 g of mushrooms
6. 170 g baby spinach
7. raisins 200g
8. 3 eggplants
9. 1 tbsp of olive oil
10. garlic cloves: 11
Can these ingredients make tofu scramble for 3 servings?
```
**Gold:** no Tofu Scramble

No, you can't make tofu scramble: you need 600 g of firm tofu for 3 servings but only have 210 g and you need 30 ml of olive oil for 3 servings but only have 15 ml.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04264 - specific_no_insufficient 

```
Stuff at home: 4 garlic cloves, 80 g red lentils, carrots - 2, 1 tbsp of cumin, 3 cups of runny honey, 2 cucumbers, 200 g ginger, 1 onion, lemons x3, vegetable stock: 1.7 l, olive oil - 0.25 cups. Can these ingredients make lentil soup for 3 servings?
```
**Gold:** no Lentil Soup

No, you can't make lentil soup: you need 190 g of red lentils for 3 servings but only have 80 g.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02635 - specific_no_insufficient 

```
Can guacamole for 4 of us be made from this?
1. pesto - 300 g
2. avocado x1
3. chili peppers - 2
4. 10 g of fresh coriander
5. limes - 3
6. tomatoes x2
7. 150 g of jam
8. bell peppers: 2
```
**Gold:** no Guacamole

No, you can't make guacamole: you need 4 avocados for 4 servings but only have 1.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00889 - specific_no_insufficient 

```
Can I make coleslaw? My pantry has 50g kidney beans, 10 g sugar, 6 x carrots, 2 cans of white beans, 1 tbsp tomato paste, 200 g cabbage and 190 g mayo.
```
**Gold:** no Coleslaw

No, you can't make coleslaw: you need 400 g of cabbage for 4 servings but only have 200 g.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01104 - specific_no_insufficient 

```
Inventory: ricotta (0.5 kg), rolled oats (270 g), bananas 3, ground cinnamon, 2 tbsp, celery sticks 6, white wine vinegar (30 ml), vegetable oil (3 tbsp), eggs 18. Could I prepare banana oat pancakes to feed 6 with this
```
**Gold:** no Banana Oat Pancakes

No, you can't make banana oat pancakes: you need 6 bananas for 6 servings but only have 3.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03083 - specific_no_insufficient [near_boundary]

```
My kids want veggie wrap for 4 portions, can I make it?
Here's my list:
- 15 flour tortillas
- 5 cucumbers
- plain yogurt: 420 g
- 3 carrots
- egg noodles - 1500 g
- chia seeds - 150 g
- ground turmeric: 2 tbsp
- frozen peas - 1000 g
```
**Gold:** no Hummus Veggie Wrap

No, you can't make hummus veggie wrap: you need 4 carrots for 4 servings but only have 3.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04800 - specific_no_insufficient [servings_scaling]

```
In the kitchen I found ham slices: 250 g, chickpea 280g, cucumbers: 5, 2 tbsp olive oil, ripe tomatoes: 2, 1 lemon, onions - 3, coconut milk: 250 ml, 20 g of parsley, wheat tortillas: 8 and 3 x bread slices. Can I make chickpea salad for 4 persons?
```
**Gold:** no Chickpea Salad

No, you can't make chickpea salad: you need 480 g of chickpea for 4 servings but only have 280 g, you need 50 ml of olive oil for 4 servings but only have 30 ml and you need 4 ripe tomatoes for 4 servings but only have 2.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05880 - specific_no_missing [profile,paraphrase]

```
User profile - dislikes garlic, spinach.
Fridge:
* 2 x bananas
* bell peppers - 7
* 0.75 cups hot sauce
* mangoes: 2
No cooking at all please, I have no kitchen.
Can I make mango smoothie for 2 servings?
```
**Gold:** no Mango Smoothie

No, you can't make mango smoothie: you don't have any milk (or a substitute such as oat milk or soy milk or almond milk).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05399 - specific_no_missing [zero_quantity]

```
Let me know if tomato bruschetta is possible. Available ingredients: tomatoes (0), white mushrooms, 5.5 cups, bread slices 12, lemons 2, garlic cloves (5), olive oil, 40 ml, basil, 5 g.
```
**Gold:** no Tomato Bruschetta

No, you can't make tomato bruschetta: you don't have any tomatoes (or a substitute such as cherry tomatoes).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05282 - specific_no_missing [profile]

```
Is it possible to cook mixed fruit salad for 2 people? What I have: 750g all-purpose flour, 100 g tahini, strawberries: 0.9 kg, 1000 g cherry tomatoes, lemons: 3, 2 tbsp red curry paste, 200g tomato paste, ripe bananas x2. I can't eat lemons. User profile - likes chicken breast; dislikes garlic, spinach.
```
**Gold:** no Classic Fruit Salad

No, you can't make classic fruit salad: your list has no apples.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02530 - specific_no_missing [profile]

```
Enough for potato soup for 4 people? So I have baking soda 150g, chili peppers: 6, veggie stock 1.7l, 3.25 cups of milk, 50g beef steak, 400 g of red lentils, 750 g cauliflower, cod fillets: 5, 2 spring onions and 15 potatoes. Please don't use the beef steak. Profile: likes mushrooms, feta cheese.
```
**Gold:** no Potato Soup

No, you can't make potato soup: it needs butter, which you don't have (or a substitute such as vegetable oil or olive oil or coconut oil).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04382 - specific_no_missing [zero_quantity]

```
Is it possible to cook chicken tacos for 6 persons?
Fridge:
* limes - 3
* 8 lettuce
* dark chocolate - 0.8 kg
* 4 tomatoes
* corn tortillas: 0
* 0.5 cups of vegetable oil
* chicken thighs: 1.4 kg
* cashew nuts 150g
* 20 g cilantro
* onions: 7
* 200g mozzarella
I can't eat mozzarella.
```
**Gold:** no Chicken Tacos

No, you can't make chicken tacos: your list has no corn tortillas (or a substitute such as flour tortillas).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02548 - specific_no_missing [zero_quantity]

```
No nuts or peanuts.
What I have:
- 1 kg plain yogurt
- lemons x2
- 0 cooked rice
- eggs: 8
- flour tortillas: 10
- bell peppers - 8
- 1070 g canned tomatoes
- cheddar 270g
- black beans: 1.1 kg
Could I whip up stuffed peppers for 3 servings?
```
**Gold:** no Stuffed Peppers

No, you can't make stuffed peppers: you don't have any cooked rice.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02519 - specific_no_missing 

```
Avoid eggs. granulated garlic, 200 g; butter (30 g); zucchinis 2; bread slices (2); feta cheese, 250 g; cheddar cheese (1 cup) Let me know if ham and cheese toastie for myself is possible.
```
**Gold:** no Ham and Cheese Toastie

No, you can't make ham and cheese toastie: it needs ham, which you don't have.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05633 - specific_no_missing 

```
I have 300g cream cheese, 2 limes, mixed berries 750g, cucumber - 1, plain yogurt: 0.25 cups, chicken stock - 2 tbsp, 1 kg salmon, 1 x carrot, 55 g of spinach and 200 ml of balsamic vinegar. Can you check if I can make wraps? No cooking at all please, I have no kitchen.
```
**Gold:** no Hummus Veggie Wrap

No, you can't make any kind of wraps with what you have. The closest option, hummus veggie wrap, fails because it needs flour tortillas, which you don't have (or a substitute such as corn tortillas).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06450 - specific_no_missing 

```
I'm allergic to salmon.
What I have:
* 45 g of parsley
* eggs: 43
* neutral oil 0.75 cups
* pasta 750g
* 65 g of butter
* 2 salmon fillets
* yeast 150g
Enough for tomato herb omelette for 6 persons?
```
**Gold:** no Tomato Herb Omelette

No, you can't make tomato herb omelette: it needs tomatoes, which you don't have (or a substitute such as cherry tomatoes).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01886 - specific_no_missing 

```
Is oatmeal raisin cookies to feed 2 doable with what I have? Inventory: fresh parsley (30 g), quick oats, 2.25 cups, baking powder (2 tbsp), raisins (170 g), butter, 250 g, sugar (260 g), lemon 1, flour, 430 g. Don't use any lemons.
```
**Gold:** no Oatmeal Raisin Cookies

No, you can't make oatmeal raisin cookies: you don't have any eggs.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03592 - specific_no_missing 

```
1. 3 tbsp of ground nutmeg
2. semi-skimmed milk - 1 l
3. 1 tbsp of honey
4. 0.5 cups of coconut milk
5. balsamic vinegar - 500 ml
6. 30g cocoa powder
7. potato: 1
8. 65 g rolled oats
9. greek yoghurt: 1.6 kg
Can these ingredients make parfait for 2 persons?
```
**Gold:** no Berry Yogurt Parfait

No, you can't make any kind of parfait with what you have. The closest option, berry yogurt parfait, fails because your list has no mixed berries (or a substitute such as strawberries or blueberries).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03160 - specific_no_missing 

```
In my kitchen: 1 ball of mozzarella, 3 x mangos, olive oil - 4 tbsp, 200 g of raisins, 2 oz of mint, cucumbers x4, 12 bread slices, zucchinis: 4, 150 g of feta cheese. Can you check if I can make insalata caprese?
```
**Gold:** no Caprese Salad

No, you can't make caprese salad: your list has no tomatoes (or a substitute such as cherry tomatoes).

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00286 - specific_yes [paraphrase]

```
I currently have 210 g of butter, lemons - 3, 300 g of rolled oats, 290g raisins, whole wheat flour - 440 g, baking soda 1 tbsp, 250 g of panko, 3 eggs, 150 g blueberries, 150 g dates and sugar 470g. No meat, I'm veggie. Keep the breadcrumbs out of it. Is it possible to cook oatmeal raisin cookies for 4 people please?
```
**Gold:** yes Oatmeal Raisin Cookies

Yes - you have everything for oatmeal raisin cookies (12 servings). It is made as a whole batch, which gives 12 servings. Use your whole wheat flour instead of flour. Skip the optional ground cinnamon.

Ingredients: 1 pcs eggs; 120 g rolled oats; 100 g raisins; 200 g whole wheat flour; 115 g butter; 100 g sugar; 3 g baking soda

Steps:
1. Preheat the oven to 180C and line two trays.
2. Beat the softened butter with the sugar until creamy, then beat in the eggs.
3. Mix in the whole wheat flour and baking soda.
4. Fold in the rolled oats and raisins.
5. Drop spoonfuls on the trays and bake for 10-12 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02889 - specific_yes [profile]

```
I'm dairy-free. I'm not a fan of tofu and bell peppers.
Ingredients:
- basil 2 tbsp
- bell peppers x3
- 0.8 kg roasted peanuts
- eggplants: 2
- 10 ml evoo
- 250 g of cheddar cheese
- 9 eggs
- 2 ripe avocados
- 50 g chia
- mint 20g
- 50 g of cooked ham
- 190 g of canned tomatoes
- 3 x zucchinis
Could I whip up ratatouille for 1 person?
No meat, I'm veggie. Leave out the basil.
```
**Gold:** yes Ratatouille

Yes, you can make ratatouille for 1. Skip the optional onions, garlic and basil. Note that it contains bell peppers, which you prefer to avoid.

Ingredients: 1 pcs eggplants; 1 pcs zucchinis; 1 pcs bell peppers; 10 ml evoo; 100 g canned tomatoes

Steps:
1. Dice the eggplants, zucchinis and bell peppers.
2. Heat the evoo in a large pan.
3. Add the vegetables and cook for 10 minutes.
4. Add the canned tomatoes and simmer for 30 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02769 - specific_yes [profile]

```
Not big on chili peppers and raisins. In the kitchen I found 10 g paprika, spring onions x15, 3.3 kg extra-firm tofu, cottage cheese 400g, 4 tbsp olive oil, 1 lb black beans, 200g breadcrumbs, 9g ground turmeric, 1.75 lb of chicken thighs, sweetcorn 9oz and rolled oats 1000g. Can tofu scramble for 6 portions be made from this?
```
**Gold:** yes Tofu Scramble

Yes, you can make tofu scramble for 6. Skip the optional spinach.

Ingredients: 1200 g extra-firm tofu; 6 g ground turmeric; 60 ml olive oil; 6 pcs spring onions

Steps:
1. Crumble the extra-firm tofu with your hands.
2. Heat the olive oil in a pan over medium heat.
3. Add the extra-firm tofu and ground turmeric and fry for 5 minutes, stirring.
4. Top with sliced spring onions.
5. Season with salt and pepper and serve.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03669 - specific_yes [profile]

```
dry yeast, 2 tbsp; chia seeds (300 g); onion 1; celery stalks 4; jam (3 tbsp); baking potatoes 2; vegetable stock, 3.4 l; canola oil, 45 ml; carrots 2; courgettes (3) Can't use the oven today. Keep it meat-free (no fish either). Could I prepare vegetable soup with this? FYI I'm dairy-free. Please, no kale and spinach if you can avoid it.
```
**Gold:** yes Vegetable Soup

Yes - you have everything for vegetable soup (4 servings). Use the canola oil you have in place of olive oil. Leave out the green beans and tomatoes; they are optional.

Ingredients: 1 pcs onion; 2 pcs carrots; 2 pcs baking potatoes; 1200 ml vegetable stock; 20 ml canola oil; 2 pcs celery stalks; 1 pcs courgettes

Steps:
1. Heat the canola oil in a large pot and soften the chopped onion.
2. Add the diced carrots and baking potatoes.
3. Add the diced celery stalks.
4. Pour in the vegetable stock.
5. Simmer for 15 minutes.
6. Add the diced courgettes.
7. Simmer 10 minutes more and season.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01024 - specific_yes [profile]

```
can you check if i can make muffins? 20 g brown sugar; bread slices: 10; 400 g of cheddar cheese; 1 kg of whole wheat flour; 140ml vegetable oil; 12 g baking powder; white sugar - 190 g; eggs x3; 950ml semi-skimmed milk; 11 oz of cream cheese; 1 orange; ricotta: 100 g; bananas: 4; spring onions x8 please don't use the bread. i only have 45 minutes. about me: dislikes garlic, cabbage.
```
**Gold:** yes Banana Muffins

Yes - you have everything for banana muffins (12 servings). Use your whole wheat flour instead of flour.

Ingredients: 2 pcs eggs; 10 g baking powder; 2 pcs bananas; 250 g whole wheat flour; 120 g white sugar; 200 ml semi-skimmed milk; 80 ml vegetable oil

Steps:
1. Preheat the oven to 190C and line a muffin tin.
2. Mix the whole wheat flour, white sugar and baking powder.
3. Whisk the eggs, semi-skimmed milk and vegetable oil and stir into the dry ingredients until just combined.
4. Fold in the mashed bananas.
5. Divide between the cases and bake for 20-22 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03219 - specific_yes [paraphrase]

```
30g mayonnaise; garlic cloves: 2; 6 cucumbers; 9 pitas; sour cream - 50 g; 4 spring onions; eggs: 17; 5 tbsp soy sauce; 100 g of cream cheese; 2 x tomatoes; 1670 g of cooked rice; 0.5 cups of extra-virgin olive oil I'd like to make fried rice for 3 of us. Do I have everything?
```
**Gold:** yes Egg Fried Rice

Yes, egg fried rice works with what you have. Use the extra-virgin olive oil you have in place of vegetable oil. Leave out the frozen peas and carrots; they are optional.

Ingredients: 675 g cooked rice; 30 ml soy sauce; 3 pcs eggs; 30 ml extra-virgin olive oil; 3 pcs spring onions

Steps:
1. Heat the extra-virgin olive oil in a large pan or wok over high heat.
2. Push to one side and scramble the eggs.
3. Add the cooked rice and stir-fry for 3 minutes, breaking up clumps.
4. Season with the soy sauce.
5. Scatter with sliced spring onions.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00847 - specific_yes [profile]

```
Available ingredients:
- mixed berries, 1 kg
- apples 2
- dried thyme (3.25 cups)
- carrots (10)
- active dry yeast (15 g)
- dried oregano (20 g)
- cream cheese, 250 g
- curly kale (230 g)
- bananas (3)
- milk (0.8 l)
Would I be able to cook spinach smoothie for a group of 2?
I need it ready within 15 minutes, start to finish. Nothing that needs heating.
Profile -> dislikes coconut milk.
```
**Gold:** yes Green Smoothie

Yes, you can make green smoothie for 2. Use your curly kale instead of spinach.

Ingredients: 2 pcs bananas; 80 g curly kale; 400 ml milk; 2 pcs apples

Steps:
1. Peel and slice the bananas.
2. Add the curly kale and milk to the blender with the bananas.
3. Add the chopped apples.
4. Blend until smooth and serve immediately.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00433 - specific_yes [paraphrase]

```
My pantry:
* 3 tbsp of ginger
* flour - 3.5 cups
* rolled oats - 230 g
* 180g sugar
* 200 g baking powder
* 100 g of peanuts
* 3 g baking soda
* 3 eggs
* raisins: 150 g
* 1 tbsp of vanilla extract
* 150 g butter
Am I able to make oatmeal raisin cookies for 2 persons?
No nuts, please (peanuts included). Max 55 minutes.
```
**Gold:** yes Oatmeal Raisin Cookies

Yes - you have everything for oatmeal raisin cookies (12 servings). It is made as a whole batch, which gives 12 servings. Skip the optional ground cinnamon.

Ingredients: 1 pcs eggs; 120 g rolled oats; 100 g raisins; 200 g flour; 115 g butter; 100 g sugar; 3 g baking soda

Steps:
1. Preheat the oven to 180C and line two trays.
2. Beat the softened butter with the sugar until creamy, then beat in the eggs.
3. Mix in the flour and baking soda.
4. Fold in the rolled oats and raisins.
5. Drop spoonfuls on the trays and bake for 10-12 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06818 - specific_yes [profile]

```
150 g of rolled oats; sweet potatoes x7; green beans - 100 g; 220 g of ham; 4 tbsp of coconut oil; bread slices x17; cheddar cheese 0.7kg Without rolled oats, please. Enough for cheese toastie for 4 servings? My profile: likes broccoli.
```
**Gold:** yes Ham and Cheese Toastie

Yes - you have everything for ham and cheese toastie (4 servings). Use your coconut oil instead of butter.

Ingredients: 8 pcs bread slices; 200 g ham; 240 g cheddar cheese; 50 ml coconut oil

Steps:
1. Spread the coconut oil on the outside of the bread slices.
2. Put the cheddar cheese between the slices.
3. Add the ham on top of the cheddar cheese.
4. Fry in a pan over medium heat for 3 minutes per side until golden and melted.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02577 - specific_yes [profile]

```
1. cherry tomatoes, 50 g
2. sesame oil, 15 ml
3. flat-leaf parsley (20 g)
4. unsalted butter, 0.5 cups
5. large eggs (43)
6. strawberries (0.5 kg)
7. oranges 10
Would I be able to cook simple omelette to feed 3?
Profile -> likes pasta, eggs; dislikes garlic.
```
**Gold:** yes Plain Omelette

Yes, plain omelette works with what you have.

Ingredients: 9 pcs large eggs; 30 g unsalted butter

Steps:
1. Beat the large eggs with a pinch of salt and pepper.
2. Heat the unsalted butter in a non-stick pan over medium heat.
3. Pour in the large eggs and cook gently, pulling the edges in, until almost set.
4. Fold the omelette in half and serve.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06650 - specific_yes [paraphrase]

```
5 lb cooked rice; 1 x red pepper; flour tortillas x6; 3 tbsp olive oil; 1000 g egg noodles; cucumbers - 4; 3 celery sticks; soya sauce - 45 ml; 1 x carrot; scallions: 4; sesame seed 3 tbsp; 1 cup frozen peas Got 45 minutes tops. Vegetarian dish please. Can vegetable fried rice (2 servings) be made from this?
```
**Gold:** yes Vegetable Fried Rice

Yes, vegetable fried rice works with what you have. Use the olive oil you have in place of vegetable oil.

Ingredients: 450 g cooked rice; 20 ml soya sauce; 1 pcs carrot; 20 ml olive oil; 80 g frozen peas; 2 pcs scallions; 1 pcs red pepper

Steps:
1. Heat the olive oil in a large pan or wok over high heat.
2. Fry the diced carrot for 3 minutes.
3. Add the diced red pepper.
4. Add the frozen peas.
5. Add the cooked rice and stir-fry for 3 minutes, breaking up clumps.
6. Season with the soya sauce.
7. Scatter with sliced scallions.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01568 - specific_yes [paraphrase]

```
In my kitchen:
* 30 g of peanut butter
* 4 x frozen bananas
* 3 green apples
* 1500g chicken thighs
Is there any way I can make banana nice cream for 1 person?
```
**Gold:** yes Banana Nice Cream

Yes, banana nice cream works with what you have. Skip the optional cocoa powder.

Ingredients: 2 pcs frozen bananas; 10 g peanut butter

Steps:
1. Slice the frozen bananas and let them soften for 5 minutes.
2. Add the peanut butter.
3. Blend until smooth like soft-serve and serve immediately.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01901 - specific_yes [profile]

```
I'm not a fan of spinach. I'm craving avocado tomato toast. Can I make it for 2 people? I currently have 4 x avocados, lemons - 3, 1000 g blueberries, 2.5 cups of dried thyme, 17 x bread slices, 1.75 cups of raisins, tomatoes x4, 2 tbsp of baking powder and 150 g kale. It must take under 15 minutes.
```
**Gold:** yes Avocado Tomato Toast

Yes, you can make avocado tomato toast for 2. Leave out the chili flakes; it is optional.

Ingredients: 4 pcs bread slices; 2 pcs avocados; 2 pcs tomatoes; 2 pcs lemons

Steps:
1. Toast the bread slices.
2. Mash the avocados with salt and pepper.
3. Squeeze in a little juice from the lemons.
4. Spread the avocados on the toast.
5. Top with the sliced tomatoes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01097 - specific_yes [profile]

```
Planning teriyaki salmon tonight, am I missing anything? maple syrup 55ml; 2 lemons; 500 g of raisins; 750 g of whole wheat flour; 4 salmon fillets; 2 tbsp olive oil; 2 lb of leftover rice; 100g basil; soy sauce 30ml I can't eat cooked rice. Max 25 minutes. Big fan of dark chocolate. I don't really like kale and sweetcorn.
```
**Gold:** yes Teriyaki Salmon

Yes - you have everything for teriyaki salmon (2 servings). Use the maple syrup you have in place of honey. Leave out the garlic and cooked rice; they are optional.

Ingredients: 300 g salmon fillets; 30 ml soy sauce; 15 ml olive oil; 20 ml maple syrup; 1 pcs lemons

Steps:
1. Mix the soy sauce and maple syrup.
2. Sear the salmon fillets in the olive oil for 4 minutes per side.
3. Pour in the sauce and let it bubble and glaze for 1 minute.
4. Serve with wedges of the lemons.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02808 - specific_yes [profile]

```
My profile: likes mushrooms, zucchini.
I'd like to make ham and cheese omelette. Do I have everything?
Fridge:
- 200g almonds
- gouda cheese - 40 g
- 5 oz pesto
- frozen banana x1
- 30 g butter
- slices of ham: 5
- 1 head of lettuce
- 18 eggs
```
**Gold:** yes Ham and Cheese Omelette

Yes, ham and cheese omelette works with what you have. Use the gouda cheese you have in place of cheddar cheese.

Ingredients: 3 pcs eggs; 50 g slices of ham; 10 g butter; 30 g gouda cheese

Steps:
1. Beat the eggs with a pinch of salt and pepper.
2. Heat the butter in a non-stick pan over medium heat.
3. Pour in the eggs and cook gently, pulling the edges in, until almost set.
4. Scatter the slices of ham, chopped, and the gouda cheese over one half.
5. Fold the omelette in half and serve.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06476 - specific_yes [profile]

```
Without rolled oats, please. No meat, I'm veggie.
1. 150 g of pasta
2. 5 tbsp evoo
3. 250 g rolled oats
4. 50 g almonds
5. cherry tomatoes: 5 oz
6. 70 g feta cheese
7. 15ml coconut oil
8. balsamic vinegar 3 tbsp
Can I make pasta salad for 2 servings?
I don't really like feta cheese.
```
**Gold:** yes Pasta Salad

Yes - you have everything for pasta salad (2 servings). Use your balsamic vinegar instead of white vinegar. Leave out the cucumbers, feta cheese and bell peppers; they are optional.

Ingredients: 135 g pasta; 27 ml evoo; 100 g cherry tomatoes; 10 ml balsamic vinegar

Steps:
1. Boil the pasta in salted water until al dente, then rinse under cold water.
2. Halve the cherry tomatoes.
3. Whisk the evoo with the balsamic vinegar, salt and pepper.
4. Toss everything together.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04375 - specific_yes [profile]

```
i'd rather avoid eggplant and onions if possible. cumin 1 tbsp; celery - 1; 2 tbsp extra-virgin olive oil; 2 tbsp ginger; eggs - 6; 2 x bell peppers; 300 g couscous; 2 garlic cloves; 3 cans of canned tomatoes please don't use the celery. can shakshuka for 2 persons be made from this?
```
**Gold:** yes Classic Shakshuka

Yes - you have everything for classic shakshuka (2 servings). Skip the optional onions and paprika.

Ingredients: 4 pcs eggs; 400 g canned tomatoes; 20 ml extra-virgin olive oil; 1 pcs bell peppers; 2 pcs garlic cloves; 2 g cumin

Steps:
1. Heat the extra-virgin olive oil in a deep frying pan.
2. Add the sliced bell peppers and cook 5 minutes more.
3. Stir in the garlic cloves.
4. Add the cumin.
5. Pour in the canned tomatoes and simmer for 10 minutes.
6. Make wells in the sauce and crack in the eggs.
7. Cover and cook for 6-8 minutes until the whites are set.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01295 - specific_yes [paraphrase]

```
Quick check: tomato herb omelette for 4 of us? tomatoes x9; 40 g of butter; 1 oz of parsley; bread slices x2; 0.8 kg of quinoa; 69 x eggs Quinoa is off limits for me.
```
**Gold:** yes Tomato Herb Omelette

Yes, you can make tomato herb omelette for 4.

Ingredients: 12 pcs eggs; 40 g butter; 4 pcs tomatoes; 20 g parsley

Steps:
1. Beat the eggs with a pinch of salt and pepper.
2. Dice the tomatoes and chop the parsley.
3. Heat the butter in a non-stick pan over medium heat.
4. Pour in the eggs and cook gently, pulling the edges in, until almost set.
5. Scatter the tomatoes and herbs over one half.
6. Fold the omelette in half and serve.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01087 - specific_yes [profile]

```
Fridge:
* ground cumin 1 tbsp
* garlic cloves x7
* 3 tbsp vanilla extract
* smoked paprika: 10 g
* 360 g of canned tomatoes
* 200g white fish fillets
* pumpkin - 150 g
* 220 g of red lentils
* salmon 1kg
* 1 tbsp ground turmeric
* 110ml vegetable oil
* 3 tbsp ginger
* milk: 3 cups
I don't eat ginger. I'm lactose intolerant, so no dairy at all.
Am I able to make lentil curry?
My profile: gluten-free; allergic to dairy.
```
**Gold:** yes Red Lentil Dal

Yes, red lentil dal works with what you have. Skip the optional onions and ginger.

Ingredients: 200 g red lentils; 2 g ground turmeric; 20 ml vegetable oil; 2 pcs garlic cloves; 2 g ground cumin; 200 g canned tomatoes

Steps:
1. Rinse the red lentils.
2. Heat the vegetable oil in a pot.
3. Add the garlic cloves.
4. Stir in the ground turmeric.
5. Stir in the ground cumin.
6. Add the red lentils and about three times their volume of water.
7. Add the canned tomatoes.
8. Simmer for 25 minutes, stirring, until thick; season with salt.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00437 - specific_yes [profile]

```
I'd like to make tofu vegetable stir-fry for 4 portions. Do I have everything?
1. bananas x6
2. mayo 4 tbsp
3. bell peppers: 5
4. 0.5l chicken stock
5. penne 1kg
6. 1750 g leftover rice
7. coconut oil: 80 ml
8. tofu 540g
9. garlic cloves: 9
10. 65 ml soy sauce
11. apples: 5
12. tomato concentrate: 100 g
No meat or fish please.
I'm vegan, by the way. I'd rather avoid coconut milk if possible.
```
**Gold:** yes Tofu Vegetable Stir-Fry

Yes, tofu vegetable stir-fry works with what you have. Use the coconut oil you have in place of vegetable oil. Leave out the zucchini; it is optional.

Ingredients: 60 ml soy sauce; 500 g tofu; 40 ml coconut oil; 2 pcs bell peppers; 4 pcs garlic cloves; 600 g leftover rice

Steps:
1. Heat the coconut oil in a wok or large pan over high heat.
2. Fry the cubed tofu until golden.
3. Add the sliced bell peppers and stir-fry for 3 minutes.
4. Add the garlic cloves for the last minute.
5. Add the soy sauce and toss.
6. Serve over the warmed leftover rice.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01551 - specific_yes [paraphrase]

```
Stuff at home: 12 free-range eggs, corn tortillas: 9, maple syrup: 0.5 l, 37 bread slices, chickpeas - 750 g, extra virgin olive oil - 70 ml, 1 tbsp of ground nutmeg, 1 can of white beans, 7 g of chili flakes, 25 avocados, garam masala 30g. My kids want avocado toast (6 servings), can I make it? No nuts or peanuts. I can't eat chili flakes.
```
**Gold:** yes Classic Avocado Toast

Yes, classic avocado toast works with what you have. Skip the optional lemons and chili flakes.

Ingredients: 12 pcs bread slices; 6 pcs avocados

Steps:
1. Toast the bread slices.
2. Mash the avocados with salt and pepper.
3. Spread the avocados on the toast.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03648 - specific_yes 

```
Got 90 minutes tops. I can't eat flour.
Here's my list:
* 4 cans of kidney beans
* cocoa powder: 100 g
* 1500 g of all-purpose flour
* 300 g of crushed tomatoes
* 10 oz tinned black beans
* coconut oil: 25 ml
* 1 tbsp of chili flakes
Do I have what I need for chili for 2?
```
**Gold:** yes Vegetarian Bean Chili

Yes, you can make vegetarian bean chili for 2. Use your coconut oil instead of vegetable oil. Leave out the onions, garlic and ground cumin; they are optional.

Ingredients: 200 g crushed tomatoes; 200 g kidney beans; 1 g chili flakes; 10 ml coconut oil; 200 g tinned black beans

Steps:
1. Heat the coconut oil in a large pot.
2. Add the drained tinned black beans.
3. Stir in the chili flakes.
4. Add the crushed tomatoes and drained kidney beans.
5. Simmer for 40 minutes, stirring now and then.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04565 - specific_yes 

```
400 g fresh blueberries; paprika: 9 g; 2 cans of canned tomatoes; 19 x free-range eggs; coconut oil: 0.25 cups; 3 onions; 200 g ground nutmeg; bell peppers - 4 I'm craving classic shakshuka. Can I make it (4 servings)? I don't have an oven. It must take under 30 minutes.
```
**Gold:** yes Classic Shakshuka

Yes, you can make classic shakshuka for 4. Use your coconut oil instead of olive oil. Leave out the garlic and ground cumin; they are optional.

Ingredients: 8 pcs free-range eggs; 800 g canned tomatoes; 40 ml coconut oil; 2 pcs onions; 2 pcs bell peppers; 6 g paprika

Steps:
1. Heat the coconut oil in a deep frying pan.
2. Soften the chopped onions for 5 minutes.
3. Add the sliced bell peppers and cook 5 minutes more.
4. Add the paprika.
5. Pour in the canned tomatoes and simmer for 10 minutes.
6. Make wells in the sauce and crack in the free-range eggs.
7. Cover and cook for 6-8 minutes until the whites are set.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06756 - specific_yes 

```
Help me figure out if I can make roast vegetables.
Available ingredients:
* cherry tomato, 50 g
* onion (1)
* olive oil (0.25 cups)
* zucchini 1
* carrots (5)
* bell peppers 2
* breadcrumbs, 200 g
* sesame oil, 1 cup
```
**Gold:** yes Roasted Vegetables

Yes, roasted vegetables works with what you have.

Ingredients: 30 ml olive oil; 1 pcs zucchini; 1 pcs bell peppers; 2 pcs carrots; 1 pcs onion

Steps:
1. Preheat the oven to 210C.
2. Chop the zucchini and bell peppers into chunks.
3. Chop the carrots.
4. Cut the onion into wedges.
5. Toss with the olive oil, salt and pepper.
6. Roast for 30 minutes, turning once.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00975 - specific_yes 

```
1. 1070 g gouda
2. 5 g of dried thyme
3. 200 g mayonnaise
4. vegetable stock - 0.5 cups
5. walnuts - 500 g
6. 15 g of basil
7. canned tuna 1450g
8. soy sauce - 100 ml
9. 43 bread slices
10. 60 g unsalted butter
11. 0.5 kg plain yogurt
I'm allergic to plain yogurt.
Can you check if I can make tuna melt sandwich for 6?
```
**Gold:** yes Tuna Melt

Yes, you can make tuna melt for 6. Use the gouda you have in place of cheddar cheese.

Ingredients: 720 g canned tuna; 12 pcs bread slices; 180 g mayonnaise; 240 g gouda; 60 g unsalted butter

Steps:
1. Drain the canned tuna and mix with the mayonnaise.
2. Spread the canned tuna on half of the bread slices, top with the gouda and close with the remaining bread slices.
3. Spread the unsalted butter on the outside.
4. Fry over medium heat for 3-4 minutes per side until melted and golden.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03847 - specific_yes 

```
Stuff at home:
- 2.5 cups of milk
- 4 g ground cinnamon
- 3 tbsp brown sugar
- 1000 g of cheddar cheese
- 200g cottage cheese
- 1 x apple
- 280g rolled oats
- eggplants x3
Stovetop only, no oven. Keep the cheddar cheese out of it.
Is it possible to cook apple cinnamon porridge?
```
**Gold:** yes Apple Cinnamon Oatmeal

Yes, you can make apple cinnamon oatmeal for 1.

Ingredients: 50 g rolled oats; 1 pcs apple; 2 g ground cinnamon; 250 ml milk; 10 g brown sugar

Steps:
1. Put the rolled oats and milk in a small pan.
2. Bring to a simmer and cook for 5 minutes, stirring, until creamy.
3. Stir in the grated apple and ground cinnamon and cook 2 minutes more.
4. Sprinkle with brown sugar.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01193 - specific_yes 

```
My fridge and cupboards have canned tuna: 520 g, 2.5 cups mayonnaise, 50 g whole wheat flour, lemons: 6, 10 x chillies, bread slices x23, 2 heads of broccoli and romaine x14. Without broccoli, please. I have no stove or oven, so nothing that needs cooking. Enough for tuna mayo sandwich for 4 persons?
```
**Gold:** yes Tuna Mayo Sandwich

Yes, tuna mayo sandwich works with what you have.

Ingredients: 480 g canned tuna; 8 pcs bread slices; 120 g mayonnaise; 4 pcs romaine

Steps:
1. Drain the canned tuna.
2. Mix the canned tuna with the mayonnaise, salt and pepper.
3. Lay a few romaine leaves on one slice.
4. Spread the canned tuna between the bread slices and cut in half.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00771 - specific_yes 

```
Here's my list:
- egg noodles: 0.5 kg
- lean ground beef: 250 g
- 5 g of granulated sugar
- bread slices: 6
- 1 tbsp of white wine vinegar
- 300 g whole wheat flour
- chicken thighs - 4
- garlic cloves x8
- coconut oil 75ml
- blueberries 50g
- 11 bell peppers
- soy sauce 0.5 cups
Can chicken stir-fry for 3 be made from this?
I have at most 20 minutes to cook.
```
**Gold:** yes Chicken Stir-Fry

Yes - you have everything for chicken stir-fry (3 servings). Use your coconut oil instead of vegetable oil. Use the chicken thighs you have in place of chicken breast. Leave out the cooked rice and carrots; they are optional.

Ingredients: 45 ml soy sauce; 30 ml coconut oil; 450 g chicken thighs; 2 pcs bell peppers; 3 pcs garlic cloves

Steps:
1. Heat the coconut oil in a wok or large pan over high heat.
2. Stir-fry the sliced chicken thighs for 6 minutes until cooked through.
3. Add the sliced bell peppers and stir-fry for 3 minutes.
4. Add the garlic cloves for the last minute.
5. Add the soy sauce and toss.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03693 - specific_yes 

```
I have at most 10 minutes to cook. I don't eat any animal products. 5 pears; tomatoes x9; 50 g canned tuna; 7 oranges; 13 x bread slices; 50 g brown sugar; 150 g of dried oregano; 7 lemons; avocados - 16; cornstarch: 30 g Can I make avocado tomato toast for 6
```
**Gold:** yes Avocado Tomato Toast

Yes, you can make avocado tomato toast for 6. Skip the optional chili flakes.

Ingredients: 12 pcs bread slices; 6 pcs avocados; 6 pcs tomatoes; 6 pcs lemons

Steps:
1. Toast the bread slices.
2. Mash the avocados with salt and pepper.
3. Squeeze in a little juice from the lemons.
4. Spread the avocados on the toast.
5. Top with the sliced tomatoes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02322 - specific_yes 

```
Available ingredients: butter, 2 oz, arborio rice (1.75 cups), kale, 400 g, canned tuna, 400 g, mushrooms (740 g), chicken stock (2.3 l), bell peppers 4, curry powder (200 g). Is risotto for a group of 2 doable with what I have?
```
**Gold:** yes Mushroom Risotto

Yes - you have everything for mushroom risotto (2 servings). Use the chicken stock you have in place of vegetable stock. Skip the optional onions and parmesan.

Ingredients: 200 g arborio rice; 250 g mushrooms; 800 ml chicken stock; 30 g butter

Steps:
1. Melt the butter in a wide pan.
2. Add the sliced mushrooms and cook until golden.
3. Add the arborio rice and stir for 1 minute.
4. Add the hot chicken stock a ladle at a time, stirring, for about 20 minutes until creamy.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06859 - specific_yes 

```
I can't eat ham. My oven is broken. Ingredients: 1 can of tinned black beans, 170 g of cheddar cheese, lemons x6, 200 g of ham, 80g sesame seeds, 200g jam, flour tortillas - 4, 200 g pesto, 1 tbsp cumin powder, chilli x1. I'd like to make quesadilla for 2. Do I have everything?
```
**Gold:** yes Black Bean Quesadilla

Yes, black bean quesadilla works with what you have. Skip the optional sweetcorn.

Ingredients: 4 pcs flour tortillas; 120 g cheddar cheese; 200 g tinned black beans; 2 g cumin powder

Steps:
1. Roughly mash the tinned black beans.
2. Season with cumin powder.
3. Lay half of the flour tortillas in a dry pan and cover with the cheddar cheese.
4. Spread the tinned black beans over the cheddar cheese.
5. Top with the remaining flour tortillas.
6. Cook over medium heat for 2-3 minutes per side until crisp and melted, then cut into wedges.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03422 - specific_yes 

```
Is there any way I can make butternut squash soup for 1 person?
My pantry:
- 35 ml coconut milk
- 1 tbsp of olive oil
- white onions - 3
- 100 g of dark brown sugar
- pumpkin 220g
- pesto - 150 g
- 1 tbsp of ground nutmeg
- vegetable stock 2.5 cups
Leave out the onions. Egg allergy, so nothing with eggs.
```
**Gold:** yes Pumpkin Soup

Yes - you have everything for pumpkin soup (1 serving). Skip the optional onions.

Ingredients: 200 g pumpkin; 200 ml vegetable stock; 5 ml olive oil; 25 ml coconut milk; 0.2 g ground nutmeg

Steps:
1. Heat the olive oil in a pot.
2. Add the cubed pumpkin and vegetable stock.
3. Simmer for 20 minutes until soft, then blend until smooth.
4. Stir in the coconut milk.
5. Season with ground nutmeg.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00229 - specific_yes 

```
No more than 50 minutes in total, please. 400 g of ground beef; pumpkin - 1500 g; 6 limes; corn tortillas - 10; rice noodles - 600 g; 0.5 cups toasted sesame oil; 1.75 cups sour cream; light soy sauce 200ml; oregano 7oz; peanut butter: 1 lb; 0.25 cups of maple syrup Can noodles for 6 portions be made from this?
```
**Gold:** yes Peanut Noodles

Yes - you have everything for peanut noodles (6 servings). Use your maple syrup instead of honey. Leave out the spring onions; it is optional.

Ingredients: 180 g peanut butter; 90 ml light soy sauce; 600 g rice noodles; 34 ml maple syrup; 3 pcs limes

Steps:
1. Cook the rice noodles according to the packet and drain.
2. Whisk the peanut butter, light soy sauce, maple syrup and a splash of hot water into a smooth sauce.
3. Toss the noodles in the sauce.
4. Squeeze over the limes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_03308 - specific_yes 

```
ingredients:
* bananas: 2
* 20 g of peanut butter
* 2 bread slices
* 1500 g of black beans
* rolled oats 250g
* 340 ml of skim milk
* 300 g white fish fillets
* honey: 0.25 cups
max 490 minutes. it has to be no-cook.
can these ingredients make peanut butter overnight oats?
```
**Gold:** yes Peanut Butter Overnight Oats

Yes, peanut butter overnight oats works with what you have. Skip the optional plain yogurt. Plan ahead: it needs overnight in the fridge (at least 8 hours).

Ingredients: 50 g rolled oats; 20 g peanut butter; 120 ml skim milk; 15 ml honey; 1 pcs bananas

Steps:
1. Mix the rolled oats, skim milk and honey in a jar.
2. Swirl in the peanut butter.
3. Cover and refrigerate overnight.
4. Stir and serve cold.
5. Top with sliced bananas.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06762 - specific_yes 

```
Available: feta cheese (150 g), tahini (50 g), mixed berries, 1010 g, bananas 2, milk (390 ml), flour tortillas 10 and tinned tuna, 1000 g. Help me figure out if I can make berry smoothie to feed 2. Nothing that needs heating.
```
**Gold:** yes Berry Smoothie

Yes - you have everything for berry smoothie (2 servings). Skip the optional plain yogurt.

Ingredients: 2 pcs bananas; 300 g mixed berries; 300 ml milk

Steps:
1. Peel and slice the bananas.
2. Add the mixed berries and milk to the blender with the bananas.
3. Blend until smooth and serve immediately.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_06978 - specific_yes 

```
Stuff at home:
* dried thyme 80g
* 20g ketchup
* pasta 2oz
* 60 g of mozzarella
* 3 x bread slices
* tomato paste 150g
* 80g red pepper flakes
* roasted peanuts 300g
* coconut oil - 2 tbsp
I'm craving toastie. Can I make it?
```
**Gold:** yes Classic Grilled Cheese

Yes - you have everything for classic grilled cheese (1 serving). Use the mozzarella you have in place of cheddar cheese. Use your coconut oil instead of butter.

Ingredients: 2 pcs bread slices; 60 g mozzarella; 13 ml coconut oil

Steps:
1. Spread the coconut oil on the outside of the bread slices.
2. Put the mozzarella between the slices.
3. Fry in a pan over medium heat for 3 minutes per side until golden and melted.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02568 - specific_yes 

```
Ingredients: cinnamon 1 tbsp, ground cumin 1.75 cups, 3 avocados, 90g caster sugar, 1.75 cups of milk, 50 g red lentils, 50g arborio rice, gouda 150g, 4.25 cups oat milk, vanilla extract - 5 ml. Can these ingredients make rice pudding (2 servings)? Please don't use the ground cinnamon. Time limit: 55 min.
```
**Gold:** yes Rice Pudding

Yes, you can make rice pudding for 2. Leave out the ground cinnamon; it is optional.

Ingredients: 50 g arborio rice; 400 ml milk; 30 g caster sugar; 2.5 ml vanilla extract

Steps:
1. Put the arborio rice, milk and caster sugar in a pan.
2. Add the vanilla extract.
3. Simmer gently for 35 minutes, stirring often, until thick and creamy.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01109 - specific_yes 

```
1. frozen peas 100g
2. parsley 3oz
3. 1 tbsp of ground turmeric
4. 2 tbsp ginger
5. 150 g rice noodles
6. 250g peanut butter
7. 0.5 kg of canned tomatoes
8. 80ml canola oil
9. 0.75 cups sugar
10. 3 garlic cloves
11. 1 l of heavy cream
12. lentils: 480 g
13. onions x5
I don't eat heavy cream.
Is it possible to cook daal for 4 of us?
```
**Gold:** yes Red Lentil Dal

Yes, you can make red lentil dal for 4. Skip the optional ground cumin.

Ingredients: 265 g lentils; 2.5 g ground turmeric; 27 ml canola oil; 2 pcs onions; 3 pcs garlic cloves; 13 g ginger; 265 g canned tomatoes

Steps:
1. Rinse the lentils.
2. Heat the canola oil in a pot.
3. Soften the chopped onions.
4. Add the garlic cloves.
5. Add the grated ginger.
6. Stir in the ground turmeric.
7. Add the lentils and about three times their volume of water.
8. Add the canned tomatoes.
9. Simmer for 25 minutes, stirring, until thick; season with salt.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_00432 - specific_yes 

```
Total time under 55 minutes. Keep it nut-free.
1. baking soda, 1 tbsp
2. salted butter, 5 oz
3. rolled oats, 230 g
4. all-purpose flour (440 g)
5. eggs 3
6. peanuts (100 g)
7. vanilla essence (1 tbsp)
8. baking powder (200 g)
9. ginger (3 tbsp)
10. white sugar, 180 g
11. raisins (150 g)
Could I prepare oatmeal raisin cookies to feed 2 with this?
```
**Gold:** yes Oatmeal Raisin Cookies

Yes, you can make oatmeal raisin cookies for 12. It is made as a whole batch, which gives 12 servings. Skip the optional ground cinnamon.

Ingredients: 1 pcs eggs; 120 g rolled oats; 100 g raisins; 200 g all-purpose flour; 115 g salted butter; 100 g white sugar; 3 g baking soda

Steps:
1. Preheat the oven to 180C and line two trays.
2. Beat the softened salted butter with the white sugar until creamy, then beat in the eggs.
3. Mix in the all-purpose flour and baking soda.
4. Fold in the rolled oats and raisins.
5. Drop spoonfuls on the trays and bake for 10-12 minutes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_02388 - specific_yes 

```
Would these be enough for cucumber yogurt dip for 2?
What I have:
- 4 cucumbers
- ketchup - 1 tbsp
- 250 g of all-purpose flour
- garlic cloves - 5
- tomato paste - 2 tbsp
- 440 g plain yogurt
- mustard 100g
- bread slices: 12
- 400 g of kale
- wholemeal flour 100g
- olive oil - 14 ml
Garlic is off limits for me. It must be gluten-free.
```
**Gold:** yes Tzatziki

Yes, you can make tzatziki for 2. Leave out the garlic, mint and lemons; they are optional.

Ingredients: 150 g plain yogurt; 1 pcs cucumbers; 5 ml olive oil

Steps:
1. Grate the cucumbers and squeeze out the liquid.
2. Mix with the plain yogurt and a pinch of salt.
3. Drizzle with olive oil.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_05422 - specific_yes 

```
What I have: 4 onions, canned chopped tomatoes - 0.5 kg, butter 10g, beef steak - 100 g, bread slices - 4, eggs x6, 1 tbsp thai curry paste. I'm craving scrambled eggs. Can I make it?
```
**Gold:** yes Scrambled Eggs on Toast

Yes, scrambled eggs on toast works with what you have. Skip the optional milk.

Ingredients: 2 pcs eggs; 2 pcs bread slices; 10 g butter

Steps:
1. Toast the bread slices.
2. Beat the eggs with salt and pepper.
3. Melt the butter in a pan over low heat.
4. Add the eggs and stir slowly until softly set.
5. Pile the eggs onto the toast.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_04330 - specific_yes 

```
i'm vegetarian. 100 g of baking powder; 90 g all-purpose flour; 85 g of sugar; 25g rolled oats; 4 apples; 1 stick of butter; 150 g of black beans; 8 g of cinnamon; 500 g mozzarella can apple crumble for 2 of us be made from this?
```
**Gold:** yes Apple Crumble

Yes - you have everything for apple crumble (2 servings).

Ingredients: 40 g butter; 2 pcs apples; 50 g all-purpose flour; 40 g sugar; 25 g rolled oats; 1.5 g cinnamon

Steps:
1. Preheat the oven to 190C.
2. Slice the apples, toss with half the sugar and place in a dish.
3. Toss in the cinnamon.
4. Rub the all-purpose flour, butter and remaining sugar into crumbs.
5. Stir in the rolled oats.
6. Scatter over the fruit and bake for 35 minutes until golden.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

## ex_01612 - specific_yes 

```
Avoid eggs.
Inventory:
- tomatoes 2
- onions (2)
- sweet corn (50 g)
- limes 2
- corn tortillas 11
- vegetable oil, 2 tbsp
- hot sauce (0.5 cups)
- chicken thigh fillets, 950 g
- paprika (1 tbsp)
- cilantro, 5 g
- frozen banana (1)
Help me figure out if I can make chicken tacos.
```
**Gold:** yes Chicken Tacos

Yes - you have everything for chicken tacos (2 servings). Skip the optional lettuce.

Ingredients: 4 pcs corn tortillas; 300 g chicken thigh fillets; 15 ml vegetable oil; 1 pcs onions; 1 pcs tomatoes; 1 pcs limes; 5 g cilantro; 3 g paprika

Steps:
1. Slice the chicken thigh fillets and fry in the vegetable oil for 10 minutes until cooked through.
2. Season with the paprika.
3. Warm the corn tortillas in a dry pan.
4. Fill the corn tortillas.
5. Top with finely chopped raw onions.
6. Top with diced tomatoes.
7. Top with chopped cilantro.
8. Serve with wedges of the limes.

- [ ] label ok  - [ ] explanation ok  - [ ] recipe ok  Notes:

