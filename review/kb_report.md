# Kitchen AI knowledge base report

145 ingredients, 87 families, 149 recipe variants, 38 substitution groups.

## Overview

- recipes by meal: main 89, snack 50, breakfast 48, dessert 26, side 13
- recipes by method: stovetop 91, no_cook 29, oven 28, microwave 1
- recipes by taste: savory 107, sweet 42
- recipes whose REQUIRED items fit a diet: nut-free 137, vegetarian 117, egg-free 108, gluten-free 84, dairy-free 78, vegan 41
- passive-time recipes: 6; batch (non-scalable): 9
- ingredients that appear only as substitutes (12): almond milk, cashews, coconut oil, garam masala, gouda, kale, oat milk, peanuts, soy milk, sweet potatoes, white beans, whole wheat flour
- ingredients used by no recipe at all (pantry distractors only): cornstarch, cottage cheese, cream cheese, curry paste, garlic powder, ketchup, pears, ricotta, sesame seeds

## Ingredients

| name | unit | category | flags | ambiguous for | g/ml | g/piece | max at home | aliases |
|---|---|---|---|---|---|---|---|---|
| all-purpose flour | g | baking | gluten |  | 0.53 |  | 15000 | flour, plain flour, white flour, wheat flour, ap flour |
| baking powder | g | baking (seasoning) |  |  | 0.9 |  | 1000 |  |
| baking soda | g | baking (seasoning) |  |  | 0.9 |  | 1000 | bicarbonate of soda, bicarb soda |
| breadcrumbs | g | baking | gluten |  | 0.45 |  | 2000 | bread crumbs, panko |
| brown sugar | g | baking (seasoning) |  |  | 0.9 |  | 5000 | light brown sugar, dark brown sugar |
| cocoa powder | g | baking (seasoning) |  |  | 0.45 |  | 2000 | unsweetened cocoa, unsweetened cocoa powder |
| cornstarch | g | baking (seasoning) |  |  | 0.55 |  | 1000 | corn starch, cornflour |
| dark chocolate | g | baking |  | dairy-free, vegan | 0.7 |  | 3000 | dark chocolate chips, semisweet chocolate, bittersweet chocolate |
| dry yeast | g | baking (seasoning) |  |  | 0.6 |  | 500 | yeast, instant yeast, active dry yeast |
| sugar | g | baking (seasoning) |  |  | 0.85 |  | 10000 | white sugar, granulated sugar, caster sugar |
| vanilla extract | ml | baking (seasoning) |  |  | 1.0 |  | 500 | vanilla essence |
| whole wheat flour | g | baking | gluten |  | 0.51 |  | 10000 | wholemeal flour, whole-wheat flour |
| balsamic vinegar | ml | condiments (seasoning) |  |  | 1.05 |  | 1000 | balsamic |
| chicken stock | ml | condiments (seasoning) | meat |  | 1.0 |  | 10000 | chicken broth, chicken bouillon |
| coconut milk | ml | condiments |  |  | 1.0 | 400 | 3000 | canned coconut milk, tinned coconut milk, full-fat coconut milk |
| curry paste | g | condiments (seasoning) |  | vegan, vegetarian | 1.1 |  | 1000 | red curry paste, green curry paste, thai curry paste |
| honey | ml | condiments (seasoning) | honey |  | 1.4 |  | 3000 | runny honey |
| hot sauce | ml | condiments (seasoning) |  |  | 1.05 |  | 1000 | sriracha, chili sauce, tabasco |
| jam | g | condiments (seasoning) |  |  | 1.3 |  | 3000 | strawberry jam, raspberry jam, jelly, fruit jam, apricot jam |
| ketchup | g | condiments (seasoning) |  |  | 1.15 |  | 2000 | tomato ketchup |
| maple syrup | ml | condiments (seasoning) |  |  | 1.3 |  | 2000 | pure maple syrup |
| mayonnaise | g | condiments (seasoning) | egg |  | 0.95 |  | 2000 | mayo |
| mustard | g | condiments (seasoning) |  |  | 1.05 |  | 1000 | dijon mustard, yellow mustard, wholegrain mustard |
| pesto | g | condiments | dairy, nuts | vegetarian | 1.0 |  | 1000 | basil pesto, green pesto, pesto sauce |
| soy sauce | ml | condiments (seasoning) | gluten | gluten-free | 1.1 |  | 2000 | soya sauce, light soy sauce |
| tomato paste | g | condiments (seasoning) |  |  | 1.1 |  | 1000 | tomato puree, tomato concentrate |
| vegetable stock | ml | condiments (seasoning) |  |  | 1.0 |  | 10000 | vegetable broth, veg stock, veggie stock, vegetable bouillon |
| white vinegar | ml | condiments (seasoning) |  |  | 1.0 |  | 3000 | vinegar, white wine vinegar, apple cider vinegar, cider vinegar |
| almond milk | ml | dairy_eggs | nuts |  | 1.03 |  | 6000 |  |
| butter | g | dairy_eggs | dairy |  | 0.96 | 113 | 3000 | unsalted butter, salted butter |
| cheddar cheese | g | dairy_eggs | dairy |  | 0.45 |  | 3000 | cheddar, grated cheddar, shredded cheddar |
| cottage cheese | g | dairy_eggs | dairy |  | 1.0 |  | 2000 |  |
| cream cheese | g | dairy_eggs | dairy |  | 1.0 |  | 2000 | soft cheese |
| eggs | pcs | dairy_eggs | egg |  |  | 50 | 60 | egg, large eggs, large egg, medium eggs, free-range eggs |
| feta cheese | g | dairy_eggs | dairy |  | 0.5 |  | 2000 | feta |
| gouda | g | dairy_eggs | dairy |  | 0.45 |  | 3000 | gouda cheese |
| heavy cream | ml | dairy_eggs | dairy |  | 1.0 |  | 3000 | whipping cream, double cream, heavy whipping cream |
| milk | ml | dairy_eggs | dairy |  | 1.03 |  | 8000 | whole milk, skim milk, cow milk, cow's milk, semi-skimmed milk |
| mozzarella | g | dairy_eggs | dairy |  | 0.45 | 125 | 3000 | mozzarella cheese, fresh mozzarella, shredded mozzarella, grated mozzarella |
| oat milk | ml | dairy_eggs |  | gluten-free | 1.03 |  | 6000 | oatmilk |
| parmesan | g | dairy_eggs | dairy | vegetarian | 0.4 |  | 2000 | parmesan cheese, parmigiano, parmigiano reggiano, grated parmesan |
| plain yogurt | g | dairy_eggs | dairy |  | 1.03 |  | 5000 | yogurt, yoghurt, natural yogurt, greek yogurt, plain yoghurt, greek yoghurt |
| ricotta | g | dairy_eggs | dairy |  | 1.0 |  | 2000 | ricotta cheese |
| sour cream | g | dairy_eggs | dairy |  | 1.0 |  | 2000 |  |
| soy milk | ml | dairy_eggs |  |  | 1.03 |  | 6000 | soya milk |
| apples | pcs | fruit |  |  |  | 180 | 40 | apple, green apples, red apples |
| bananas | pcs | fruit |  |  |  | 120 | 40 | banana, ripe bananas, ripe banana |
| blueberries | g | fruit |  |  | 0.6 |  | 3000 | blueberry, fresh blueberries, frozen blueberries |
| dates | g | fruit |  |  | 0.6 | 8 | 2000 | medjool dates, pitted dates |
| frozen bananas | pcs | fruit |  |  |  | 120 | 30 | frozen banana |
| lemons | pcs | fruit |  |  | 1.0 | 100 | 30 | lemon |
| limes | pcs | fruit |  |  | 1.0 | 65 | 30 | lime |
| mangoes | pcs | fruit |  |  |  | 300 | 20 | mango, mangos |
| mixed berries | g | fruit |  |  | 0.6 |  | 3000 | frozen berries, frozen mixed berries, berries |
| oranges | pcs | fruit |  |  |  | 150 | 40 | orange |
| pears | pcs | fruit |  |  |  | 180 | 30 | pear |
| raisins | g | fruit |  |  | 0.6 |  | 2000 | sultanas |
| shredded coconut | g | fruit |  |  | 0.35 |  | 1000 | desiccated coconut, coconut flakes |
| strawberries | g | fruit |  |  | 0.6 | 15 | 5000 | strawberry, fresh strawberries |
| arborio rice | g | grains |  |  | 0.8 |  | 5000 | risotto rice, carnaroli rice |
| bread | pcs | grains | gluten |  |  | 30 | 60 | bread slices, slices of bread, slice of bread, sandwich bread, toast bread, white bread, whole wheat bread |
| cooked rice | g | grains |  |  | 0.6 |  | 5000 | leftover rice, leftover cooked rice, day-old rice, steamed rice |
| corn tortillas | pcs | grains |  |  |  | 25 | 60 | corn tortilla |
| couscous | g | grains | gluten |  | 0.7 |  | 5000 |  |
| egg noodles | g | grains | egg, gluten |  |  |  | 5000 |  |
| flour tortillas | pcs | grains | gluten |  |  | 40 | 50 | flour tortilla, wheat tortillas |
| pasta | g | grains | gluten |  |  |  | 10000 | spaghetti, penne, macaroni, fusilli, linguine, rigatoni, dried pasta |
| pita bread | pcs | grains | gluten |  |  | 60 | 40 | pita, pitas, pita breads, pitta |
| quinoa | g | grains |  |  | 0.75 |  | 5000 |  |
| rice | g | grains |  |  | 0.8 |  | 15000 | white rice, uncooked rice, basmati rice, jasmine rice, long-grain rice, dry rice |
| rice noodles | g | grains |  |  |  |  | 5000 | rice vermicelli, rice stick noodles |
| rolled oats | g | grains |  | gluten-free | 0.4 |  | 5000 | oats, oatmeal, porridge oats, old-fashioned oats, quick oats |
| basil | g | herbs (seasoning) |  |  | 0.1 |  | 500 | fresh basil, basil leaves |
| cilantro | g | herbs (seasoning) |  |  | 0.125 |  | 500 | fresh cilantro, coriander leaves, fresh coriander |
| mint | g | herbs (seasoning) |  |  | 0.1 |  | 500 | fresh mint, mint leaves |
| parsley | g | herbs (seasoning) |  |  | 0.125 |  | 500 | fresh parsley, flat-leaf parsley |
| black beans | g | legumes |  |  | 0.7 | 240 | 5000 | canned black beans, tinned black beans |
| canned chickpeas | g | legumes |  |  | 0.65 | 240 | 5000 | chickpeas, chickpea, garbanzo beans, tinned chickpeas, cooked chickpeas |
| dried chickpeas | g | legumes |  |  | 0.8 |  | 5000 | dry chickpeas, dried garbanzo beans |
| kidney beans | g | legumes |  |  | 0.7 | 240 | 5000 | canned kidney beans, red kidney beans |
| red lentils | g | legumes |  |  | 0.85 |  | 5000 | lentils, lentil, split red lentils, dried lentils |
| white beans | g | legumes |  |  | 0.7 | 240 | 5000 | cannellini beans, canned white beans, navy beans |
| almonds | g | nuts_seeds | nuts |  | 0.6 |  | 3000 | almond, whole almonds, sliced almonds, flaked almonds |
| cashews | g | nuts_seeds | nuts |  | 0.55 |  | 3000 | cashew, cashew nuts |
| chia seeds | g | nuts_seeds |  |  | 0.7 |  | 1000 | chia |
| peanut butter | g | nuts_seeds | nuts |  | 1.05 |  | 3000 | smooth peanut butter, crunchy peanut butter |
| peanuts | g | nuts_seeds | nuts |  | 0.6 |  | 3000 | peanut, roasted peanuts, salted peanuts |
| sesame seeds | g | nuts_seeds (seasoning) |  |  | 0.6 |  | 1000 | sesame seed |
| tahini | g | nuts_seeds |  |  | 1.0 |  | 2000 | sesame paste, tahina |
| walnuts | g | nuts_seeds | nuts |  | 0.45 |  | 3000 | walnut, walnut halves, chopped walnuts |
| coconut oil | ml | oils (seasoning) |  |  | 0.92 |  | 2000 |  |
| olive oil | ml | oils (seasoning) |  |  | 0.92 |  | 5000 | extra virgin olive oil, extra-virgin olive oil, evoo |
| sesame oil | ml | oils (seasoning) |  |  | 0.92 |  | 1000 | toasted sesame oil |
| vegetable oil | ml | oils (seasoning) |  |  | 0.92 |  | 5000 | canola oil, sunflower oil, cooking oil, rapeseed oil, neutral oil |
| bacon | g | protein | meat |  |  | 25 | 3000 | bacon strips, bacon slices, streaky bacon, bacon rashers |
| beef steak | g | protein | meat |  |  | 250 | 8000 | steak, steaks, sirloin steak, ribeye steak, beef steaks |
| canned tuna | g | protein | fish |  |  | 120 | 3000 | tinned tuna, tuna in water, tuna in oil |
| chicken breast | g | protein | meat |  |  | 200 | 10000 | chicken breasts, chicken fillet, chicken fillets, boneless chicken breast, skinless chicken breast |
| chicken thighs | g | protein | meat |  |  | 120 | 10000 | chicken thigh, boneless chicken thighs, chicken thigh fillets |
| ground beef | g | protein | meat |  |  |  | 10000 | minced beef, beef mince, ground meat, minced meat, lean ground beef |
| ham | g | protein | meat |  |  | 15 | 3000 | sliced ham, ham slices, cooked ham, deli ham |
| salmon | g | protein | fish |  |  | 150 | 5000 | salmon fillet, salmon fillets, fresh salmon |
| sausages | pcs | protein | meat |  |  | 60 | 40 | sausage, pork sausages, beef sausages |
| shrimp | g | protein | fish |  |  |  | 3000 | prawns, raw shrimp, raw prawns, peeled shrimp |
| tofu | g | protein |  |  |  | 400 | 3000 | firm tofu, extra firm tofu, extra-firm tofu |
| white fish fillets | g | protein | fish |  |  | 150 | 5000 | white fish, cod, cod fillets, cod fillet, tilapia, tilapia fillets, haddock |
| chili flakes | g | spices (seasoning) |  |  | 0.4 |  | 300 | red pepper flakes, crushed red pepper, chilli flakes, chili powder, chilli powder |
| curry powder | g | spices (seasoning) |  |  | 0.45 |  | 500 |  |
| dried oregano | g | spices (seasoning) |  |  | 0.2 |  | 300 | oregano |
| dried thyme | g | spices (seasoning) |  |  | 0.25 |  | 300 | thyme |
| garam masala | g | spices (seasoning) |  |  | 0.5 |  | 500 |  |
| garlic powder | g | spices (seasoning) |  |  | 0.6 |  | 500 | granulated garlic |
| ground cinnamon | g | spices (seasoning) |  |  | 0.55 |  | 500 | cinnamon, cinnamon powder |
| ground cumin | g | spices (seasoning) |  |  | 0.5 |  | 500 | cumin, cumin powder |
| ground nutmeg | g | spices (seasoning) |  |  | 0.5 |  | 300 | nutmeg |
| ground turmeric | g | spices (seasoning) |  |  | 0.5 |  | 500 | turmeric, turmeric powder |
| paprika | g | spices (seasoning) |  |  | 0.45 |  | 500 | smoked paprika, sweet paprika |
| avocados | pcs | vegetables |  |  |  | 200 | 30 | avocado, ripe avocados |
| bell peppers | pcs | vegetables |  |  |  | 150 | 30 | bell pepper, red pepper, red peppers, green pepper, green peppers, yellow pepper, capsicum, red bell pepper, sweet peppers |
| broccoli | g | vegetables |  |  | 0.38 | 350 | 3000 | broccoli florets, broccoli head |
| cabbage | g | vegetables |  |  | 0.35 | 900 | 4000 | white cabbage, green cabbage, red cabbage |
| canned tomatoes | g | vegetables |  |  | 1.0 | 400 | 5000 | tinned tomatoes, crushed tomatoes, canned diced tomatoes, tomato passata, passata, tinned chopped tomatoes, canned chopped tomatoes |
| carrots | pcs | vegetables |  |  |  | 70 | 50 | carrot |
| cauliflower | g | vegetables |  |  | 0.45 | 600 | 4000 | cauliflower florets |
| celery | pcs | vegetables |  |  |  | 40 | 30 | celery stalks, celery stalk, celery sticks, stalks of celery |
| cherry tomatoes | g | vegetables |  |  | 0.6 | 15 | 3000 | cherry tomato, grape tomatoes |
| chili peppers | pcs | vegetables (seasoning) |  |  |  | 15 | 60 | chili pepper, chilli, chillies, red chili, green chili, jalapeno, jalapenos, fresh chili |
| cucumbers | pcs | vegetables |  |  |  | 300 | 30 | cucumber |
| eggplant | pcs | vegetables |  |  |  | 300 | 20 | eggplants, aubergine, aubergines |
| frozen peas | g | vegetables |  |  | 0.6 |  | 3000 | peas, green peas |
| garlic | pcs | vegetables |  |  |  | 5 | 100 | garlic cloves, garlic clove, cloves of garlic, clove of garlic |
| ginger | g | vegetables (seasoning) |  |  | 0.5 |  | 1000 | fresh ginger, ginger root |
| green beans | g | vegetables |  |  | 0.45 |  | 3000 | string beans, french beans |
| kale | g | vegetables |  |  | 0.1 |  | 2000 | curly kale, kale leaves |
| lettuce | pcs | vegetables |  |  |  | 400 | 10 | romaine lettuce, romaine, iceberg lettuce, lettuce head, head of lettuce |
| mushrooms | g | vegetables |  |  | 0.3 | 20 | 3000 | mushroom, button mushrooms, white mushrooms, cremini mushrooms, brown mushrooms |
| onions | pcs | vegetables |  |  |  | 150 | 40 | onion, yellow onion, yellow onions, white onion, white onions, red onion, red onions, brown onion |
| potatoes | pcs | vegetables |  |  |  | 200 | 50 | potato, baking potatoes, russet potatoes, yukon gold potatoes |
| pumpkin | g | vegetables |  |  | 0.5 |  | 6000 | butternut squash, squash |
| spinach | g | vegetables |  |  | 0.125 |  | 3000 | baby spinach, fresh spinach, spinach leaves |
| spring onions | pcs | vegetables |  |  |  | 15 | 40 | spring onion, scallions, scallion, green onions, green onion |
| sweet potatoes | pcs | vegetables |  |  |  | 250 | 30 | sweet potato, yams |
| sweetcorn | g | vegetables |  |  | 0.7 |  | 3000 | corn, canned corn, corn kernels, sweet corn |
| tomatoes | pcs | vegetables |  |  |  | 120 | 40 | tomato, fresh tomatoes, ripe tomatoes, plum tomatoes |
| zucchini | pcs | vegetables |  |  |  | 200 | 30 | zucchinis, courgette, courgettes |

## Substitution groups

| group | members (ratio vs. reference) |
|---|---|
| any_sweetener | sugar x1, brown sugar x1, honey x0.8, maple syrup x0.9 |
| baking_fat | butter x1, vegetable oil x0.8, coconut oil x0.8 |
| berries | strawberries x1, blueberries x1, mixed berries x1 |
| canned_beans | black beans x1, kidney beans x1, white beans x1 |
| chicken | chicken breast x1, chicken thighs x1 |
| chili | chili flakes x1, chili peppers x10 |
| citrus | lemons x1, limes x1 |
| cooking_fat | butter x1, vegetable oil x0.8, olive oil x0.8, coconut oil x0.8 |
| creamy_dairy | plain yogurt x1, sour cream x1 |
| creamy_tuna_binder | mayonnaise x1, plain yogurt x1, sour cream x1 |
| curry_liquid | coconut milk x1, canned tomatoes x1 |
| curry_spice | curry powder x1, garam masala x1 |
| dry_sugar | sugar x1, brown sugar x1 |
| flour | all-purpose flour x1, whole wheat flour x1 |
| fresh_tomato | tomatoes x1, cherry tomatoes x1 |
| fried_rice_veg | frozen peas x1, sweetcorn x1 |
| frying_oil | vegetable oil x1, olive oil x1, coconut oil x1 |
| hard_cheese | parmesan x1, cheddar cheese x1.2 |
| leafy_greens | spinach x1, kale x1 |
| leavening | baking powder x1, baking soda x0.25 |
| liquid_sweetener | honey x1, maple syrup x1 |
| melting_cheese | cheddar cheese x1, mozzarella x1, gouda x1 |
| milk | milk x1, oat milk x1, soy milk x1, almond milk x1 |
| noodles | egg noodles x1, rice noodles x1, pasta x1 |
| nut | walnuts x1, almonds x1, cashews x1, peanuts x1 |
| nut_butter | peanut butter x1, tahini x1 |
| onion | onions x1, spring onions x1 |
| pudding_rice | arborio rice x1, rice x1 |
| rice_side | rice x1, cooked rice x2.5 |
| roast_veg | zucchini x1, eggplant x1, sweet potatoes x1 |
| roast_veg2 | bell peppers x1, carrots x1 |
| salad_acid | white vinegar x1, balsamic vinegar x1 |
| soft_herb | parsley x1, cilantro x1, basil x1, mint x1 |
| stir_fry_veg | bell peppers x1, broccoli x1, zucchini x1, mushrooms x1 |
| stock | vegetable stock x1, chicken stock x1 |
| tomato_base | canned tomatoes x1, tomatoes x1, tomato paste x0.3 |
| tortillas | flour tortillas x1, corn tortillas x1 |
| white_fish_or_salmon | white fish fillets x1, salmon x1 |

## Recipes

### Avocado Toast  
_aliases: avocado toast, avo toast_

**Classic Avocado Toast** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/snack; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 2 pcs bread [req]; 1 pcs avocados [req]; 1 pcs lemons [opt]; 1 g chili flakes [opt]  
Steps: Toast the {bread}. / Mash the {avocados} with salt and pepper. / Squeeze in a little juice from the {lemons}. (if lemons) / Spread the {avocados} on the toast. / Sprinkle with {chili flakes}. (if chili flakes)

**Avocado Toast with Egg** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/snack; fits: vegetarian, dairy-free, nut-free  
Items: 2 pcs bread [req]; 1 pcs avocados [req]; 1 pcs lemons [opt]; 1 g chili flakes [opt]; 1 pcs eggs [req]; 5 ml vegetable oil [sub:cooking_fat]  
Steps: Toast the {bread}. / Mash the {avocados} with salt and pepper. / Squeeze in a little juice from the {lemons}. (if lemons) / Spread the {avocados} on the toast. / Fry the {eggs} in the {vegetable oil} and place on top. / Sprinkle with {chili flakes}. (if chili flakes)

**Avocado Tomato Toast** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/snack; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 2 pcs bread [req]; 1 pcs avocados [req]; 1 pcs lemons [opt]; 1 g chili flakes [opt]; 1 pcs tomatoes [sub:fresh_tomato]  
Steps: Toast the {bread}. / Mash the {avocados} with salt and pepper. / Squeeze in a little juice from the {lemons}. (if lemons) / Spread the {avocados} on the toast. / Top with the sliced {tomatoes}. / Sprinkle with {chili flakes}. (if chili flakes)

### Baba Ganoush  
_aliases: baba ganoush, baba ghanoush, eggplant dip_

**Baba Ganoush** - serves 4, active 15 min, total 50 min, oven, savory, snack/side; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 2 pcs eggplant [req]; 40 g tahini [req]; 1 pcs lemons [sub:citrus]; 1 pcs garlic [opt]; 15 ml olive oil [opt]; 5 g parsley [opt]  
Steps: Prick the {eggplant} and roast whole at 220C for 35 minutes until collapsed. / Scoop out the flesh and mash with the {tahini}, juice of the {lemons} and salt. / Stir in crushed {garlic}. (if garlic) / Drizzle with {olive oil}. (if olive oil) / Sprinkle with chopped {parsley}. (if parsley)

### Baked Apples  
_aliases: baked apples, baked apple_

**Baked Apples** - serves 2, active 10 min, total 45 min, oven, sweet, dessert; fits: vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 2 pcs apples [req]; 20 ml honey [sub:any_sweetener]; 2 g ground cinnamon [opt]; 20 g walnuts [opt]; 10 g butter [opt]  
Steps: Preheat the oven to 180C. / Core the {apples} and place them in a dish. / Fill with the {honey}. / Add the chopped {walnuts}. (if walnuts) / Add the {ground cinnamon}. (if ground cinnamon) / Top each with a little {butter}. (if butter) / Bake for 35 minutes until soft.

### Baked Fish  
_aliases: baked fish, baked cod, fish fillet_

**Baked Lemon Cod** - serves 2, active 10 min, total 25 min, oven, savory, main; fits: gluten-free, nut-free, egg-free  
Items: 300 g white fish fillets [req]; 1 pcs lemons [sub:citrus]; 20 g butter [sub:cooking_fat]; 5 g parsley [opt]; 1 pcs garlic [opt]  
Steps: Preheat the oven to 200C. / Place the {white fish fillets} in a baking dish and dot with the {butter}. / Add the minced {garlic}. (if garlic) / Squeeze over the {lemons}, season and bake for 15 minutes. / Sprinkle with chopped {parsley}. (if parsley)

### Banana Bread  
_aliases: banana bread, banana loaf, banana cake_

**Banana Bread** - serves 8 (whole batch), active 15 min, total 70 min, oven, sweet, dessert/breakfast; fits: vegetarian, nut-free  
Items: 3 pcs bananas [req]; 200 g all-purpose flour [sub:flour]; 100 g sugar [sub:dry_sugar]; 2 pcs eggs [req]; 80 g butter [sub:baking_fat]; 8 g baking powder [sub:leavening]; 50 g walnuts [opt]  
Steps: Preheat the oven to 175C and line a loaf tin. / Mash the {bananas} and mix with the melted {butter}, {sugar} and {eggs}. / Fold in the {all-purpose flour} and {baking powder}. / Fold in the chopped {walnuts}. (if walnuts) / Pour into the tin and bake for about 55 minutes.

### Banana Nice Cream  
_aliases: nice cream, banana ice cream, banana nice cream_

**Banana Nice Cream** - serves 2, active 5 min, total 5 min, no_cook, sweet, dessert/snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 3 pcs frozen bananas [req]; 20 g peanut butter [opt]; 5 g cocoa powder [opt]  
Steps: Slice the {frozen bananas} and let them soften for 5 minutes. / Add the {peanut butter}. (if peanut butter) / Add the {cocoa powder}. (if cocoa powder) / Blend until smooth like soft-serve and serve immediately.

### Banana Oat Pancakes  
_aliases: oat pancakes, 2-ingredient pancakes_

**Banana Oat Pancakes** - serves 1, active 15 min, total 15 min, stovetop, sweet, breakfast; fits: vegetarian, gluten-free, dairy-free, nut-free  
Items: 1 pcs bananas [req]; 2 pcs eggs [req]; 40 g rolled oats [req]; 5 ml vegetable oil [sub:cooking_fat]; 1 g ground cinnamon [opt]  
Steps: Blend or mash the {bananas}, {eggs} and {rolled oats} into a thick batter. / Stir in the {ground cinnamon}. (if ground cinnamon) / Heat the {vegetable oil} in a non-stick pan over medium heat. / Cook small pancakes for about 2 minutes per side.

### Bolognese  
_aliases: bolognese, spaghetti bolognese, pasta bolognese, spag bol_

**Spaghetti Bolognese** - serves 4, active 20 min, total 50 min, stovetop, savory, main; fits: dairy-free, nut-free, egg-free  
Items: 400 g pasta [req]; 400 g canned tomatoes [req]; 1 pcs onions [opt]; 1 pcs carrots [opt]; 2 pcs garlic [opt]; 20 ml olive oil [sub:frying_oil]; 20 g tomato paste [opt]; 400 g ground beef [req]  
Steps: Heat the {olive oil} in a large pan. / Soften the chopped {onions}. (if onions) / Add the grated {carrots}. (if carrots) / Add the {garlic}. (if garlic) / Add the {ground beef} and brown it, breaking it up. / Stir in the {tomato paste}. (if tomato paste) / Add the {canned tomatoes} and simmer for 30 minutes. / Boil the {pasta} and serve with the sauce.

**Lentil Bolognese** - serves 4, active 20 min, total 50 min, stovetop, savory, main; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 400 g pasta [req]; 400 g canned tomatoes [req]; 1 pcs onions [opt]; 1 pcs carrots [opt]; 2 pcs garlic [opt]; 20 ml olive oil [sub:frying_oil]; 20 g tomato paste [opt]; 150 g red lentils [req]; 300 ml vegetable stock [opt]  
Steps: Heat the {olive oil} in a large pan. / Soften the chopped {onions}. (if onions) / Add the grated {carrots}. (if carrots) / Add the {garlic}. (if garlic) / Stir in the rinsed {red lentils}. / Add the {vegetable stock}. (if vegetable stock) / Stir in the {tomato paste}. (if tomato paste) / Add the {canned tomatoes} and simmer for 30 minutes. / Boil the {pasta} and serve with the sauce.

### Breaded Chicken  
_aliases: breaded chicken, chicken schnitzel, schnitzel, chicken cutlets_

**Chicken Schnitzel** - serves 2, active 25 min, total 25 min, stovetop, savory, main; fits: dairy-free, nut-free  
Items: 300 g chicken breast [req]; 1 pcs eggs [req]; 80 g breadcrumbs [req]; 30 g all-purpose flour [sub:flour]; 60 ml vegetable oil [sub:frying_oil]; 1 pcs lemons [opt]  
Steps: Slice the {chicken breast} horizontally into thin cutlets. / Dust with the {all-purpose flour}, dip in the beaten {eggs}, then coat in the {breadcrumbs}. / Fry in the {vegetable oil} for 3-4 minutes per side until golden and cooked through. / Serve with wedges of the {lemons}. (if lemons)

### Breakfast Burrito  
_aliases: breakfast burrito, breakfast wrap_

**Breakfast Burrito** - serves 1, active 15 min, total 15 min, stovetop, savory, breakfast/main; fits: vegetarian, nut-free  
Items: 1 pcs flour tortillas [sub:tortillas]; 2 pcs eggs [req]; 30 g cheddar cheese [sub:melting_cheese]; 60 g black beans [opt]; 10 g butter [sub:cooking_fat]; 5 ml hot sauce [opt]  
Steps: Scramble the {eggs} in the {butter} over low heat. / Warm the {black beans} in a small pan. (if black beans) / Warm the {flour tortillas} in a dry pan. / Fill with the {eggs} and {cheddar cheese}. / Add the beans. (if black beans) / Add a few drops of {hot sauce}. (if hot sauce) / Roll up tightly and serve.

### Brownies  
_aliases: brownies, brownie, chocolate brownies_

**Chocolate Brownies** - serves 8 (whole batch), active 20 min, total 45 min, oven, sweet, dessert; fits: vegetarian, nut-free  
Items: 120 g butter [req]; 200 g sugar [sub:dry_sugar]; 2 pcs eggs [req]; 70 g all-purpose flour [sub:flour]; 40 g cocoa powder [req]; 100 g dark chocolate [opt]  
Steps: Preheat the oven to 180C and line a 20 cm tin. / Melt the {butter}. / Melt the {dark chocolate} with the {butter}. (if dark chocolate) / Whisk in the {sugar} and {eggs}. / Fold in the {all-purpose flour} and {cocoa powder}. / Pour into the tin and bake for 25 minutes.

### Bruschetta  
_aliases: bruschetta, tomato bruschetta_

**Tomato Bruschetta** - serves 2, active 15 min, total 15 min, stovetop, savory, snack; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 4 pcs bread [req]; 3 pcs tomatoes [sub:fresh_tomato]; 1 pcs garlic [opt]; 5 g basil [opt]; 20 ml olive oil [req]  
Steps: Toast the {bread} in a dry pan until crisp. / Rub the toast with the cut side of the halved {garlic}. (if garlic) / Dice the {tomatoes} and mix with half the {olive oil}, salt and pepper. / Tear in the {basil}. (if basil) / Spoon the {tomatoes} onto the toast and drizzle with the remaining {olive oil}.

### Burrito Bowl  
_aliases: burrito bowl, rice and beans_

**Burrito Bowl** - serves 2, active 15 min, total 30 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 150 g rice [sub:rice_side]; 240 g black beans [sub:canned_beans]; 100 g sweetcorn [opt]; 1 pcs avocados [opt]; 1 pcs tomatoes [opt]; 1 pcs limes [opt]; 2 g ground cumin [opt]; 40 g cheddar cheese [opt]  
Steps: Cook the {rice}. / Warm the {black beans} in a small pan with a splash of water. / Season the beans with the {ground cumin}. (if ground cumin) / Warm the {sweetcorn}. (if sweetcorn) / Divide the {rice} and {black beans} between bowls. / Top with sliced {avocados}. (if avocados) / Top with diced {tomatoes}. (if tomatoes) / Top with grated {cheddar cheese}. (if cheddar cheese) / Squeeze over the {limes}. (if limes)

### Caprese Salad  
_aliases: caprese, caprese salad, insalata caprese_

**Caprese Salad** - serves 2, active 10 min, total 10 min, no_cook, savory, snack/side; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 2 pcs tomatoes [sub:fresh_tomato]; 125 g mozzarella [req]; 10 g basil [opt]; 20 ml olive oil [req]; 10 ml balsamic vinegar [opt]  
Steps: Slice the {tomatoes} and {mozzarella}. / Alternate them on a plate. / Tuck the {basil} leaves between them. (if basil) / Drizzle with the {olive oil} and season. / Finish with a little {balsamic vinegar}. (if balsamic vinegar)

### Carbonara  
_aliases: carbonara, pasta carbonara, spaghetti carbonara_

**Pasta Carbonara** - serves 2, active 20 min, total 20 min, stovetop, savory, main; fits: nut-free  
Items: 200 g pasta [req]; 120 g bacon [req]; 2 pcs eggs [req]; 50 g parmesan [sub:hard_cheese]  
Steps: Boil the {pasta} in salted water. / Fry the chopped {bacon} until crisp. / Whisk the {eggs} with the grated {parmesan} and plenty of black pepper. / Off the heat, toss the drained {pasta} with the {bacon} and the egg mixture, adding a splash of the cooking water, until creamy.

### Chia Pudding  
_aliases: chia pudding, chia seed pudding_

**Chia Pudding** - serves 1, active 5 min, total 245 min (at least 4 hours in the fridge), no_cook, sweet, breakfast/dessert/snack; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 30 g chia seeds [req]; 200 ml milk [sub:milk]; 10 ml maple syrup [sub:liquid_sweetener]; 50 g mixed berries [opt]  
Steps: Stir the {chia seeds}, {milk} and {maple syrup} together in a jar. / Wait 5 minutes and stir again to break up clumps. / Refrigerate for at least 4 hours. / Top with {mixed berries} before serving. (if mixed berries)

### Chicken Noodle Soup  
_aliases: chicken noodle soup, chicken soup_

**Chicken Noodle Soup** - serves 4, active 15 min, total 40 min, stovetop, savory, main; fits: dairy-free, nut-free  
Items: 300 g chicken breast [sub:chicken]; 1200 ml chicken stock [req]; 120 g egg noodles [sub:noodles]; 2 pcs carrots [opt]; 2 pcs celery [opt]; 1 pcs onions [opt]; 5 g parsley [opt]  
Steps: Bring the {chicken stock} to a simmer in a large pot. / Add the diced {onions}. (if onions) / Add the sliced {carrots}. (if carrots) / Add the sliced {celery}. (if celery) / Add the {chicken breast} and poach for 15 minutes until cooked through. / Remove the {chicken breast}, shred it and return it to the pot. / Add the {egg noodles} and cook until tender. / Finish with chopped {parsley}. (if parsley)

### Chickpea Salad  
_aliases: chickpea salad_

**Chickpea Salad** - serves 2, active 10 min, total 10 min, no_cook, savory, main/snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 240 g canned chickpeas [req]; 1 pcs cucumbers [opt]; 2 pcs tomatoes [sub:fresh_tomato]; 1 pcs onions [opt]; 10 g parsley [opt]; 25 ml olive oil [req]; 1 pcs lemons [sub:citrus]  
Steps: Drain and rinse the {canned chickpeas}. / Chop the {tomatoes}. / Dice the {cucumbers}. (if cucumbers) / Finely chop the {onions}. (if onions) / Chop the {parsley}. (if parsley) / Toss with the {olive oil}, juice of the {lemons}, salt and pepper.

### Chili  
_aliases: chili, chilli, chili con carne_

**Chili con Carne** - serves 4, active 20 min, total 60 min, stovetop, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 400 g canned tomatoes [req]; 400 g kidney beans [sub:canned_beans]; 1 pcs onions [opt]; 2 pcs garlic [opt]; 2 g chili flakes [sub:chili]; 3 g ground cumin [opt]; 20 ml vegetable oil [sub:frying_oil]; 500 g ground beef [req]  
Steps: Heat the {vegetable oil} in a large pot. / Soften the chopped {onions}. (if onions) / Add the {garlic}. (if garlic) / Add the {ground beef} and brown it. / Stir in the {chili flakes}. / Stir in the {ground cumin}. (if ground cumin) / Add the {canned tomatoes} and drained {kidney beans}. / Simmer for 40 minutes, stirring now and then.

**Vegetarian Bean Chili** - serves 4, active 20 min, total 60 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 400 g canned tomatoes [req]; 400 g kidney beans [sub:canned_beans]; 1 pcs onions [opt]; 2 pcs garlic [opt]; 2 g chili flakes [sub:chili]; 3 g ground cumin [opt]; 20 ml vegetable oil [sub:frying_oil]; 400 g black beans [sub:canned_beans]; 1 pcs bell peppers [opt]  
Steps: Heat the {vegetable oil} in a large pot. / Soften the chopped {onions}. (if onions) / Add the {garlic}. (if garlic) / Add the diced {bell peppers}. (if bell peppers) / Add the drained {black beans}. / Stir in the {chili flakes}. / Stir in the {ground cumin}. (if ground cumin) / Add the {canned tomatoes} and drained {kidney beans}. / Simmer for 40 minutes, stirring now and then.

### Chocolate Strawberries  
_aliases: chocolate strawberries, chocolate covered strawberries, chocolate dipped strawberries_

**Chocolate Strawberries** - serves 2, active 15 min, total 35 min, stovetop, sweet, dessert/snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 250 g strawberries [req]; 100 g dark chocolate [req]  
Steps: Melt the {dark chocolate} in a bowl over simmering water. / Dip the {strawberries} halfway into the melted {dark chocolate}. / Lay on baking paper and chill for 20 minutes until set.

### Chopped Salad  
_aliases: chopped salad, israeli salad, tomato cucumber salad, cucumber tomato salad_

**Israeli Salad** - serves 2, active 10 min, total 10 min, no_cook, savory, side/snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 2 pcs tomatoes [sub:fresh_tomato]; 2 pcs cucumbers [req]; 1 pcs onions [opt]; 5 g parsley [opt]; 20 ml olive oil [req]; 1 pcs lemons [sub:citrus]  
Steps: Dice the {tomatoes} and {cucumbers} finely. / Finely chop the {onions}. (if onions) / Chop the {parsley}. (if parsley) / Toss with the {olive oil}, juice of the {lemons}, salt and pepper.

### Coleslaw  
_aliases: coleslaw, slaw_

**Coleslaw** - serves 4, active 15 min, total 15 min, no_cook, savory, side; fits: vegetarian, gluten-free, dairy-free, nut-free  
Items: 400 g cabbage [req]; 2 pcs carrots [req]; 80 g mayonnaise [sub:creamy_tuna_binder]; 10 ml white vinegar [opt]; 5 g sugar [opt]  
Steps: Finely shred the {cabbage} and grate the {carrots}. / Mix the {mayonnaise} with salt and pepper. / Stir in the {white vinegar}. (if white vinegar) / Stir in the {sugar}. (if sugar) / Toss the dressing through the vegetables.

### Cookies  
_aliases: cookies, cookie, biscuits_

**Chocolate Chip Cookies** - serves 12 (whole batch), active 20 min, total 35 min, oven, sweet, dessert/snack; fits: vegetarian, nut-free  
Items: 200 g all-purpose flour [sub:flour]; 115 g butter [sub:baking_fat]; 100 g sugar [sub:dry_sugar]; 1 pcs eggs [req]; 3 g baking soda [sub:leavening]; 150 g dark chocolate [req]; 5 ml vanilla extract [opt]  
Steps: Preheat the oven to 180C and line two trays. / Beat the softened {butter} with the {sugar} until creamy, then beat in the {eggs}. / Mix in the {all-purpose flour} and {baking soda}. / Fold in the chopped {dark chocolate}. / Add the {vanilla extract}. (if vanilla extract) / Drop spoonfuls on the trays and bake for 10-12 minutes.

**Oatmeal Raisin Cookies** - serves 12 (whole batch), active 20 min, total 35 min, oven, sweet, dessert/snack; fits: vegetarian, nut-free  
Items: 200 g all-purpose flour [sub:flour]; 115 g butter [sub:baking_fat]; 100 g sugar [sub:dry_sugar]; 1 pcs eggs [req]; 3 g baking soda [sub:leavening]; 120 g rolled oats [req]; 100 g raisins [req]; 2 g ground cinnamon [opt]  
Steps: Preheat the oven to 180C and line two trays. / Beat the softened {butter} with the {sugar} until creamy, then beat in the {eggs}. / Mix in the {all-purpose flour} and {baking soda}. / Fold in the {rolled oats} and {raisins}. / Add the {ground cinnamon}. (if ground cinnamon) / Drop spoonfuls on the trays and bake for 10-12 minutes.

**Peanut Butter Cookies** - serves 12 (whole batch), active 10 min, total 25 min, oven, sweet, dessert/snack; fits: vegetarian, gluten-free, dairy-free  
Items: 250 g peanut butter [req]; 150 g sugar [sub:dry_sugar]; 1 pcs eggs [req]  
Steps: Preheat the oven to 180C and line a tray. / Mix the {peanut butter}, {sugar} and {eggs} into a dough. / Roll into balls, flatten with a fork and bake for 10-12 minutes.

### Couscous  
_aliases: couscous, couscous salad_

**Vegetable Couscous** - serves 2, active 15 min, total 15 min, stovetop, savory, main/side; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 150 g couscous [req]; 200 ml vegetable stock [opt]; 1 pcs cucumbers [opt]; 100 g cherry tomatoes [opt]; 120 g canned chickpeas [opt]; 20 ml olive oil [req]; 1 pcs lemons [opt]; 5 g mint [opt]  
Steps: Bring the {vegetable stock} to the boil (otherwise use boiling water). (if vegetable stock) / Pour the same volume of boiling liquid as couscous over the {couscous}, cover and leave for 5 minutes. / Fluff with a fork and stir in the {olive oil}. / Add the diced {cucumbers}. (if cucumbers) / Add the halved {cherry tomatoes}. (if cherry tomatoes) / Add the drained {canned chickpeas}. (if canned chickpeas) / Squeeze over the {lemons}. (if lemons) / Scatter with chopped {mint}. (if mint)

### Creamy Mushroom Pasta  
_aliases: mushroom pasta, creamy mushroom pasta_

**Creamy Mushroom Pasta** - serves 2, active 20 min, total 20 min, stovetop, savory, main; fits: vegetarian, nut-free, egg-free  
Items: 200 g pasta [req]; 250 g mushrooms [req]; 150 ml heavy cream [req]; 2 pcs garlic [opt]; 20 g butter [sub:cooking_fat]; 30 g parmesan [opt]; 5 g parsley [opt]  
Steps: Boil the {pasta} in salted water. / Fry the sliced {mushrooms} in the {butter} until golden. / Add the {garlic}. (if garlic) / Pour in the {heavy cream} and simmer for 3 minutes. / Toss in the {pasta}. / Stir through the {parmesan}. (if parmesan) / Finish with chopped {parsley}. (if parsley)

### Crepes  
_aliases: crepes, crepe, crêpes_

**Sweet Crepes** - serves 2, active 25 min, total 25 min, stovetop, sweet, breakfast/dessert; fits: vegetarian, nut-free  
Items: 100 g all-purpose flour [sub:flour]; 250 ml milk [sub:milk]; 2 pcs eggs [req]; 20 g butter [sub:cooking_fat]; 20 g sugar [sub:any_sweetener]; 1 pcs lemons [opt]  
Steps: Whisk the {all-purpose flour}, {eggs}, {milk} and a pinch of salt into a thin batter. / Heat a little {butter} in a frying pan. / Pour in a thin layer of batter, swirl and cook 1 minute per side. / Sprinkle with the {sugar}. / Squeeze over the {lemons}. (if lemons) / Fold and serve.

**Ham and Cheese Crepes** - serves 2, active 25 min, total 25 min, stovetop, savory, breakfast/main; fits: nut-free  
Items: 100 g all-purpose flour [sub:flour]; 250 ml milk [sub:milk]; 2 pcs eggs [req]; 20 g butter [sub:cooking_fat]; 80 g ham [req]; 60 g cheddar cheese [sub:melting_cheese]  
Steps: Whisk the {all-purpose flour}, {eggs}, {milk} and a pinch of salt into a thin batter. / Heat a little {butter} in a frying pan. / Pour in a thin layer of batter, swirl and cook 1 minute per side. / Fill each crepe with {ham} and {cheddar cheese}, fold and warm until melted.

### Crumble  
_aliases: crumble, fruit crumble_

**Apple Crumble** - serves 4, active 15 min, total 50 min, oven, sweet, dessert; fits: vegetarian, nut-free, egg-free  
Items: 100 g all-purpose flour [sub:flour]; 80 g butter [req]; 80 g sugar [sub:dry_sugar]; 50 g rolled oats [opt]; 4 pcs apples [req]; 3 g ground cinnamon [opt]  
Steps: Preheat the oven to 190C. / Slice the {apples}, toss with half the {sugar} and place in a dish. / Toss in the {ground cinnamon}. (if ground cinnamon) / Rub the {all-purpose flour}, {butter} and remaining {sugar} into crumbs. / Stir in the {rolled oats}. (if rolled oats) / Scatter over the fruit and bake for 35 minutes until golden.

**Berry Crumble** - serves 4, active 15 min, total 50 min, oven, sweet, dessert; fits: vegetarian, nut-free, egg-free  
Items: 100 g all-purpose flour [sub:flour]; 80 g butter [req]; 80 g sugar [sub:dry_sugar]; 50 g rolled oats [opt]; 400 g mixed berries [sub:berries]  
Steps: Preheat the oven to 190C. / Toss the {mixed berries} with half the {sugar} and place in a dish. / Rub the {all-purpose flour}, {butter} and remaining {sugar} into crumbs. / Stir in the {rolled oats}. (if rolled oats) / Scatter over the fruit and bake for 35 minutes until golden.

### Curry  
_aliases: curry_

**Chickpea Curry** - serves 3, active 15 min, total 35 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 1 pcs onions [opt]; 2 pcs garlic [opt]; 10 g ginger [opt]; 10 g curry powder [sub:curry_spice]; 20 ml vegetable oil [sub:frying_oil]; 200 g rice [opt]; 400 g canned chickpeas [req]; 400 ml coconut milk [sub:curry_liquid]; 200 g canned tomatoes [opt]; 80 g spinach [opt]  
Steps: Cook the {rice}. (if rice) / Heat the {vegetable oil} in a pot. / Soften the chopped {onions}. (if onions) / Add the {garlic}. (if garlic) / Add the grated {ginger}. (if ginger) / Stir in the {curry powder} for 1 minute. / Add the {canned chickpeas} and {coconut milk}. / Add the {canned tomatoes}. (if canned tomatoes) / Simmer for 20 minutes. / Stir in the {spinach} until wilted. (if spinach) / Serve with the {rice}. (if rice)

**Chicken Curry** - serves 3, active 15 min, total 45 min, stovetop, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 1 pcs onions [opt]; 2 pcs garlic [opt]; 10 g ginger [opt]; 10 g curry powder [sub:curry_spice]; 20 ml vegetable oil [sub:frying_oil]; 200 g rice [opt]; 400 g chicken thighs [sub:chicken]; 400 ml coconut milk [sub:curry_liquid]  
Steps: Cook the {rice}. (if rice) / Heat the {vegetable oil} in a pot. / Soften the chopped {onions}. (if onions) / Add the {garlic}. (if garlic) / Add the grated {ginger}. (if ginger) / Stir in the {curry powder} for 1 minute. / Add the diced {chicken thighs} and brown for 5 minutes. / Pour in the {coconut milk} and simmer for 25 minutes until the {chicken thighs} are cooked through. / Serve with the {rice}. (if rice)

**Vegetable Curry** - serves 3, active 15 min, total 40 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 1 pcs onions [opt]; 2 pcs garlic [opt]; 10 g ginger [opt]; 10 g curry powder [sub:curry_spice]; 20 ml vegetable oil [sub:frying_oil]; 200 g rice [opt]; 2 pcs potatoes [req]; 300 g cauliflower [opt]; 100 g frozen peas [opt]; 400 ml coconut milk [sub:curry_liquid]  
Steps: Cook the {rice}. (if rice) / Heat the {vegetable oil} in a pot. / Soften the chopped {onions}. (if onions) / Add the {garlic}. (if garlic) / Add the grated {ginger}. (if ginger) / Stir in the {curry powder} for 1 minute. / Add the diced {potatoes}. / Add the {cauliflower} florets. (if cauliflower) / Pour in the {coconut milk} and simmer for 20 minutes until the {potatoes} are tender. / Stir in the {frozen peas}. (if frozen peas) / Serve with the {rice}. (if rice)

### Dal  
_aliases: dal, dhal, lentil curry, daal_

**Red Lentil Dal** - serves 3, active 10 min, total 35 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 200 g red lentils [req]; 1 pcs onions [opt]; 2 pcs garlic [opt]; 10 g ginger [opt]; 2 g ground turmeric [req]; 2 g ground cumin [opt]; 200 g canned tomatoes [opt]; 20 ml vegetable oil [sub:cooking_fat]  
Steps: Rinse the {red lentils}. / Heat the {vegetable oil} in a pot. / Soften the chopped {onions}. (if onions) / Add the {garlic}. (if garlic) / Add the grated {ginger}. (if ginger) / Stir in the {ground turmeric}. / Stir in the {ground cumin}. (if ground cumin) / Add the {red lentils} and about three times their volume of water. / Add the {canned tomatoes}. (if canned tomatoes) / Simmer for 25 minutes, stirring, until thick; season with salt.

### Egg Salad Sandwich  
_aliases: egg salad sandwich, egg mayo sandwich, egg sandwich_

**Egg Salad Sandwich** - serves 1, active 10 min, total 20 min, stovetop, savory, main/snack; fits: vegetarian, dairy-free, nut-free  
Items: 2 pcs eggs [req]; 25 g mayonnaise [sub:creamy_tuna_binder]; 2 pcs bread [req]; 5 g mustard [opt]; 1 pcs spring onions [opt]  
Steps: Boil the {eggs} for 10 minutes, then cool in cold water and peel. / Mash the {eggs} with the {mayonnaise}, salt and pepper. / Stir in the {mustard}. (if mustard) / Add the sliced {spring onions}. (if spring onions) / Spread between the {bread} slices.

### Energy Balls  
_aliases: energy balls, energy bites, protein balls_

**Peanut Butter Energy Balls** - serves 4, active 15 min, total 25 min, no_cook, sweet, snack/dessert; fits: vegetarian, gluten-free, dairy-free, egg-free  
Items: 100 g rolled oats [req]; 80 g peanut butter [sub:nut_butter]; 40 ml honey [sub:liquid_sweetener]; 40 g dark chocolate [opt]  
Steps: Mix the {rolled oats}, {peanut butter} and {honey}. / Fold in the chopped {dark chocolate}. (if dark chocolate) / Roll into small balls and chill for 10 minutes.

**Date Energy Balls** - serves 4, active 15 min, total 25 min, no_cook, sweet, snack/dessert; fits: vegan, vegetarian, gluten-free, dairy-free, egg-free  
Items: 100 g rolled oats [req]; 150 g dates [req]; 60 g almonds [sub:nut]; 10 g cocoa powder [opt]; 20 g shredded coconut [opt]  
Steps: Blend the {dates}, {almonds} and {rolled oats} into a sticky dough. / Blend in the {cocoa powder}. (if cocoa powder) / Roll the balls in the {shredded coconut}. (if shredded coconut) / Roll into small balls and chill for 10 minutes.

### Falafel  
_aliases: falafel, falafels_

**Falafel** - serves 4, active 40 min, total 760 min (soak the dried chickpeas for 12 hours), stovetop, savory, main/snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 250 g dried chickpeas [req]; 1 pcs onions [req]; 3 pcs garlic [opt]; 20 g parsley [sub:soft_herb]; 4 g ground cumin [req]; 500 ml vegetable oil [req]  
Steps: Soak the {dried chickpeas} in plenty of cold water for 12 hours, then drain well (do not cook them). / Blend the soaked {dried chickpeas} with the {onions}, {parsley}, {ground cumin} and salt into a coarse paste. / Blend in the {garlic}. (if garlic) / Shape into small balls. / Deep-fry in the {vegetable oil} at 175C for 3-4 minutes until deep golden.

### French Toast  
_aliases: french toast, eggy bread_

**Classic French Toast** - serves 2, active 15 min, total 15 min, stovetop, sweet, breakfast; fits: vegetarian, nut-free  
Items: 4 pcs bread [req]; 2 pcs eggs [req]; 120 ml milk [sub:milk]; 2 g ground cinnamon [opt]; 10 g sugar [opt]; 20 g butter [sub:cooking_fat]  
Steps: Whisk the {eggs} and {milk} in a shallow dish. / Whisk in the {ground cinnamon}. (if ground cinnamon) / Whisk in the {sugar}. (if sugar) / Dip the {bread} in the mixture, one slice at a time. / Fry in the {butter} over medium heat until golden on both sides. / Serve warm.

**Banana French Toast** - serves 2, active 15 min, total 15 min, stovetop, sweet, breakfast; fits: vegetarian, nut-free  
Items: 4 pcs bread [req]; 2 pcs eggs [req]; 120 ml milk [sub:milk]; 2 g ground cinnamon [opt]; 10 g sugar [opt]; 20 g butter [sub:cooking_fat]; 1 pcs bananas [req]; 30 ml maple syrup [opt]  
Steps: Whisk the {eggs} and {milk} in a shallow dish. / Whisk in the {ground cinnamon}. (if ground cinnamon) / Whisk in the {sugar}. (if sugar) / Dip the {bread} in the mixture, one slice at a time. / Fry in the {butter} over medium heat until golden on both sides. / Top with the sliced {bananas}. / Drizzle with {maple syrup}. (if maple syrup)

### Fried Rice  
_aliases: fried rice_

**Egg Fried Rice** - serves 2, active 15 min, total 15 min, stovetop, savory, main; fits: vegetarian, dairy-free, nut-free  
Items: 450 g cooked rice [req]; 20 ml soy sauce [req]; 20 ml vegetable oil [sub:frying_oil]; 2 pcs spring onions [opt]; 2 pcs eggs [req]; 80 g frozen peas [opt]; 1 pcs carrots [opt]  
Steps: Heat the {vegetable oil} in a large pan or wok over high heat. / Fry the diced {carrots} for 3 minutes. (if carrots) / Add the {frozen peas}. (if frozen peas) / Push to one side and scramble the {eggs}. / Add the {cooked rice} and stir-fry for 3 minutes, breaking up clumps. / Season with the {soy sauce}. / Scatter with sliced {spring onions}. (if spring onions)

**Vegetable Fried Rice** - serves 2, active 15 min, total 15 min, stovetop, savory, main; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 450 g cooked rice [req]; 20 ml soy sauce [req]; 20 ml vegetable oil [sub:frying_oil]; 2 pcs spring onions [opt]; 1 pcs carrots [req]; 80 g frozen peas [sub:fried_rice_veg]; 1 pcs bell peppers [opt]  
Steps: Heat the {vegetable oil} in a large pan or wok over high heat. / Fry the diced {carrots} for 3 minutes. / Add the diced {bell peppers}. (if bell peppers) / Add the {frozen peas}. / Add the {cooked rice} and stir-fry for 3 minutes, breaking up clumps. / Season with the {soy sauce}. / Scatter with sliced {spring onions}. (if spring onions)

**Chicken Fried Rice** - serves 2, active 15 min, total 15 min, stovetop, savory, main; fits: dairy-free, nut-free, egg-free  
Items: 450 g cooked rice [req]; 20 ml soy sauce [req]; 20 ml vegetable oil [sub:frying_oil]; 2 pcs spring onions [opt]; 200 g chicken breast [sub:chicken]; 1 pcs eggs [opt]; 60 g frozen peas [opt]  
Steps: Heat the {vegetable oil} in a large pan or wok over high heat. / Stir-fry the diced {chicken breast} for 6 minutes until cooked through. / Add the {frozen peas}. (if frozen peas) / Push to one side and scramble the {eggs}. (if eggs) / Add the {cooked rice} and stir-fry for 3 minutes, breaking up clumps. / Season with the {soy sauce}. / Scatter with sliced {spring onions}. (if spring onions)

### Frittata  
_aliases: frittata_

**Spinach and Feta Frittata** - serves 4, active 15 min, total 35 min, oven, savory, breakfast/main; fits: vegetarian, gluten-free, nut-free  
Items: 6 pcs eggs [req]; 15 ml olive oil [sub:cooking_fat]; 50 ml milk [opt]; 100 g spinach [sub:leafy_greens]; 80 g feta cheese [req]  
Steps: Preheat the oven to 190C. / Beat the {eggs} with salt and pepper. / Whisk in the {milk}. (if milk) / Wilt the {spinach} in the pan, then scatter it and the crumbled {feta cheese} evenly. / Grease an ovenproof pan with the {olive oil} and pour in the {eggs}. / Bake for 15-20 minutes until set.

**Potato Frittata** - serves 4, active 15 min, total 45 min, oven, savory, breakfast/main; fits: vegetarian, gluten-free, dairy-free, nut-free  
Items: 6 pcs eggs [req]; 15 ml olive oil [sub:cooking_fat]; 50 ml milk [opt]; 3 pcs potatoes [req]; 1 pcs onions [opt]  
Steps: Preheat the oven to 190C. / Beat the {eggs} with salt and pepper. / Whisk in the {milk}. (if milk) / Slice the {potatoes} thinly and fry gently in the pan for 12 minutes until tender. / Add the sliced {onions}. (if onions) / Grease an ovenproof pan with the {olive oil} and pour in the {eggs}. / Bake for 15-20 minutes until set.

### Fruit Salad  
_aliases: fruit salad, fruit bowl_

**Classic Fruit Salad** - serves 2, active 10 min, total 10 min, no_cook, sweet, dessert/snack/breakfast; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 1 pcs apples [req]; 1 pcs bananas [req]; 150 g strawberries [sub:berries]; 1 pcs oranges [opt]; 1 pcs lemons [opt]  
Steps: Chop the {apples}, {bananas} and {strawberries}. / Segment the {oranges}. (if oranges) / Toss with the juice of the {lemons}. (if lemons) / Serve chilled.

**Tropical Fruit Salad** - serves 2, active 10 min, total 10 min, no_cook, sweet, dessert/snack/breakfast; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 1 pcs mangoes [req]; 1 pcs bananas [req]; 1 pcs oranges [opt]; 1 pcs limes [opt]; 3 g mint [opt]  
Steps: Peel and dice the {mangoes} and slice the {bananas}. / Segment the {oranges}. (if oranges) / Squeeze over the juice of the {limes}. (if limes) / Scatter with torn {mint}. (if mint) / Serve chilled.

### Garlic Pasta  
_aliases: garlic pasta, aglio e olio, spaghetti aglio e olio, garlic and oil pasta_

**Spaghetti Aglio e Olio** - serves 2, active 15 min, total 15 min, stovetop, savory, main; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 200 g pasta [req]; 4 pcs garlic [req]; 50 ml olive oil [req]; 1 g chili flakes [opt]; 10 g parsley [opt]  
Steps: Boil the {pasta} in salted water until al dente. / Gently fry the thinly sliced {garlic} in the {olive oil} until pale golden. / Add the {chili flakes}. (if chili flakes) / Toss the drained {pasta} in the flavoured oil with a splash of the cooking water. / Finish with chopped {parsley}. (if parsley)

### Garlic Shrimp  
_aliases: garlic shrimp, garlic butter shrimp, gambas al ajillo, garlic prawns_

**Garlic Butter Shrimp** - serves 2, active 15 min, total 15 min, stovetop, savory, main/snack; fits: gluten-free, nut-free, egg-free  
Items: 300 g shrimp [req]; 4 pcs garlic [req]; 30 g butter [sub:cooking_fat]; 1 g chili flakes [opt]; 1 pcs lemons [opt]; 5 g parsley [opt]  
Steps: Melt the {butter} in a pan over medium heat. / Add the sliced {garlic} and cook for 1 minute. / Add the {chili flakes}. (if chili flakes) / Add the {shrimp} and cook for 2 minutes per side until pink. / Squeeze over the {lemons}. (if lemons) / Scatter with chopped {parsley}. (if parsley)

### Granola  
_aliases: granola, homemade granola_

**Homemade Granola** - serves 8 (whole batch), active 10 min, total 40 min, oven, sweet, breakfast/snack; fits: vegetarian, gluten-free, dairy-free, egg-free  
Items: 300 g rolled oats [req]; 80 ml honey [sub:liquid_sweetener]; 50 ml vegetable oil [sub:frying_oil]; 80 g almonds [sub:nut]; 60 g raisins [opt]; 3 g ground cinnamon [opt]  
Steps: Preheat the oven to 160C. / Mix the {rolled oats} and chopped {almonds} in a bowl. / Add the {ground cinnamon}. (if ground cinnamon) / Warm the {honey} with the {vegetable oil} and stir into the {rolled oats}. / Spread on a lined tray and bake for 25 minutes, stirring halfway. / Stir in the {raisins} once cooled. (if raisins)

### Greek Salad  
_aliases: greek salad, horiatiki_

**Greek Salad** - serves 2, active 10 min, total 10 min, no_cook, savory, main/snack/side; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 2 pcs tomatoes [sub:fresh_tomato]; 1 pcs cucumbers [req]; 100 g feta cheese [req]; 1 pcs onions [opt]; 1 pcs bell peppers [opt]; 1 g dried oregano [opt]; 30 ml olive oil [req]  
Steps: Chop the {tomatoes} and {cucumbers} into chunks. / Thinly slice the {onions}. (if onions) / Slice the {bell peppers}. (if bell peppers) / Place in a bowl and top with the {feta cheese}. / Sprinkle with {dried oregano}. (if dried oregano) / Dress with the {olive oil}, salt and pepper.

### Grilled Cheese  
_aliases: grilled cheese, grilled cheese sandwich, cheese toastie, toastie_

**Classic Grilled Cheese** - serves 1, active 10 min, total 10 min, stovetop, savory, main/snack; fits: vegetarian, nut-free, egg-free  
Items: 2 pcs bread [req]; 60 g cheddar cheese [sub:melting_cheese]; 15 g butter [sub:cooking_fat]  
Steps: Spread the {butter} on the outside of the {bread} slices. / Put the {cheddar cheese} between the slices. / Fry in a pan over medium heat for 3 minutes per side until golden and melted.

**Tomato Grilled Cheese** - serves 1, active 10 min, total 10 min, stovetop, savory, main/snack; fits: vegetarian, nut-free, egg-free  
Items: 2 pcs bread [req]; 60 g cheddar cheese [sub:melting_cheese]; 15 g butter [sub:cooking_fat]; 1 pcs tomatoes [sub:fresh_tomato]  
Steps: Spread the {butter} on the outside of the {bread} slices. / Put the {cheddar cheese} between the slices. / Add the sliced {tomatoes} on top of the {cheddar cheese}. / Fry in a pan over medium heat for 3 minutes per side until golden and melted.

**Ham and Cheese Toastie** - serves 1, active 10 min, total 10 min, stovetop, savory, main/snack; fits: nut-free, egg-free  
Items: 2 pcs bread [req]; 60 g cheddar cheese [sub:melting_cheese]; 15 g butter [sub:cooking_fat]; 50 g ham [req]  
Steps: Spread the {butter} on the outside of the {bread} slices. / Put the {cheddar cheese} between the slices. / Add the {ham} on top of the {cheddar cheese}. / Fry in a pan over medium heat for 3 minutes per side until golden and melted.

### Guacamole  
_aliases: guacamole, guac_

**Guacamole** - serves 2, active 10 min, total 10 min, no_cook, savory, snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 2 pcs avocados [req]; 1 pcs limes [sub:citrus]; 1 pcs onions [opt]; 1 pcs tomatoes [opt]; 5 g cilantro [opt]; 1 pcs chili peppers [opt]  
Steps: Mash the {avocados} in a bowl. / Finely chop the {onions} and add. (if onions) / Dice the {tomatoes} and add. (if tomatoes) / Finely chop the {chili peppers} and add. (if chili peppers) / Chop the {cilantro} and stir through. (if cilantro) / Season with the juice of the {limes} and salt.

### Hummus  
_aliases: hummus, houmous, humus_

**Classic Hummus** - serves 4, active 10 min, total 10 min, no_cook, savory, snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 400 g canned chickpeas [req]; 60 g tahini [req]; 1 pcs lemons [sub:citrus]; 1 pcs garlic [opt]; 30 ml olive oil [opt]; 1 g ground cumin [opt]  
Steps: Drain the {canned chickpeas}, keeping a little of the liquid. / Blend the {canned chickpeas} with the {tahini} and the juice of the {lemons}. / Add the {garlic}. (if garlic) / Add the {ground cumin}. (if ground cumin) / Add a splash of water and blend until creamy; season with salt. / Drizzle with the {olive oil} to serve. (if olive oil)

**Roasted Red Pepper Hummus** - serves 4, active 15 min, total 40 min, oven, savory, snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 400 g canned chickpeas [req]; 60 g tahini [req]; 1 pcs lemons [sub:citrus]; 1 pcs garlic [opt]; 30 ml olive oil [opt]; 1 g ground cumin [opt]; 1 pcs bell peppers [req]  
Steps: Drain the {canned chickpeas}, keeping a little of the liquid. / Blend the {canned chickpeas} with the {tahini} and the juice of the {lemons}. / Add the {garlic}. (if garlic) / Add the {ground cumin}. (if ground cumin) / Roast the {bell peppers} at 220C for 25 minutes, peel and blend them in. / Add a splash of water and blend until creamy; season with salt. / Drizzle with the {olive oil} to serve. (if olive oil)

### Lentil Soup  
_aliases: lentil soup_

**Lentil Soup** - serves 4, active 15 min, total 45 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 250 g red lentils [req]; 2 pcs carrots [opt]; 1 pcs onions [opt]; 1 pcs celery [opt]; 2 pcs garlic [opt]; 1000 ml vegetable stock [sub:stock]; 3 g ground cumin [opt]; 20 ml olive oil [sub:cooking_fat]; 1 pcs lemons [opt]  
Steps: Heat the {olive oil} in a pot. / Soften the chopped {onions}. (if onions) / Add the diced {carrots}. (if carrots) / Add the diced {celery}. (if celery) / Add the {garlic}. (if garlic) / Add the {red lentils} and {vegetable stock}. / Stir in the {ground cumin}. (if ground cumin) / Simmer for 30 minutes until the {red lentils} are soft, then season. / Finish with a squeeze of the {lemons}. (if lemons)

### Mac and Cheese  
_aliases: mac and cheese, macaroni and cheese, mac n cheese, mac & cheese_

**Stovetop Mac and Cheese** - serves 2, active 25 min, total 25 min, stovetop, savory, main; fits: vegetarian, nut-free, egg-free  
Items: 200 g pasta [req]; 150 g cheddar cheese [sub:melting_cheese]; 300 ml milk [sub:milk]; 30 g butter [req]; 20 g all-purpose flour [sub:flour]  
Steps: Boil the {pasta} until tender and drain. / Melt the {butter}, stir in the {all-purpose flour} and cook for 1 minute. / Gradually whisk in the {milk} and simmer until thick. / Stir in the {cheddar cheese} until melted. / Mix the sauce with the {pasta}. / Serve hot.

**Baked Mac and Cheese** - serves 2, active 25 min, total 50 min, oven, savory, main; fits: vegetarian, nut-free, egg-free  
Items: 200 g pasta [req]; 150 g cheddar cheese [sub:melting_cheese]; 300 ml milk [sub:milk]; 30 g butter [req]; 20 g all-purpose flour [sub:flour]; 30 g breadcrumbs [opt]  
Steps: Boil the {pasta} until tender and drain. / Melt the {butter}, stir in the {all-purpose flour} and cook for 1 minute. / Gradually whisk in the {milk} and simmer until thick. / Stir in the {cheddar cheese} until melted. / Mix the sauce with the {pasta}. / Transfer to a baking dish. / Scatter the {breadcrumbs} over the top. (if breadcrumbs) / Bake at 190C for 20 minutes until bubbling.

### Meatballs  
_aliases: meatballs, meatballs in tomato sauce_

**Meatballs in Tomato Sauce** - serves 4, active 25 min, total 45 min, stovetop, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 500 g ground beef [req]; 50 g breadcrumbs [opt]; 1 pcs eggs [opt]; 1 pcs onions [opt]; 2 pcs garlic [opt]; 800 g canned tomatoes [req]; 20 ml olive oil [sub:frying_oil]; 30 g parmesan [opt]  
Steps: Mix the {ground beef} with salt and pepper. / Mix in the {breadcrumbs}. (if breadcrumbs) / Mix in the beaten {eggs}. (if eggs) / Mix in the grated {parmesan}. (if parmesan) / Shape into walnut-sized balls. / Brown the meatballs in the {olive oil} and set aside. / Soften the chopped {onions} in the same pan. (if onions) / Add the {garlic}. (if garlic) / Add the {canned tomatoes}, return the meatballs and simmer for 20 minutes.

### Muffins  
_aliases: muffins, muffin_

**Blueberry Muffins** - serves 12 (whole batch), active 15 min, total 40 min, oven, sweet, breakfast/dessert/snack; fits: vegetarian, nut-free  
Items: 250 g all-purpose flour [sub:flour]; 120 g sugar [sub:dry_sugar]; 2 pcs eggs [req]; 200 ml milk [sub:milk]; 80 ml vegetable oil [sub:baking_fat]; 10 g baking powder [req]; 150 g blueberries [sub:berries]  
Steps: Preheat the oven to 190C and line a muffin tin. / Mix the {all-purpose flour}, {sugar} and {baking powder}. / Whisk the {eggs}, {milk} and {vegetable oil} and stir into the dry ingredients until just combined. / Fold in the {blueberries}. / Divide between the cases and bake for 20-22 minutes.

**Banana Muffins** - serves 12 (whole batch), active 15 min, total 40 min, oven, sweet, breakfast/dessert/snack; fits: vegetarian, nut-free  
Items: 250 g all-purpose flour [sub:flour]; 120 g sugar [sub:dry_sugar]; 2 pcs eggs [req]; 200 ml milk [sub:milk]; 80 ml vegetable oil [sub:baking_fat]; 10 g baking powder [req]; 2 pcs bananas [req]  
Steps: Preheat the oven to 190C and line a muffin tin. / Mix the {all-purpose flour}, {sugar} and {baking powder}. / Whisk the {eggs}, {milk} and {vegetable oil} and stir into the dry ingredients until just combined. / Fold in the mashed {bananas}. / Divide between the cases and bake for 20-22 minutes.

### Mug Cake  
_aliases: mug cake, microwave cake_

**Chocolate Mug Cake** - serves 1, active 5 min, total 5 min, microwave, sweet, dessert; fits: vegetarian, nut-free, egg-free  
Items: 30 g all-purpose flour [sub:flour]; 25 g sugar [sub:dry_sugar]; 10 g cocoa powder [req]; 45 ml milk [sub:milk]; 15 ml vegetable oil [sub:baking_fat]; 1 g baking powder [opt]  
Steps: Mix the {all-purpose flour}, {sugar} and {cocoa powder} in a large mug. / Add the {baking powder}. (if baking powder) / Stir in the {milk} and {vegetable oil} until smooth. / Microwave on high for 70-90 seconds.

### Noodles  
_aliases: noodles, stir-fried noodles_

**Peanut Noodles** - serves 2, active 15 min, total 20 min, stovetop, savory, main; fits: vegetarian, dairy-free, egg-free  
Items: 200 g rice noodles [sub:noodles]; 60 g peanut butter [req]; 30 ml soy sauce [req]; 1 pcs limes [opt]; 2 pcs spring onions [opt]; 10 ml honey [sub:any_sweetener]  
Steps: Cook the {rice noodles} according to the packet and drain. / Whisk the {peanut butter}, {soy sauce}, {honey} and a splash of hot water into a smooth sauce. / Toss the noodles in the sauce. / Squeeze over the {limes}. (if limes) / Top with sliced {spring onions}. (if spring onions)

**Garlic Soy Noodles** - serves 2, active 15 min, total 20 min, stovetop, savory, main; fits: vegetarian, dairy-free, nut-free  
Items: 200 g egg noodles [sub:noodles]; 30 ml soy sauce [req]; 3 pcs garlic [req]; 15 ml vegetable oil [sub:frying_oil]; 5 ml sesame oil [opt]; 2 pcs spring onions [opt]  
Steps: Cook the {egg noodles} and drain. / Fry the minced {garlic} in the {vegetable oil} for 1 minute. / Add the noodles and {soy sauce} and toss for 2 minutes. / Drizzle with the {sesame oil}. (if sesame oil) / Top with sliced {spring onions}. (if spring onions)

### Oatmeal  
_aliases: oatmeal, porridge, hot oatmeal_

**Banana Oatmeal** - serves 1, active 10 min, total 10 min, stovetop, sweet, breakfast; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 50 g rolled oats [req]; 250 ml milk [sub:milk]; 1 pcs bananas [req]; 10 ml honey [opt]  
Steps: Put the {rolled oats} and {milk} in a small pan. / Bring to a simmer and cook for 5 minutes, stirring, until creamy. / Top with the sliced {bananas}. / Drizzle with {honey}. (if honey)

**Apple Cinnamon Oatmeal** - serves 1, active 10 min, total 10 min, stovetop, sweet, breakfast; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 50 g rolled oats [req]; 250 ml milk [sub:milk]; 1 pcs apples [req]; 2 g ground cinnamon [req]; 10 g brown sugar [opt]  
Steps: Put the {rolled oats} and {milk} in a small pan. / Bring to a simmer and cook for 5 minutes, stirring, until creamy. / Stir in the grated {apples} and {ground cinnamon} and cook 2 minutes more. / Sprinkle with {brown sugar}. (if brown sugar)

### Omelette  
_aliases: omelette, omelet, omelettes_

**Plain Omelette** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/main; fits: vegetarian, gluten-free, nut-free  
Items: 3 pcs eggs [req]; 10 g butter [sub:cooking_fat]  
Steps: Beat the {eggs} with a pinch of salt and pepper. / Heat the {butter} in a non-stick pan over medium heat. / Pour in the {eggs} and cook gently, pulling the edges in, until almost set. / Fold the omelette in half and serve.

**Cheese Omelette** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/main; fits: vegetarian, gluten-free, nut-free  
Items: 3 pcs eggs [req]; 10 g butter [sub:cooking_fat]; 30 g cheddar cheese [sub:melting_cheese]  
Steps: Beat the {eggs} with a pinch of salt and pepper. / Heat the {butter} in a non-stick pan over medium heat. / Pour in the {eggs} and cook gently, pulling the edges in, until almost set. / Sprinkle the {cheddar cheese} over one half. / Fold the omelette in half and serve.

**Spinach Omelette** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/main; fits: vegetarian, gluten-free, nut-free  
Items: 3 pcs eggs [req]; 10 g butter [sub:cooking_fat]; 40 g spinach [sub:leafy_greens]; 30 g feta cheese [opt]  
Steps: Beat the {eggs} with a pinch of salt and pepper. / Wilt the {spinach} in the pan for 1 minute, then set aside. / Heat the {butter} in a non-stick pan over medium heat. / Pour in the {eggs} and cook gently, pulling the edges in, until almost set. / Scatter the wilted {spinach} over one half. / Crumble the {feta cheese} on top. (if feta cheese) / Fold the omelette in half and serve.

**Mushroom Omelette** - serves 1, active 15 min, total 15 min, stovetop, savory, breakfast/main; fits: vegetarian, gluten-free, nut-free  
Items: 3 pcs eggs [req]; 10 g butter [sub:cooking_fat]; 80 g mushrooms [req]; 20 g cheddar cheese [opt]  
Steps: Beat the {eggs} with a pinch of salt and pepper. / Slice the {mushrooms} and fry them in a little of the fat for 4 minutes, then set aside. / Heat the {butter} in a non-stick pan over medium heat. / Pour in the {eggs} and cook gently, pulling the edges in, until almost set. / Spoon the {mushrooms} over one half. / Add the {cheddar cheese}. (if cheddar cheese) / Fold the omelette in half and serve.

**Ham and Cheese Omelette** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/main; fits: gluten-free, nut-free  
Items: 3 pcs eggs [req]; 10 g butter [sub:cooking_fat]; 50 g ham [req]; 30 g cheddar cheese [sub:melting_cheese]  
Steps: Beat the {eggs} with a pinch of salt and pepper. / Heat the {butter} in a non-stick pan over medium heat. / Pour in the {eggs} and cook gently, pulling the edges in, until almost set. / Scatter the {ham}, chopped, and the {cheddar cheese} over one half. / Fold the omelette in half and serve.

**Tomato Herb Omelette** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/main; fits: vegetarian, gluten-free, nut-free  
Items: 3 pcs eggs [req]; 10 g butter [sub:cooking_fat]; 1 pcs tomatoes [sub:fresh_tomato]; 5 g parsley [sub:soft_herb]  
Steps: Beat the {eggs} with a pinch of salt and pepper. / Dice the {tomatoes} and chop the {parsley}. / Heat the {butter} in a non-stick pan over medium heat. / Pour in the {eggs} and cook gently, pulling the edges in, until almost set. / Scatter the {tomatoes} and herbs over one half. / Fold the omelette in half and serve.

### Overnight Oats  
_aliases: overnight oats, overnight oatmeal_

**Classic Overnight Oats** - serves 1, active 5 min, total 485 min (overnight in the fridge (at least 8 hours)), no_cook, sweet, breakfast; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 50 g rolled oats [req]; 120 ml milk [sub:milk]; 60 g plain yogurt [opt]; 15 ml honey [sub:liquid_sweetener]  
Steps: Mix the {rolled oats}, {milk} and {honey} in a jar. / Stir in the {plain yogurt}. (if plain yogurt) / Cover and refrigerate overnight. / Stir and serve cold.

**Peanut Butter Overnight Oats** - serves 1, active 5 min, total 485 min (overnight in the fridge (at least 8 hours)), no_cook, sweet, breakfast; fits: vegetarian, gluten-free, egg-free  
Items: 50 g rolled oats [req]; 120 ml milk [sub:milk]; 60 g plain yogurt [opt]; 15 ml honey [sub:liquid_sweetener]; 20 g peanut butter [req]; 1 pcs bananas [opt]  
Steps: Mix the {rolled oats}, {milk} and {honey} in a jar. / Stir in the {plain yogurt}. (if plain yogurt) / Swirl in the {peanut butter}. / Cover and refrigerate overnight. / Stir and serve cold. / Top with sliced {bananas}. (if bananas)

**Berry Overnight Oats** - serves 1, active 5 min, total 485 min (overnight in the fridge (at least 8 hours)), no_cook, sweet, breakfast; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 50 g rolled oats [req]; 120 ml milk [sub:milk]; 60 g plain yogurt [opt]; 15 ml honey [sub:liquid_sweetener]; 80 g mixed berries [sub:berries]; 10 g chia seeds [opt]  
Steps: Mix the {rolled oats}, {milk} and {honey} in a jar. / Stir in the {plain yogurt}. (if plain yogurt) / Fold in the {mixed berries}. / Add the {chia seeds}. (if chia seeds) / Cover and refrigerate overnight. / Stir and serve cold.

### Pancakes  
_aliases: pancakes, pancake, american pancakes_

**Classic Pancakes** - serves 2, active 20 min, total 20 min, stovetop, sweet, breakfast/dessert; fits: vegetarian, nut-free  
Items: 150 g all-purpose flour [sub:flour]; 250 ml milk [sub:milk]; 1 pcs eggs [req]; 20 g sugar [sub:any_sweetener]; 8 g baking powder [req]; 20 g butter [sub:cooking_fat]  
Steps: Whisk the {all-purpose flour}, {sugar}, {baking powder} and a pinch of salt in a bowl. / Add the {milk} and {eggs} and whisk into a smooth batter. / Heat a little {butter} in a frying pan over medium heat. / Pour in small ladles of batter and cook 1-2 minutes per side until golden.

**Banana Pancakes** - serves 2, active 20 min, total 20 min, stovetop, sweet, breakfast/dessert; fits: vegetarian, nut-free  
Items: 150 g all-purpose flour [sub:flour]; 250 ml milk [sub:milk]; 1 pcs eggs [req]; 20 g sugar [sub:any_sweetener]; 8 g baking powder [req]; 20 g butter [sub:cooking_fat]; 1 pcs bananas [req]  
Steps: Whisk the {all-purpose flour}, {sugar}, {baking powder} and a pinch of salt in a bowl. / Add the {milk} and {eggs} and whisk into a smooth batter. / Mash the {bananas} and stir them into the batter. / Heat a little {butter} in a frying pan over medium heat. / Pour in small ladles of batter and cook 1-2 minutes per side until golden.

**Blueberry Pancakes** - serves 2, active 20 min, total 20 min, stovetop, sweet, breakfast/dessert; fits: vegetarian, nut-free  
Items: 150 g all-purpose flour [sub:flour]; 250 ml milk [sub:milk]; 1 pcs eggs [req]; 20 g sugar [sub:any_sweetener]; 8 g baking powder [req]; 20 g butter [sub:cooking_fat]; 100 g blueberries [sub:berries]  
Steps: Whisk the {all-purpose flour}, {sugar}, {baking powder} and a pinch of salt in a bowl. / Add the {milk} and {eggs} and whisk into a smooth batter. / Fold the {blueberries} into the batter. / Heat a little {butter} in a frying pan over medium heat. / Pour in small ladles of batter and cook 1-2 minutes per side until golden.

### Pasta Salad  
_aliases: pasta salad, cold pasta salad_

**Pasta Salad** - serves 3, active 15 min, total 25 min, stovetop, savory, main/side; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 200 g pasta [req]; 150 g cherry tomatoes [sub:fresh_tomato]; 1 pcs cucumbers [opt]; 80 g feta cheese [opt]; 1 pcs bell peppers [opt]; 40 ml olive oil [req]; 15 ml white vinegar [sub:salad_acid]  
Steps: Boil the {pasta} in salted water until al dente, then rinse under cold water. / Halve the {cherry tomatoes}. / Dice the {cucumbers}. (if cucumbers) / Dice the {bell peppers}. (if bell peppers) / Whisk the {olive oil} with the {white vinegar}, salt and pepper. / Toss everything together. / Crumble the {feta cheese} on top. (if feta cheese)

### Peanut Butter Sandwich  
_aliases: peanut butter sandwich, pb sandwich_

**Peanut Butter Banana Sandwich** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack; fits: vegan, vegetarian, dairy-free, egg-free  
Items: 2 pcs bread [req]; 30 g peanut butter [req]; 1 pcs bananas [req]; 10 ml honey [opt]  
Steps: Spread the {peanut butter} on the {bread} slices. / Slice the {bananas} over one slice. / Drizzle with {honey}. (if honey) / Close the sandwich and cut in half.

**Peanut Butter and Jelly Sandwich** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack; fits: vegan, vegetarian, dairy-free, egg-free  
Items: 2 pcs bread [req]; 30 g peanut butter [req]; 25 g jam [req]  
Steps: Spread the {peanut butter} on the {bread} slices. / Spread the {jam} on the other slice. / Close the sandwich and cut in half.

### Pesto Pasta  
_aliases: pesto pasta, pasta with pesto, pasta pesto_

**Pesto Pasta** - serves 2, active 15 min, total 15 min, stovetop, savory, main; fits: vegetarian, egg-free  
Items: 200 g pasta [req]; 80 g pesto [req]; 20 g parmesan [opt]; 100 g cherry tomatoes [opt]  
Steps: Boil the {pasta} in salted water until al dente. / Drain, keeping a splash of the water, and toss with the {pesto}. / Add the halved {cherry tomatoes}. (if cherry tomatoes) / Top with grated {parmesan}. (if parmesan)

**Chicken Pesto Pasta** - serves 2, active 25 min, total 25 min, stovetop, savory, main; fits: egg-free  
Items: 200 g pasta [req]; 80 g pesto [req]; 20 g parmesan [opt]; 100 g cherry tomatoes [opt]; 200 g chicken breast [sub:chicken]; 10 ml olive oil [sub:frying_oil]  
Steps: Boil the {pasta} in salted water until al dente. / Meanwhile slice the {chicken breast} and fry in the {olive oil} for 8 minutes until cooked through. / Drain, keeping a splash of the water, and toss with the {pesto}. / Add the halved {cherry tomatoes}. (if cherry tomatoes) / Top with grated {parmesan}. (if parmesan)

### Pizza  
_aliases: pizza, homemade pizza_

**Margherita Pizza** - serves 2, active 30 min, total 120 min (1 hour for the dough to rise), oven, savory, main; fits: vegetarian, nut-free, egg-free  
Items: 125 g mozzarella [sub:melting_cheese]; 5 g basil [opt]; 250 g all-purpose flour [req]; 5 g dry yeast [req]; 15 ml olive oil [opt]; 150 g canned tomatoes [sub:tomato_base]  
Steps: Mix the {all-purpose flour}, {dry yeast}, a pinch of salt and enough warm water (about 2/3 of the flour weight) into a soft dough. / Knead in the {olive oil}. (if olive oil) / Knead 8 minutes, cover and leave to rise for 1 hour. / Preheat the oven to 250C. / Stretch the dough thin, spread with the {canned tomatoes} and top with torn {mozzarella}. / Bake for 10-12 minutes until blistered. / Top with {basil}. (if basil)

**Pita Pizza** - serves 2, active 10 min, total 20 min, oven, savory, main; fits: vegetarian, nut-free, egg-free  
Items: 125 g mozzarella [sub:melting_cheese]; 5 g basil [opt]; 2 pcs pita bread [req]; 30 g tomato paste [sub:tomato_base]; 1 g dried oregano [opt]  
Steps: Preheat the oven to 220C. / Spread the {pita bread} with the {tomato paste}. / Top with the {mozzarella}. / Sprinkle with {dried oregano}. (if dried oregano) / Bake for 8-10 minutes until the {mozzarella} bubbles. / Top with {basil}. (if basil)

### Potato Soup  
_aliases: potato soup_

**Potato Soup** - serves 4, active 15 min, total 40 min, stovetop, savory, main; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 5 pcs potatoes [req]; 1 pcs onions [opt]; 1000 ml vegetable stock [sub:stock]; 200 ml milk [opt]; 30 g butter [sub:cooking_fat]; 2 pcs spring onions [opt]  
Steps: Melt the {butter} in a pot. / Soften the chopped {onions}. (if onions) / Add the peeled, diced {potatoes} and {vegetable stock}. / Simmer for 20 minutes until the {potatoes} are soft. / Blend until smooth. / Stir in the {milk}. (if milk) / Top with sliced {spring onions}. (if spring onions)

### Potatoes  
_aliases: potatoes, potato side_

**Mashed Potatoes** - serves 3, active 15 min, total 30 min, stovetop, savory, side; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 5 pcs potatoes [req]; 50 g butter [sub:cooking_fat]; 150 ml milk [sub:milk]  
Steps: Peel and chop the {potatoes}. / Boil in salted water until tender, about 15 minutes. / Drain and mash with the {butter} and warm {milk}; season.

**Roast Potatoes** - serves 3, active 15 min, total 50 min, oven, savory, side; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 5 pcs potatoes [req]; 30 ml olive oil [sub:frying_oil]; 3 pcs garlic [opt]; 1 g dried thyme [opt]  
Steps: Preheat the oven to 210C. / Cut the {potatoes} into chunks and toss with the {olive oil}, salt and pepper. / Add the whole {garlic} cloves. (if garlic) / Sprinkle with {dried thyme}. (if dried thyme) / Roast for 40 minutes, turning once, until crisp.

**Potato Pancakes** - serves 2, active 30 min, total 35 min, stovetop, savory, side; fits: vegetarian, dairy-free, nut-free  
Items: 5 pcs potatoes [req]; 1 pcs onions [opt]; 1 pcs eggs [req]; 20 g all-purpose flour [sub:flour]; 60 ml vegetable oil [sub:frying_oil]  
Steps: Grate the {potatoes}, squeeze out the liquid. / Grate in the {onions}. (if onions) / Mix with the beaten {eggs}, {all-purpose flour} and salt. / Fry spoonfuls in the {vegetable oil} for 3-4 minutes per side until crisp and golden.

**Baked Potato with Cheese** - serves 2, active 10 min, total 70 min, oven, savory, main/side; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 2 pcs potatoes [req]; 60 g cheddar cheese [sub:melting_cheese]; 20 g butter [opt]; 40 g sour cream [opt]  
Steps: Preheat the oven to 200C. / Prick the {potatoes} and bake for 60 minutes until soft. / Split open and fill with the {cheddar cheese}. / Add the {butter}. (if butter) / Top with the {sour cream}. (if sour cream)

### Pumpkin Soup  
_aliases: pumpkin soup, butternut squash soup, squash soup_

**Pumpkin Soup** - serves 4, active 15 min, total 40 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 800 g pumpkin [req]; 1 pcs onions [opt]; 800 ml vegetable stock [sub:stock]; 100 ml coconut milk [opt]; 20 ml olive oil [sub:cooking_fat]; 1 g ground nutmeg [opt]  
Steps: Heat the {olive oil} in a pot. / Soften the chopped {onions}. (if onions) / Add the cubed {pumpkin} and {vegetable stock}. / Simmer for 20 minutes until soft, then blend until smooth. / Stir in the {coconut milk}. (if coconut milk) / Season with {ground nutmeg}. (if ground nutmeg)

### Quesadilla  
_aliases: quesadilla, quesadillas_

**Cheese Quesadilla** - serves 1, active 10 min, total 10 min, stovetop, savory, main/snack; fits: vegetarian, nut-free, egg-free  
Items: 2 pcs flour tortillas [sub:tortillas]; 60 g cheddar cheese [sub:melting_cheese]  
Steps: Lay half of the {flour tortillas} in a dry pan and cover with the {cheddar cheese}. / Top with the remaining {flour tortillas}. / Cook over medium heat for 2-3 minutes per side until crisp and melted, then cut into wedges.

**Chicken Quesadilla** - serves 1, active 20 min, total 20 min, stovetop, savory, main/snack; fits: nut-free, egg-free  
Items: 2 pcs flour tortillas [sub:tortillas]; 60 g cheddar cheese [sub:melting_cheese]; 100 g chicken breast [sub:chicken]; 10 ml vegetable oil [sub:frying_oil]; 1 pcs bell peppers [opt]  
Steps: Slice the {chicken breast} and fry in the {vegetable oil} until cooked through. / Add the sliced {bell peppers} for the last 3 minutes. (if bell peppers) / Lay half of the {flour tortillas} in a dry pan and cover with the {cheddar cheese}. / Scatter the {chicken breast} over the {cheddar cheese}. / Top with the remaining {flour tortillas}. / Cook over medium heat for 2-3 minutes per side until crisp and melted, then cut into wedges.

**Black Bean Quesadilla** - serves 1, active 10 min, total 10 min, stovetop, savory, main/snack; fits: vegetarian, nut-free, egg-free  
Items: 2 pcs flour tortillas [sub:tortillas]; 60 g cheddar cheese [sub:melting_cheese]; 100 g black beans [sub:canned_beans]; 50 g sweetcorn [opt]; 1 g ground cumin [opt]  
Steps: Roughly mash the {black beans}. / Season with {ground cumin}. (if ground cumin) / Lay half of the {flour tortillas} in a dry pan and cover with the {cheddar cheese}. / Spread the {black beans} over the {cheddar cheese}. / Add the {sweetcorn}. (if sweetcorn) / Top with the remaining {flour tortillas}. / Cook over medium heat for 2-3 minutes per side until crisp and melted, then cut into wedges.

### Quinoa Salad  
_aliases: quinoa salad, quinoa bowl_

**Quinoa Salad** - serves 2, active 15 min, total 30 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 150 g quinoa [req]; 1 pcs cucumbers [opt]; 150 g cherry tomatoes [sub:fresh_tomato]; 120 g canned chickpeas [opt]; 60 g feta cheese [opt]; 25 ml olive oil [req]; 1 pcs lemons [sub:citrus]; 10 g parsley [opt]  
Steps: Rinse the {quinoa} and simmer in twice its volume of water for 15 minutes, then cool. / Halve the {cherry tomatoes}. / Dice the {cucumbers}. (if cucumbers) / Drain the {canned chickpeas}. (if canned chickpeas) / Chop the {parsley}. (if parsley) / Toss everything with the {olive oil}, juice of the {lemons}, salt and pepper. / Crumble the {feta cheese} over the top. (if feta cheese)

### Ratatouille  
_aliases: ratatouille_

**Ratatouille** - serves 4, active 25 min, total 60 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 1 pcs eggplant [req]; 2 pcs zucchini [req]; 1 pcs bell peppers [req]; 400 g canned tomatoes [sub:tomato_base]; 1 pcs onions [opt]; 2 pcs garlic [opt]; 40 ml olive oil [req]; 5 g basil [opt]  
Steps: Dice the {eggplant}, {zucchini} and {bell peppers}. / Heat the {olive oil} in a large pan. / Soften the chopped {onions}. (if onions) / Add the {garlic}. (if garlic) / Add the vegetables and cook for 10 minutes. / Add the {canned tomatoes} and simmer for 30 minutes. / Stir in torn {basil}. (if basil)

### Rice Pudding  
_aliases: rice pudding_

**Rice Pudding** - serves 4, active 10 min, total 45 min, stovetop, sweet, dessert; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 100 g arborio rice [sub:pudding_rice]; 800 ml milk [sub:milk]; 60 g sugar [sub:any_sweetener]; 5 ml vanilla extract [opt]; 1 g ground cinnamon [opt]  
Steps: Put the {arborio rice}, {milk} and {sugar} in a pan. / Add the {vanilla extract}. (if vanilla extract) / Simmer gently for 35 minutes, stirring often, until thick and creamy. / Dust with {ground cinnamon}. (if ground cinnamon)

### Risotto  
_aliases: risotto_

**Mushroom Risotto** - serves 2, active 35 min, total 40 min, stovetop, savory, main; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 200 g arborio rice [req]; 800 ml vegetable stock [sub:stock]; 1 pcs onions [opt]; 30 g butter [sub:cooking_fat]; 40 g parmesan [opt]; 250 g mushrooms [req]  
Steps: Melt the {butter} in a wide pan. / Soften the chopped {onions}. (if onions) / Add the sliced {mushrooms} and cook until golden. / Add the {arborio rice} and stir for 1 minute. / Add the hot {vegetable stock} a ladle at a time, stirring, for about 20 minutes until creamy. / Stir in the {parmesan}. (if parmesan)

**Pea Risotto** - serves 2, active 35 min, total 40 min, stovetop, savory, main; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 200 g arborio rice [req]; 800 ml vegetable stock [sub:stock]; 1 pcs onions [opt]; 30 g butter [sub:cooking_fat]; 40 g parmesan [opt]; 150 g frozen peas [req]  
Steps: Melt the {butter} in a wide pan. / Soften the chopped {onions}. (if onions) / Add the {arborio rice} and stir for 1 minute. / Add the hot {vegetable stock} a ladle at a time, stirring, for about 20 minutes until creamy. / Stir in the {frozen peas} for the last 3 minutes. / Stir in the {parmesan}. (if parmesan)

### Roast Chicken  
_aliases: roast chicken, roasted chicken, chicken and potatoes_

**Roast Chicken and Potatoes** - serves 2, active 15 min, total 60 min, oven, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 500 g chicken thighs [sub:chicken]; 30 ml olive oil [sub:frying_oil]; 3 pcs garlic [opt]; 5 g paprika [opt]; 4 pcs potatoes [req]  
Steps: Preheat the oven to 200C. / Cut the {potatoes} into wedges and spread on a tray. / Rub the {chicken thighs} with the {olive oil}, salt and pepper. / Rub with the {paprika}. (if paprika) / Add the whole {garlic} cloves to the tray. (if garlic) / Roast for 40-45 minutes until the {chicken thighs} are cooked through.

**Sheet Pan Chicken and Vegetables** - serves 2, active 15 min, total 60 min, oven, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 500 g chicken thighs [sub:chicken]; 30 ml olive oil [sub:frying_oil]; 3 pcs garlic [opt]; 5 g paprika [opt]; 1 pcs zucchini [sub:roast_veg]; 1 pcs bell peppers [sub:roast_veg2]; 1 pcs onions [opt]  
Steps: Preheat the oven to 200C. / Rub the {chicken thighs} with the {olive oil}, salt and pepper. / Rub with the {paprika}. (if paprika) / Add the whole {garlic} cloves to the tray. (if garlic) / Add the chopped {zucchini} and {bell peppers} around the {chicken thighs}. / Add the {onions} cut into wedges. (if onions) / Roast for 40-45 minutes until the {chicken thighs} are cooked through.

### Roasted Chickpeas  
_aliases: roasted chickpeas, crispy chickpeas_

**Roasted Chickpeas** - serves 2, active 5 min, total 35 min, oven, savory, snack; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 240 g canned chickpeas [req]; 15 ml olive oil [sub:frying_oil]; 2 g paprika [opt]; 1 g ground cumin [opt]  
Steps: Preheat the oven to 200C. / Drain the {canned chickpeas} and pat them very dry. / Toss with the {olive oil} and salt. / Add the {paprika}. (if paprika) / Add the {ground cumin}. (if ground cumin) / Roast for 25-30 minutes, shaking the tray halfway, until crunchy.

### Roasted Vegetables  
_aliases: roasted vegetables, roast vegetables, oven roasted vegetables_

**Roasted Vegetables** - serves 2, active 10 min, total 40 min, oven, savory, main/side; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 1 pcs zucchini [sub:roast_veg]; 1 pcs bell peppers [sub:roast_veg2]; 2 pcs carrots [opt]; 1 pcs onions [opt]; 30 ml olive oil [req]  
Steps: Preheat the oven to 210C. / Chop the {zucchini} and {bell peppers} into chunks. / Chop the {carrots}. (if carrots) / Cut the {onions} into wedges. (if onions) / Toss with the {olive oil}, salt and pepper. / Roast for 30 minutes, turning once.

### Salmon  
_aliases: salmon, salmon fillet_

**Baked Salmon** - serves 2, active 10 min, total 25 min, oven, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 300 g salmon [req]; 1 pcs lemons [opt]; 15 ml olive oil [sub:frying_oil]; 2 pcs garlic [opt]  
Steps: Preheat the oven to 200C. / Place the {salmon} on a tray and brush with the {olive oil}. / Rub with minced {garlic}. (if garlic) / Top with slices of the {lemons}. (if lemons) / Season and bake for 12-15 minutes.

**Pan-Seared Salmon** - serves 2, active 10 min, total 15 min, stovetop, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 300 g salmon [req]; 1 pcs lemons [opt]; 15 ml olive oil [sub:frying_oil]; 2 pcs garlic [opt]  
Steps: Pat the {salmon} dry and season. / Heat the {olive oil} in a pan over medium-high heat. / Cook skin-side down for 4 minutes, then flip and cook 3 minutes more. / Add the sliced {garlic} for the last minute. (if garlic) / Squeeze over the {lemons}. (if lemons)

**Teriyaki Salmon** - serves 2, active 10 min, total 20 min, stovetop, savory, main; fits: dairy-free, nut-free, egg-free  
Items: 300 g salmon [req]; 1 pcs lemons [opt]; 15 ml olive oil [sub:frying_oil]; 2 pcs garlic [opt]; 30 ml soy sauce [req]; 20 ml honey [sub:liquid_sweetener]; 300 g cooked rice [opt]  
Steps: Mix the {soy sauce} and {honey}. / Add the minced {garlic} to the sauce. (if garlic) / Sear the {salmon} in the {olive oil} for 4 minutes per side. / Pour in the sauce and let it bubble and glaze for 1 minute. / Serve with the warmed {cooked rice}. (if cooked rice) / Serve with wedges of the {lemons}. (if lemons)

### Sausages and Mash  
_aliases: sausages and mash, bangers and mash, sausage and mash_

**Sausages and Mash** - serves 2, active 20 min, total 35 min, stovetop, savory, main; fits: gluten-free, nut-free, egg-free  
Items: 4 pcs sausages [req]; 4 pcs potatoes [req]; 30 g butter [req]; 80 ml milk [sub:milk]; 1 pcs onions [opt]  
Steps: Boil the peeled, chopped {potatoes} in salted water for 15 minutes until tender. / Meanwhile fry the {sausages} over medium heat for 15 minutes, turning, until cooked through. / Fry the sliced {onions} alongside until soft. (if onions) / Drain the {potatoes} and mash with the {butter} and {milk}. / Serve the {sausages} on the mash.

### Scrambled Eggs  
_aliases: scrambled eggs, scrambled egg_

**Scrambled Eggs** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast; fits: vegetarian, gluten-free, nut-free  
Items: 2 pcs eggs [req]; 10 g butter [sub:cooking_fat]; 15 ml milk [opt]  
Steps: Beat the {eggs} with salt and pepper. / Whisk in the {milk}. (if milk) / Melt the {butter} in a pan over low heat. / Add the {eggs} and stir slowly until softly set. / Serve immediately.

**Scrambled Eggs on Toast** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast; fits: vegetarian, nut-free  
Items: 2 pcs eggs [req]; 10 g butter [sub:cooking_fat]; 15 ml milk [opt]; 2 pcs bread [req]  
Steps: Toast the {bread}. / Beat the {eggs} with salt and pepper. / Whisk in the {milk}. (if milk) / Melt the {butter} in a pan over low heat. / Add the {eggs} and stir slowly until softly set. / Pile the {eggs} onto the toast.

### Shakshuka  
_aliases: shakshuka, shakshouka, eggs in tomato sauce_

**Classic Shakshuka** - serves 2, active 15 min, total 30 min, stovetop, savory, breakfast/main; fits: vegetarian, gluten-free, dairy-free, nut-free  
Items: 4 pcs eggs [req]; 400 g canned tomatoes [req]; 1 pcs onions [opt]; 1 pcs bell peppers [opt]; 2 pcs garlic [opt]; 3 g paprika [opt]; 2 g ground cumin [opt]; 20 ml olive oil [sub:frying_oil]  
Steps: Heat the {olive oil} in a deep frying pan. / Soften the chopped {onions} for 5 minutes. (if onions) / Add the sliced {bell peppers} and cook 5 minutes more. (if bell peppers) / Stir in the {garlic}. (if garlic) / Add the {paprika}. (if paprika) / Add the {ground cumin}. (if ground cumin) / Pour in the {canned tomatoes} and simmer for 10 minutes. / Make wells in the sauce and crack in the {eggs}. / Cover and cook for 6-8 minutes until the whites are set.

**Shakshuka with Feta** - serves 2, active 15 min, total 30 min, stovetop, savory, breakfast/main; fits: vegetarian, gluten-free, nut-free  
Items: 4 pcs eggs [req]; 400 g canned tomatoes [req]; 1 pcs onions [opt]; 1 pcs bell peppers [opt]; 2 pcs garlic [opt]; 3 g paprika [opt]; 2 g ground cumin [opt]; 20 ml olive oil [sub:frying_oil]; 80 g feta cheese [req]  
Steps: Heat the {olive oil} in a deep frying pan. / Soften the chopped {onions} for 5 minutes. (if onions) / Add the sliced {bell peppers} and cook 5 minutes more. (if bell peppers) / Stir in the {garlic}. (if garlic) / Add the {paprika}. (if paprika) / Add the {ground cumin}. (if ground cumin) / Pour in the {canned tomatoes} and simmer for 10 minutes. / Crumble the {feta cheese} into the sauce. / Make wells in the sauce and crack in the {eggs}. / Cover and cook for 6-8 minutes until the whites are set.

**Green Shakshuka** - serves 2, active 15 min, total 25 min, stovetop, savory, breakfast/main; fits: vegetarian, gluten-free, dairy-free, nut-free  
Items: 4 pcs eggs [req]; 200 g spinach [sub:leafy_greens]; 1 pcs zucchini [opt]; 2 pcs garlic [opt]; 1 pcs onions [opt]; 60 g feta cheese [opt]; 20 ml olive oil [sub:frying_oil]  
Steps: Heat the {olive oil} in a deep frying pan. / Soften the chopped {onions}. (if onions) / Add the grated {zucchini} and cook 4 minutes. (if zucchini) / Add the {garlic}. (if garlic) / Add the {spinach} and cook until wilted, about 3 minutes. / Make wells and crack in the {eggs}. / Cover and cook 6-8 minutes until the whites are set. / Crumble the {feta cheese} on top. (if feta cheese)

### Smoothie  
_aliases: smoothie, smoothies, shake_

**Strawberry Banana Smoothie** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 1 pcs bananas [req]; 150 g strawberries [req]; 150 g plain yogurt [sub:creamy_dairy]  
Steps: Peel and slice the {bananas}. / Add the {strawberries} and {plain yogurt} to the blender with the {bananas}. / Blend until smooth and serve immediately.

**Mango Smoothie** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 1 pcs bananas [req]; 1 pcs mangoes [req]; 150 ml milk [sub:milk]  
Steps: Peel and slice the {bananas}. / Peel and chop the {mangoes}; add to the blender with the {bananas} and {milk}. / Blend until smooth and serve immediately.

**Green Smoothie** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 1 pcs bananas [req]; 40 g spinach [sub:leafy_greens]; 200 ml milk [sub:milk]; 1 pcs apples [opt]  
Steps: Peel and slice the {bananas}. / Add the {spinach} and {milk} to the blender with the {bananas}. / Add the chopped {apples}. (if apples) / Blend until smooth and serve immediately.

**Peanut Butter Banana Smoothie** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack; fits: vegetarian, gluten-free, egg-free  
Items: 1 pcs bananas [req]; 30 g peanut butter [req]; 250 ml milk [sub:milk]; 10 ml honey [opt]  
Steps: Peel and slice the {bananas}. / Add the {peanut butter} and {milk} to the blender with the {bananas}. / Add the {honey}. (if honey) / Blend until smooth and serve immediately.

**Berry Smoothie** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 1 pcs bananas [req]; 150 g mixed berries [sub:berries]; 100 g plain yogurt [opt]; 150 ml milk [sub:milk]  
Steps: Peel and slice the {bananas}. / Add the {mixed berries} and {milk} to the blender with the {bananas}. / Add the {plain yogurt}. (if plain yogurt) / Blend until smooth and serve immediately.

### Steak  
_aliases: steak, pan-seared steak_

**Pan-Seared Steak** - serves 2, active 20 min, total 20 min, stovetop, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 400 g beef steak [req]; 15 ml vegetable oil [sub:frying_oil]; 20 g butter [opt]; 2 pcs garlic [opt]  
Steps: Bring the {beef steak} to room temperature and season generously. / Heat the {vegetable oil} in a heavy pan until smoking. / Sear the {beef steak} for 3 minutes per side for medium-rare. / Add the {butter} and baste for the last minute. (if butter) / Add the crushed {garlic} to the pan for the last minute. (if garlic) / Rest for 5 minutes before slicing.

### Stir-Fry  
_aliases: stir fry, stir-fry, stirfry_

**Chicken Stir-Fry** - serves 2, active 20 min, total 20 min, stovetop, savory, main; fits: dairy-free, nut-free, egg-free  
Items: 30 ml soy sauce [req]; 2 pcs garlic [opt]; 20 ml vegetable oil [sub:frying_oil]; 300 g cooked rice [opt]; 300 g chicken breast [sub:chicken]; 1 pcs bell peppers [sub:stir_fry_veg]; 1 pcs carrots [opt]  
Steps: Heat the {vegetable oil} in a wok or large pan over high heat. / Stir-fry the sliced {chicken breast} for 6 minutes until cooked through. / Add the sliced {bell peppers} and stir-fry for 3 minutes. / Add the sliced {carrots}. (if carrots) / Add the {garlic} for the last minute. (if garlic) / Add the {soy sauce} and toss. / Serve over the warmed {cooked rice}. (if cooked rice)

**Tofu Vegetable Stir-Fry** - serves 2, active 20 min, total 20 min, stovetop, savory, main; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 30 ml soy sauce [req]; 2 pcs garlic [opt]; 20 ml vegetable oil [sub:frying_oil]; 300 g cooked rice [opt]; 250 g tofu [req]; 1 pcs bell peppers [sub:stir_fry_veg]; 1 pcs zucchini [opt]  
Steps: Heat the {vegetable oil} in a wok or large pan over high heat. / Fry the cubed {tofu} until golden. / Add the sliced {bell peppers} and stir-fry for 3 minutes. / Add the sliced {zucchini}. (if zucchini) / Add the {garlic} for the last minute. (if garlic) / Add the {soy sauce} and toss. / Serve over the warmed {cooked rice}. (if cooked rice)

**Beef and Broccoli** - serves 2, active 20 min, total 20 min, stovetop, savory, main; fits: dairy-free, nut-free, egg-free  
Items: 30 ml soy sauce [req]; 2 pcs garlic [opt]; 20 ml vegetable oil [sub:frying_oil]; 300 g cooked rice [opt]; 300 g beef steak [req]; 250 g broccoli [req]; 5 g ginger [opt]  
Steps: Heat the {vegetable oil} in a wok or large pan over high heat. / Stir-fry the thinly sliced {beef steak} for 2 minutes and set aside. / Stir-fry the {broccoli} florets for 4 minutes with a splash of water. / Add the grated {ginger}. (if ginger) / Return the {beef steak} to the pan. / Add the {garlic} for the last minute. (if garlic) / Add the {soy sauce} and toss. / Serve over the warmed {cooked rice}. (if cooked rice)

**Shrimp Stir-Fry** - serves 2, active 20 min, total 20 min, stovetop, savory, main; fits: dairy-free, nut-free, egg-free  
Items: 30 ml soy sauce [req]; 2 pcs garlic [opt]; 20 ml vegetable oil [sub:frying_oil]; 300 g cooked rice [opt]; 250 g shrimp [req]; 1 pcs bell peppers [sub:stir_fry_veg]; 2 pcs spring onions [opt]  
Steps: Heat the {vegetable oil} in a wok or large pan over high heat. / Stir-fry the sliced {bell peppers} for 3 minutes. / Add the {shrimp} and cook for 3 minutes until pink. / Add the sliced {spring onions}. (if spring onions) / Add the {garlic} for the last minute. (if garlic) / Add the {soy sauce} and toss. / Serve over the warmed {cooked rice}. (if cooked rice)

**Vegetable Stir-Fry** - serves 2, active 20 min, total 20 min, stovetop, savory, main; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 30 ml soy sauce [req]; 2 pcs garlic [opt]; 20 ml vegetable oil [sub:frying_oil]; 300 g cooked rice [opt]; 200 g broccoli [sub:stir_fry_veg]; 1 pcs carrots [req]; 1 pcs bell peppers [opt]; 100 g mushrooms [opt]  
Steps: Heat the {vegetable oil} in a wok or large pan over high heat. / Stir-fry the {broccoli} and sliced {carrots} for 4 minutes. / Add the sliced {bell peppers}. (if bell peppers) / Add the sliced {mushrooms}. (if mushrooms) / Add the {garlic} for the last minute. (if garlic) / Add the {soy sauce} and toss. / Serve over the warmed {cooked rice}. (if cooked rice)

### Stuffed Peppers  
_aliases: stuffed peppers, stuffed bell peppers_

**Stuffed Peppers** - serves 2, active 20 min, total 55 min, oven, savory, main; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 2 pcs bell peppers [req]; 200 g cooked rice [req]; 200 g canned tomatoes [req]; 60 g cheddar cheese [sub:melting_cheese]; 1 pcs onions [opt]; 120 g black beans [opt]  
Steps: Preheat the oven to 190C. / Halve the {bell peppers} and remove the seeds. / Soften the chopped {onions} in a pan. (if onions) / Mix the {cooked rice} with the {canned tomatoes} and season. / Stir in the {black beans}. (if black beans) / Fill the peppers, top with the {cheddar cheese} and bake for 30 minutes.

### Tacos  
_aliases: tacos, taco_

**Beef Tacos** - serves 2, active 20 min, total 25 min, stovetop, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 4 pcs corn tortillas [sub:tortillas]; 1 pcs onions [opt]; 1 pcs tomatoes [opt]; 1 pcs lettuce [opt]; 1 pcs limes [opt]; 5 g cilantro [opt]; 250 g ground beef [req]; 3 g ground cumin [opt]; 60 g cheddar cheese [opt]  
Steps: Brown the {ground beef} in a dry pan, breaking it up. / Season with the {ground cumin}. (if ground cumin) / Grate the {cheddar cheese}. (if cheddar cheese) / Warm the {corn tortillas} in a dry pan. / Fill the {corn tortillas}. / Top with finely chopped raw {onions}. (if onions) / Top with diced {tomatoes}. (if tomatoes) / Top with shredded {lettuce}. (if lettuce) / Top with chopped {cilantro}. (if cilantro) / Serve with wedges of the {limes}. (if limes)

**Black Bean Tacos** - serves 2, active 20 min, total 25 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 4 pcs corn tortillas [sub:tortillas]; 1 pcs onions [opt]; 1 pcs tomatoes [opt]; 1 pcs lettuce [opt]; 1 pcs limes [opt]; 5 g cilantro [opt]; 300 g black beans [sub:canned_beans]; 1 pcs avocados [opt]; 3 g ground cumin [opt]  
Steps: Warm the {black beans} in a small pan. / Season with the {ground cumin}. (if ground cumin) / Slice the {avocados}. (if avocados) / Warm the {corn tortillas} in a dry pan. / Fill the {corn tortillas}. / Top with finely chopped raw {onions}. (if onions) / Top with diced {tomatoes}. (if tomatoes) / Top with shredded {lettuce}. (if lettuce) / Top with chopped {cilantro}. (if cilantro) / Serve with wedges of the {limes}. (if limes)

**Chicken Tacos** - serves 2, active 20 min, total 25 min, stovetop, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 4 pcs corn tortillas [sub:tortillas]; 1 pcs onions [opt]; 1 pcs tomatoes [opt]; 1 pcs lettuce [opt]; 1 pcs limes [opt]; 5 g cilantro [opt]; 300 g chicken thighs [sub:chicken]; 3 g paprika [opt]; 15 ml vegetable oil [sub:frying_oil]  
Steps: Slice the {chicken thighs} and fry in the {vegetable oil} for 10 minutes until cooked through. / Season with the {paprika}. (if paprika) / Warm the {corn tortillas} in a dry pan. / Fill the {corn tortillas}. / Top with finely chopped raw {onions}. (if onions) / Top with diced {tomatoes}. (if tomatoes) / Top with shredded {lettuce}. (if lettuce) / Top with chopped {cilantro}. (if cilantro) / Serve with wedges of the {limes}. (if limes)

**Fish Tacos** - serves 2, active 20 min, total 25 min, stovetop, savory, main; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 4 pcs corn tortillas [sub:tortillas]; 1 pcs onions [opt]; 1 pcs tomatoes [opt]; 1 pcs lettuce [opt]; 1 pcs limes [opt]; 5 g cilantro [opt]; 300 g white fish fillets [sub:white_fish_or_salmon]; 15 ml vegetable oil [sub:frying_oil]; 100 g cabbage [opt]; 60 g sour cream [opt]  
Steps: Pan-fry the {white fish fillets} in the {vegetable oil} for 3-4 minutes per side, then flake. / Shred the {cabbage}. (if cabbage) / Serve with the {sour cream}. (if sour cream) / Warm the {corn tortillas} in a dry pan. / Fill the {corn tortillas}. / Top with finely chopped raw {onions}. (if onions) / Top with diced {tomatoes}. (if tomatoes) / Top with shredded {lettuce}. (if lettuce) / Top with chopped {cilantro}. (if cilantro) / Serve with wedges of the {limes}. (if limes)

### Tofu Scramble  
_aliases: tofu scramble, scrambled tofu, vegan scramble_

**Tofu Scramble** - serves 1, active 10 min, total 10 min, stovetop, savory, breakfast/main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 200 g tofu [req]; 10 ml olive oil [sub:frying_oil]; 1 g ground turmeric [req]; 30 g spinach [opt]; 1 pcs spring onions [opt]  
Steps: Crumble the {tofu} with your hands. / Heat the {olive oil} in a pan over medium heat. / Add the {tofu} and {ground turmeric} and fry for 5 minutes, stirring. / Stir in the {spinach} until wilted. (if spinach) / Top with sliced {spring onions}. (if spring onions) / Season with salt and pepper and serve.

### Tomato Pasta  
_aliases: tomato pasta, pasta with tomato sauce, pasta in tomato sauce_

**Pasta Pomodoro** - serves 2, active 10 min, total 25 min, stovetop, savory, main; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 200 g pasta [req]; 400 g canned tomatoes [req]; 2 pcs garlic [opt]; 30 ml olive oil [sub:frying_oil]; 10 g basil [opt]; 30 g parmesan [opt]  
Steps: Boil the {pasta} in salted water until al dente. / Warm the {olive oil} in a pan. / Saute the sliced {garlic} for 1 minute. (if garlic) / Add the {canned tomatoes} and simmer for 10 minutes. / Toss the {pasta} with the sauce. / Tear in the {basil}. (if basil) / Serve with grated {parmesan}. (if parmesan)

**Penne Arrabbiata** - serves 2, active 10 min, total 25 min, stovetop, savory, main; fits: vegan, vegetarian, dairy-free, nut-free, egg-free  
Items: 200 g pasta [req]; 400 g canned tomatoes [req]; 2 pcs garlic [opt]; 30 ml olive oil [sub:frying_oil]; 10 g basil [opt]; 30 g parmesan [opt]; 2 g chili flakes [sub:chili]  
Steps: Boil the {pasta} in salted water until al dente. / Warm the {olive oil} in a pan. / Saute the sliced {garlic} for 1 minute. (if garlic) / Add the {chili flakes} and fry for 30 seconds. / Add the {canned tomatoes} and simmer for 10 minutes. / Toss the {pasta} with the sauce. / Tear in the {basil}. (if basil) / Serve with grated {parmesan}. (if parmesan)

### Tomato Soup  
_aliases: tomato soup_

**Tomato Soup** - serves 2, active 10 min, total 30 min, stovetop, savory, main; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 800 g canned tomatoes [req]; 1 pcs onions [opt]; 2 pcs garlic [opt]; 500 ml vegetable stock [sub:stock]; 20 g butter [sub:cooking_fat]; 50 ml heavy cream [opt]; 5 g basil [opt]  
Steps: Melt the {butter} in a pot. / Soften the chopped {onions}. (if onions) / Add the {garlic}. (if garlic) / Add the {canned tomatoes} and {vegetable stock}. / Simmer for 15 minutes, then blend until smooth and season. / Stir in the {heavy cream}. (if heavy cream) / Garnish with {basil}. (if basil)

### Tuna Salad  
_aliases: tuna salad_

**Tuna Salad** - serves 2, active 10 min, total 10 min, no_cook, savory, main/snack; fits: gluten-free, dairy-free, nut-free, egg-free  
Items: 240 g canned tuna [req]; 1 pcs cucumbers [opt]; 2 pcs tomatoes [sub:fresh_tomato]; 1 pcs onions [opt]; 20 ml olive oil [req]; 1 pcs lemons [sub:citrus]; 1 pcs lettuce [opt]  
Steps: Drain the {canned tuna}. / Chop the {tomatoes}. / Chop the {cucumbers}. (if cucumbers) / Finely slice the {onions}. (if onions) / Tear the {lettuce} into a bowl. (if lettuce) / Combine everything with the {canned tuna}. / Dress with the {olive oil}, juice of the {lemons}, salt and pepper.

### Tuna Sandwich  
_aliases: tuna sandwich, tuna mayo sandwich_

**Tuna Mayo Sandwich** - serves 1, active 10 min, total 10 min, no_cook, savory, main/snack; fits: dairy-free, nut-free  
Items: 120 g canned tuna [req]; 30 g mayonnaise [sub:creamy_tuna_binder]; 2 pcs bread [req]; 1 pcs lettuce [opt]  
Steps: Drain the {canned tuna}. / Mix the {canned tuna} with the {mayonnaise}, salt and pepper. / Lay a few {lettuce} leaves on one slice. (if lettuce) / Spread the {canned tuna} between the {bread} slices and cut in half.

**Tuna Melt** - serves 1, active 15 min, total 15 min, stovetop, savory, main/snack; fits: nut-free  
Items: 120 g canned tuna [req]; 30 g mayonnaise [sub:creamy_tuna_binder]; 2 pcs bread [req]; 40 g cheddar cheese [sub:melting_cheese]; 10 g butter [sub:cooking_fat]  
Steps: Drain the {canned tuna} and mix with the {mayonnaise}. / Spread the {canned tuna} on half of the {bread}, top with the {cheddar cheese} and close with the remaining {bread}. / Spread the {butter} on the outside. / Fry over medium heat for 3-4 minutes per side until melted and golden.

### Tzatziki  
_aliases: tzatziki, cucumber yogurt dip_

**Tzatziki** - serves 4, active 10 min, total 10 min, no_cook, savory, snack/side; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 300 g plain yogurt [req]; 1 pcs cucumbers [req]; 1 pcs garlic [opt]; 5 g mint [opt]; 10 ml olive oil [opt]; 1 pcs lemons [opt]  
Steps: Grate the {cucumbers} and squeeze out the liquid. / Mix with the {plain yogurt} and a pinch of salt. / Add the crushed {garlic}. (if garlic) / Add the chopped {mint}. (if mint) / Add a squeeze of juice from the {lemons}. (if lemons) / Drizzle with {olive oil}. (if olive oil)

### Vegetable Soup  
_aliases: vegetable soup, veggie soup, vegetable broth soup_

**Vegetable Soup** - serves 4, active 15 min, total 40 min, stovetop, savory, main; fits: vegan, vegetarian, gluten-free, dairy-free, nut-free, egg-free  
Items: 1200 ml vegetable stock [sub:stock]; 1 pcs onions [req]; 2 pcs carrots [req]; 2 pcs potatoes [req]; 2 pcs celery [opt]; 1 pcs zucchini [opt]; 100 g green beans [opt]; 200 g canned tomatoes [opt]; 20 ml olive oil [sub:cooking_fat]  
Steps: Heat the {olive oil} in a large pot and soften the chopped {onions}. / Add the diced {carrots} and {potatoes}. / Add the diced {celery}. (if celery) / Pour in the {vegetable stock}. / Add the {canned tomatoes}. (if canned tomatoes) / Simmer for 15 minutes. / Add the diced {zucchini}. (if zucchini) / Add the chopped {green beans}. (if green beans) / Simmer 10 minutes more and season.

### Wrap  
_aliases: wrap, wraps_

**Hummus Veggie Wrap** - serves 1, active 10 min, total 10 min, no_cook, savory, main/snack; fits: vegetarian, nut-free, egg-free  
Items: 1 pcs flour tortillas [sub:tortillas]; 1 pcs cucumbers [req]; 1 pcs carrots [req]; 20 g spinach [opt]; 40 g plain yogurt [sub:creamy_dairy]  
Steps: Spread the {plain yogurt} over the {flour tortillas}. / Add the sliced {cucumbers} and grated {carrots}. / Add the {spinach}. (if spinach) / Roll the {flour tortillas} up tightly and cut in half.

**Chicken Wrap** - serves 1, active 20 min, total 20 min, stovetop, savory, main/snack; fits: dairy-free, nut-free, egg-free  
Items: 1 pcs flour tortillas [sub:tortillas]; 120 g chicken breast [sub:chicken]; 1 pcs lettuce [opt]; 1 pcs tomatoes [opt]; 15 g mayonnaise [opt]; 10 ml vegetable oil [sub:frying_oil]  
Steps: Slice the {chicken breast} and fry in the {vegetable oil} for 8 minutes until cooked through. / Spread the {mayonnaise} on the {flour tortillas}. (if mayonnaise) / Add the {chicken breast}. / Add shredded {lettuce}. (if lettuce) / Add sliced {tomatoes}. (if tomatoes) / Roll the {flour tortillas} up tightly and cut in half.

### Yogurt Bowl  
_aliases: yogurt bowl, yogurt parfait, parfait_

**Berry Yogurt Parfait** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack/dessert; fits: vegetarian, gluten-free, nut-free, egg-free  
Items: 200 g plain yogurt [req]; 100 g mixed berries [sub:berries]; 30 g rolled oats [opt]; 10 ml honey [opt]  
Steps: Spoon the {plain yogurt} into a bowl or glass. / Layer with the {mixed berries}. / Sprinkle with {rolled oats}. (if rolled oats) / Drizzle with {honey}. (if honey)

**Yogurt with Honey and Walnuts** - serves 1, active 5 min, total 5 min, no_cook, sweet, breakfast/snack/dessert; fits: vegetarian, gluten-free, egg-free  
Items: 200 g plain yogurt [req]; 20 ml honey [sub:liquid_sweetener]; 30 g walnuts [sub:nut]  
Steps: Spoon the {plain yogurt} into a bowl or glass. / Top with the chopped {walnuts} and drizzle with the {honey}.

### Yogurt Cake  
_aliases: yogurt cake, yoghurt cake_

**Yogurt Cake** - serves 8 (whole batch), active 15 min, total 55 min, oven, sweet, dessert/breakfast; fits: vegetarian, nut-free  
Items: 125 g plain yogurt [req]; 250 g all-purpose flour [sub:flour]; 200 g sugar [sub:dry_sugar]; 3 pcs eggs [req]; 100 ml vegetable oil [sub:baking_fat]; 10 g baking powder [sub:leavening]; 1 pcs lemons [opt]  
Steps: Preheat the oven to 180C and grease a loaf tin. / Whisk the {plain yogurt}, {sugar}, {eggs} and {vegetable oil}. / Add the grated zest of the {lemons}. (if lemons) / Fold in the {all-purpose flour} and {baking powder}. / Pour into the tin and bake for 40 minutes.

