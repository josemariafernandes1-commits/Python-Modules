from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    valid_ingredients = False
    for name in light_spell_allowed_ingredients():
        if name in ingredients.lower():
            valid_ingredients = True
    if valid_ingredients:
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"
