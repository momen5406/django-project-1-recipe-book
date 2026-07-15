# The Recipe Book

A small Django project I built while going through the "Python Django - The Practical Guide" course on Udemy by Maximilian Schwarzmüller. I had just finished the sections on URLs, views, templates, and static files, so I wanted to actually build something with them instead of moving straight to the next lecture.

## What it is

A basic recipe site. There's a home page with a grid of recipe cards, an about page, and a detail page for each recipe with the ingredients and steps. Nothing fancy, no database yet — the recipes are just a list of Python dictionaries sitting in `views.py`. That part's on purpose. I haven't gotten to models in the course yet, so this was my way of practicing everything else first.

## What I practiced

- Routing with static and dynamic URLs (`/recipe/<int:recipe_id>/`)
- Passing context from views into templates
- Template inheritance with `{% extends %}` and `{% block %}` so I'm not repeating the navbar and footer on every page
- `{% include %}` for the recipe card, since it shows up on the home page in a loop
- Loading static files properly instead of hardcoding paths
- Raising a 404 when someone hits a recipe id that doesn't exist

## Project structure

```
recipe_book/          # project settings
recipe/                # the app
  views.py             # recipe data + view functions
  urls.py
  templates/recipe/
    home.html
    about.html
    recipe.html
    shared/recipe_card.html
  static/recipe/images/
templates/
  index.html            # base template
static/
  app.css
```

## Screenshots
 
**Home page**
![Home page](screenshot.png)


## Running it locally

```bash
python manage.py runserver
```

Then go to `http://127.0.0.1:8000/`.

## Things I know are still rough

- The recipe data is hardcoded in `views.py`. Once I get to the models/database part of the course I'll move this into a real `Recipe` model.
- No tests yet.
- The design is fine but pretty simple — I focused more on getting the Django concepts right than making it look polished.

## Why I built this

I find it way easier to remember something once I've actually used it for a real (small) project instead of just following along with the course. This was that.