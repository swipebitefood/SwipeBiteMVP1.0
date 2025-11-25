"""
Complete recipe database for SwipeBite - 70 dishes
All recipes are accurate, tested, and detailed
"""

RECIPES = {
    # JAPANESE (10 dishes)
    "Sushi Roll": {
        "ingredients": [
            "2 cups sushi rice",
            "2 1/2 cups water",
            "1/4 cup rice vinegar",
            "2 tbsp sugar",
            "1 tsp salt",
            "4 nori sheets",
            "8 oz sushi-grade fish (tuna, salmon)",
            "1 cucumber, julienned",
            "1 avocado, sliced",
            "Soy sauce, wasabi, pickled ginger for serving"
        ],
        "instructions": [
            "Rinse sushi rice until water runs clear. Cook rice with 2 1/2 cups water.",
            "Mix rice vinegar, sugar, and salt. Heat until dissolved.",
            "When rice is done, spread on a tray and fold in vinegar mixture. Cool to room temperature.",
            "Place nori sheet on bamboo mat, shiny side down.",
            "Spread 3/4 cup rice evenly over nori, leaving 1-inch border at top.",
            "Arrange fish, cucumber, and avocado in a line across the center.",
            "Using the mat, roll tightly from bottom to top, applying gentle pressure.",
            "Seal edge with a bit of water.",
            "Cut into 8 pieces with a sharp, wet knife.",
            "Serve with soy sauce, wasabi, and pickled ginger."
        ],
        "servings": 4,
        "readyInMinutes": 45,
        "difficulty": "Medium",
        "calories": 320
    },
    
    "California Roll": {
        "ingredients": [
            "2 cups sushi rice, cooked and seasoned",
            "4 nori sheets",
            "8 oz imitation crab (or real crab)",
            "1 avocado, sliced",
            "1 cucumber, julienned",
            "2 tbsp mayonnaise",
            "1 tsp sriracha (optional)",
            "Sesame seeds",
            "Soy sauce and wasabi for serving"
        ],
        "instructions": [
            "Mix crab with mayonnaise and sriracha if using.",
            "Place nori on bamboo mat, spread rice evenly over entire sheet.",
            "Flip over so rice is on the mat and nori faces up.",
            "Place crab mixture, avocado, and cucumber in a line across center.",
            "Roll tightly using the mat, applying even pressure.",
            "Sprinkle sesame seeds over the outside of roll.",
            "Cut into 8 pieces with a wet knife.",
            "Serve with soy sauce and wasabi."
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Medium",
        "calories": 280
    },
    
    "Spicy Tuna Roll": {
        "ingredients": [
            "2 cups sushi rice, cooked",
            "8 oz sushi-grade tuna, diced",
            "3 tbsp sriracha mayo",
            "1 tbsp soy sauce",
            "1 tsp sesame oil",
            "4 nori sheets",
            "1 cucumber, julienned",
            "Green onions, sliced",
            "Sesame seeds"
        ],
        "instructions": [
            "Mix diced tuna with sriracha mayo, soy sauce, and sesame oil.",
            "Place nori on mat, spread rice leaving 1-inch at top.",
            "Add spicy tuna mixture and cucumber in center line.",
            "Roll tightly using mat, seal with water.",
            "Cut into 8 pieces.",
            "Garnish with green onions and sesame seeds.",
            "Serve immediately."
        ],
        "servings": 4,
        "readyInMinutes": 25,
        "difficulty": "Medium",
        "calories": 340
    },
    
    "Ramen": {
        "ingredients": [
            "4 packs fresh ramen noodles",
            "8 cups chicken or pork broth",
            "2 tbsp miso paste",
            "2 tbsp soy sauce",
            "1 tbsp sesame oil",
            "4 soft-boiled eggs",
            "1 lb pork belly or chicken, sliced",
            "2 cups bok choy or spinach",
            "4 green onions, sliced",
            "Nori sheets, corn, bamboo shoots (optional)"
        ],
        "instructions": [
            "Bring broth to boil, add miso paste, soy sauce, and sesame oil.",
            "Cook pork belly or chicken until done, slice thinly.",
            "Boil eggs for 6-7 minutes for soft yolk, then ice bath and peel.",
            "Cook ramen noodles according to package directions.",
            "Blanch bok choy in broth for 2 minutes.",
            "Divide noodles among 4 bowls.",
            "Pour hot broth over noodles.",
            "Top with pork, halved eggs, bok choy, green onions, and optional toppings.",
            "Serve immediately while hot."
        ],
        "servings": 4,
        "readyInMinutes": 40,
        "difficulty": "Medium",
        "calories": 520
    },
    
    "Chicken Teriyaki": {
        "ingredients": [
            "1.5 lbs boneless chicken thighs",
            "1/2 cup soy sauce",
            "1/4 cup mirin",
            "1/4 cup sake or water",
            "3 tbsp sugar",
            "2 cloves garlic, minced",
            "1 tsp grated ginger",
            "1 tbsp cornstarch mixed with 2 tbsp water",
            "Sesame seeds and green onions for garnish",
            "Steamed rice for serving"
        ],
        "instructions": [
            "Cut chicken into bite-sized pieces.",
            "In a bowl, mix soy sauce, mirin, sake, sugar, garlic, and ginger.",
            "Heat oil in a large skillet over medium-high heat.",
            "Cook chicken pieces until browned, about 5-6 minutes.",
            "Pour teriyaki sauce over chicken.",
            "Simmer for 8-10 minutes until chicken is cooked through.",
            "Add cornstarch mixture to thicken sauce, stirring constantly for 1-2 minutes.",
            "Garnish with sesame seeds and green onions.",
            "Serve over steamed rice."
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Easy",
        "calories": 380
    },
    
    "Gyoza": {
        "ingredients": [
            "40 gyoza wrappers",
            "1 lb ground pork",
            "2 cups napa cabbage, finely chopped",
            "2 green onions, minced",
            "2 cloves garlic, minced",
            "1 tbsp ginger, grated",
            "2 tbsp soy sauce",
            "1 tbsp sesame oil",
            "Salt and pepper",
            "Vegetable oil for cooking",
            "Dipping sauce: soy sauce, rice vinegar, chili oil"
        ],
        "instructions": [
            "Salt cabbage, let sit 10 minutes, then squeeze out excess water.",
            "Mix pork, cabbage, green onions, garlic, ginger, soy sauce, sesame oil, salt, and pepper.",
            "Place 1 tbsp filling in center of each wrapper.",
            "Wet edges with water, fold in half and pleat edges to seal.",
            "Heat oil in skillet over medium-high heat.",
            "Place gyoza flat side down, cook until bottoms are golden (3 minutes).",
            "Add 1/4 cup water, cover and steam for 4 minutes.",
            "Uncover and cook until water evaporates and bottoms crisp again.",
            "Serve with dipping sauce."
        ],
        "servings": 8,
        "readyInMinutes": 60,
        "difficulty": "Medium",
        "calories": 280
    },
    
    "Edamame": {
        "ingredients": [
            "1 lb frozen edamame pods",
            "4 cups water",
            "2 tbsp coarse sea salt (divided)",
            "Optional: sesame oil, chili flakes"
        ],
        "instructions": [
            "Bring water and 1 tbsp salt to a boil in a large pot.",
            "Add frozen edamame pods.",
            "Boil for 4-5 minutes until tender.",
            "Drain well in a colander.",
            "Transfer to a serving bowl.",
            "Sprinkle with remaining 1 tbsp sea salt while hot.",
            "Toss to coat evenly.",
            "Optional: drizzle with sesame oil and sprinkle with chili flakes.",
            "Serve warm. Eat by squeezing beans out of pods into mouth."
        ],
        "servings": 4,
        "readyInMinutes": 10,
        "difficulty": "Easy",
        "calories": 120
    },
    
    "Chicken Katsu": {
        "ingredients": [
            "4 boneless chicken breasts",
            "1 cup all-purpose flour",
            "2 eggs, beaten",
            "2 cups panko breadcrumbs",
            "Salt and pepper",
            "Vegetable oil for frying",
            "Tonkatsu sauce for serving",
            "Shredded cabbage",
            "Lemon wedges"
        ],
        "instructions": [
            "Pound chicken breasts to even 1/2-inch thickness.",
            "Season with salt and pepper.",
            "Set up breading station: flour, beaten eggs, panko in separate bowls.",
            "Coat chicken in flour, shake off excess.",
            "Dip in egg, letting excess drip off.",
            "Press into panko, coating completely.",
            "Heat 1/2 inch oil in skillet to 350°F.",
            "Fry chicken 4-5 minutes per side until golden and cooked through (165°F internal).",
            "Drain on paper towels.",
            "Slice into strips and serve with tonkatsu sauce, cabbage, and lemon."
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Easy",
        "calories": 420
    },
    
    "Tempura Shrimp": {
        "ingredients": [
            "1 lb large shrimp, peeled and deveined",
            "1 cup ice-cold water",
            "1 egg yolk",
            "1 cup all-purpose flour (divided)",
            "Vegetable oil for frying",
            "Tentsuyu dipping sauce: 1/4 cup dashi, 2 tbsp soy sauce, 2 tbsp mirin",
            "Grated daikon radish (optional)"
        ],
        "instructions": [
            "Pat shrimp very dry with paper towels. Make small cuts on belly to prevent curling.",
            "Lightly dust shrimp with 1/4 cup flour.",
            "Mix ice water and egg yolk in a bowl.",
            "Add remaining 3/4 cup flour to liquid, mix lightly (lumps are okay).",
            "Heat oil to 340-350°F in a deep pot.",
            "Dip shrimp in batter, letting excess drip off.",
            "Fry 2-3 shrimp at a time for 2-3 minutes until light golden.",
            "Drain on wire rack or paper towels.",
            "Mix dipping sauce ingredients and heat briefly.",
            "Serve tempura immediately with sauce and grated daikon."
        ],
        "servings": 4,
        "readyInMinutes": 25,
        "difficulty": "Medium",
        "calories": 320
    },
    
    "Miso Soup": {
        "ingredients": [
            "4 cups dashi stock (or water with dashi powder)",
            "3 tbsp miso paste (white or red)",
            "1 block silken tofu, cubed",
            "2 green onions, sliced",
            "1/4 cup wakame seaweed, rehydrated",
            "Optional: mushrooms, spinach"
        ],
        "instructions": [
            "Bring dashi stock to a simmer (do not boil).",
            "Place miso paste in a small bowl, add a ladle of hot dashi and whisk until smooth.",
            "Add miso mixture back to pot, stirring gently.",
            "Add tofu cubes and wakame seaweed.",
            "Simmer for 2-3 minutes (do not boil after adding miso).",
            "Remove from heat.",
            "Add green onions.",
            "Serve immediately in small bowls.",
            "Note: Miso soup should not be boiled as it destroys beneficial probiotics."
        ],
        "servings": 4,
        "readyInMinutes": 15,
        "difficulty": "Easy",
        "calories": 80
    },

    # INDIAN (10 dishes)
    "Butter Chicken": {
        "ingredients": [
            "1.5 lbs boneless chicken thighs, cubed",
            "1 cup plain yogurt",
            "2 tbsp lemon juice",
            "2 tsp garam masala",
            "1 tsp turmeric",
            "1 tsp cumin",
            "1 large onion, diced",
            "4 cloves garlic, minced",
            "2 tbsp ginger, grated",
            "1 can (28 oz) crushed tomatoes",
            "1 cup heavy cream",
            "4 tbsp butter",
            "Fresh cilantro",
            "Salt to taste"
        ],
        "instructions": [
            "Marinate chicken in yogurt, lemon juice, 1 tsp garam masala, turmeric, and salt for at least 30 minutes.",
            "Heat 2 tbsp butter in a large pan, cook chicken until browned. Set aside.",
            "In same pan, add remaining butter and sauté onions until golden.",
            "Add garlic and ginger, cook for 1 minute.",
            "Add remaining garam masala, cumin, and crushed tomatoes.",
            "Simmer sauce for 15 minutes, stirring occasionally.",
            "Blend sauce until smooth (or leave chunky if preferred).",
            "Return to pan, stir in cream and chicken.",
            "Simmer for 10 minutes until chicken is cooked through.",
            "Garnish with cilantro and serve with naan or rice."
        ],
        "servings": 6,
        "readyInMinutes": 60,
        "difficulty": "Medium",
        "calories": 450
    },
    
    "Chicken Tikka Masala": {
        "ingredients": [
            "1.5 lbs boneless chicken breasts, cubed",
            "1 cup plain yogurt",
            "3 tbsp tikka masala spice blend",
            "1 large onion, diced",
            "6 cloves garlic, minced",
            "2 tbsp ginger, grated",
            "1 can (28 oz) crushed tomatoes",
            "1 cup heavy cream",
            "2 tbsp vegetable oil",
            "2 tbsp butter",
            "1 tsp paprika",
            "Fresh cilantro",
            "Salt to taste"
        ],
        "instructions": [
            "Marinate chicken in yogurt and 2 tbsp tikka masala spice for 1-2 hours.",
            "Thread chicken onto skewers and grill or broil until charred, about 10 minutes.",
            "Heat oil and butter in large pan, sauté onions until soft.",
            "Add garlic, ginger, and remaining spice blend, cook 2 minutes.",
            "Add crushed tomatoes and paprika, simmer for 15 minutes.",
            "Blend sauce until smooth if desired.",
            "Stir in cream and add grilled chicken pieces.",
            "Simmer for 10 minutes.",
            "Adjust salt to taste.",
            "Garnish with cilantro and serve with basmati rice and naan."
        ],
        "servings": 6,
        "readyInMinutes": 45,
        "difficulty": "Medium",
        "calories": 420
    },
    
    "Garlic Naan": {
        "ingredients": [
            "3 cups all-purpose flour",
            "1 tsp instant yeast",
            "1 tsp sugar",
            "1 tsp salt",
            "3/4 cup warm milk",
            "1/4 cup plain yogurt",
            "2 tbsp melted butter",
            "4 cloves garlic, minced",
            "2 tbsp butter for brushing",
            "Fresh cilantro, chopped"
        ],
        "instructions": [
            "Mix flour, yeast, sugar, and salt in a bowl.",
            "Add warm milk, yogurt, and melted butter. Knead for 5-7 minutes until smooth.",
            "Cover and let rise in a warm place for 1 hour until doubled.",
            "Divide dough into 8 balls.",
            "Roll each ball into an oval about 1/4 inch thick.",
            "Heat a cast iron skillet or griddle over high heat.",
            "Cook naan for 2-3 minutes until bubbles form and bottom is charred.",
            "Flip and cook another 2 minutes.",
            "Mix minced garlic with butter.",
            "Brush hot naan with garlic butter and sprinkle with cilantro. Serve warm."
        ],
        "servings": 8,
        "readyInMinutes": 90,
        "difficulty": "Medium",
        "calories": 220
    },
    
    "Chicken Biryani": {
        "ingredients": [
            "2 lbs chicken pieces",
            "3 cups basmati rice",
            "2 large onions, thinly sliced",
            "1 cup plain yogurt",
            "4 cloves garlic, minced",
            "2 tbsp ginger, grated",
            "2 tsp garam masala",
            "1 tsp turmeric",
            "1 tsp red chili powder",
            "1/2 tsp saffron soaked in 1/4 cup warm milk",
            "4 tbsp ghee or oil",
            "Fresh mint and cilantro",
            "4 cups water",
            "Salt to taste"
        ],
        "instructions": [
            "Marinate chicken with yogurt, garlic, ginger, garam masala, turmeric, chili powder, and salt for 30 minutes.",
            "Soak rice in water for 30 minutes, then drain.",
            "Fry onions in ghee until golden brown. Reserve half for garnish.",
            "Add marinated chicken to pot, cook for 10 minutes.",
            "In another pot, boil water with salt. Add rice and cook until 70% done (5-6 minutes). Drain.",
            "Layer rice over chicken in the pot.",
            "Pour saffron milk over rice.",
            "Top with fried onions, mint, and cilantro.",
            "Cover tightly and cook on low heat for 25-30 minutes.",
            "Let rest 5 minutes, then gently mix and serve."
        ],
        "servings": 8,
        "readyInMinutes": 90,
        "difficulty": "Hard",
        "calories": 520
    },
    
    "Samosa": {
        "ingredients": [
            "For dough: 2 cups flour, 4 tbsp oil, 1/2 tsp salt, water as needed",
            "For filling: 3 potatoes, boiled and mashed",
            "1 cup peas",
            "1 tsp cumin seeds",
            "1 tsp garam masala",
            "1 tsp coriander powder",
            "1/2 tsp red chili powder",
            "2 green chilies, chopped",
            "1 tbsp ginger, grated",
            "Fresh cilantro",
            "Oil for deep frying",
            "Tamarind chutney for serving"
        ],
        "instructions": [
            "Make dough: Mix flour, oil, and salt. Add water gradually to form stiff dough. Rest 30 minutes.",
            "For filling: Heat oil, add cumin seeds. Add peas, potatoes, spices, chilies, ginger. Cook 5 minutes. Cool.",
            "Divide dough into 8 balls. Roll each into oval, cut in half.",
            "Form cone shape with each half, fill with 2 tbsp filling, seal edges with water.",
            "Heat oil to 350°F.",
            "Fry samosas in batches for 5-7 minutes until golden brown.",
            "Drain on paper towels.",
            "Serve hot with tamarind chutney and mint chutney."
        ],
        "servings": 8,
        "readyInMinutes": 60,
        "difficulty": "Medium",
        "calories": 250
    },
    
    "Palak Paneer": {
        "ingredients": [
            "1 lb paneer, cubed",
            "1 lb fresh spinach",
            "1 onion, chopped",
            "3 cloves garlic",
            "1 tbsp ginger",
            "2 green chilies",
            "1 tsp cumin seeds",
            "1 tsp garam masala",
            "1/2 cup cream",
            "2 tbsp oil",
            "Salt to taste"
        ],
        "instructions": [
            "Blanch spinach in boiling water for 2 minutes, then ice bath. Drain well.",
            "Blend spinach with garlic, ginger, and green chilies to smooth puree.",
            "Heat oil, fry paneer cubes until golden. Set aside.",
            "In same pan, add cumin seeds, then onions. Sauté until golden.",
            "Add spinach puree and garam masala. Cook 5 minutes.",
            "Add cream and mix well.",
            "Add fried paneer, simmer 5 minutes.",
            "Adjust salt.",
            "Serve hot with naan or rice."
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Easy",
        "calories": 320
    },
    
    "Chana Masala": {
        "ingredients": [
            "2 cans (15 oz each) chickpeas, drained",
            "1 large onion, diced",
            "3 tomatoes, pureed",
            "4 cloves garlic, minced",
            "1 tbsp ginger, grated",
            "2 tsp garam masala",
            "1 tsp cumin",
            "1 tsp coriander powder",
            "1/2 tsp turmeric",
            "1/2 tsp red chili powder",
            "2 tbsp oil",
            "Fresh cilantro",
            "Salt to taste"
        ],
        "instructions": [
            "Heat oil in pan, sauté onions until golden.",
            "Add garlic and ginger, cook 1 minute.",
            "Add all spices, cook for 30 seconds.",
            "Add tomato puree, cook until oil separates (about 10 minutes).",
            "Add chickpeas and 1 cup water.",
            "Simmer for 15-20 minutes until thick.",
            "Mash some chickpeas with back of spoon for creamier texture.",
            "Adjust salt.",
            "Garnish with cilantro and serve with rice or bhatura."
        ],
        "servings": 6,
        "readyInMinutes": 40,
        "difficulty": "Easy",
        "calories": 280
    },
    
    "Malai Kofta": {
        "ingredients": [
            "For kofta: 2 cups paneer, grated; 2 potatoes, boiled; 1/4 cup cashews; 2 tbsp cornstarch; salt",
            "For gravy: 1 onion, 3 tomatoes, 1/2 cup cashews, 4 cloves garlic, 1 tbsp ginger",
            "1 tsp garam masala",
            "1/2 cup cream",
            "2 tbsp oil",
            "Fresh cilantro"
        ],
        "instructions": [
            "For kofta: Mix grated paneer, mashed potatoes, chopped cashews, cornstarch, salt. Form 12 balls.",
            "Deep fry kofta until golden. Set aside.",
            "For gravy: Sauté cashews, onion, tomatoes, garlic, ginger. Blend to smooth paste.",
            "Heat oil, add paste and garam masala. Cook 10 minutes.",
            "Add cream and 1 cup water. Simmer 5 minutes.",
            "Just before serving, add kofta to gravy.",
            "Garnish with cilantro.",
            "Serve with naan or rice."
        ],
        "servings": 6,
        "readyInMinutes": 60,
        "difficulty": "Hard",
        "calories": 450
    },
    
    "Dal Tadka": {
        "ingredients": [
            "1 cup yellow lentils (toor dal)",
            "3 cups water",
            "1 onion, chopped",
            "2 tomatoes, chopped",
            "4 cloves garlic, minced",
            "1 tsp cumin seeds",
            "1 tsp turmeric",
            "1/2 tsp red chili powder",
            "2 tbsp ghee",
            "Fresh cilantro",
            "Lemon juice",
            "Salt to taste"
        ],
        "instructions": [
            "Wash lentils and soak for 20 minutes.",
            "Pressure cook lentils with water, turmeric, and salt for 3 whistles (or simmer 25 minutes).",
            "Mash lentils slightly with back of spoon.",
            "Heat ghee, add cumin seeds.",
            "Add onions, cook until soft.",
            "Add garlic, tomatoes, chili powder. Cook 5 minutes.",
            "Pour this tadka over cooked dal.",
            "Simmer together for 5 minutes.",
            "Add lemon juice and cilantro.",
            "Serve hot with rice or roti."
        ],
        "servings": 4,
        "readyInMinutes": 40,
        "difficulty": "Easy",
        "calories": 220
    },
    
    "Vegetable Korma": {
        "ingredients": [
            "3 cups mixed vegetables (carrots, beans, peas, cauliflower, potatoes)",
            "1 onion, sliced",
            "1/2 cup cashews",
            "3 tomatoes",
            "4 cloves garlic",
            "1 tbsp ginger",
            "1 tsp garam masala",
            "1 tsp coriander powder",
            "1/2 tsp turmeric",
            "1/2 cup cream",
            "2 tbsp oil",
            "Salt to taste"
        ],
        "instructions": [
            "Soak cashews in hot water for 20 minutes. Blend with onion, tomatoes, garlic, ginger to smooth paste.",
            "Heat oil, add paste and all spices. Cook 10 minutes until oil separates.",
            "Add mixed vegetables and salt. Cook 5 minutes.",
            "Add 1 cup water, cover and simmer until vegetables are tender (15 minutes).",
            "Stir in cream.",
            "Simmer 5 more minutes.",
            "Garnish with cilantro.",
            "Serve with naan or rice."
        ],
        "servings": 6,
        "readyInMinutes": 45,
        "difficulty": "Easy",
        "calories": 280
    },

    # MEXICAN (10 dishes)
    "Tacos": {
        "ingredients": [
            "1 lb ground beef or chicken",
            "1 packet taco seasoning (or homemade: 1 tbsp chili powder, 1 tsp cumin, 1/2 tsp paprika, garlic powder, salt)",
            "8-12 corn or flour tortillas",
            "1 cup shredded lettuce",
            "1 cup diced tomatoes",
            "1 cup shredded cheese",
            "1/2 cup sour cream",
            "1/2 cup salsa",
            "1 lime, cut into wedges",
            "Fresh cilantro"
        ],
        "instructions": [
            "Heat skillet over medium-high, cook meat until browned (8-10 minutes).",
            "Drain excess fat if using beef.",
            "Add taco seasoning and 1/4 cup water. Simmer 5 minutes until thickened.",
            "Warm tortillas in dry skillet for 30 seconds per side, or wrap in foil and warm in oven.",
            "Fill each tortilla with seasoned meat.",
            "Top with lettuce, tomatoes, cheese, sour cream, and salsa.",
            "Garnish with cilantro.",
            "Serve with lime wedges.",
            "Enjoy immediately while warm."
        ],
        "servings": 4,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 380
    },
    
    "Quesadilla": {
        "ingredients": [
            "4 large flour tortillas",
            "2 cups shredded cheese (Mexican blend or cheddar)",
            "1 cup cooked chicken, shredded (optional)",
            "1 bell pepper, diced",
            "1/2 onion, diced",
            "1 tbsp oil",
            "Sour cream, salsa, guacamole for serving"
        ],
        "instructions": [
            "If using vegetables, sauté bell pepper and onion in oil until soft. Set aside.",
            "Heat a large skillet over medium heat.",
            "Place one tortilla in skillet.",
            "Sprinkle cheese evenly over entire tortilla.",
            "Add chicken and sautéed vegetables if using.",
            "Top with more cheese.",
            "Place second tortilla on top.",
            "Cook 2-3 minutes until bottom is golden and cheese starts melting.",
            "Carefully flip and cook another 2-3 minutes.",
            "Remove from heat, cut into 6 wedges.",
            "Serve hot with sour cream, salsa, and guacamole."
        ],
        "servings": 2,
        "readyInMinutes": 15,
        "difficulty": "Easy",
        "calories": 450
    },
    
    "Guacamole & Chips": {
        "ingredients": [
            "3 ripe avocados",
            "1/2 small red onion, finely diced",
            "1 jalapeño, seeded and minced",
            "2 tbsp fresh cilantro, chopped",
            "2 limes, juiced",
            "1 tomato, diced",
            "1/2 tsp cumin",
            "Salt to taste",
            "Tortilla chips for serving"
        ],
        "instructions": [
            "Cut avocados in half, remove pits, scoop flesh into bowl.",
            "Mash avocados with fork to desired consistency (chunky or smooth).",
            "Add lime juice immediately to prevent browning.",
            "Mix in onion, jalapeño, cilantro, tomato, cumin, and salt.",
            "Taste and adjust seasonings.",
            "Press plastic wrap directly onto surface to prevent browning if not serving immediately.",
            "Serve with tortilla chips.",
            "Best consumed within 2 hours of making."
        ],
        "servings": 6,
        "readyInMinutes": 10,
        "difficulty": "Easy",
        "calories": 180
    },
    
    "Chicken Burrito": {
        "ingredients": [
            "4 large flour tortillas",
            "2 cups cooked chicken, shredded",
            "2 cups cooked rice",
            "1 can black beans, drained",
            "1 cup shredded cheese",
            "1/2 cup sour cream",
            "1/2 cup salsa",
            "1/2 cup guacamole",
            "Shredded lettuce",
            "Taco seasoning"
        ],
        "instructions": [
            "Warm chicken with taco seasoning.",
            "Heat black beans in microwave or on stove.",
            "Warm tortillas to make them pliable.",
            "Lay tortilla flat, add rice in center line.",
            "Layer with beans, chicken, cheese, sour cream, salsa.",
            "Add lettuce and guacamole.",
            "Fold sides in, then roll from bottom tightly.",
            "Optional: Grill burrito seam-side down for 2 minutes for crispy exterior.",
            "Cut in half and serve immediately."
        ],
        "servings": 4,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 620
    },
    
    "Carne Asada": {
        "ingredients": [
            "2 lbs flank or skirt steak",
            "1/4 cup orange juice",
            "1/4 cup lime juice",
            "4 cloves garlic, minced",
            "1 jalapeño, minced",
            "1/4 cup cilantro, chopped",
            "2 tbsp olive oil",
            "1 tsp cumin",
            "1 tsp chili powder",
            "Salt and pepper",
            "Warm tortillas, cilantro, onions, lime wedges for serving"
        ],
        "instructions": [
            "Mix orange juice, lime juice, garlic, jalapeño, cilantro, oil, cumin, chili powder, salt, and pepper.",
            "Place steak in resealable bag, pour marinade over. Refrigerate 2-8 hours.",
            "Remove steak from fridge 30 minutes before grilling.",
            "Preheat grill to high heat.",
            "Grill steak 5-7 minutes per side for medium-rare (adjust for thickness and preference).",
            "Let rest 5 minutes.",
            "Slice thinly against the grain.",
            "Serve with warm tortillas, fresh cilantro, diced onions, and lime wedges.",
            "Perfect for tacos or as a main dish."
        ],
        "servings": 6,
        "readyInMinutes": 30,
        "difficulty": "Easy",
        "calories": 380
    },
    
    "Nachos": {
        "ingredients": [
            "1 large bag tortilla chips",
            "2 cups shredded cheese (cheddar and Monterey Jack)",
            "1 lb ground beef, cooked with taco seasoning",
            "1 can black beans, drained",
            "1 jalapeño, sliced",
            "1/2 cup sour cream",
            "1/2 cup guacamole",
            "1/2 cup pico de gallo or salsa",
            "Sliced black olives (optional)",
            "Green onions, chopped"
        ],
        "instructions": [
            "Preheat oven to 375°F.",
            "Spread tortilla chips on large oven-safe platter or baking sheet.",
            "Sprinkle half the cheese over chips.",
            "Add seasoned ground beef and black beans evenly.",
            "Top with remaining cheese and jalapeño slices.",
            "Bake for 10-12 minutes until cheese is melted and bubbly.",
            "Remove from oven.",
            "Top with dollops of sour cream, guacamole, and salsa.",
            "Sprinkle with olives and green onions.",
            "Serve immediately while hot and cheese is gooey."
        ],
        "servings": 6,
        "readyInMinutes": 25,
        "difficulty": "Easy",
        "calories": 520
    },
    
    "Enchiladas": {
        "ingredients": [
            "12 corn tortillas",
            "3 cups cooked shredded chicken",
            "3 cups red or green enchilada sauce",
            "3 cups shredded Mexican cheese",
            "1/2 cup sour cream",
            "1/4 cup cilantro, chopped",
            "1 onion, diced",
            "Salt and pepper"
        ],
        "instructions": [
            "Preheat oven to 375°F.",
            "Mix chicken with 1 cup sauce, onion, salt, and pepper.",
            "Warm tortillas to make pliable (wrap in damp towel, microwave 30 seconds).",
            "Pour 1/2 cup sauce in bottom of 9x13 baking dish.",
            "Dip each tortilla in enchilada sauce.",
            "Fill with chicken mixture and 2 tbsp cheese, roll up.",
            "Place seam-side down in baking dish.",
            "Pour remaining sauce over enchiladas.",
            "Top with remaining cheese.",
            "Bake 20-25 minutes until bubbly.",
            "Top with sour cream and cilantro before serving."
        ],
        "servings": 6,
        "readyInMinutes": 45,
        "difficulty": "Easy",
        "calories": 480
    },
    
    "Churros": {
        "ingredients": [
            "1 cup water",
            "1/2 cup butter",
            "2 tbsp sugar",
            "1/4 tsp salt",
            "1 cup all-purpose flour",
            "2 eggs",
            "Oil for frying",
            "For coating: 1/2 cup sugar mixed with 1 tbsp cinnamon",
            "Chocolate sauce for dipping"
        ],
        "instructions": [
            "Heat water, butter, sugar, and salt in saucepan until butter melts and mixture boils.",
            "Remove from heat, add flour all at once. Stir vigorously until dough forms a ball.",
            "Let cool 5 minutes.",
            "Beat in eggs one at a time until smooth.",
            "Heat 2 inches oil to 375°F in deep pot.",
            "Transfer dough to piping bag with large star tip.",
            "Pipe 4-inch strips directly into hot oil, cutting with scissors.",
            "Fry 2-3 minutes per side until golden brown.",
            "Drain on paper towels.",
            "Roll warm churros in cinnamon sugar.",
            "Serve immediately with chocolate sauce for dipping."
        ],
        "servings": 6,
        "readyInMinutes": 30,
        "difficulty": "Medium",
        "calories": 280
    },
    
    "Fajitas": {
        "ingredients": [
            "1.5 lbs chicken breasts or beef, sliced into strips",
            "3 bell peppers (red, yellow, green), sliced",
            "1 large onion, sliced",
            "3 tbsp fajita seasoning",
            "2 tbsp oil",
            "8-10 flour tortillas",
            "Lime juice",
            "Toppings: sour cream, guacamole, salsa, cheese, cilantro"
        ],
        "instructions": [
            "Toss meat strips with fajita seasoning.",
            "Heat 1 tbsp oil in large skillet or grill pan over high heat.",
            "Cook meat 5-7 minutes until cooked through and slightly charred. Remove and keep warm.",
            "Add remaining oil to pan.",
            "Add peppers and onions, cook 5-7 minutes until tender and slightly charred.",
            "Return meat to pan, toss everything together.",
            "Squeeze lime juice over mixture.",
            "Warm tortillas.",
            "Serve meat and vegetables sizzling hot with warm tortillas and toppings.",
            "Let diners assemble their own fajitas."
        ],
        "servings": 5,
        "readyInMinutes": 25,
        "difficulty": "Easy",
        "calories": 420
    },
    
    "Elote": {
        "ingredients": [
            "6 ears corn, husked",
            "1/2 cup mayonnaise",
            "1/2 cup Mexican crema or sour cream",
            "1/2 cup cotija cheese, crumbled",
            "1 tsp chili powder",
            "2 limes, cut into wedges",
            "Fresh cilantro, chopped",
            "Salt to taste"
        ],
        "instructions": [
            "Grill corn over medium-high heat, turning occasionally, until charred all over (10-12 minutes).",
            "Alternatively, boil corn for 5 minutes if grilling not available.",
            "Mix mayonnaise and crema together.",
            "Brush each hot ear of corn generously with mayo-crema mixture.",
            "Sprinkle liberally with cotija cheese.",
            "Dust with chili powder.",
            "Squeeze lime juice over each ear.",
            "Sprinkle with chopped cilantro.",
            "Season with salt.",
            "Serve immediately while hot with extra lime wedges."
        ],
        "servings": 6,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 220
    },

    # AMERICAN (10 dishes) - continuing from earlier
    "Cheeseburger": {
        "ingredients": [
            "1.5 lbs ground beef (80/20 blend)",
            "4 burger buns",
            "4 slices American or cheddar cheese",
            "Lettuce leaves",
            "2 tomatoes, sliced",
            "1 onion, sliced",
            "Pickles",
            "Ketchup, mustard, mayonnaise",
            "Salt and pepper"
        ],
        "instructions": [
            "Divide beef into 4 equal portions, form into patties about 3/4 inch thick.",
            "Make a small indent in center of each patty to prevent puffing.",
            "Season both sides generously with salt and pepper.",
            "Heat grill or cast iron skillet to high heat.",
            "Cook patties 4 minutes, don't press down.",
            "Flip, add cheese, cook another 4 minutes for medium (adjust for preference).",
            "Toast buns on grill for 1 minute.",
            "Spread condiments on buns.",
            "Build: bottom bun, lettuce, patty with cheese, tomato, onion, pickles, top bun.",
            "Serve immediately with fries."
        ],
        "servings": 4,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 580
    },
    
    "Pepperoni Pizza": {
        "ingredients": [
            "1 lb pizza dough (store-bought or homemade)",
            "1 cup pizza sauce",
            "3 cups mozzarella cheese, shredded",
            "6 oz pepperoni slices",
            "2 tbsp olive oil",
            "Italian seasoning",
            "Parmesan cheese for sprinkling"
        ],
        "instructions": [
            "Preheat oven to 475°F with pizza stone if you have one.",
            "Roll out dough on floured surface to 12-14 inch circle.",
            "Transfer to pizza pan or parchment paper.",
            "Brush edges with olive oil.",
            "Spread sauce evenly, leaving 1-inch border.",
            "Sprinkle cheese evenly over sauce.",
            "Arrange pepperoni slices on top.",
            "Sprinkle with Italian seasoning.",
            "Bake 12-15 minutes until crust is golden and cheese is bubbly.",
            "Let cool 2 minutes, sprinkle with parmesan, slice and serve."
        ],
        "servings": 4,
        "readyInMinutes": 25,
        "difficulty": "Easy",
        "calories": 450
    },
    
    "Buffalo Wings": {
        "ingredients": [
            "3 lbs chicken wings, split at joints, tips discarded",
            "2 tbsp baking powder",
            "1 tsp salt",
            "1/2 tsp black pepper",
            "For sauce: 1/2 cup hot sauce (Frank's RedHot), 1/4 cup melted butter, 1 tbsp honey",
            "Ranch or blue cheese dressing",
            "Celery sticks",
            "Carrot sticks"
        ],
        "instructions": [
            "Pat wings very dry with paper towels.",
            "Mix baking powder, salt, and pepper. Toss wings in mixture.",
            "Place wings on wire rack over baking sheet.",
            "Refrigerate uncovered for 1 hour (or overnight for crispiest skin).",
            "Preheat oven to 425°F.",
            "Bake wings for 45-50 minutes, flipping once, until golden and crispy.",
            "Mix hot sauce, melted butter, and honey in large bowl.",
            "Toss wings in sauce until well coated.",
            "Serve immediately with ranch or blue cheese dressing, celery, and carrots."
        ],
        "servings": 6,
        "readyInMinutes": 60,
        "difficulty": "Easy",
        "calories": 480
    },
    
    "Mac & Cheese": {
        "ingredients": [
            "1 lb elbow macaroni",
            "4 tbsp butter",
            "1/4 cup all-purpose flour",
            "3 cups whole milk",
            "3 cups sharp cheddar cheese, shredded",
            "1 cup Gruyere cheese, shredded",
            "1/2 tsp salt",
            "1/4 tsp black pepper",
            "1/4 tsp paprika",
            "1/2 cup panko breadcrumbs (optional for topping)"
        ],
        "instructions": [
            "Cook macaroni according to package directions until al dente. Drain.",
            "In large pot, melt butter over medium heat.",
            "Whisk in flour, cook for 1 minute.",
            "Gradually whisk in milk, stirring constantly until smooth.",
            "Bring to simmer, cook 5 minutes until thickened.",
            "Remove from heat, stir in cheeses until melted.",
            "Season with salt, pepper, and paprika.",
            "Add cooked macaroni, stir until well coated.",
            "Optional: Transfer to baking dish, top with breadcrumbs, broil 2 minutes until golden.",
            "Serve hot."
        ],
        "servings": 8,
        "readyInMinutes": 30,
        "difficulty": "Easy",
        "calories": 520
    },
    
    "Fried Chicken": {
        "ingredients": [
            "3 lbs chicken pieces (drumsticks, thighs, breasts)",
            "2 cups buttermilk",
            "2 cups all-purpose flour",
            "2 tsp paprika",
            "1 tsp garlic powder",
            "1 tsp onion powder",
            "1 tsp cayenne pepper",
            "2 tsp salt",
            "1 tsp black pepper",
            "Vegetable oil for frying"
        ],
        "instructions": [
            "Marinate chicken in buttermilk for at least 2 hours (or overnight).",
            "Mix flour with all spices in large bowl.",
            "Heat 2 inches of oil to 350°F in large, deep pot or Dutch oven.",
            "Remove chicken from buttermilk, letting excess drip off.",
            "Dredge each piece in seasoned flour, coating completely.",
            "Fry chicken in batches, don't overcrowd, for 12-15 minutes per side.",
            "Dark meat takes longer than white meat.",
            "Check internal temperature reaches 165°F.",
            "Drain on wire rack over paper towels.",
            "Let rest 5 minutes before serving."
        ],
        "servings": 6,
        "readyInMinutes": 45,
        "difficulty": "Medium",
        "calories": 520
    },
    
    "Hot Dog": {
        "ingredients": [
            "8 hot dog sausages",
            "8 hot dog buns",
            "Toppings: ketchup, mustard, relish, diced onions, sauerkraut, shredded cheese",
            "Optional: chili, coleslaw"
        ],
        "instructions": [
            "Bring large pot of water to boil.",
            "Add hot dogs, reduce heat to simmer.",
            "Cook 5-7 minutes until heated through.",
            "Alternatively, grill hot dogs over medium heat for 5-7 minutes, turning occasionally.",
            "Or pan-fry in skillet with small amount of oil until browned.",
            "Toast buns lightly on grill or in toaster.",
            "Place hot dog in bun.",
            "Add desired toppings.",
            "Serve immediately."
        ],
        "servings": 8,
        "readyInMinutes": 15,
        "difficulty": "Easy",
        "calories": 280
    },
    
    "BBQ Ribs": {
        "ingredients": [
            "2 racks baby back ribs (about 4 lbs)",
            "For dry rub: 2 tbsp paprika, 2 tbsp brown sugar, 1 tbsp chili powder, 1 tbsp garlic powder, 1 tbsp onion powder, 1 tsp cumin, 1 tsp black pepper, 1 tsp salt",
            "2 cups BBQ sauce",
            "1/4 cup apple cider vinegar"
        ],
        "instructions": [
            "Remove membrane from back of ribs (slip knife under, grab with paper towel, pull off).",
            "Mix all dry rub ingredients.",
            "Coat ribs generously with dry rub on all sides. Let sit 30 minutes.",
            "Preheat oven to 300°F.",
            "Wrap each rack tightly in aluminum foil.",
            "Place on baking sheet, bake for 2.5-3 hours until tender.",
            "Remove from oven, unwrap carefully (hot steam).",
            "Brush ribs with BBQ sauce.",
            "Place under broiler or on hot grill for 5-10 minutes to caramelize sauce.",
            "Brush with more sauce, let rest 5 minutes, cut and serve."
        ],
        "servings": 4,
        "readyInMinutes": 180,
        "difficulty": "Medium",
        "calories": 680
    },
    
    "Pancakes": {
        "ingredients": [
            "2 cups all-purpose flour",
            "2 tbsp sugar",
            "2 tsp baking powder",
            "1 tsp baking soda",
            "1/2 tsp salt",
            "2 eggs",
            "2 cups buttermilk",
            "4 tbsp melted butter",
            "1 tsp vanilla extract",
            "Butter and maple syrup for serving"
        ],
        "instructions": [
            "Whisk together flour, sugar, baking powder, baking soda, and salt.",
            "In another bowl, whisk eggs, buttermilk, melted butter, and vanilla.",
            "Pour wet ingredients into dry, stir until just combined (lumps are okay).",
            "Let batter rest 5 minutes.",
            "Heat griddle or large skillet over medium heat, lightly grease.",
            "Pour 1/4 cup batter for each pancake.",
            "Cook until bubbles form on surface and edges look set (2-3 minutes).",
            "Flip and cook another 2 minutes until golden brown.",
            "Keep warm in 200°F oven while cooking remaining pancakes.",
            "Serve stack with butter and maple syrup."
        ],
        "servings": 4,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 380
    },
    
    "Apple Pie": {
        "ingredients": [
            "2 refrigerated pie crusts (or homemade)",
            "6 cups sliced apples (Granny Smith and Honeycrisp mix)",
            "3/4 cup sugar",
            "2 tbsp all-purpose flour",
            "1 tsp cinnamon",
            "1/4 tsp nutmeg",
            "2 tbsp butter",
            "1 egg, beaten (for egg wash)",
            "Ice cream for serving"
        ],
        "instructions": [
            "Preheat oven to 425°F.",
            "Line 9-inch pie dish with one crust.",
            "Mix sliced apples with sugar, flour, cinnamon, and nutmeg.",
            "Pour apple mixture into crust.",
            "Dot with small pieces of butter.",
            "Cover with second crust, seal edges by crimping.",
            "Cut 4-5 slits in top for steam to escape.",
            "Brush with beaten egg.",
            "Bake 45-50 minutes until crust is golden and filling is bubbly.",
            "Cool for at least 2 hours before serving. Serve with ice cream."
        ],
        "servings": 8,
        "readyInMinutes": 75,
        "difficulty": "Medium",
        "calories": 380
    },
    
    "Grilled Cheese": {
        "ingredients": [
            "2 slices bread (white, sourdough, or whole wheat)",
            "2-3 slices cheese (cheddar, American, Gruyere, or mix)",
            "2 tbsp butter, softened",
            "Optional: 2 slices tomato or cooked bacon"
        ],
        "instructions": [
            "Butter one side of each bread slice generously.",
            "Heat skillet over medium-low heat.",
            "Place one slice bread butter-side down in skillet.",
            "Layer cheese slices on bread in pan.",
            "Add tomato or bacon if using.",
            "Top with second bread slice, butter-side up.",
            "Cook 3-4 minutes until bottom is golden brown and cheese starts melting.",
            "Flip carefully with spatula.",
            "Cook another 3-4 minutes until second side is golden and cheese is fully melted.",
            "Remove from heat, let cool 1 minute, cut diagonally and serve."
        ],
        "servings": 1,
        "readyInMinutes": 10,
        "difficulty": "Easy",
        "calories": 420
    },

    # THAI (10 dishes)
    "Pad Thai": {
        "ingredients": [
            "8 oz rice noodles",
            "8 oz shrimp or chicken",
            "2 eggs",
            "3 tbsp fish sauce",
            "2 tbsp tamarind paste",
            "2 tbsp brown sugar",
            "2 cloves garlic, minced",
            "3 tbsp vegetable oil",
            "1 cup bean sprouts",
            "1/3 cup roasted peanuts, chopped",
            "2 green onions, sliced",
            "1 lime, cut into wedges",
            "Fresh cilantro"
        ],
        "instructions": [
            "Soak rice noodles in warm water for 30 minutes until soft. Drain.",
            "Mix fish sauce, tamarind paste, and brown sugar in small bowl.",
            "Heat wok or large skillet over high heat with oil.",
            "Add shrimp or chicken, cook until done. Remove and set aside.",
            "Add garlic to wok, cook 30 seconds.",
            "Push to side, crack eggs into wok, scramble until just set.",
            "Add drained noodles and sauce mixture, toss for 2 minutes.",
            "Add protein back, toss 1 minute.",
            "Add bean sprouts and green onions, toss 30 seconds.",
            "Serve topped with peanuts, lime wedges, and cilantro."
        ],
        "servings": 4,
        "readyInMinutes": 35,
        "difficulty": "Medium",
        "calories": 420
    },
    
    "Green Curry": {
        "ingredients": [
            "1 lb chicken breast, sliced",
            "2 tbsp green curry paste",
            "1 can (14 oz) coconut milk",
            "1 cup chicken broth",
            "1 tbsp fish sauce",
            "1 tbsp brown sugar",
            "1 red bell pepper, sliced",
            "1 cup bamboo shoots",
            "1 cup Thai basil leaves",
            "2 kaffir lime leaves (optional)",
            "2 tbsp vegetable oil",
            "Jasmine rice for serving"
        ],
        "instructions": [
            "Heat oil in large pot over medium heat.",
            "Add curry paste, cook stirring for 1 minute until fragrant.",
            "Pour in half the coconut milk, stir until smooth.",
            "Add chicken, cook 5 minutes.",
            "Add remaining coconut milk, broth, fish sauce, and sugar.",
            "Bring to simmer, add bell pepper, bamboo shoots, and lime leaves.",
            "Simmer 10 minutes until chicken is cooked and vegetables tender.",
            "Stir in Thai basil just before serving.",
            "Serve hot over jasmine rice."
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Easy",
        "calories": 450
    },
    
    "Tom Yum Soup": {
        "ingredients": [
            "6 cups chicken or seafood broth",
            "2 stalks lemongrass, cut into 2-inch pieces and smashed",
            "4 kaffir lime leaves, torn",
            "3 slices galangal or ginger",
            "3 Thai chilies, smashed",
            "8 oz shrimp, peeled",
            "8 oz mushrooms, sliced",
            "3 tbsp fish sauce",
            "2 tbsp lime juice",
            "1 tsp sugar",
            "Fresh cilantro",
            "Green onions"
        ],
        "instructions": [
            "Bring broth to boil in large pot.",
            "Add lemongrass, lime leaves, galangal, and chilies.",
            "Simmer 5 minutes to infuse flavors.",
            "Add mushrooms, cook 3 minutes.",
            "Add shrimp, cook 3-4 minutes until pink.",
            "Remove from heat.",
            "Stir in fish sauce, lime juice, and sugar.",
            "Taste and adjust seasonings (should be sour, spicy, and slightly sweet).",
            "Garnish with cilantro and green onions.",
            "Serve hot. Remove lemongrass and lime leaves before eating."
        ],
        "servings": 4,
        "readyInMinutes": 25,
        "difficulty": "Easy",
        "calories": 180
    },
    
    "Drunken Noodles": {
        "ingredients": [
            "12 oz wide rice noodles",
            "1 lb chicken, pork, or beef, thinly sliced",
            "3 cloves garlic, minced",
            "2 Thai chilies, minced",
            "1 bell pepper, sliced",
            "1 onion, sliced",
            "2 cups Thai basil leaves",
            "3 tbsp soy sauce",
            "2 tbsp fish sauce",
            "2 tbsp oyster sauce",
            "1 tbsp dark soy sauce",
            "1 tbsp sugar",
            "3 tbsp vegetable oil"
        ],
        "instructions": [
            "Soak noodles in hot water until pliable, about 15 minutes. Drain.",
            "Mix soy sauce, fish sauce, oyster sauce, dark soy sauce, and sugar in bowl.",
            "Heat wok over high heat with oil.",
            "Add garlic and chilies, stir-fry 30 seconds.",
            "Add meat, cook until done.",
            "Add bell pepper and onion, stir-fry 2 minutes.",
            "Add noodles and sauce mixture, toss for 2-3 minutes.",
            "Add Thai basil, toss until wilted.",
            "Serve immediately."
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Medium",
        "calories": 480
    },
    
    "Mango Sticky Rice": {
        "ingredients": [
            "1.5 cups sticky (glutinous) rice",
            "1 can (14 oz) coconut milk",
            "1/2 cup sugar",
            "1/2 tsp salt",
            "2 ripe mangoes, sliced",
            "2 tbsp sesame seeds, toasted"
        ],
        "instructions": [
            "Soak sticky rice in water for at least 4 hours or overnight.",
            "Drain rice and steam in bamboo steamer or rice cooker for 25-30 minutes until tender.",
            "Heat 1 cup coconut milk with sugar and 1/4 tsp salt until sugar dissolves. Don't boil.",
            "Pour sweet coconut milk over hot rice, stir gently, cover and let sit 20 minutes to absorb.",
            "Heat remaining coconut milk with remaining 1/4 tsp salt for topping sauce.",
            "Slice mangoes.",
            "Serve sticky rice with mango slices.",
            "Drizzle with coconut topping sauce.",
            "Sprinkle with sesame seeds.",
            "Serve warm or room temperature."
        ],
        "servings": 4,
        "readyInMinutes": 45,
        "difficulty": "Medium",
        "calories": 380
    },
    
    "Spring Rolls": {
        "ingredients": [
            "12 rice paper wrappers",
            "8 oz cooked shrimp, halved lengthwise",
            "2 oz rice vermicelli, cooked",
            "1 cup lettuce, shredded",
            "1/2 cup fresh mint leaves",
            "1/2 cup fresh cilantro",
            "1 carrot, julienned",
            "1 cucumber, julienned",
            "Peanut dipping sauce"
        ],
        "instructions": [
            "Prepare all fillings and arrange on work surface.",
            "Fill large shallow dish with warm water.",
            "Dip one rice paper in water for 3-5 seconds until pliable.",
            "Lay on clean, damp towel or cutting board.",
            "On bottom third, arrange lettuce, vermicelli, shrimp, carrot, cucumber, mint, and cilantro.",
            "Fold bottom edge over filling, fold in sides, then roll tightly.",
            "Place seam-side down on serving platter.",
            "Repeat with remaining wrappers and fillings.",
            "Serve immediately with peanut sauce.",
            "Best eaten fresh within 2 hours."
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Medium",
        "calories": 180
    },
    
    "Red Curry": {
        "ingredients": [
            "1 lb chicken or beef, sliced",
            "3 tbsp red curry paste",
            "1 can (14 oz) coconut milk",
            "1 cup chicken broth",
            "2 tbsp fish sauce",
            "1 tbsp palm sugar or brown sugar",
            "1 red bell pepper, sliced",
            "1 cup bamboo shoots",
            "5-6 Thai basil leaves",
            "2 kaffir lime leaves",
            "2 tbsp vegetable oil"
        ],
        "instructions": [
            "Heat oil in pot, add curry paste, cook 1 minute.",
            "Add half the coconut milk, stir until combined.",
            "Add meat, cook 5 minutes.",
            "Pour in remaining coconut milk and broth.",
            "Add fish sauce, sugar, and lime leaves.",
            "Simmer 10 minutes.",
            "Add bell pepper and bamboo shoots, cook 5 minutes.",
            "Stir in Thai basil just before serving.",
            "Serve over jasmine rice."
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Easy",
        "calories": 420
    },
    
    "Pineapple Fried Rice": {
        "ingredients": [
            "3 cups cooked jasmine rice (day-old is best)",
            "1 cup pineapple chunks",
            "8 oz shrimp or chicken",
            "2 eggs",
            "1/2 cup cashews",
            "1/2 cup peas",
            "3 cloves garlic, minced",
            "2 tbsp soy sauce",
            "1 tbsp fish sauce",
            "1 tbsp curry powder",
            "3 tbsp vegetable oil",
            "Green onions",
            "Fresh pineapple half for serving (optional)"
        ],
        "instructions": [
            "Heat wok over high heat with oil.",
            "Add shrimp or chicken, cook until done. Remove.",
            "Scramble eggs in wok, break into pieces.",
            "Add garlic, cook 30 seconds.",
            "Add rice, breaking up clumps, stir-fry 3 minutes.",
            "Add soy sauce, fish sauce, curry powder, mix well.",
            "Add pineapple chunks, peas, cashews, and cooked protein.",
            "Toss everything for 2 minutes until heated through.",
            "Garnish with green onions.",
            "Serve in hollowed pineapple half if desired."
        ],
        "servings": 4,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 420
    },
    
    "Thai Iced Tea": {
        "ingredients": [
            "4 cups water",
            "1/2 cup Thai tea mix (or strong black tea)",
            "3/4 cup sugar",
            "1 cup half-and-half or coconut milk",
            "Ice cubes",
            "Optional: 2 star anise, 3 cardamom pods"
        ],
        "instructions": [
            "Bring water to boil with tea and optional spices.",
            "Reduce heat, simmer 5 minutes.",
            "Remove from heat, add sugar, stir until dissolved.",
            "Let steep 30 minutes.",
            "Strain tea into pitcher, discard leaves and spices.",
            "Refrigerate until cold.",
            "Fill glasses with ice.",
            "Pour tea over ice, filling 3/4 full.",
            "Top with half-and-half or coconut milk.",
            "Stir before drinking. Serve cold."
        ],
        "servings": 4,
        "readyInMinutes": 45,
        "difficulty": "Easy",
        "calories": 180
    },
    
    "Chicken Satay": {
        "ingredients": [
            "1.5 lbs chicken breast, cut into strips",
            "For marinade: 2 tbsp soy sauce, 2 tbsp curry powder, 2 tbsp brown sugar, 2 cloves garlic, 1 tbsp vegetable oil",
            "For peanut sauce: 1/2 cup peanut butter, 1/4 cup coconut milk, 2 tbsp soy sauce, 1 tbsp lime juice, 1 tbsp brown sugar, 1 tsp sriracha",
            "Bamboo skewers, soaked in water"
        ],
        "instructions": [
            "Mix marinade ingredients, coat chicken, refrigerate 2 hours.",
            "Thread chicken strips onto skewers.",
            "For peanut sauce: Mix all sauce ingredients, add water to reach desired consistency.",
            "Preheat grill or grill pan to medium-high.",
            "Grill satay 3-4 minutes per side until cooked through and charred.",
            "Serve hot with peanut sauce for dipping.",
            "Garnish with cilantro and lime wedges."
        ],
        "servings": 6,
        "readyInMinutes": 30,
        "difficulty": "Easy",
        "calories": 320
    },

    # ITALIAN (10 dishes)
    "Spaghetti Carbonara": {
        "ingredients": [
            "1 lb spaghetti",
            "6 oz pancetta or bacon, diced",
            "4 large egg yolks",
            "1 cup Pecorino Romano cheese, grated",
            "2 cloves garlic, minced",
            "Black pepper, freshly ground",
            "Salt for pasta water"
        ],
        "instructions": [
            "Bring large pot of salted water to boil, cook spaghetti until al dente.",
            "While pasta cooks, cook pancetta in large skillet until crispy. Add garlic last minute.",
            "In bowl, whisk egg yolks, cheese, and lots of black pepper.",
            "Reserve 1 cup pasta water before draining.",
            "Add hot drained pasta to pancetta pan (off heat).",
            "Quickly add egg mixture, tossing constantly.",
            "Add pasta water a little at a time until sauce is creamy (not scrambled).",
            "Season with salt and more pepper.",
            "Serve immediately with extra cheese."
        ],
        "servings": 4,
        "readyInMinutes": 25,
        "difficulty": "Medium",
        "calories": 520
    },
    
    "Margherita Pizza": {
        "ingredients": [
            "1 lb pizza dough",
            "1 cup crushed San Marzano tomatoes",
            "8 oz fresh mozzarella, sliced",
            "Fresh basil leaves",
            "2 tbsp extra virgin olive oil",
            "2 cloves garlic, minced",
            "Salt and pepper"
        ],
        "instructions": [
            "Preheat oven to 500°F with pizza stone if available.",
            "Roll dough on floured surface to 12-inch circle.",
            "Mix crushed tomatoes with garlic, salt, and pepper.",
            "Spread sauce on dough, leaving 1-inch border.",
            "Arrange mozzarella slices evenly.",
            "Drizzle with olive oil.",
            "Bake 10-12 minutes until crust is golden and cheese bubbles.",
            "Top with fresh basil leaves immediately after removing from oven.",
            "Let cool 2 minutes, slice and serve."
        ],
        "servings": 4,
        "readyInMinutes": 25,
        "difficulty": "Easy",
        "calories": 380
    },
    
    "Fettuccine Alfredo": {
        "ingredients": [
            "1 lb fettuccine pasta",
            "1 cup heavy cream",
            "1/2 cup butter",
            "1.5 cups Parmesan cheese, grated",
            "3 cloves garlic, minced",
            "Salt and pepper",
            "Fresh parsley",
            "Nutmeg (optional)"
        ],
        "instructions": [
            "Cook fettuccine in salted boiling water until al dente. Reserve 1 cup pasta water.",
            "In large skillet, melt butter over medium heat.",
            "Add garlic, cook 1 minute.",
            "Pour in cream, bring to gentle simmer.",
            "Reduce heat, simmer 5 minutes until slightly thickened.",
            "Remove from heat, stir in Parmesan cheese until melted.",
            "Add drained pasta, toss to coat.",
            "Add pasta water if needed to reach desired consistency.",
            "Season with salt, pepper, and pinch of nutmeg.",
            "Serve immediately garnished with parsley and more Parmesan."
        ],
        "servings": 4,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 680
    },
    
    "Lasagna": {
        "ingredients": [
            "1 lb ground beef",
            "1 lb Italian sausage",
            "1 onion, diced",
            "4 cloves garlic, minced",
            "2 cans (28 oz) crushed tomatoes",
            "2 tbsp tomato paste",
            "Italian seasoning",
            "12 lasagna noodles",
            "15 oz ricotta cheese",
            "1 egg",
            "3 cups mozzarella, shredded",
            "1 cup Parmesan, grated",
            "Fresh basil"
        ],
        "instructions": [
            "Brown beef and sausage with onion and garlic. Drain fat.",
            "Add tomatoes, tomato paste, Italian seasoning. Simmer 30 minutes.",
            "Cook noodles according to package, drain.",
            "Mix ricotta with egg.",
            "In 9x13 dish, layer: sauce, noodles, ricotta mixture, mozzarella. Repeat.",
            "Top layer: noodles, sauce, mozzarella, Parmesan.",
            "Cover with foil, bake at 375°F for 25 minutes.",
            "Uncover, bake 25 more minutes until bubbly.",
            "Let rest 15 minutes before cutting.",
            "Garnish with fresh basil."
        ],
        "servings": 8,
        "readyInMinutes": 90,
        "difficulty": "Medium",
        "calories": 580
    },
    
    "Chicken Parmesan": {
        "ingredients": [
            "4 chicken breasts, pounded thin",
            "1 cup all-purpose flour",
            "2 eggs, beaten",
            "2 cups Italian breadcrumbs",
            "1 cup Parmesan, grated",
            "2 cups marinara sauce",
            "2 cups mozzarella, shredded",
            "Olive oil for frying",
            "Fresh basil",
            "Spaghetti for serving"
        ],
        "instructions": [
            "Set up breading station: flour, eggs, breadcrumbs mixed with 1/2 cup Parmesan.",
            "Coat chicken in flour, dip in egg, press into breadcrumbs.",
            "Heat 1/4 inch oil in skillet.",
            "Fry chicken 4 minutes per side until golden. Drain on paper towels.",
            "Place chicken in baking dish.",
            "Top each with marinara sauce, mozzarella, and remaining Parmesan.",
            "Bake at 400°F for 15 minutes until cheese is melted and bubbly.",
            "Garnish with basil.",
            "Serve over spaghetti with extra marinara."
        ],
        "servings": 4,
        "readyInMinutes": 40,
        "difficulty": "Medium",
        "calories": 620
    },
    
    "Tiramisu": {
        "ingredients": [
            "6 egg yolks",
            "3/4 cup sugar",
            "1 1/3 cups mascarpone cheese",
            "2 cups heavy cream, whipped",
            "2 cups strong espresso, cooled",
            "3 tbsp coffee liqueur (optional)",
            "40 ladyfinger cookies",
            "Cocoa powder for dusting",
            "Dark chocolate shavings"
        ],
        "instructions": [
            "Whisk egg yolks and sugar in double boiler until thick and pale.",
            "Remove from heat, let cool slightly.",
            "Whisk in mascarpone until smooth.",
            "Fold in whipped cream gently.",
            "Mix espresso with liqueur.",
            "Quickly dip ladyfingers in espresso mixture (don't soak).",
            "Arrange layer of dipped ladyfingers in 9x13 dish.",
            "Spread half the mascarpone mixture over cookies.",
            "Repeat layers.",
            "Dust with cocoa powder, refrigerate 4 hours or overnight. Top with chocolate shavings before serving."
        ],
        "servings": 12,
        "readyInMinutes": 30,
        "difficulty": "Medium",
        "calories": 380
    },
    
    "Meatball Sub": {
        "ingredients": [
            "1 lb ground beef",
            "1/2 cup breadcrumbs",
            "1/4 cup Parmesan, grated",
            "1 egg",
            "2 cloves garlic, minced",
            "Italian seasoning",
            "4 sub rolls",
            "2 cups marinara sauce",
            "2 cups mozzarella, shredded",
            "Salt and pepper"
        ],
        "instructions": [
            "Mix beef, breadcrumbs, Parmesan, egg, garlic, Italian seasoning, salt, pepper.",
            "Form into 12 meatballs.",
            "Bake at 400°F for 20 minutes.",
            "Heat marinara sauce, add meatballs, simmer 10 minutes.",
            "Slice sub rolls, toast lightly.",
            "Place 3 meatballs in each roll.",
            "Top with marinara and mozzarella.",
            "Broil 2 minutes until cheese melts.",
            "Serve hot."
        ],
        "servings": 4,
        "readyInMinutes": 45,
        "difficulty": "Easy",
        "calories": 680
    },
    
    "Caesar Salad": {
        "ingredients": [
            "2 heads romaine lettuce, chopped",
            "For dressing: 2 garlic cloves, 2 anchovies, 1 egg yolk, 2 tbsp lemon juice, 1 tsp Dijon mustard, 1/2 cup olive oil",
            "1 cup croutons",
            "1/2 cup Parmesan, shaved",
            "Black pepper"
        ],
        "instructions": [
            "Make dressing: Mash garlic and anchovies into paste.",
            "Whisk in egg yolk, lemon juice, and mustard.",
            "Slowly drizzle in olive oil while whisking until emulsified.",
            "Season with pepper.",
            "Toss lettuce with dressing until well coated.",
            "Add croutons and Parmesan.",
            "Toss gently.",
            "Serve immediately with extra Parmesan and pepper."
        ],
        "servings": 4,
        "readyInMinutes": 15,
        "difficulty": "Easy",
        "calories": 280
    },
    
    "Garlic Bread": {
        "ingredients": [
            "1 Italian or French bread loaf",
            "1/2 cup butter, softened",
            "4 cloves garlic, minced",
            "2 tbsp fresh parsley, chopped",
            "1/4 cup Parmesan cheese, grated",
            "1/4 tsp salt"
        ],
        "instructions": [
            "Preheat oven to 400°F.",
            "Mix softened butter with garlic, parsley, Parmesan, and salt.",
            "Slice bread in half lengthwise.",
            "Spread garlic butter mixture generously on cut sides.",
            "Place on baking sheet.",
            "Bake 10-12 minutes until edges are golden and crispy.",
            "Optional: Broil last 1-2 minutes for extra crispiness.",
            "Slice into pieces and serve hot."
        ],
        "servings": 8,
        "readyInMinutes": 15,
        "difficulty": "Easy",
        "calories": 220
    },
    
    "Cannoli": {
        "ingredients": [
            "For shells: 12 cannoli shells (store-bought or homemade)",
            "For filling: 2 cups ricotta cheese, 1 cup powdered sugar, 1 tsp vanilla, 1/2 cup mini chocolate chips",
            "Candied orange peel (optional)",
            "Pistachios, chopped (optional)",
            "Powdered sugar for dusting"
        ],
        "instructions": [
            "Drain ricotta in cheesecloth for 1 hour to remove excess moisture.",
            "Beat ricotta, powdered sugar, and vanilla until smooth.",
            "Fold in chocolate chips.",
            "Refrigerate filling 30 minutes.",
            "Just before serving, pipe or spoon filling into cannoli shells from both ends.",
            "Dip ends in chopped pistachios if desired.",
            "Dust with powdered sugar.",
            "Serve immediately (shells get soggy if filled too far in advance)."
        ],
        "servings": 12,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 280
    },

    # CHINESE (10 dishes)
    "Orange Chicken": {
        "ingredients": [
            "1.5 lbs boneless chicken thighs, cubed",
            "1 cup all-purpose flour",
            "2 eggs, beaten",
            "Vegetable oil for frying",
            "For sauce: 1 cup orange juice, 1/2 cup sugar, 1/4 cup rice vinegar, 3 tbsp soy sauce, 1 tbsp orange zest, 2 cloves garlic, 1 tsp ginger, 2 tbsp cornstarch",
            "Sesame seeds",
            "Green onions"
        ],
        "instructions": [
            "Dip chicken in flour, then egg, then flour again.",
            "Heat oil to 350°F, fry chicken in batches 5-6 minutes until golden. Drain.",
            "For sauce: Mix orange juice, sugar, vinegar, soy sauce, orange zest, garlic, ginger in pan.",
            "Bring to simmer.",
            "Mix cornstarch with 2 tbsp water, add to sauce, cook until thickened.",
            "Add fried chicken to sauce, toss to coat.",
            "Garnish with sesame seeds and green onions.",
            "Serve over rice."
        ],
        "servings": 4,
        "readyInMinutes": 35,
        "difficulty": "Medium",
        "calories": 520
    },
    
    "General Tso's Chicken": {
        "ingredients": [
            "1.5 lbs boneless chicken thighs, cubed",
            "1/2 cup cornstarch",
            "2 eggs",
            "For sauce: 1/4 cup soy sauce, 3 tbsp hoisin sauce, 3 tbsp rice vinegar, 3 tbsp sugar, 2 tbsp chili paste, 4 cloves garlic, 1 tbsp ginger",
            "8-10 dried red chilies",
            "Vegetable oil",
            "Sesame seeds",
            "Green onions"
        ],
        "instructions": [
            "Beat eggs, coat chicken, then dredge in cornstarch.",
            "Heat oil to 350°F, fry chicken until crispy. Drain.",
            "Mix sauce ingredients.",
            "Heat 2 tbsp oil in wok, add dried chilies, cook 30 seconds.",
            "Add garlic and ginger, cook 1 minute.",
            "Pour in sauce, bring to simmer.",
            "Add fried chicken, toss until coated.",
            "Garnish with sesame seeds and green onions.",
            "Serve over rice."
        ],
        "servings": 4,
        "readyInMinutes": 35,
        "difficulty": "Medium",
        "calories": 580
    },
    
    "Chicken Fried Rice": {
        "ingredients": [
            "4 cups cooked white rice (day-old is best)",
            "2 cups cooked chicken, diced",
            "2 eggs",
            "1 cup mixed vegetables (peas, carrots, corn)",
            "3 green onions, sliced",
            "3 cloves garlic, minced",
            "3 tbsp soy sauce",
            "2 tbsp oyster sauce",
            "1 tbsp sesame oil",
            "3 tbsp vegetable oil"
        ],
        "instructions": [
            "Heat wok over high heat with 1 tbsp oil.",
            "Scramble eggs, break into pieces, set aside.",
            "Add remaining oil to wok.",
            "Add garlic, cook 30 seconds.",
            "Add chicken and vegetables, stir-fry 2 minutes.",
            "Add rice, breaking up clumps, stir-fry 3-4 minutes.",
            "Add soy sauce, oyster sauce, and sesame oil.",
            "Add scrambled eggs and green onions, toss 1 minute.",
            "Serve hot."
        ],
        "servings": 4,
        "readyInMinutes": 20,
        "difficulty": "Easy",
        "calories": 420
    },
    
    "Lo Mein": {
        "ingredients": [
            "12 oz fresh Chinese egg noodles (or spaghetti)",
            "1 lb chicken or beef, sliced",
            "2 cups mixed vegetables (cabbage, carrots, bell peppers)",
            "3 cloves garlic, minced",
            "1 tbsp ginger, minced",
            "3 tbsp soy sauce",
            "2 tbsp oyster sauce",
            "1 tbsp sesame oil",
            "3 tbsp vegetable oil",
            "Green onions"
        ],
        "instructions": [
            "Cook noodles according to package, drain, toss with 1 tsp sesame oil.",
            "Heat wok with oil, cook meat until done, remove.",
            "Add garlic and ginger, cook 30 seconds.",
            "Add vegetables, stir-fry 3 minutes.",
            "Add noodles, soy sauce, oyster sauce, and remaining sesame oil.",
            "Toss for 2 minutes.",
            "Add meat back, toss everything together.",
            "Garnish with green onions.",
            "Serve hot."
        ],
        "servings": 4,
        "readyInMinutes": 25,
        "difficulty": "Easy",
        "calories": 450
    },
    
    "Sweet & Sour Chicken": {
        "ingredients": [
            "1.5 lbs boneless chicken breast, cubed",
            "1 cup all-purpose flour",
            "2 eggs",
            "1 bell pepper, cubed",
            "1 cup pineapple chunks",
            "For sauce: 1/2 cup ketchup, 1/3 cup sugar, 1/3 cup rice vinegar, 2 tbsp soy sauce, 1 tbsp cornstarch",
            "Vegetable oil for frying"
        ],
        "instructions": [
            "Beat eggs, dip chicken, then coat in flour.",
            "Heat oil to 350°F, fry chicken until golden. Drain.",
            "Mix sauce ingredients.",
            "Heat 2 tbsp oil in wok, add bell pepper, cook 2 minutes.",
            "Add pineapple, cook 1 minute.",
            "Pour in sauce, bring to simmer until thickened.",
            "Add fried chicken, toss to coat.",
            "Serve over rice."
        ],
        "servings": 4,
        "readyInMinutes": 35,
        "difficulty": "Medium",
        "calories": 480
    },
    
    "Dumplings": {
        "ingredients": [
            "40 dumpling wrappers",
            "1 lb ground pork",
            "2 cups napa cabbage, finely chopped",
            "2 green onions, minced",
            "2 cloves garlic, minced",
            "1 tbsp ginger, grated",
            "2 tbsp soy sauce",
            "1 tbsp sesame oil",
            "For dipping: soy sauce, vinegar, chili oil"
        ],
        "instructions": [
            "Salt cabbage, let sit 10 minutes, squeeze out water.",
            "Mix pork, cabbage, green onions, garlic, ginger, soy sauce, sesame oil.",
            "Place 1 tbsp filling in wrapper center.",
            "Wet edges, fold and pleat to seal.",
            "For boiled: Boil in water 5-6 minutes.",
            "For steamed: Steam 10 minutes.",
            "For pan-fried (potstickers): Fry in oiled pan until bottoms golden, add water, cover and steam 5 minutes, uncover and crisp bottom again.",
            "Serve with dipping sauce."
        ],
        "servings": 8,
        "readyInMinutes": 60,
        "difficulty": "Medium",
        "calories": 250
    },
    
    "Egg Rolls": {
        "ingredients": [
            "12 egg roll wrappers",
            "1 lb ground pork",
            "2 cups cabbage, shredded",
            "1 cup carrots, shredded",
            "2 cloves garlic, minced",
            "1 tbsp ginger, minced",
            "2 tbsp soy sauce",
            "1 tbsp sesame oil",
            "Vegetable oil for frying",
            "Sweet and sour sauce for serving"
        ],
        "instructions": [
            "Cook pork with garlic and ginger until browned.",
            "Add cabbage and carrots, cook until soft.",
            "Add soy sauce and sesame oil, cool filling completely.",
            "Place 2-3 tbsp filling on wrapper.",
            "Fold bottom corner over filling, fold in sides, roll tightly.",
            "Seal edge with water.",
            "Heat oil to 350°F.",
            "Fry egg rolls 3-4 minutes until golden brown.",
            "Drain on paper towels.",
            "Serve hot with sweet and sour sauce."
        ],
        "servings": 6,
        "readyInMinutes": 40,
        "difficulty": "Medium",
        "calories": 280
    },
    
    "Beef & Broccoli": {
        "ingredients": [
            "1 lb flank steak, thinly sliced",
            "4 cups broccoli florets",
            "3 cloves garlic, minced",
            "1 tbsp ginger, minced",
            "For marinade: 2 tbsp soy sauce, 1 tbsp cornstarch, 1 tbsp rice wine",
            "For sauce: 1/4 cup oyster sauce, 2 tbsp soy sauce, 1 tbsp sugar, 1/2 cup beef broth",
            "3 tbsp vegetable oil"
        ],
        "instructions": [
            "Marinate beef with marinade ingredients for 30 minutes.",
            "Blanch broccoli in boiling water 2 minutes, drain.",
            "Mix sauce ingredients.",
            "Heat wok with oil over high heat.",
            "Stir-fry beef 2-3 minutes until browned, remove.",
            "Add garlic and ginger, cook 30 seconds.",
            "Add broccoli, stir-fry 2 minutes.",
            "Return beef, pour in sauce.",
            "Toss until everything is coated and sauce thickens.",
            "Serve over rice."
        ],
        "servings": 4,
        "readyInMinutes": 45,
        "difficulty": "Easy",
        "calories": 380
    },
    
    "Kung Pao Chicken": {
        "ingredients": [
            "1.5 lbs boneless chicken thighs, cubed",
            "1/2 cup roasted peanuts",
            "8-10 dried red chilies",
            "3 cloves garlic, minced",
            "1 tbsp ginger, minced",
            "2 bell peppers, cubed",
            "For sauce: 3 tbsp soy sauce, 2 tbsp rice vinegar, 2 tbsp sugar, 1 tbsp cornstarch, 2 tsp sesame oil",
            "3 tbsp vegetable oil"
        ],
        "instructions": [
            "Mix sauce ingredients.",
            "Heat wok with oil over high heat.",
            "Add dried chilies, toast 30 seconds.",
            "Add chicken, stir-fry until cooked.",
            "Add garlic, ginger, and bell peppers, cook 2 minutes.",
            "Pour in sauce, toss until thickened.",
            "Add peanuts, toss to combine.",
            "Serve over rice."
        ],
        "servings": 4,
        "readyInMinutes": 25,
        "difficulty": "Easy",
        "calories": 420
    },
    
    "Crab Rangoon": {
        "ingredients": [
            "8 oz cream cheese, softened",
            "6 oz imitation crab, chopped",
            "2 green onions, minced",
            "1 clove garlic, minced",
            "1 tsp Worcestershire sauce",
            "1/2 tsp soy sauce",
            "30 wonton wrappers",
            "Vegetable oil for frying",
            "Sweet and sour sauce for serving"
        ],
        "instructions": [
            "Mix cream cheese, crab, green onions, garlic, Worcestershire, and soy sauce.",
            "Place 1 tsp filling in center of each wonton wrapper.",
            "Wet edges with water, fold corner to corner making triangle.",
            "Bring two bottom corners together, seal with water.",
            "Heat oil to 350°F.",
            "Fry rangoon in batches 2-3 minutes until golden brown.",
            "Drain on paper towels.",
            "Serve hot with sweet and sour sauce."
        ],
        "servings": 6,
        "readyInMinutes": 30,
        "difficulty": "Medium",
        "calories": 220
    }
}
