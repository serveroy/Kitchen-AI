"""Phrasing banks and text rendering for the synthetic inputs.

Every bank is a list of templates. Templates whose index i satisfies i % 5 == 4 (20%) are
HELD OUT: they are never used for training examples and are used for ~half of the test
examples, so the test set measures generalisation to unseen phrasings (plan item 11).
Each rendered example records the ids of the templates it used ("bank:index").
"""
from __future__ import annotations

import random

HELDOUT_EVERY = 5


class Picker:
    """Chooses templates according to the example's split and records their ids."""

    def __init__(self, rng: random.Random, split: str, p_heldout: float = 0.5):
        self.rng, self.split, self.ids = rng, split, []
        self.use_heldout = split == "test" and rng.random() < p_heldout

    def pick(self, bank_name: str, bank: list):
        idx = list(range(len(bank)))
        train_idx = [i for i in idx if i % HELDOUT_EVERY != HELDOUT_EVERY - 1]
        held_idx = [i for i in idx if i % HELDOUT_EVERY == HELDOUT_EVERY - 1]
        pool = held_idx if (self.use_heldout and held_idx) else train_idx
        i = self.rng.choice(pool)
        self.ids.append(f"{bank_name}:{i}")
        return bank[i]


def is_heldout(template_id: str) -> bool:
    return int(template_id.rsplit(":", 1)[1]) % HELDOUT_EVERY == HELDOUT_EVERY - 1


# --------------------------------------------------------------------------------------
# pantry
# --------------------------------------------------------------------------------------
PANTRY_SENTENCE = ["I have ", "I've got ", "At home I have ", "In my kitchen there's ", "Right now I have ",
                   "My fridge and cupboards have ", "I currently have ", "Here's what I have: ", "We have ",
                   "Leftovers in my fridge: ", "I've got these at home: ", "In the kitchen I found ",
                   "So I have ", "My pantry has ", "Available: "]
PANTRY_HEADER = ["Ingredients:", "My pantry:", "What I have:", "Fridge:", "Inventory:", "In my kitchen:",
                 "Pantry list:", "Here's my list:", "Stuff at home:", "Available ingredients:"]
LIST_STYLE = ["comma", "sentence", "dash", "numbered", "semicolon", "bullet"]
ITEM_UNIT = ["{q} {u} {n}", "{q}{u} {n}", "{q} {u} of {n}", "{n}: {q} {u}", "{n} ({q} {u})", "{n} - {q} {u}",
             "{q} {u} {n}", "{n} {q}{u}", "{q} {u} of {n}", "{n}, {q} {u}"]
ITEM_COUNT = ["{q} {n}", "{n} x{q}", "{n}: {q}", "{q} {n}", "{n} ({q})", "{q} x {n}", "{n} - {q}", "{q} {n}",
              "{n}: {q}", "{n} {q}"]

# --------------------------------------------------------------------------------------
# requests
# --------------------------------------------------------------------------------------
SPECIFIC_REQ = [
    "Can I make {dish}{srv}?", "Is it possible to cook {dish}{srv}?", "I'd like to make {dish}{srv}. Do I have everything?",
    "Do I have what I need for {dish}{srv}?", "Could I prepare {dish}{srv} with this?",
    "Thinking of making {dish}{srv} - will that work?", "Would these be enough for {dish}{srv}?",
    "Can you check if I can make {dish}{srv}?", "I'm craving {dish}. Can I make it{srv}?",
    "Is {dish}{srv} doable with what I have?", "Enough for {dish}{srv}?",
    "Planning {dish}{srv} tonight, am I missing anything?", "Can these ingredients make {dish}{srv}?",
    "Want to cook {dish}{srv}. Possible?", "Help me figure out if I can make {dish}{srv}.",
    "Is there any way I can make {dish}{srv}?", "My kids want {dish}{srv}, can I make it?",
    "Could I whip up {dish}{srv}?", "Do I have enough to make {dish}{srv}?", "Let me know if {dish}{srv} is possible.",
    "I was hoping to make {dish}{srv}. Can I?", "Can {dish}{srv} be made from this?", "Am I able to make {dish}{srv}?",
    "Quick check: {dish}{srv}?", "Would I be able to cook {dish}{srv}?",
]
OPEN_REQ = [
    "What can I make{srv}?", "What can I cook with this{srv}?", "Any idea what I can prepare{srv}?",
    "Suggest a dish I can make{srv}.", "What should I cook{srv}?", "Give me one recipe I can make{srv}.",
    "What's something I could make{srv} with these?", "Any recipe ideas{srv}?", "I'm hungry, what can I make{srv}?",
    "Recommend something to cook{srv}.", "Is there anything I can make{srv}?", "Help me use up these ingredients{srv}.",
    "What would you cook with this{srv}?", "Can I make anything{srv}?", "Surprise me with a dish{srv}.",
    "What dish can I put together{srv}?", "Ideas for a meal{srv}?", "What could I prepare{srv} from this?",
    "Tell me what I can cook{srv}.", "Find me something to make{srv}.",
]
SRV = [" for {n} people", " for {n}", " ({n} servings)", " for {n} servings", " to feed {n}", " for {n} of us",
       " for {n} persons", " for {n} portions", " for {n} people please", " for a group of {n}"]
SRV_ONE = [" for 1 person", " for one", " (1 serving)", " just for me", " for myself"]

# --------------------------------------------------------------------------------------
# hard constraints written in the message (always HARD)
# --------------------------------------------------------------------------------------
DIET = {
    "vegan": ["It has to be vegan.", "I'm vegan.", "Vegan only, please.", "I don't eat any animal products.",
              "Nothing from animals please, I'm vegan.", "Plant-based only.", "Make it vegan."],
    "vegetarian": ["I'm vegetarian.", "No meat or fish please.", "It must be vegetarian.", "I don't eat meat or fish.",
                   "Keep it meat-free (no fish either).", "Vegetarian dish please.", "No meat, I'm veggie."],
    "gluten-free": ["It must be gluten-free.", "I have celiac disease, so no gluten.", "Gluten-free please.",
                    "I can't have gluten.", "Nothing with wheat or gluten.", "Needs to be GF.", "Avoid gluten completely."],
    "dairy-free": ["No dairy please.", "It must be dairy-free.", "I can't have any dairy.",
                   "I'm lactose intolerant, so no dairy at all.", "Avoid milk products.", "Dairy-free only.",
                   "Nothing with milk, butter or cheese."],
    "nut-free": ["I'm allergic to nuts.", "It must be nut-free.", "No nuts, please (peanuts included).",
                 "Nut allergy here.", "Keep it nut-free.", "No nuts or peanuts.", "Severe nut allergy in the family."],
    "egg-free": ["It must be egg-free.", "No eggs in the dish, please.", "I can't eat eggs.",
                 "Egg allergy, so nothing with eggs.", "Avoid eggs.", "Make it without eggs.", "Eggs are a no-go."],
    "pescatarian": ["I'm pescatarian.", "No meat, but fish is fine.", "I eat fish but no meat.",
                    "Pescatarian please.", "Seafood is OK, meat is not.", "I don't eat meat (fish is fine).",
                    "Keep it pescatarian."],
    "soy-free": ["I'm allergic to soy.", "It must be soy-free.", "No soy please (no tofu, no soy sauce).",
                 "Soy allergy here.", "Nothing with soy.", "Avoid soy completely.", "Soy is a no-go for me."],
    "sesame-free": ["I'm allergic to sesame.", "It must be sesame-free.", "No sesame please.",
                    "Sesame allergy, so no tahini or sesame oil.", "Avoid sesame.", "Nothing with sesame in it.",
                    "Keep it sesame-free."],
    "shellfish-free": ["I'm allergic to shellfish.", "No shellfish please.", "It must be shellfish-free.",
                       "Shellfish allergy, so no shrimp.", "Avoid shellfish.", "No prawns or other shellfish.",
                       "Keep shellfish out of it."],
    "halal": ["It has to be halal.", "I eat halal.", "Halal only, please.", "No pork or alcohol, I keep halal.",
              "Make it halal.", "I only eat halal food.", "Nothing with pork or wine, please (halal)."],
    "kosher": ["It has to be kosher.", "I keep kosher.", "Kosher only, please.",
               "I keep kosher, so no pork, no shellfish and no meat with dairy.", "Make it kosher.",
               "I only eat kosher food.", "Kosher please (no mixing meat and milk)."],
    "low-carb": ["I'm on a low-carb diet.", "Low-carb please: no bread, pasta, rice, potatoes or sugar.",
                 "I'm doing keto, so no carbs.", "Nothing carb-heavy, please.", "Keep it low-carb.",
                 "I'm cutting carbs, so no grains or sugar.", "No carbs for me (no flour, rice, pasta or potatoes)."],
}
TASTE = {"sweet": ["I'm craving something sweet.", "I want something sweet.", "Something sweet would be nice.",
                   "In the mood for something sugary.", "Something sweet, please."],
         "savory": ["I want something savory.", "Nothing sweet please, something savory.",
                    "Something savory, not a dessert.", "I'm not in the mood for sweets.", "Savory please."]}
SPICE = {"spicy": ["I want something spicy.", "Make it spicy, please.", "I'm craving something hot and spicy.",
                   "The spicier the better.", "Something with a kick, please.", "I'd like a spicy dish."],
         "mild": ["Nothing spicy, please.", "I can't handle spicy food.", "Keep it mild.", "No chili, please.",
                  "Mild only, no heat.", "I don't like spicy food at all."]}
CUISINE = ["I'm in the mood for {c} food.", "Something {c}, please.", "I'd like a {c} dish.", "Let's go {c} tonight.",
           "I'm craving {c} food.", "Make it {c}.", "Any {c} ideas?", "I want to cook something {c}.",
           "{C} food tonight, please.", "I feel like {c} cuisine."]
CUISINE_NAME = {"italian": "Italian", "mexican": "Mexican", "asian": "Asian", "indian": "Indian",
                "middle_eastern": "Middle Eastern", "american": "American", "mediterranean": "Mediterranean",
                "japanese": "Japanese", "korean": "Korean", "thai": "Thai", "chinese": "Chinese", "vietnamese": "Vietnamese",
                "greek": "Greek", "spanish": "Spanish", "french": "French", "british": "British", "african": "African",
                "caribbean": "Caribbean"}
MEAL = {"breakfast": ["It's for breakfast.", "I need breakfast.", "Looking for a breakfast idea.",
                      "Something for the morning.", "Breakfast time!"],
        "main": ["It's for dinner.", "I need a main course for lunch.", "It's for dinner tonight.",
                 "I need a proper meal for lunch.", "Main course, please."],
        "dessert": ["I want a dessert.", "It's for dessert.", "Something for after dinner, a dessert.",
                    "Dessert ideas please.", "I need a dessert."],
        "snack": ["Just a snack.", "I want a light snack.", "Something small to snack on.", "Snack time.",
                  "Only a quick snack."]}
TIME = ["I only have {t} minutes.", "It must take under {t} minutes.", "Max {t} minutes.",
        "I have at most {t} minutes to cook.", "I need it ready within {t} minutes, start to finish.",
        "No more than {t} minutes in total, please.", "Time limit: {t} min.", "Got {t} minutes tops.",
        "It has to be on the table in {t} minutes.", "Total time under {t} minutes."]
METHOD = {"no_oven": ["My oven is broken.", "No oven please.", "I don't have an oven.", "Stovetop only, no oven.",
                      "Can't use the oven today."],
          "no_cook": ["I have no stove or oven, so nothing that needs cooking.", "It has to be no-cook.",
                      "I can't use any heat.", "No cooking at all please, I have no kitchen.", "Nothing that needs heating."],
          "no_blender": ["I don't have a blender.", "No blender or food processor, please.", "My blender is broken.",
                         "Nothing that needs blending.", "I can't use a blender."],
          "microwave_only": ["I only have a microwave.", "Microwave only, no stove or oven.",
                             "I'm in a dorm with just a microwave.", "All I can use is a microwave.",
                             "No stove and no oven, only a microwave."],
          "no_grill": ["I don't have a grill.", "No grill or barbecue, please.", "Nothing that needs a grill.",
                       "I can't grill anything.", "No barbecue here."],
          "no_air_fryer": ["I don't have an air fryer.", "No air fryer, please.", "Nothing that needs an air fryer.",
                           "My air fryer is broken.", "I don't own an air fryer."],
          "no_slow_cooker": ["I don't have a slow cooker.", "No slow cooker or crock pot, please.",
                             "Nothing that needs a slow cooker.", "I don't own a crock pot.", "No slow cooker here."],
          "no_pressure_cooker": ["I don't have a pressure cooker.", "No pressure cooker or Instant Pot, please.",
                                 "Nothing that needs a pressure cooker.", "I don't own an Instant Pot.",
                                 "No pressure cooker here."]}
EXCLUDE = ["I don't eat {x}.", "Please don't use the {x}.", "I'm allergic to {x}.", "Keep the {x} out of it.",
           "No {x}, please.", "Without {x}, please.", "I can't eat {x}.", "Leave out the {x}.",
           "{X} is off limits for me.", "Don't use any {x}."]

# --------------------------------------------------------------------------------------
# user profile (diet + allergies = HARD, likes / dislikes = SOFT)
# --------------------------------------------------------------------------------------
ALLERGEN_WORD = {"nut-free": "nuts", "egg-free": "eggs", "dairy-free": "dairy", "gluten-free": "gluten",
                 "soy-free": "soy", "sesame-free": "sesame", "shellfish-free": "shellfish"}
PROFILE_STYLE = ["labeled", "natural"]
PROFILE_LABELED = ["Profile: {body}", "My profile: {body}", "About me: {body}", "User profile - {body}", "Profile -> {body}"]
NATURAL_DIET = ["I'm {diet}.", "I follow a {diet} diet.", "I eat {diet}.", "I'm {diet}, by the way.", "FYI I'm {diet}."]
NATURAL_ALLERGY = ["I'm allergic to {a}.", "I have an allergy to {a}.", "I react badly to {a} (allergy).",
                   "Allergic to {a}.", "Note: {a} allergy."]
NATURAL_LIKE = ["I love {l}.", "I really like {l}.", "My favourite: {l}.", "Big fan of {l}.", "I enjoy {l}."]
NATURAL_DISLIKE = ["I'm not a fan of {d}.", "I don't really like {d}.", "I'd rather avoid {d} if possible.",
                   "Not big on {d}.", "Please, no {d} if you can avoid it."]


def cap(s: str) -> str:
    return s[:1].upper() + s[1:]
