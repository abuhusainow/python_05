def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    from .light_validator import validate_ingredients

    valid_res: str = validate_ingredients(ingredients)
    if "INVALID" not in valid_res and "VALID" in valid_res:
        return f"Spell recorded: {spell_name} ({valid_res})"
    return f"Spell rejected: {spell_name} ({valid_res})"