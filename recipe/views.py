from django.shortcuts import render
from django.http import Http404

recipes = [
    {
        "id": 1,
        "title": "Tomato & Basil Pasta",
        "category": "Dinner",
        "image": "pasta.jpg",
        "time": "30 min",
        "servings": "Serves 4",
"description": "A weeknight staple — ripe tomatoes, fresh basil, and just enough garlic. Ready in half an hour, no fuss.",
        "ingredients": [
            "400g spaghetti",
            "4 ripe tomatoes, diced",
            "3 cloves garlic, minced",
            "A handful of fresh basil",
            "3 tbsp olive oil",
            "Salt & pepper to taste",
        ],
        "steps": [
            "Boil the spaghetti in salted water until al dente.",
            "Heat olive oil in a pan and sauté garlic until fragrant.",
            "Add diced tomatoes and cook for 8-10 minutes.",
            "Toss in the cooked pasta and fresh basil.",
            "Season with salt and pepper, then serve hot.",
        ],
    },
    {
        "id": 2,
        "title": "Fluffy Pancakes",
        "category": "Breakfast",
        "image": "pancakes.jpg",
        "time": "20 min",
        "servings": "Serves 2",
"description": "Soft, golden pancakes with crisp edges — a lazy weekend breakfast that comes together with pantry staples.",
        "ingredients": [
            "1 cup flour",
            "1 tbsp sugar",
            "1 tsp baking powder",
            "1 egg",
            "3/4 cup milk",
            "1 tbsp melted butter",
        ],
        "steps": [
            "Mix flour, sugar, and baking powder in a bowl.",
            "Whisk in the egg, milk, and melted butter until smooth.",
            "Pour small circles of batter onto a hot, greased pan.",
            "Flip once bubbles form on the surface.",
            "Serve warm with syrup.",
        ],
    },
    {
        "id": 3,
        "title": "Crunchy Green Salad",
        "category": "Lunch",
        "image": "salad.jpg",
        "time": "15 min",
        "servings": "Serves 3",
"description": "A light, crisp salad that's ready faster than you can set the table — perfect on its own or alongside anything off the grill.",
        "ingredients": [
            "1 head romaine lettuce, chopped",
            "1 cucumber, sliced",
            "1/2 cup cherry tomatoes, halved",
            "1/4 cup croutons",
            "2 tbsp olive oil",
            "1 tbsp lemon juice",
        ],
        "steps": [
            "Combine lettuce, cucumber, and tomatoes in a large bowl.",
            "Whisk together olive oil and lemon juice for the dressing.",
            "Pour dressing over the salad and toss well.",
            "Top with croutons and serve immediately.",
        ],
    },
    {
        "id": 4,
        "title": "Chocolate Chip Cookies",
        "category": "Dessert",
        "image": "cookies.jpg",
        "time": "40 min",
        "servings": "Makes 12",
"description": "Chewy in the middle, crisp at the edges — the kind of cookie that disappears from the tray before it cools.",
        "ingredients": [
            "2 1/4 cups flour",
            "1 tsp baking soda",
            "1 cup butter, softened",
            "3/4 cup brown sugar",
            "2 eggs",
            "2 cups chocolate chips",
        ],
        "steps": [
            "Preheat oven to 190°C (375°F).",
            "Cream together butter and brown sugar.",
            "Beat in eggs, then mix in flour and baking soda.",
            "Fold in chocolate chips.",
            "Scoop onto a baking sheet and bake for 10-12 minutes.",
        ],
    }
]

# Create your views here.
def index(request):
    return render(request, "recipe/home.html", {
        "recipes": recipes
    })

def recipe_ingredients(request, recipe_id):
    recipe = next((recipe for recipe in recipes if recipe["id"] == recipe_id), None)
    if recipe is None:
        raise Http404("Recipe not found")
    return render(request, "recipe/recipe.html", {
        "recipe": recipe
    })


def about(request):
    return render(request, "recipe/about.html")