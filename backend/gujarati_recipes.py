"""
WellPlate: Comprehensive Gujarati Culinary Recipe Catalog
Covers every category of Gujarati cuisine:
1. Farsan & Morning Nashta (Khaman Dhokla, Khatta Dhokla, Khandvi, Handvo, Muthiya, Patra, Locho, Dhebra, Fafda, Gathiya, Bhakri)
2. Thali, Dal, Khichdi & Rotlo (Gujarati Tuvar Dal, Dal Dhokli, Vaghareli Khichdi, Fada Khichdi, Bajra Rotlo & Ringan Olo, Jowar Bhakri & Pithla)
3. Gujarati Shaak / Sabzi (Surti Undhiyu, Sev Tameta, Bhinda Sambhariya, Dudhi Chana Dal, Lasaniya Batata, Rasawala Batata, Kaju Gathiya, Turiya Patra, Mag Nu Shaak, Ringan Batata)
4. Street Food & Festive Snacks (Kutchi Dabeli, Lilva Kachori, Panki, Chorafali)
5. Sweets (Mithai) & Cooling Drinks/Sides (Sukhdi, Kesar Shrikhand, Dudhi Halwa, Fada Ni Lapsi, Mohanthal, Masala Chaas, Papaya Sambharo, Kesar Aamras)
"""

def get_gujarati_recipes():
    return {
        "khaman_dhokla": {
            "name": "Soft & Spongy Nylon Khaman Dhokla",
            "dish_key": "khaman_dhokla",
            "cuisine": "gujarati",
            "category": "gujarati farsan breakfast snack high-protein",
            "badge": "GUJARATI FARSAN",
            "description": "Light, steamed chickpea flour cakes tempered with mustard seeds, curry leaves, green chillies, and fresh coriander.",
            "prep_time": "10 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "fine besan (chickpea flour), sifted"},
                {"qty": 1.0, "unit": "tbsp", "item": "semolina (rava) for airy texture"},
                {"qty": 1.0, "unit": "tbsp", "item": "fresh lemon juice & 1 tsp grated ginger-green chilli paste"},
                {"qty": 1.0, "unit": "tsp", "item": "fruit salt (Eno) or baking soda"},
                {"qty": 0.25, "unit": "tsp", "item": "turmeric powder & pinch of hing"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds (rai) & 1 tsp sesame seeds (til)"},
                {"qty": 8.0, "unit": "pcs", "item": "fresh curry leaves & 2 slit green chillies"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed oil & 2 tbsp chopped coriander"}
            ],
            "prep_instructions": "Sift besan to remove lumps. Whisk with water, ginger-chilli paste, turmeric, lemon juice, and salt into a smooth batter.",
            "steps": [
                "Grease a steaming thali with 1/2 tsp oil and bring water to a boil in a steamer.",
                "Add fruit salt (Eno) with 1 tbsp water into the batter and whisk briskly for 15 seconds until frothy.",
                "Immediately pour into the greased plate and steam on high-medium heat for 12-15 minutes until a toothpick comes out clean.",
                "Cool slightly and cut into neat square cubes.",
                "For tadka: heat 1 tsp oil, crackle mustard seeds, sesame seeds, curry leaves, and slit green chillies. Add 3 tbsp water and 1 tsp jaggery/lemon, bring to a quick boil, and spoon evenly over the khaman.",
                "Garnish with fresh coriander and grated coconut. Serve with mint-coriander chutney."
            ],
            "nutrition_per_serving": {"calories": 245, "protein_g": 11, "carbs_g": 34, "fats_g": 7, "fiber_g": 5},
            "dietitian_tip": "Steamed besan provides slow-digesting plant protein and iron with minimal oil, making Khaman Dhokla a great low-GI breakfast or tea-time snack."
        },
        "khatta_dhokla": {
            "name": "Fermented White Khatta Dhokla (Idada)",
            "dish_key": "khatta_dhokla",
            "cuisine": "gujarati",
            "category": "gujarati farsan breakfast snack",
            "badge": "PROBIOTIC FARSAN",
            "description": "Traditional fermented rice and urad dal steamed cakes dusted with freshly cracked black pepper and red chilli powder.",
            "prep_time": "15 mins (plus fermentation)",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.5, "unit": "cups", "item": "fermented rice & urad dal dhokla batter (3:1 ratio)"},
                {"qty": 2.0, "unit": "tbsp", "item": "sour curd (dahi)"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-green chilli paste"},
                {"qty": 0.5, "unit": "tsp", "item": "freshly crushed black pepper & Kashmiri red chilli powder"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, sesame seeds & pinch of hing"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed peanut oil"}
            ],
            "prep_instructions": "Mix fermented dhokla batter with sour curd, ginger-chilli paste, 1 tsp oil, and rock salt.",
            "steps": [
                "Grease a steaming plate and pour the fermented batter to 1/2 inch thickness.",
                "Sprinkle freshly crushed black pepper and red chilli powder gently across the top surface.",
                "Steam on medium-high flame for 12-14 minutes until fluffy and spongy.",
                "Heat 1/2 tsp oil, splutter mustard seeds, sesame seeds, and curry leaves, and drizzle over the sliced dhokla.",
                "Serve warm with green chutney and garlic chutney."
            ],
            "nutrition_per_serving": {"calories": 260, "protein_g": 9, "carbs_g": 44, "fats_g": 5, "fiber_g": 3},
            "dietitian_tip": "Natural lacto-fermentation breaks down phytic acid and enhances gut probiotic diversity while keeping calories light."
        },
        "khandvi": {
            "name": "Silky Gujarati Besan Khandvi Rolls",
            "dish_key": "khandvi",
            "cuisine": "gujarati",
            "category": "gujarati farsan breakfast snack light",
            "badge": "CLASSIC FARSAN",
            "description": "Paper-thin, melt-in-the-mouth gram flour and buttermilk pinwheels tempered with mustard seeds, sesame, and fresh coconut.",
            "prep_time": "10 mins",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.5, "unit": "cup", "item": "fine besan (chickpea flour)"},
                {"qty": 0.5, "unit": "cup", "item": "sour homemade curd whisked with 1 cup water (chaas)"},
                {"qty": 0.5, "unit": "tsp", "item": "ginger-green chilli paste & 1/4 tsp turmeric"},
                {"qty": 1.0, "unit": "pinch", "item": "asafoetida (hing) & salt to taste"},
                {"qty": 1.0, "unit": "tsp", "item": "oil with mustard seeds, sesame seeds & curry leaves"},
                {"qty": 2.0, "unit": "tbsp", "item": "fresh grated coconut & chopped coriander"}
            ],
            "prep_instructions": "Whisk besan, buttermilk, turmeric, ginger-chilli paste, hing, and salt until completely lump-free.",
            "steps": [
                "Cook the smooth mixture in a heavy non-stick pan over low heat, stirring continuously for 7-8 minutes until thick and glossy.",
                "Do the plate test: spread a drop on a flat plate; if it peels cleanly when cool, the batter is ready.",
                "Quickly spread the hot batter thinly over the back of greased steel plates or a clean countertop using a flat spatula.",
                "Let cool for 3 minutes, sprinkle half the coconut and coriander, cut into 2-inch strips, and roll tightly into spirals.",
                "Heat 1 tsp oil, splutter mustard seeds, sesame seeds, and curry leaves, and pour over the khandvi rolls."
            ],
            "nutrition_per_serving": {"calories": 210, "protein_g": 10, "carbs_g": 26, "fats_g": 7, "fiber_g": 4},
            "dietitian_tip": "Khandvi uses buttermilk and gram flour with just 1 tsp total oil for two servings, making it one of the lightest Gujarati savories."
        },
        "handvo": {
            "name": "Crispy Vegetable & Mixed-Dal Gujarati Handvo",
            "dish_key": "handvo",
            "cuisine": "gujarati",
            "category": "gujarati farsan breakfast dinner snack high-protein",
            "badge": "NUTRIENT POWERHOUSE",
            "description": "Savory lentil-and-rice bake packed with grated lauki (bottle gourd), carrots, and a crackling sesame-mustard crust.",
            "prep_time": "15 mins (plus soaking)",
            "cook_time": "20 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "fermented handvo batter (rice, chana dal, tuvar dal, urad dal)"},
                {"qty": 0.75, "unit": "cup", "item": "grated bottle gourd (lauki/dudhi) & grated carrot"},
                {"qty": 2.0, "unit": "tbsp", "item": "fresh green peas or sweet corn & chopped methi"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-garlic-green chilli paste & 1/4 tsp turmeric"},
                {"qty": 1.5, "unit": "tsp", "item": "sesame seeds (til), mustard seeds (rai) & cumin"},
                {"qty": 2.0, "unit": "tsp", "item": "cold-pressed peanut oil"}
            ],
            "prep_instructions": "Squeeze excess water lightly from grated lauki and fold into fermented handvo batter along with carrots, ginger-chilli paste, turmeric, and salt.",
            "steps": [
                "Heat 1.5 tsp oil in a heavy cast-iron or non-stick pan. Add mustard seeds, cumin, hing, curry leaves, and half the sesame seeds.",
                "Pour the vegetable-packed handvo batter into the pan and sprinkle remaining sesame seeds on top.",
                "Cover tightly with a lid and cook on very low flame for 10-12 minutes until the bottom crust turns golden crisp.",
                "Carefully flip onto a plate and slide back into the pan with 1/2 tsp oil to crisp the second side for 7-8 minutes.",
                "Slice into warm wedges and serve with green chutney or masala chai."
            ],
            "nutrition_per_serving": {"calories": 325, "protein_g": 14, "carbs_g": 46, "fats_g": 9, "fiber_g": 7},
            "dietitian_tip": "Combining 3 pulses with rice and lauki gives Handvo all 9 essential amino acids while hiding generous veggies inside a crunchy crust."
        },
        "muthiya": {
            "name": "Steamed Dudhi & Methi Muthiya",
            "dish_key": "muthiya",
            "cuisine": "gujarati",
            "category": "gujarati farsan breakfast snack light",
            "badge": "STEAMED & HEALTHY",
            "description": "Wholesome steamed dumplings of grated bottle gourd, fenugreek leaves, whole wheat, and besan finished with a sesame-mustard tadka.",
            "prep_time": "15 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "grated bottle gourd (dudhi/lauki)"},
                {"qty": 0.5, "unit": "cup", "item": "chopped fresh methi leaves & coriander"},
                {"qty": 0.75, "unit": "cup", "item": "coarse whole wheat flour (bhakhri flour) + 2 tbsp besan"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-green chilli paste, turmeric & coriander-cumin powder"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, sesame seeds, curry leaves & pinch of hing"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed oil & 1 tsp lemon juice"}
            ],
            "prep_instructions": "Combine grated dudhi (with its natural moisture), methi, flours, spices, lemon juice, and 1/2 tsp oil into a soft cylindrical dough.",
            "steps": [
                "Shape the dough into two firm cylindrical logs.",
                "Place on a greased steamer plate and steam on medium-high flame for 15 minutes until firm.",
                "Let cool for 5 minutes and slice into 1/2-inch thick round medallions.",
                "Heat 1 tsp oil in a wide pan. Crackle mustard seeds, sesame seeds, hing, and curry leaves.",
                "Toss the sliced muthiyas gently for 2-3 minutes until lightly golden on the edges. Garnish with fresh coriander."
            ],
            "nutrition_per_serving": {"calories": 255, "protein_g": 9, "carbs_g": 39, "fats_g": 7, "fiber_g": 6},
            "dietitian_tip": "Dudhi Muthiya offers high hydration, soluble fiber, and zero deep-frying—ideal for weight loss and diabetic breakfast plans."
        },
        "patra": {
            "name": "Steamed Patra (Aloo Vadi / Colocasia Pinwheels)",
            "dish_key": "patra",
            "cuisine": "gujarati",
            "category": "gujarati farsan snack",
            "badge": "TRADITIONAL FARSAN",
            "description": "Tender colocasia (arbi) leaves layered with spiced tamarind-jaggery gram flour paste, steamed and pan-tossed with sesame.",
            "prep_time": "20 mins",
            "cook_time": "18 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 6.0, "unit": "pcs", "item": "medium colocasia (patra/arbi) leaves, deveined"},
                {"qty": 0.75, "unit": "cup", "item": "besan (gram flour)"},
                {"qty": 2.0, "unit": "tbsp", "item": "tamarind-date-jaggery pulp (khatta-meetha balance)"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-green chilli paste, turmeric, coriander-cumin powder"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, sesame seeds & 1.5 tsp oil"},
                {"qty": 2.0, "unit": "tbsp", "item": "grated fresh coconut & chopped coriander"}
            ],
            "prep_instructions": "Whisk besan, tamarind-jaggery pulp, spices, hing, and water into a thick spreadable paste. Trim thick stems from colocasia leaves.",
            "steps": [
                "Spread a thin layer of besan paste over the underside of a leaf, stack 3 leaves alternately, and roll tightly into a log.",
                "Steam the rolls for 15-18 minutes until firm and cooked through.",
                "Cool completely and slice into 1/2-inch pinwheel rounds.",
                "Heat 1.5 tsp oil in a skillet, add mustard seeds, sesame seeds, and curry leaves. Shallow-toss the pinwheels until lightly crisp.",
                "Garnish with fresh grated coconut and coriander."
            ],
            "nutrition_per_serving": {"calories": 270, "protein_g": 10, "carbs_g": 38, "fats_g": 8, "fiber_g": 6},
            "dietitian_tip": "Tamarind neutralizes the natural oxalates in colocasia leaves while adding digestive tartness and rich antioxidants."
        },
        "surti_locho": {
            "name": "Steamed Surti Masala Locho (Oil-Light)",
            "dish_key": "surti_locho",
            "cuisine": "gujarati",
            "category": "gujarati farsan street-food breakfast high-protein",
            "badge": "SURTI SPECIAL",
            "description": "Surat's iconic soft, savory steamed chana dal batter served warm with locho masala, mint chutney, onions, and crisp sev.",
            "prep_time": "15 mins (plus soaking)",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.75, "unit": "cup", "item": "split chana dal (soaked 4 hrs & ground coarse with 2 tbsp poha)"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-green chilli paste, turmeric & pinch of hing"},
                {"qty": 0.5, "unit": "tsp", "item": "fruit salt (Eno) for fluffiness"},
                {"qty": 1.0, "unit": "tsp", "item": "melted cow ghee or cold-pressed groundnut oil"},
                {"qty": 1.0, "unit": "tsp", "item": "Surti locho masala (black salt, cumin, chaat masala, chilli)"},
                {"qty": 2.0, "unit": "tbsp", "item": "finely chopped onions, coriander, mint chutney & light sev"}
            ],
            "prep_instructions": "Grind soaked chana dal and poha into a smooth yet airy batter. Stir in ginger-chilli paste, turmeric, hing, and salt.",
            "steps": [
                "Add Eno just before steaming and mix gently.",
                "Pour into a greased steamer plate and steam on high flame for 10-12 minutes (keep consistency soft and spoonable).",
                "Scoop warm locho onto a serving plate using a flat spatula.",
                "Drizzle 1/2 tsp melted ghee/oil per plate, dust generously with Surti locho masala, and top with green chutney, diced onions, coriander, and a light sprinkle of sev."
            ],
            "nutrition_per_serving": {"calories": 295, "protein_g": 15, "carbs_g": 38, "fats_g": 9, "fiber_g": 7},
            "dietitian_tip": "Unlike restaurant versions drenched in butter, homestyle steamed Locho delivers 15g plant protein from chana dal with controlled fat."
        },
        "dhebra": {
            "name": "Spiced Bajra & Methi Dhebra",
            "dish_key": "dhebra",
            "cuisine": "gujarati",
            "category": "gujarati farsan breakfast snack gluten-free",
            "badge": "MILLET SUPERFOOD",
            "description": "Nutritious pearl millet (bajra) flatbreads kneaded with fresh fenugreek leaves, sesame seeds, curd, and jaggery.",
            "prep_time": "15 mins",
            "cook_time": "10 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "pearl millet flour (Bajra no lot)"},
                {"qty": 0.25, "unit": "cup", "item": "jowar or whole wheat flour (for binding)"},
                {"qty": 0.75, "unit": "cup", "item": "finely chopped fresh methi leaves"},
                {"qty": 2.0, "unit": "tbsp", "item": "fresh curd (dahi) & 1 tsp grated jaggery"},
                {"qty": 1.0, "unit": "tsp", "item": "sesame seeds, ginger-chilli-garlic paste & turmeric"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed oil for tawa roasting"}
            ],
            "prep_instructions": "Mix bajra flour, methi leaves, sesame seeds, curd, jaggery, and spices. Knead with warm water into a soft dough.",
            "steps": [
                "Pat small portions between palms or roll gently on parchment paper into thick round flatbreads.",
                "Cook on a hot cast-iron tawa over medium flame until brown spots form.",
                "Brush a few drops of oil on both sides and roast until fragrant and crisp-tender.",
                "Serve hot with homemade curd, garlic chutney, or hot ginger masala chai."
            ],
            "nutrition_per_serving": {"calories": 285, "protein_g": 9, "carbs_g": 45, "fats_g": 7, "fiber_g": 6},
            "dietitian_tip": "Bajra is rich in magnesium, iron, and resistant starch—supporting hemoglobin health and steady winter energy."
        },
        "fafda": {
            "name": "Homestyle Baked/Crisp Besan Fafda with Papaya Sambharo",
            "dish_key": "fafda",
            "cuisine": "gujarati",
            "category": "gujarati farsan breakfast snack",
            "badge": "SUNDAY CLASSIC",
            "description": "Savory ajwain-spiced gram flour strips paired with refreshing raw papaya sambharo and warm besan chutney.",
            "prep_time": "15 mins",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "besan (gram flour)"},
                {"qty": 0.5, "unit": "tsp", "item": "ajwain (carom seeds), crushed + pinch of turmeric & hing"},
                {"qty": 0.25, "unit": "tsp", "item": "baking soda (papad kharo) & salt"},
                {"qty": 1.0, "unit": "cup", "item": "grated raw papaya (for fresh sambharo)"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed peanut oil for dough & air-frying/pan-crisping"}
            ],
            "prep_instructions": "Knead besan, ajwain, turmeric, baking soda, salt, and 1 tsp oil with minimal water into a smooth, stiff dough.",
            "steps": [
                "Divide into small ovals and stretch smoothly on a clean wooden board using the heel of your palm into thin ribbons (or roll thin).",
                "Pan-crisp on a heavy griddle/air-fryer at 175°C for 7-9 minutes until light golden and crisp (eliminating deep-frying excess oil).",
                "For Papaya Sambharo: heat 1/2 tsp oil, splutter mustard seeds, hing, and slit green chillies, toss grated raw papaya with turmeric and salt for 1 minute.",
                "Serve crisp fafda with warm papaya sambharo and besan kadhi chutney."
            ],
            "nutrition_per_serving": {"calories": 265, "protein_g": 12, "carbs_g": 34, "fats_g": 8, "fiber_g": 6},
            "dietitian_tip": "Air-frying or tawa-crisping Fafda cuts fat by 65%, while raw papaya provides papain enzymes that aid protein digestion."
        },
        "gathiya": {
            "name": "Soft Bhavnagari Gathiya (Air-Crisped) & Sambharo",
            "dish_key": "gathiya",
            "cuisine": "gujarati",
            "category": "gujarati farsan snack",
            "badge": "SAURASHTRA SPECIAL",
            "description": "Peppercorn and ajwain-infused gram flour sticks made lighter for tea-time crunch, served with raw papaya sambharo.",
            "prep_time": "10 mins",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "besan (gram flour)"},
                {"qty": 0.5, "unit": "tsp", "item": "coarsely crushed black pepper & ajwain"},
                {"qty": 1.0, "unit": "pinch", "item": "hing & baking soda"},
                {"qty": 1.5, "unit": "tsp", "item": "peanut oil & warm water"},
                {"qty": 1.0, "unit": "cup", "item": "raw papaya-carrot sambharo"}
            ],
            "prep_instructions": "Whisk oil and water into an emulsion, then mix in besan, black pepper, ajwain, and hing into a soft piping dough.",
            "steps": [
                "Pipe strips onto a parchment-lined baking tray using a gathiya press or star piping tip.",
                "Bake or air-fry at 170°C for 10-12 minutes until dry, crisp, and tender inside.",
                "Serve warm alongside crunchy papaya sambharo and a cup of ginger-elaichi tea."
            ],
            "nutrition_per_serving": {"calories": 250, "protein_g": 11, "carbs_g": 31, "fats_g": 8, "fiber_g": 5},
            "dietitian_tip": "Portioning savory farsan with enzyme-rich raw papaya sambharo keeps blood sugar steady during evening tea."
        },
        "bhakri": {
            "name": "Crisp Gujarati Whole Wheat Masala Bhakri",
            "dish_key": "bhakri",
            "cuisine": "gujarati",
            "category": "gujarati farsan breakfast snack",
            "badge": "HOMESTYLE CLASSIC",
            "description": "Thick, biscuit-crisp whole wheat flatbread flavored with cumin, sesame seeds, and a touch of ghee, ideal with chai or shaak.",
            "prep_time": "10 mins",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "coarse whole wheat flour (bhakri lot)"},
                {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, sesame seeds & crushed ajwain"},
                {"qty": 0.25, "unit": "tsp", "item": "turmeric & mild red chilli powder"},
                {"qty": 1.5, "unit": "tsp", "item": "pure cow ghee or cold-pressed oil"},
                {"qty": 0.5, "unit": "tsp", "item": "rock salt"}
            ],
            "prep_instructions": "Rub ghee into coarse whole wheat flour and spices until crumbly, then knead with minimal water into a very firm dough.",
            "steps": [
                "Roll into thick 5-inch discs and prick lightly with a fork so it cooks evenly without puffing.",
                "Place on a pre-heated clay or iron tawa on slow flame.",
                "Press gently with a clean folded kitchen towel (or wooden dabhani) while roasting both sides until golden-crisp and nutty.",
                "Apply a drop of ghee if desired and serve hot with curd, chunda, or masala chai."
            ],
            "nutrition_per_serving": {"calories": 275, "protein_g": 8, "carbs_g": 46, "fats_g": 6, "fiber_g": 6},
            "dietitian_tip": "Coarse stone-ground wheat retains bran and germ, delivering slow-release energy and sustained morning satiety."
        },
        "gujarati_dal": {
            "name": "Authentic Sweet & Tangy Gujarati Tuvar Dal",
            "dish_key": "gujarati_dal",
            "cuisine": "gujarati",
            "category": "gujarati thali lunch dinner high-protein",
            "badge": "GUJARATI THALI",
            "description": "Silky spiced pigeon-pea lentil soup balanced with kokum/lemon, jaggery, raw peanuts, curry leaves, and whole-spice tadka.",
            "prep_time": "10 mins",
            "cook_time": "18 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.75, "unit": "cup", "item": "tuvar dal (split pigeon peas, washed & soaked 20 mins)"},
                {"qty": 1.0, "unit": "medium", "item": "ripe tomato, chopped + 2 tbsp raw peanuts"},
                {"qty": 2.0, "unit": "pcs", "item": "kokum petals (or 1 tbsp fresh lemon juice)"},
                {"qty": 1.0, "unit": "tsp", "item": "organic jaggery (gol) & 1 tsp ginger-chilli paste"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, cumin, methi seeds, 1 clove, 1 inch cinnamon"},
                {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee & 8 curry leaves"}
            ],
            "prep_instructions": "Pressure cook soaked tuvar dal with tomatoes, peanuts, turmeric, and 2.5 cups water for 4 whistles until completely soft.",
            "steps": [
                "Blend the cooked dal gently with a hand-whisk (ravaiya) until smooth and velvety.",
                "Add 1 cup warm water, kokum, jaggery, ginger-chilli paste, and salt. Simmer on low heat for 6-8 minutes.",
                "In a tadka pan, heat 1 tsp ghee. Add mustard seeds, cumin, methi seeds, clove, cinnamon, dried red chilli, hing, and curry leaves.",
                "Pour sizzling tadka directly into the simmering dal and cover immediately for 2 minutes to lock in aroma.",
                "Garnish with fresh coriander and serve with steamed rice or phulkas."
            ],
            "nutrition_per_serving": {"calories": 280, "protein_g": 15, "carbs_g": 42, "fats_g": 6, "fiber_g": 7},
            "dietitian_tip": "Peanuts and tuvar dal create a protein-dense lentil base, while kokum and methi seeds keep digestion light."
        },
        "vaghareli_khichdi": {
            "name": "Kathiyawadi Vaghareli Masala Khichdi",
            "dish_key": "vaghareli_khichdi",
            "cuisine": "gujarati",
            "category": "gujarati thali dinner lunch",
            "badge": "KATHIYAWADI COMFORT",
            "description": "Spiced one-pot moong dal and rice cooked with fresh vegetables, peanuts, whole spices, and a fragrant garlic-cumin tadka.",
            "prep_time": "10 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.5, "unit": "cup", "item": "split green or yellow moong dal"},
                {"qty": 0.5, "unit": "cup", "item": "rice (washed & soaked 15 mins)"},
                {"qty": 0.75, "unit": "cup", "item": "diced potatoes, green peas, carrots & tomatoes"},
                {"qty": 2.0, "unit": "tbsp", "item": "raw peanuts & 3 crushed garlic cloves (optional)"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, cumin, clove, bay leaf, turmeric & red chilli"},
                {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee or groundnut oil"}
            ],
            "prep_instructions": "Wash dal and rice together. Chop vegetables and prepare garlic-ginger-cumin paste.",
            "steps": [
                "Heat 1 tsp ghee in a pressure cooker. Add mustard seeds, cumin, bay leaf, clove, hing, curry leaves, and peanuts.",
                "Add crushed garlic, onions, and diced vegetables. Sauté for 2 minutes.",
                "Stir in turmeric, mild red chilli, coriander-cumin powder, and drained dal-rice.",
                "Pour 3.5 cups water and salt. Pressure cook for 3 whistles.",
                "Allow pressure to release naturally, garnish with coriander, and serve hot with Kathiyawadi Kadhi and roasted papad."
            ],
            "nutrition_per_serving": {"calories": 395, "protein_g": 16, "carbs_g": 60, "fats_g": 9, "fiber_g": 7},
            "dietitian_tip": "A classic Kathiyawadi night comfort meal—complete amino acids, potassium-rich vegetables, and gut-soothing spices."
        },
        "dal_dhokli": {
            "name": "Comforting Whole-Wheat Gujarati Dal Dhokli",
            "dish_key": "dal_dhokli",
            "cuisine": "gujarati",
            "category": "gujarati thali lunch dinner",
            "badge": "ONE-POT CLASSIC",
            "description": "Spiced whole-wheat pasta diamonds simmered right inside aromatic sweet-and-tangy Gujarati tuvar dal with peanuts.",
            "prep_time": "15 mins",
            "cook_time": "20 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.5, "unit": "cup", "item": "tuvar dal (cooked and whisked smooth)"},
                {"qty": 0.75, "unit": "cup", "item": "whole wheat flour (kneaded with turmeric, ajwain, chilli, salt & 1/2 tsp oil)"},
                {"qty": 2.0, "unit": "tbsp", "item": "raw peanuts"},
                {"qty": 2.0, "unit": "pcs", "item": "kokum petals (or lemon juice) & 1 tsp jaggery"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, cumin, clove, cinnamon, curry leaves & hing"},
                {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee"}
            ],
            "prep_instructions": "Cook tuvar dal with peanuts and whisk smooth. Roll spiced whole wheat dough into thin chapatis and cut into 1-inch diamond pieces (dhokli).",
            "steps": [
                "Dilute cooked dal with 2.5 cups water in a wide pot. Add kokum, jaggery, ginger-chilli paste, and bring to a rolling boil.",
                "Drop the whole-wheat dhokli diamonds one by one into the boiling dal so they don't stick.",
                "Simmer gently uncovered on medium-low flame for 12-14 minutes, stirring occasionally until dhoklis are tender and dal thickens.",
                "Temper with ghee, mustard seeds, cumin, curry leaves, clove, and hing. Pour over the dal dhokli.",
                "Garnish with fresh coriander and serve hot with a drizzle of ghee and chopped onions."
            ],
            "nutrition_per_serving": {"calories": 410, "protein_g": 17, "carbs_g": 65, "fats_g": 8, "fiber_g": 8},
            "dietitian_tip": "Cooking whole wheat directly inside spiced dal turns a Sunday comfort meal into a complete plant-protein and fiber powerhouse."
        },
        "rotlo_olo": {
            "name": "Bajra No Rotlo & Smoky Ringan No Olo",
            "dish_key": "rotlo_olo",
            "cuisine": "gujarati",
            "category": "gujarati thali dinner lunch gluten-free",
            "badge": "KATHIYAWADI HERITAGE",
            "description": "Hand-patted rustic pearl millet flatbread served with fire-roasted smoky eggplant mash sautéed with green garlic and spices.",
            "prep_time": "15 mins",
            "cook_time": "20 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.25, "unit": "cups", "item": "pearl millet flour (Bajra no lot)"},
                {"qty": 1.0, "unit": "large", "item": "bharta brinjal (eggplant), fire-roasted & peeled"},
                {"qty": 0.5, "unit": "cup", "item": "chopped spring onions, green garlic & green peas"},
                {"qty": 1.0, "unit": "medium", "item": "ripe tomato, finely chopped"},
                {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, ginger-chilli paste, turmeric, Kashmiri chilli"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed peanut oil & 1 tsp cow ghee for rotlo"}
            ],
            "prep_instructions": "Roast eggplant directly over open flame until skin chars and pulp softens. Peel and mash pulp. Knead bajra flour with warm water and salt.",
            "steps": [
                "Heat 1.5 tsp oil in a pan. Crackle cumin seeds and sauté green garlic, spring onions, and green peas for 2 minutes.",
                "Add tomatoes, turmeric, red chilli, and coriander-cumin powder. Cook until soft, then fold in smoky mashed eggplant. Simmer 5 minutes.",
                "For Rotlo: pat bajra dough gently between moist palms into a round rustic flatbread.",
                "Roast on a hot clay/iron tawa until spotted, then puff directly over open flame for 20 seconds.",
                "Top warm rotlo with a smear of ghee and serve with Ringan No Olo, fresh chaas, and jaggery."
            ],
            "nutrition_per_serving": {"calories": 350, "protein_g": 10, "carbs_g": 55, "fats_g": 9, "fiber_g": 10},
            "dietitian_tip": "Eggplant skin compounds (nasunin) and pearl millet fiber protect gut flora and support healthy blood sugar regulation."
        },
        "jowar_bhakri": {
            "name": "Gluten-Free Jowar Bhakri with Spiced Besan Pithla",
            "dish_key": "jowar_bhakri",
            "cuisine": "gujarati",
            "category": "gujarati thali lunch dinner gluten-free",
            "badge": "GLUTEN-FREE RURAL",
            "description": "Soft sorghum millet flatbread paired with warm, savory tempered gram-flour curry (Pithla / Zunka).",
            "prep_time": "10 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "white sorghum flour (Jowar no lot)"},
                {"qty": 0.5, "unit": "cup", "item": "besan (gram flour) whisked with 1.5 cups water"},
                {"qty": 1.0, "unit": "medium", "item": "onion, finely chopped + 4 garlic cloves"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, cumin, curry leaves, turmeric & hing"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed oil"}
            ],
            "prep_instructions": "Knead jowar flour with boiling hot water for elasticity. Whisk besan with water, turmeric, and salt.",
            "steps": [
                "Roll or pat jowar dough into thin rounds and roast on a hot tawa using a damp cloth to steam-puff evenly.",
                "For Pithla: heat oil, crackle mustard seeds, cumin, garlic, curry leaves, and sauté chopped onions.",
                "Slowly pour besan mixture while whisking continuously on low flame for 5-6 minutes until creamy and cooked.",
                "Garnish pithla with fresh coriander and serve hot with jowar bhakri."
            ],
            "nutrition_per_serving": {"calories": 335, "protein_g": 13, "carbs_g": 54, "fats_g": 7, "fiber_g": 8},
            "dietitian_tip": "Jowar is naturally gluten-free and alkaline-forming, while besan pithla delivers high vegetarian protein."
        },
        "fada_khichdi": {
            "name": "High-Fiber Gujarati Fada (Dalia) Vegetable Khichdi",
            "dish_key": "fada_khichdi",
            "cuisine": "gujarati",
            "category": "gujarati thali dinner lunch light",
            "badge": "WEIGHT LOSS HERO",
            "description": "Nutty cracked whole wheat (Fada/Dalia) pressure-cooked with yellow moong dal, lauki, and cumin tadka as a low-GI rice swap.",
            "prep_time": "10 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.5, "unit": "cup", "item": "broken wheat (Fada / Dalia)"},
                {"qty": 0.5, "unit": "cup", "item": "split yellow moong dal"},
                {"qty": 0.75, "unit": "cup", "item": "diced lauki, carrots & green peas"},
                {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, grated ginger, turmeric & hing"},
                {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee & 3.5 cups water"}
            ],
            "prep_instructions": "Dry-roast fada lightly for 2 minutes for nutty aroma. Wash moong dal and chop vegetables.",
            "steps": [
                "Heat 1 tsp ghee in a pressure cooker. Add cumin seeds, hing, and ginger.",
                "Sauté lauki, carrots, and peas for 1 minute.",
                "Add roasted fada, washed moong dal, turmeric, salt, and 3.5 cups water.",
                "Pressure cook for 3 whistles on medium flame. Serve hot with homemade curd or kadhi."
            ],
            "nutrition_per_serving": {"calories": 330, "protein_g": 15, "carbs_g": 52, "fats_g": 6, "fiber_g": 10},
            "dietitian_tip": "Replacing white rice with Fada (broken wheat) cuts glycemic load sharply and adds 10g dietary fiber per bowl."
        },
        "undhiyu": {
            "name": "Authentic Surti Homestyle Undhiyu (Oil-Light)",
            "dish_key": "undhiyu",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner",
            "badge": "SURTI KING OF SHAAK",
            "description": "Iconic slow-steamed winter vegetable medley with surti papdi, purple yam, baby brinjal, methi muthiyas, and green garlic-coconut masala.",
            "prep_time": "30 mins",
            "cook_time": "25 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.5, "unit": "cups", "item": "surti papdi (valor beans), purple yam (ratalu) & sweet potato cubes"},
                {"qty": 4.0, "unit": "pcs", "item": "small brinjals (slit) & 4 steamed methi muthiyas"},
                {"qty": 0.5, "unit": "cup", "item": "fresh coconut, green garlic, coriander, ginger & sesame paste (green masala)"},
                {"qty": 1.0, "unit": "tsp", "item": "ajwain (carom seeds), turmeric, coriander-cumin powder & hing"},
                {"qty": 2.0, "unit": "tsp", "item": "cold-pressed peanut oil & 1/2 cup water"}
            ],
            "prep_instructions": "Grind fresh coconut, coriander, green garlic, green chillies, sesame seeds, and spices into fragrant Surti green masala. Stuff slit brinjals gently.",
            "steps": [
                "Heat 2 tsp oil in a heavy wide pot (or pressure cooker without whistle). Add ajwain and hing.",
                "Layer surti papdi beans at the bottom, followed by cubed yam, sweet potato, stuffed baby brinjals, and leftover green masala.",
                "Place steamed methi muthiyas gently on top.",
                "Sprinkle 1/3 cup water around the sides, cover tightly with a lid (or weighted plate), and steam-cook on very low heat for 20-25 minutes without stirring roughly.",
                "Fluff gently from the sides and serve hot with whole wheat rotis or puri and shrikhand."
            ],
            "nutrition_per_serving": {"calories": 385, "protein_g": 12, "carbs_g": 54, "fats_g": 13, "fiber_g": 11},
            "dietitian_tip": "Steaming winter tubers, papdi beans, and methi muthiyas in a green coconut-garlic masala preserves maximum phytonutrients with 70% less oil than commercial undhiyu."
        },
        "sev_tameta": {
            "name": "Tangy Kathiyawadi Sev Tameta Nu Shaak",
            "dish_key": "sev_tameta",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner",
            "badge": "KATHIYAWADI SHAAK",
            "description": "Sweet, spicy, and tangy fresh tomato curry simmered with curry leaves and topped at serving with crisp besan sev.",
            "prep_time": "10 mins",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 3.0, "unit": "medium", "item": "ripe red tomatoes, finely chopped"},
                {"qty": 0.5, "unit": "cup", "item": "crisp medium ratlami or plain besan sev"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, cumin, ginger-garlic-chilli paste & curry leaves"},
                {"qty": 1.0, "unit": "tsp", "item": "jaggery (gol), turmeric, Kashmiri chilli & coriander powder"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed peanut oil"}
            ],
            "prep_instructions": "Finely chop ripe red tomatoes and prepare ginger-garlic-chilli paste.",
            "steps": [
                "Heat 1.5 tsp oil in a pan. Crackle mustard seeds, cumin seeds, hing, and curry leaves.",
                "Add ginger-garlic-chilli paste and sauté 30 seconds.",
                "Add chopped tomatoes, turmeric, red chilli, coriander powder, and salt. Cover and cook 6-7 minutes until juicy.",
                "Add 1/2 cup warm water and 1 tsp jaggery; simmer 3 minutes.",
                "Turn off heat, garnish with coriander, and stir in crisp sev right before serving with hot phulkas or bhakri."
            ],
            "nutrition_per_serving": {"calories": 245, "protein_g": 7, "carbs_g": 26, "fats_g": 12, "fiber_g": 4},
            "dietitian_tip": "Cooked tomatoes release bioavailable Lycopene—add sev only on your plate right before eating so it stays crunchy."
        },
        "bhindi_shaak": {
            "name": "Crispy Gujarati Bhinda Sambhariya Shaak",
            "dish_key": "bhindi_shaak",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner",
            "badge": "EVERYDAY SHAAK",
            "description": "Tender okra stuffed or tossed with roasted peanut, sesame, besan, and coriander-cumin spice masala.",
            "prep_time": "15 mins",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 250.0, "unit": "g", "item": "fresh tender okra (bhindi), washed, dried & slit"},
                {"qty": 2.0, "unit": "tbsp", "item": "roasted peanut powder + 1 tbsp besan (roasted)"},
                {"qty": 1.0, "unit": "tsp", "item": "sesame seeds, coriander-cumin powder, turmeric & amchur"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed oil & pinch of ajwain"}
            ],
            "prep_instructions": "Pat bhindi completely dry before slicing to avoid stickiness. Mix roasted peanut powder, besan, sesame, spices, and salt.",
            "steps": [
                "Stuff the spice mix inside slit bhindi (or toss directly in a wide pan).",
                "Heat 1.5 tsp oil in a flat pan, crackle ajwain and hing.",
                "Arrange bhindi and sauté uncovered on medium-low flame for 10-12 minutes, tossing gently until tender and crisp.",
                "Serve hot alongside rotli, Gujarati dal, and kachumber."
            ],
            "nutrition_per_serving": {"calories": 215, "protein_g": 7, "carbs_g": 18, "fats_g": 12, "fiber_g": 6},
            "dietitian_tip": "Okra mucilage acts as a prebiotic soluble fiber that binds excess cholesterol and moderates post-meal blood sugar."
        },
        "dudhi_chana_dal": {
            "name": "Homestyle Dudhi Chana Dal Nu Shaak",
            "dish_key": "dudhi_chana_dal",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner light high-protein",
            "badge": "GUT-FRIENDLY SHAAK",
            "description": "Hydrating bottle gourd (lauki/dudhi) pressure-cooked with protein-rich Bengal gram dal in a light tomato-cumin gravy.",
            "prep_time": "10 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 2.0, "unit": "cups", "item": "peeled & cubed bottle gourd (dudhi/lauki)"},
                {"qty": 0.35, "unit": "cup", "item": "chana dal (soaked 1 hour)"},
                {"qty": 1.0, "unit": "medium", "item": "tomato, finely chopped + 1 tsp ginger-chilli paste"},
                {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, mustard seeds, turmeric & dhana-jeeru"},
                {"qty": 1.0, "unit": "tsp", "item": "cold-pressed oil or ghee"}
            ],
            "prep_instructions": "Soak chana dal for 1 hour. Peel and dice tender dudhi into small cubes.",
            "steps": [
                "Heat 1 tsp oil/ghee in a pressure cooker. Crackle mustard seeds, cumin, curry leaves, and hing.",
                "Add ginger-chilli paste and chopped tomato; sauté 2 minutes.",
                "Add dudhi cubes, drained chana dal, turmeric, coriander-cumin powder, salt, and 1 cup water.",
                "Pressure cook for 3 whistles until dal is soft yet holds shape. Garnish with fresh coriander and lemon."
            ],
            "nutrition_per_serving": {"calories": 195, "protein_g": 9, "carbs_g": 28, "fats_g": 5, "fiber_g": 6},
            "dietitian_tip": "Pairing cooling bottle gourd with chana dal produces a protein-rich, low-calorie curry ideal for weight management and blood pressure."
        },
        "lasaniya_batata": {
            "name": "Fiery Kathiyawadi Lasaniya Batata",
            "dish_key": "lasaniya_batata",
            "cuisine": "gujarati",
            "category": "gujarati shaak dinner lunch",
            "badge": "KATHIYAWADI SPICE",
            "description": "Baby potatoes tossed in a vibrant, aromatic Kathiyawadi crushed garlic and Kashmiri red chilli masala.",
            "prep_time": "15 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 250.0, "unit": "g", "item": "baby potatoes (boiled, peeled & pricked)"},
                {"qty": 8.0, "unit": "cloves", "item": "fresh garlic crushed with 1 tbsp Kashmiri red chilli powder"},
                {"qty": 2.0, "unit": "tbsp", "item": "whisked fresh curd (dahi)"},
                {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, dhana-jeeru, turmeric & pinch of hing"},
                {"qty": 2.0, "unit": "tsp", "item": "cold-pressed groundnut oil"}
            ],
            "prep_instructions": "Boil baby potatoes until 90% tender, peel, and prick with a fork. Pound garlic and Kashmiri chilli with warm water into a vibrant red paste.",
            "steps": [
                "Heat 2 tsp groundnut oil in a pan. Crackle cumin seeds and hing.",
                "Add garlic-chilli paste and sauté on low flame for 2 minutes until fragrant.",
                "Stir in whisked curd smoothly, then add baby potatoes, turmeric, dhana-jeeru, and salt.",
                "Cover and simmer 6-8 minutes until potatoes absorb the fiery red masala. Serve hot with bajra rotlo and chaas."
            ],
            "nutrition_per_serving": {"calories": 230, "protein_g": 6, "carbs_g": 36, "fats_g": 7, "fiber_g": 4},
            "dietitian_tip": "Fresh crushed garlic provides heart-healthy allicin; pairing with bajra rotlo and chaas keeps the spice soothing on the gut."
        },
        "rasawala_batata": {
            "name": "Classic Homestyle Rasawala Batata Nu Shaak",
            "dish_key": "rasawala_batata",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner",
            "badge": "FESTIVE HOME SHAAK",
            "description": "Mildly spiced Gujarati tomato-potato curry with subtle sweetness, eaten across households with warm rotli or festive poori.",
            "prep_time": "10 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 2.0, "unit": "medium", "item": "potatoes (peeled & diced)"},
                {"qty": 2.0, "unit": "medium", "item": "ripe tomatoes, pureed or finely chopped"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, cumin, cinnamon, curry leaves & hing"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-chilli paste, jaggery, turmeric & dhana-jeeru"},
                {"qty": 1.5, "unit": "tsp", "item": "oil & 1.5 cups water"}
            ],
            "prep_instructions": "Cube potatoes and chop/puree fresh ripe tomatoes.",
            "steps": [
                "Heat 1.5 tsp oil in a pressure cooker. Add mustard seeds, cumin, cinnamon, curry leaves, and hing.",
                "Add ginger-chilli paste and tomatoes; sauté 3 minutes.",
                "Add cubed potatoes, spices, jaggery, salt, and 1.5 cups water. Pressure cook for 2 whistles.",
                "Lightly mash 3-4 potato cubes to thicken the broth naturally. Garnish with coriander."
            ],
            "nutrition_per_serving": {"calories": 210, "protein_g": 4, "carbs_g": 35, "fats_g": 6, "fiber_g": 4},
            "dietitian_tip": "Pair Rasawala Batata with protein-rich Gujarati dal or curd so the meal maintains a slow blood glucose curve."
        },
        "kaju_gathiya": {
            "name": "Kathiyawadi Kaju Gathiya Nu Shaak",
            "dish_key": "kaju_gathiya",
            "cuisine": "gujarati",
            "category": "gujarati shaak dinner lunch",
            "badge": "DHABA FAVORITE",
            "description": "Popular Kathiyawadi highway-style rich onion-tomato gravy studded with toasted cashews and crisp gathiya.",
            "prep_time": "10 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.5, "unit": "cup", "item": "thick Bhavnagari gathiya"},
                {"qty": 15.0, "unit": "pcs", "item": "whole cashews (kaju), lightly toasted"},
                {"qty": 2.0, "unit": "medium", "item": "tomatoes & 1 onion finely chopped"},
                {"qty": 1.0, "unit": "tsp", "item": "garlic-ginger paste, garam masala, Kashmiri chilli"},
                {"qty": 2.0, "unit": "tsp", "item": "cow ghee or groundnut oil"}
            ],
            "prep_instructions": "Chop onions and tomatoes finely. Lightly toast cashews in 1/2 tsp ghee.",
            "steps": [
                "Heat remaining oil/ghee, add cumin seeds, onions, and ginger-garlic paste; sauté until golden.",
                "Add tomatoes and spices. Simmer until glossy and thick, then add 1 cup hot water.",
                "Stir in toasted cashews and simmer 3 minutes.",
                "Add gathiya just 1 minute before serving with hot rotli or parathas."
            ],
            "nutrition_per_serving": {"calories": 340, "protein_g": 10, "carbs_g": 34, "fats_g": 18, "fiber_g": 5},
            "dietitian_tip": "Cashews supply heart-healthy monounsaturated fats and magnesium; balance the rich gravy with fresh kachumber salad."
        },
        "turiya_patra": {
            "name": "Gujarati Turiya Patra Nu Shaak",
            "dish_key": "turiya_patra",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner light",
            "badge": "SURTI SHAAK",
            "description": "Tender ridge gourd (turiya) simmered with steamed colocasia patra pinwheels in a comforting spiced masala.",
            "prep_time": "12 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 2.0, "unit": "cups", "item": "peeled & cubed ridge gourd (turiya)"},
                {"qty": 6.0, "unit": "pcs", "item": "steamed patra pinwheels"},
                {"qty": 1.0, "unit": "tsp", "item": "ajwain, sesame seeds, ginger-chilli paste, turmeric"},
                {"qty": 1.0, "unit": "tsp", "item": "cold-pressed oil & chopped coriander"}
            ],
            "prep_instructions": "Peel ridges from turiya (taste a small bit to ensure sweetness) and cube.",
            "steps": [
                "Heat 1 tsp oil in a pan, crackle ajwain, sesame seeds, and hing.",
                "Add turiya cubes, ginger-chilli paste, turmeric, dhana-jeeru, and salt. Cover and cook 6 minutes in its own moisture.",
                "Gently nestle steamed patra slices on top, cover, and simmer 4 more minutes so flavors meld.",
                "Serve hot with soft phulkas and fresh curd."
            ],
            "nutrition_per_serving": {"calories": 225, "protein_g": 7, "carbs_g": 33, "fats_g": 7, "fiber_g": 6},
            "dietitian_tip": "Ridge gourd is 95% water and low in calories, turning rich patra into a balanced, easy-to-digest lunch."
        },
        "mag_nu_shaak": {
            "name": "High-Protein Khatta Mag Nu Shaak (Green Moong)",
            "dish_key": "mag_nu_shaak",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner high-protein",
            "badge": "HIGH PROTEIN",
            "description": "Whole green moong beans slow-simmered with buttermilk (chaas), ginger, garlic, and cumin—famous across Gujarat for easy protein.",
            "prep_time": "10 mins (plus soaking)",
            "cook_time": "18 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.75, "unit": "cup", "item": "whole green moong (soaked 4 hrs & boiled soft)"},
                {"qty": 0.5, "unit": "cup", "item": "sour buttermilk (chaas) or 2 tbsp curd whisked in water"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-garlic-green chilli paste & cumin seeds"},
                {"qty": 1.0, "unit": "tsp", "item": "coriander-cumin powder, turmeric & curry leaves"},
                {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee or peanut oil"}
            ],
            "prep_instructions": "Pressure cook soaked whole green moong with turmeric and salt for 3 whistles until tender.",
            "steps": [
                "Heat 1 tsp ghee in a pot. Crackle cumin seeds, mustard seeds, curry leaves, hing, and sauté ginger-garlic-chilli paste.",
                "Pour in boiled green moong along with its broth.",
                "Lower the flame completely and stir in whisked buttermilk gently while simmering for 5 minutes.",
                "Garnish with fresh coriander and serve hot with bajra rotlo or khichdi."
            ],
            "nutrition_per_serving": {"calories": 265, "protein_g": 17, "carbs_g": 41, "fats_g": 4, "fiber_g": 11},
            "dietitian_tip": "Whole green moong + buttermilk provides 17g plant protein and 11g fiber per serving with minimal fat—ideal for PCOS and muscle recovery."
        },
        "ringan_batata": {
            "name": "Classic Ringan Batata Nu Shaak (Brinjal Potato)",
            "dish_key": "ringan_batata",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner",
            "badge": "HOMESTYLE FAVORITE",
            "description": "Everyday Gujarati home curry of baby brinjals and potatoes simmered with tomatoes, garlic, and coriander-cumin.",
            "prep_time": "10 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 150.0, "unit": "g", "item": "purple brinjals (ringan), cubed"},
                {"qty": 1.0, "unit": "medium", "item": "potato, cubed + 1 chopped tomato"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, cumin, ginger-garlic paste, dhana-jeeru"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed oil & 1/2 cup water"}
            ],
            "prep_instructions": "Cube brinjals into salted water to prevent browning. Cube potatoes and chop tomato.",
            "steps": [
                "Heat 1.5 tsp oil in a cooker or heavy pan. Crackle mustard seeds, cumin, and hing.",
                "Add ginger-garlic paste, tomato, and dry spices; sauté 2 minutes.",
                "Add drained brinjals, potatoes, salt, and 1/2 cup water. Pressure cook 2 whistles (or simmer covered 12 mins).",
                "Garnish with fresh coriander and serve warm with rotlis and dal-bhat."
            ],
            "nutrition_per_serving": {"calories": 195, "protein_g": 4, "carbs_g": 30, "fats_g": 6, "fiber_g": 5},
            "dietitian_tip": "Brinjals are low-calorie and high in chlorogenic acid, supporting healthy liver lipid metabolism."
        },
        "dabeli": {
            "name": "Authentic Kutchi Dabeli (Whole Wheat Pav)",
            "dish_key": "dabeli",
            "cuisine": "gujarati",
            "category": "gujarati street-food snack",
            "badge": "KUTCHI STREET FOOD",
            "description": "Sweet, tangy, and spicy mashed potato filling layered with dates-tamarind chutney, masala peanuts, pomegranate, and toasted whole-wheat pav.",
            "prep_time": "15 mins",
            "cook_time": "10 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 4.0, "unit": "pcs", "item": "whole wheat pav buns"},
                {"qty": 2.0, "unit": "medium", "item": "boiled potatoes, mashed"},
                {"qty": 1.5, "unit": "tbsp", "item": "Kutchi dabeli masala + 2 tbsp dates-tamarind chutney"},
                {"qty": 2.0, "unit": "tbsp", "item": "spicy garlic chutney, masala peanuts & pomegranate seeds"},
                {"qty": 1.5, "unit": "tsp", "item": "cow ghee or butter for toasting"}
            ],
            "prep_instructions": "Boil and mash potatoes. Prepare dabeli masala, sweet dates-tamarind chutney, and spicy garlic chutney.",
            "steps": [
                "Heat 1 tsp oil, stir in dabeli masala, dates-tamarind chutney, 1/4 cup water, and mashed potatoes. Mix until flavorful.",
                "Transfer potato mixture to a flat plate and garnish with fresh pomegranate, chopped coriander, grated coconut, and masala peanuts.",
                "Slit whole wheat pav, spread sweet and garlic chutneys inside, and stuff generously with the dabeli filling.",
                "Toast on a hot tawa with a touch of ghee until crisp outside, and roll edges in fine sev."
            ],
            "nutrition_per_serving": {"calories": 355, "protein_g": 9, "carbs_g": 58, "fats_g": 10, "fiber_g": 6},
            "dietitian_tip": "Using whole wheat pav, antioxidant-rich pomegranate pearls, and roasted peanuts upgrades Kutchi Dabeli into a satisfying evening treat."
        },
        "lilva_kachori": {
            "name": "Air-Fried Fresh Tuvar Lilva Kachori",
            "dish_key": "lilva_kachori",
            "cuisine": "gujarati",
            "category": "gujarati street-food snack farsan",
            "badge": "WINTER DELICACY",
            "description": "Fresh green pigeon peas (tuvar lilva) spiced with ginger, coconut, fennel, and lemon encased in crisp whole-wheat pastry.",
            "prep_time": "20 mins",
            "cook_time": "18 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "fresh green pigeon peas (tuvar lilva), coarsely crushed"},
                {"qty": 0.75, "unit": "cup", "item": "whole wheat flour (with 2 tbsp suji for crispness)"},
                {"qty": 2.0, "unit": "tbsp", "item": "fresh grated coconut, chopped coriander & sesame seeds"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-chilli paste, fennel seeds (saunf) & lemon juice"},
                {"qty": 2.0, "unit": "tsp", "item": "cold-pressed oil"}
            ],
            "prep_instructions": "Coarsely crush tuvar lilva (do not make a paste). Sauté filling with cumin, fennel, ginger-chilli, coconut, and lemon juice for 4 minutes; cool.",
            "steps": [
                "Knead whole wheat flour, suji, 1 tsp oil, and salt into a firm pastry dough.",
                "Roll small balls into 3-inch circles, place 1 tbsp lilva filling in the center, and seal edges neatly.",
                "Brush lightly with oil and air-fry or bake at 180°C for 16-18 minutes (flipping halfway) until golden and flaky.",
                "Serve hot with tamarind-date chutney and mint chutney."
            ],
            "nutrition_per_serving": {"calories": 295, "protein_g": 11, "carbs_g": 45, "fats_g": 8, "fiber_g": 7},
            "dietitian_tip": "Air-frying whole wheat Lilva Kachori gives authentic winter crunch while eliminating deep-fried trans fats."
        },
        "panki": {
            "name": "Steamed Gujarati Panki in Banana Leaf",
            "dish_key": "panki",
            "cuisine": "gujarati",
            "category": "gujarati street-food farsan light snack gluten-free",
            "badge": "ULTRA LIGHT",
            "description": "Delicate, wafer-thin rice flour crepes steamed between aromatic banana leaves with cumin, green chilli, and buttermilk.",
            "prep_time": "15 mins",
            "cook_time": "10 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.75, "unit": "cup", "item": "fine rice flour"},
                {"qty": 0.5, "unit": "cup", "item": "fresh buttermilk (chaas) + 1/2 cup water"},
                {"qty": 1.0, "unit": "tsp", "item": "cumin seeds (jeera), ginger-green chilli paste & turmeric"},
                {"qty": 4.0, "unit": "pcs", "item": "fresh banana leaf squares (or parchment paper), lightly oiled"}
            ],
            "prep_instructions": "Whisk rice flour, buttermilk, water, jeera, ginger-chilli paste, turmeric, and salt into a smooth pouring batter. Rest 15 minutes.",
            "steps": [
                "Lightly brush banana leaf squares with a drop of oil.",
                "Spread a thin layer of batter over one leaf square and cover with a second leaf square.",
                "Place on a hot tawa on medium flame and cook 2 minutes per side until leaves char slightly and the crepe peels cleanly.",
                "Serve hot wrapped in the fragrant banana leaf with spicy green coriander chutney."
            ],
            "nutrition_per_serving": {"calories": 175, "protein_g": 4, "carbs_g": 35, "fats_g": 2, "fiber_g": 2},
            "dietitian_tip": "At under 180 kcal and virtually fat-free, Gujarati Panki is an ideal light dinner or digestive recovery meal."
        },
        "chorafali": {
            "name": "Crispy Air-Crisped Gujarati Chorafali",
            "dish_key": "chorafali",
            "cuisine": "gujarati",
            "category": "gujarati street-food snack farsan",
            "badge": "DIWALI FARSAN",
            "description": "Spiced urad dal and chickpea flour crisp ribbons dusted with black salt and red chilli, served with tangy mint chutney.",
            "prep_time": "15 mins",
            "cook_time": "10 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.75, "unit": "cup", "item": "besan (gram flour) + 1/4 cup urad dal flour"},
                {"qty": 0.25, "unit": "tsp", "item": "baking soda, black salt (sanchal) & red chilli powder"},
                {"qty": 1.5, "unit": "tsp", "item": "oil & warm water"}
            ],
            "prep_instructions": "Knead besan, urad flour, soda, and salt into a tight dough. Pound briefly to make it pliable.",
            "steps": [
                "Roll out thin like papad and slice into 1.5-inch wide strips.",
                "Brush very lightly with oil and air-fry/bake at 185°C for 5-7 minutes until crisp and puffed.",
                "Immediately dust with a mix of black salt (sanchal) and Kashmiri red chilli powder. Serve with mint-coriander chutney."
            ],
            "nutrition_per_serving": {"calories": 220, "protein_g": 11, "carbs_g": 31, "fats_g": 5, "fiber_g": 5},
            "dietitian_tip": "Combining urad dal and besan makes Chorafali naturally high in protein without refined white flour."
        },
        "sukhdi": {
            "name": "Traditional Wheat-Jaggery Sukhdi (Gol Papdi)",
            "dish_key": "sukhdi",
            "cuisine": "gujarati",
            "category": "gujarati sweet snack",
            "badge": "ENERGY MITHAI",
            "description": "Melt-in-your-mouth roasted whole wheat flour fudge sweetened exclusively with organic jaggery and flavored with cardamom.",
            "prep_time": "5 mins",
            "cook_time": "12 mins",
            "base_servings": 4,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "coarse whole wheat flour"},
                {"qty": 0.5, "unit": "cup", "item": "finely chopped organic jaggery (deshi gol)"},
                {"qty": 0.35, "unit": "cup", "item": "pure cow ghee"},
                {"qty": 0.5, "unit": "tsp", "item": "cardamom powder & 1 tsp dry ginger powder (sunth)"},
                {"qty": 1.0, "unit": "tbsp", "item": "slivered almonds"}
            ],
            "prep_instructions": "Grease a flat thali with a drop of ghee. Finely chop jaggery so it melts evenly.",
            "steps": [
                "Heat ghee in a heavy-bottomed pan on low flame. Add whole wheat flour and stir continuously for 8-10 minutes until golden brown and nutty-fragrant.",
                "Turn OFF the gas completely and immediately mix in chopped jaggery, cardamom, and dry ginger powder until jaggery melts smoothly.",
                "Press quickly onto the greased thali, sprinkle slivered almonds, and cut into small diamond/square pieces while warm."
            ],
            "nutrition_per_serving": {"calories": 235, "protein_g": 4, "carbs_g": 30, "fats_g": 11, "fiber_g": 2},
            "dietitian_tip": "Unlike refined white sugar sweets, one small square of Sukhdi supplies bioavailable iron from jaggery and warming dry ginger."
        },
        "shrikhand": {
            "name": "Protein-Rich Kesar Elaichi Shrikhand",
            "dish_key": "shrikhand",
            "cuisine": "gujarati",
            "category": "gujarati sweet dessert high-protein",
            "badge": "PROBIOTIC MITHAI",
            "description": "Creamy strained hung yogurt (chakka) whipped with saffron milk, green cardamom, and crushed pistachios.",
            "prep_time": "10 mins (plus curd straining)",
            "cook_time": "0 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "thick hung curd (chakka, made from low-fat fresh dahi)"},
                {"qty": 2.0, "unit": "tbsp", "item": "organic honey, jaggery powder, or unrefined cane sugar"},
                {"qty": 1.0, "unit": "pinch", "item": "saffron strands soaked in 1 tbsp warm milk"},
                {"qty": 0.25, "unit": "tsp", "item": "cardamom & nutmeg powder"},
                {"qty": 1.0, "unit": "tbsp", "item": "slivered pistachios & almonds"}
            ],
            "prep_instructions": "Tie fresh curd in a muslin cloth in the fridge for 4 hours to drain excess whey and obtain thick chakka.",
            "steps": [
                "In a chilled bowl, whisk hung curd and sweetener together until airy and silky-smooth.",
                "Fold in saffron-infused milk, cardamom powder, and a pinch of nutmeg.",
                "Chill for 1 hour, garnish with pistachios and almonds, and serve with warm rotlis or as a cool dessert."
            ],
            "nutrition_per_serving": {"calories": 195, "protein_g": 12, "carbs_g": 21, "fats_g": 7, "fiber_g": 0},
            "dietitian_tip": "Hung curd concentrates casein protein and live probiotics, delivering 12g protein per bowl."
        },
        "dudhi_halwa": {
            "name": "Homestyle Low-Sugar Dudhi (Lauki) Halwa",
            "dish_key": "dudhi_halwa",
            "cuisine": "gujarati",
            "category": "gujarati sweet dessert light",
            "badge": "GUILT-FREE SWEET",
            "description": "Tender grated bottle gourd slow-simmered in milk with green cardamom, nutmeg, and toasted almonds.",
            "prep_time": "10 mins",
            "cook_time": "18 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 2.0, "unit": "cups", "item": "grated tender bottle gourd (dudhi/lauki)"},
                {"qty": 1.0, "unit": "cup", "item": "milk (or low-fat milk)"},
                {"qty": 1.5, "unit": "tbsp", "item": "organic jaggery powder or dates paste"},
                {"qty": 1.0, "unit": "tsp", "item": "pure cow ghee & 1/4 tsp cardamom powder"},
                {"qty": 1.0, "unit": "tbsp", "item": "chopped almonds & cashews"}
            ],
            "prep_instructions": "Peel, deseed, and grate fresh bottle gourd.",
            "steps": [
                "Heat 1 tsp ghee in a heavy pan. Sauté grated dudhi for 4-5 minutes until moisture reduces.",
                "Pour in milk and simmer on medium-low heat until milk reduces and coats the dudhi completely.",
                "Turn heat low, stir in sweetener and cardamom, and garnish with toasted nuts."
            ],
            "nutrition_per_serving": {"calories": 185, "protein_g": 6, "carbs_g": 24, "fats_g": 7, "fiber_g": 3},
            "dietitian_tip": "Vegetable-based halwa satisfies sweet cravings with high water content, potassium, and under 190 kcal."
        },
        "lapsi": {
            "name": "Traditional Festive Fada Ni Lapsi",
            "dish_key": "lapsi",
            "cuisine": "gujarati",
            "category": "gujarati sweet breakfast",
            "badge": "AUSPICIOUS SWEET",
            "description": "Aromatic broken wheat (fada) roasted in cow ghee and simmered with jaggery, cardamom, raisins, and cashews.",
            "prep_time": "5 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.5, "unit": "cup", "item": "coarse broken wheat (fada)"},
                {"qty": 0.35, "unit": "cup", "item": "organic jaggery (gol), melted in 1.5 cups hot water"},
                {"qty": 1.5, "unit": "tsp", "item": "pure cow ghee"},
                {"qty": 0.25, "unit": "tsp", "item": "cardamom powder, 6 raisins & chopped almonds"}
            ],
            "prep_instructions": "Dissolve jaggery in 1.5 cups hot water and keep ready.",
            "steps": [
                "Heat ghee in a heavy pot or cooker. Roast broken wheat on low flame for 5-6 minutes until light golden and fragrant.",
                "Carefully pour in hot jaggery water, stir well, and cover.",
                "Cook on low flame (or 2 whistles) until fluffy and grains separate cleanly.",
                "Fold in cardamom, raisins, and almonds. Serve warm."
            ],
            "nutrition_per_serving": {"calories": 265, "protein_g": 5, "carbs_g": 48, "fats_g": 6, "fiber_g": 4},
            "dietitian_tip": "Whole grain cracked wheat slows down jaggery absorption compared to semolina halwas."
        },
        "mohanthal": {
            "name": "Aromatic Saffron Besan Mohanthal (Light)",
            "dish_key": "mohanthal",
            "cuisine": "gujarati",
            "category": "gujarati sweet dessert",
            "badge": "ROYAL MITHAI",
            "description": "Rich roasted coarse chickpea flour fudge infused with warm saffron, cardamom, and pistachio slivers.",
            "prep_time": "10 mins",
            "cook_time": "20 mins",
            "base_servings": 4,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "coarse chickpea flour (magaj / ladu besan)"},
                {"qty": 0.25, "unit": "cup", "item": "pure cow ghee"},
                {"qty": 0.4, "unit": "cup", "item": "unrefined cane sugar or jaggery syrup"},
                {"qty": 0.25, "unit": "tsp", "item": "cardamom, saffron strands & sliced pistachios"}
            ],
            "prep_instructions": "Rub 1 tbsp warm milk and 1 tbsp ghee into coarse besan (dhabo method) and sieve for grainy texture.",
            "steps": [
                "Roast treated besan in remaining ghee on low heat for 12-14 minutes until deep golden and aromatic.",
                "Prepare a single-thread syrup with sugar/jaggery and 1/4 cup water + saffron.",
                "Fold syrup into warm roasted besan off-heat, pour into a greased tray, garnish with pistachios, and slice once set."
            ],
            "nutrition_per_serving": {"calories": 240, "protein_g": 6, "carbs_g": 28, "fats_g": 12, "fiber_g": 3},
            "dietitian_tip": "Besan gives Mohanthal higher protein and lower glycemic response than milk-mawa sweets—enjoy 1 small piece mindfully."
        },
        "chaas": {
            "name": "Probiotic Gujarati Masala Chaas (Buttermilk)",
            "dish_key": "chaas",
            "cuisine": "gujarati",
            "category": "gujarati drink side light",
            "badge": "PROBIOTIC HYDRATOR",
            "description": "Cooling churned yogurt drink seasoned with roasted cumin, fresh mint, coriander, ginger, and Himalayan black salt.",
            "prep_time": "5 mins",
            "cook_time": "0 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 0.75, "unit": "cup", "item": "fresh homemade curd (dahi)"},
                {"qty": 2.0, "unit": "cups", "item": "chilled or room-temp water"},
                {"qty": 1.0, "unit": "tsp", "item": "roasted cumin powder (shekelu jeeru)"},
                {"qty": 0.5, "unit": "tsp", "item": "black salt (sanchal) & finely chopped mint-coriander"},
                {"qty": 0.25, "unit": "tsp", "item": "grated ginger"}
            ],
            "prep_instructions": "Combine curd, water, mint, coriander, ginger, roasted cumin, and black salt.",
            "steps": [
                "Churn briskly with a traditional wooden hand-churner (jeroni) or blender for 20 seconds until frothy.",
                "Pour into tall glasses, dust a pinch of extra roasted jeera on top, and serve alongside lunch."
            ],
            "nutrition_per_serving": {"calories": 58, "protein_g": 3, "carbs_g": 5, "fats_g": 3, "fiber_g": 0},
            "dietitian_tip": "Drinking Masala Chaas after lunch restores digestive flora, cools body heat, and relieves afternoon bloating."
        },
        "sambharo": {
            "name": "Crunchy Gujarati Raw Papaya & Carrot Sambharo",
            "dish_key": "sambharo",
            "cuisine": "gujarati",
            "category": "gujarati side snack light",
            "badge": "DIGESTIVE SLAW",
            "description": "Flash-tossed shredded raw papaya, carrots, and cabbage tempered with mustard seeds and green chillies.",
            "prep_time": "10 mins",
            "cook_time": "3 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.5, "unit": "cups", "item": "shredded raw green papaya & carrots"},
                {"qty": 2.0, "unit": "pcs", "item": "slit green chillies"},
                {"qty": 0.5, "unit": "tsp", "item": "mustard seeds, turmeric & pinch of hing"},
                {"qty": 1.0, "unit": "tsp", "item": "cold-pressed oil & fresh lemon juice"}
            ],
            "prep_instructions": "Peel and shred raw green papaya and carrots into thin ribbons.",
            "steps": [
                "Heat 1 tsp oil in a wok. Crackle mustard seeds, hing, and slit green chillies.",
                "Toss shredded papaya and carrots with turmeric and salt on high heat for just 2 minutes so it remains crunchy.",
                "Turn off heat, squeeze fresh lemon juice, and serve with thepla, fafda, or lunch thali."
            ],
            "nutrition_per_serving": {"calories": 72, "protein_g": 1, "carbs_g": 11, "fats_g": 3, "fiber_g": 3},
            "dietitian_tip": "Raw green papaya is packed with natural Papain enzymes that accelerate protein breakdown and ease digestion."
        },
        "aamras": {
            "name": "Kesar Keri No Ras (Aamras) with Sunth & Cardamom",
            "dish_key": "aamras",
            "cuisine": "gujarati",
            "category": "gujarati sweet side",
            "badge": "SUMMER FAVORITE",
            "description": "Velvety Gir Kesar mango puree gently spiced with dry ginger (sunth) and cardamom for effortless digestion.",
            "prep_time": "10 mins",
            "cook_time": "0 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 2.0, "unit": "large", "item": "ripe Gir Kesar mangoes, peeled & pulp scooped"},
                {"qty": 0.5, "unit": "tsp", "item": "dry ginger powder (sunth) — essential for digestion"},
                {"qty": 0.25, "unit": "tsp", "item": "green cardamom powder & pinch of nutmeg"},
                {"qty": 1.0, "unit": "tsp", "item": "melted cow ghee (optional traditional touch)"}
            ],
            "prep_instructions": "Soak mangoes in water for 1 hour beforehand to reduce natural phytic heat, then squeeze and collect pulp.",
            "steps": [
                "Blend mango pulp briefly until smooth (avoid adding refined sugar; Kesar mangoes are naturally sweet).",
                "Whisk in dry ginger powder (sunth), cardamom, and a drop of ghee.",
                "Chill briefly and serve alongside warm whole-wheat rotlis."
            ],
            "nutrition_per_serving": {"calories": 165, "protein_g": 2, "carbs_g": 36, "fats_g": 2, "fiber_g": 3},
            "dietitian_tip": "Traditional Gujarati kitchens always add Sunth (dry ginger) to Aamras to balance natural fruit sugars and prevent heaviness."
        },
        "khichu": {
            "name": "Steamed Gujarati Masala Khichu",
            "dish_key": "khichu",
            "cuisine": "gujarati",
            "category": "gujarati farsan street-food snack light gluten-free",
            "badge": "MONSOON FAVORITE",
            "description": "Warm, comforting steamed rice-flour dough infused with cumin, ajwain, green chillies, and topped with a drizzle of groundnut oil & methia masala.",
            "prep_time": "5 mins",
            "cook_time": "10 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "fine rice flour (chokha no lot)"},
                {"qty": 2.5, "unit": "cups", "item": "water"},
                {"qty": 1.0, "unit": "tsp", "item": "cumin seeds, ajwain & green chilli-ginger paste"},
                {"qty": 0.25, "unit": "tsp", "item": "papad kharo (or baking soda) & salt"},
                {"qty": 1.0, "unit": "tsp", "item": "cold-pressed groundnut oil & methia pickle masala for garnish"}
            ],
            "prep_instructions": "Sift rice flour to avoid any lumps. Boil 2.5 cups water with cumin seeds, ajwain, green chilli paste, papad kharo, and salt.",
            "steps": [
                "Lower flame and slowly add rice flour while stirring briskly with a wooden rolling pin (velan) to form a smooth lump-free dough.",
                "Cover tightly and steam-cook on very low heat for 5-6 minutes.",
                "Scoop warm khichu into bowls, drizzle 1/2 tsp raw groundnut oil and sprinkle methia pickle masala on top."
            ],
            "nutrition_per_serving": {"calories": 215, "protein_g": 4, "carbs_g": 43, "fats_g": 3, "fiber_g": 2},
            "dietitian_tip": "Steamed Khichu is gluten-free, ultra-low fat, and easy to digest—especially soothing on rainy days or sensitive stomachs."
        },
        "methi_gota": {
            "name": "Air-Fried Soft Methi Na Gota (Fenugreek Fritters)",
            "dish_key": "methi_gota",
            "cuisine": "gujarati",
            "category": "gujarati farsan snack street-food",
            "badge": "MONSOON FARSAN",
            "description": "Fluffy fenugreek and chickpea flour dumplings spiced with crushed coriander seeds, fennel, and black pepper—air-fried instead of deep-fried.",
            "prep_time": "15 mins",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "fresh methi (fenugreek) leaves, chopped + 1/4 cup coriander"},
                {"qty": 1.0, "unit": "cup", "item": "coarse besan (gram flour) & 1 tbsp suji"},
                {"qty": 1.0, "unit": "tsp", "item": "crushed coriander seeds, fennel (saunf) & black peppercorns"},
                {"qty": 0.25, "unit": "tsp", "item": "baking soda, 1 tsp lemon juice & 1 tsp sugar/jaggery"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed oil for brushing"}
            ],
            "prep_instructions": "Whisk besan, suji, crushed spices, ginger-chilli paste, methi leaves, and water into a thick dropping batter.",
            "steps": [
                "Add lemon juice and baking soda just before cooking and fold gently until airy.",
                "Spoon round dumplings onto an appe pan (paniyaram pan) or greased air-fryer parchment.",
                "Brush lightly with oil and cook/air-fry at 180°C for 10-12 minutes until golden crisp outside and spongy inside.",
                "Serve piping hot with sweet-tangy dates-tamarind chutney and fried/roasted chillies."
            ],
            "nutrition_per_serving": {"calories": 240, "protein_g": 11, "carbs_g": 33, "fats_g": 7, "fiber_g": 6},
            "dietitian_tip": "Cooking Methi Gota in an appe pan or air-fryer cuts out 80% of deep-frying oil while keeping the iconic spongy crumb."
        },
        "dal_vada": {
            "name": "Crispy Gujarati Moong Dal Vada (Appe Pan)",
            "dish_key": "dal_vada",
            "cuisine": "gujarati",
            "category": "gujarati farsan street-food snack high-protein",
            "badge": "AHMEDABAD CLASSIC",
            "description": "Protein-rich soaked green moong dal fritters spiced with ginger, black pepper, and curry leaves—pan-crisped with minimal oil.",
            "prep_time": "15 mins (plus soaking)",
            "cook_time": "12 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 1.0, "unit": "cup", "item": "split green moong dal with skin (soaked 4 hrs)"},
                {"qty": 1.0, "unit": "tsp", "item": "ginger-green chilli paste & coarsely crushed black pepper"},
                {"qty": 1.0, "unit": "pinch", "item": "hing, chopped curry leaves & fresh coriander"},
                {"qty": 1.5, "unit": "tsp", "item": "groundnut oil for appe pan"},
                {"qty": 0.5, "unit": "cup", "item": "sliced onions & green chillies for serving"}
            ],
            "prep_instructions": "Drain soaked green moong dal and grind coarsely using minimal water. Whisk briskly for 2 minutes to incorporate air.",
            "steps": [
                "Fold in ginger-chilli paste, crushed pepper, curry leaves, hing, and rock salt.",
                "Heat an appe pan with 2-3 drops of oil per cavity.",
                "Spoon dal batter into cavities and roast covered on medium-low heat for 5-6 minutes per side until crunchy golden brown.",
                "Serve hot with raw sliced onions and roasted green chillies."
            ],
            "nutrition_per_serving": {"calories": 265, "protein_g": 17, "carbs_g": 36, "fats_g": 6, "fiber_g": 8},
            "dietitian_tip": "Split green moong dal with skin intact delivers 17g plant protein and 8g fiber—a far healthier monsoon snack."
        },
        "doodhpak": {
            "name": "Kesar Elaichi Gujarati Doodhpak",
            "dish_key": "doodhpak",
            "cuisine": "gujarati",
            "category": "gujarati sweet dessert",
            "badge": "FESTIVE CLASSIC",
            "description": "Slow-simmered aromatic saffron and cardamom basmati rice milk pudding studded with charoli, almonds, and pistachios.",
            "prep_time": "10 mins",
            "cook_time": "25 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 2.0, "unit": "cups", "item": "milk (whole or toned)"},
                {"qty": 2.0, "unit": "tbsp", "item": "Basmati rice (washed & soaked 20 mins)"},
                {"qty": 1.5, "unit": "tbsp", "item": "unrefined cane sugar or organic jaggery (added off-heat)"},
                {"qty": 1.0, "unit": "pinch", "item": "saffron strands, 1/4 tsp cardamom & nutmeg"},
                {"qty": 1.0, "unit": "tbsp", "item": "charoli (chironji), slivered almonds & pistachios"}
            ],
            "prep_instructions": "Soak Basmati rice with 1/2 tsp ghee for 20 minutes so grains break softly while simmering.",
            "steps": [
                "Bring milk to a gentle simmer in a wide heavy pot.",
                "Add soaked rice and saffron strands; simmer on low flame for 18-20 minutes, stirring occasionally until milk reduces slightly and rice is tender.",
                "Add sweetener, cardamom, nutmeg, charoli, and sliced nuts. Simmer 2 more minutes.",
                "Serve chilled or warm alongside whole-wheat rotlis or puri."
            ],
            "nutrition_per_serving": {"calories": 245, "protein_g": 9, "carbs_g": 32, "fats_g": 9, "fiber_g": 1},
            "dietitian_tip": "Using just 2 tbsp rice for 2 cups milk keeps Doodhpak creamy and calcium-rich without heavy calories."
        },
        "karela_shaak": {
            "name": "Sweet-Tangy Gujarati Bharwa Karela Nu Shaak",
            "dish_key": "karela_shaak",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner",
            "badge": "DIABETES SUPERFOOD",
            "description": "Sliced or stuffed bitter gourd balanced with roasted peanut-besan masala, fennel, amchur, and a whisper of jaggery.",
            "prep_time": "15 mins",
            "cook_time": "15 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 200.0, "unit": "g", "item": "fresh bitter gourd (karela), thinly sliced or slit"},
                {"qty": 2.0, "unit": "tbsp", "item": "roasted peanut powder + 1 tbsp besan"},
                {"qty": 1.0, "unit": "tsp", "item": "fennel powder, dhana-jeeru, amchur & 1/2 tsp jaggery"},
                {"qty": 1.5, "unit": "tsp", "item": "cold-pressed mustard or peanut oil"}
            ],
            "prep_instructions": "Rub sliced karela lightly with salt and turmeric for 15 minutes, then squeeze gently to soften bitterness.",
            "steps": [
                "Heat 1.5 tsp oil in a pan. Crackle cumin seeds and hing.",
                "Add squeezed karela slices and sauté covered on low flame for 8-10 minutes until tender.",
                "Sprinkle roasted peanut powder, besan, fennel, amchur, and jaggery. Toss on low heat for 3 minutes until masala roasts and coats evenly.",
                "Serve warm with phulkas and tuvar dal."
            ],
            "nutrition_per_serving": {"calories": 165, "protein_g": 6, "carbs_g": 17, "fats_g": 8, "fiber_g": 5},
            "dietitian_tip": "Karela contains charantin and polypeptide-p—natural plant compounds clinically shown to improve fasting blood glucose."
        },
        "kobi_shaak": {
            "name": "Homestyle Kobi Vatana Nu Shaak (Cabbage & Peas)",
            "dish_key": "kobi_shaak",
            "cuisine": "gujarati",
            "category": "gujarati shaak lunch dinner light",
            "badge": "TIFFIN CLASSIC",
            "description": "Quick, crunchy shredded cabbage and green peas stir-fried with mustard seeds, curry leaves, turmeric, and fresh lemon.",
            "prep_time": "10 mins",
            "cook_time": "10 mins",
            "base_servings": 2,
            "base_ingredients": [
                {"qty": 2.5, "unit": "cups", "item": "finely shredded fresh cabbage (kobi)"},
                {"qty": 0.5, "unit": "cup", "item": "fresh green peas (vatana)"},
                {"qty": 1.0, "unit": "tsp", "item": "mustard seeds, cumin, green chilli, curry leaves & turmeric"},
                {"qty": 1.0, "unit": "tsp", "item": "cold-pressed oil & fresh coriander"}
            ],
            "prep_instructions": "Wash and shred cabbage finely. Rinse green peas.",
            "steps": [
                "Heat 1 tsp oil in a pan. Crackle mustard seeds, cumin, hing, green chillies, and curry leaves.",
                "Add green peas and sauté 2 minutes.",
                "Add shredded cabbage, turmeric, and salt. Stir well and cover on medium heat for 5-6 minutes (no water needed; preserve light crunch).",
                "Garnish with fresh coriander and lemon juice. Serve hot with rotli or thepla."
            ],
            "nutrition_per_serving": {"calories": 125, "protein_g": 5, "carbs_g": 18, "fats_g": 4, "fiber_g": 6},
            "dietitian_tip": "Lightly steamed cabbage preserves sulforaphane and Vitamin C while adding volume for under 130 kcal."
        }
    }

