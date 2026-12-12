# garden_advice.py
# A small program that gives gardening advice.
# The user enters a season and a type of plant, and the program prints
# a tip that suits that combination.

# --- Step 1: Ask the user for the season and the plant type ---
# input() shows the question and waits for the user to type an answer and
# press Enter.
# .strip() removes any extra spaces around the answer, and .lower() turns it
# into lowercase letters. This means "  Summer " is treated the same as
# "summer", so the comparisons below still work.
season = input("Enter the season (for example summer): ").strip().lower()
plant_type = input("Enter the plant type (for example flower): ").strip().lower()

# --- Step 2: Prepare the advice ---
# The advice starts as an empty piece of text. The two blocks below add one
# tip about the season and one tip about the plant to it, one after the other.
advice = ""

# Add a tip that depends on the season.
# The "\n" at the end of each season tip starts a new line, so the plant tip
# is printed underneath it.
if season == "summer":
    advice += "Water your plants regularly and provide some shade.\n"
elif season == "winter":
    advice += "Protect your plants from frost with covers.\n"
else:
    # Any other season (for example "spring") has no tip yet, so we say so.
    advice += "No advice for this season.\n"

# Add a tip that depends on the type of plant.
if plant_type == "flower":
    advice += "Use fertiliser to encourage blooms."
elif plant_type == "vegetable":
    advice += "Keep an eye out for pests!"
else:
    # Any other kind of plant has no tip yet, so we say so.
    advice += "No advice for this type of plant."

# --- Step 3: Show the result ---
# Print the season tip and the plant tip together.
print(advice)

# TODO: Examples of possible features to add:
# - Refactor the code into functions for better readability and modularity.
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.
