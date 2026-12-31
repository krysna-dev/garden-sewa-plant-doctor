import webbrowser

urls = [
    "https://upload.wikimedia.org/wikipedia/commons/2/23/Black_spot.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/5/5d/Powdery_mildew_on_pumpkin_leaves_1.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/c/cf/Banana_aphids_on_pseudostem.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/6/63/K-deficient_soyabean_Cedara_2013_02_08_08_24_24_7488.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/4/4b/044_Dracunculus_vulgaris_at_Akrotiri_peninsula%2C_Crete%2C_Greece.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/e/e8/Newly_planted_Spinach.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/c/ca/Roof_Top_Garden_14.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/d/db/Coffee_and_recipe_on_a_table_%28Unsplash%29.jpg",
]

for u in urls:
    webbrowser.open(u)