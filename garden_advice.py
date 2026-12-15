# garden_advice.py
# A small program that gives gardening advice.
# The user enters a season and a type of plant, and the program prints
# a tip that suits that combination.


def get_season_advice(season):
    """Return a tip for the season (the season must be in lowercase)."""
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    if season == "winter":
        return "Protect your plants from frost with covers.\n"
    # Any other season (for example "spring") has no tip yet, so we say so.
    return "No advice for this season.\n"


def get_plant_advice(plant_type):
    """Return a tip for the type of plant (it must be in lowercase)."""
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    if plant_type == "vegetable":
        return "Keep an eye out for pests!"
    # Any other kind of plant has no tip yet, so we say so.
    return "No advice for this type of plant."


def get_advice(season, plant_type):
    """Return the season tip and the plant tip together.

    The "\\n" at the end of each season tip starts a new line, so the plant
    tip is printed underneath it.
    """
    return get_season_advice(season) + get_plant_advice(plant_type)


def main():
    """Ask the user for the season and the plant type, then show the advice."""
    # input() shows the question and waits for the user to type an answer and
    # press Enter.
    # .strip() removes any extra spaces around the answer, and .lower() turns
    # it into lowercase letters. This means "  Summer " is treated the same
    # as "summer", so the comparisons in the functions above still work.
    season = input("Enter the season (for example summer): ").strip().lower()
    plant_type = input(
        "Enter the plant type (for example flower): "
    ).strip().lower()

    print(get_advice(season, plant_type))


# Run main() only when this file is run directly, not when it is imported.
if __name__ == "__main__":
    main()

# TODO: Examples of possible features to add:
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.
