# Garden Advice

A small command-line program that gives gardening advice.

## What it does

You type a season and a type of plant, and the program prints one tip for the
season and one tip for the plant.

## How to run it

1. Install Python 3.
2. Open a terminal in this folder.
3. Run the program:

   ```
   python garden_advice.py
   ```

4. Answer the two questions, then read the advice.

## Example

```
Enter the season (for example summer): summer
Enter the plant type (for example flower): flower
Water your plants regularly and provide some shade.
Use fertiliser to encourage blooms.
```

## Which answers have advice

| Question | Answers with advice |
|---|---|
| Season | `summer`, `winter` |
| Plant type | `flower`, `vegetable` |

Any other answer prints "No advice for this season." or "No advice for this
type of plant." Capital letters and extra spaces do not matter, so `  Summer `
works the same as `summer`.

## How the code is organised

| Function | Job |
|---|---|
| `get_season_advice(season)` | Returns the tip for the season |
| `get_plant_advice(plant_type)` | Returns the tip for the type of plant |
| `get_advice(season, plant_type)` | Joins the two tips together |
| `main()` | Asks the two questions and prints the advice |

## Ideas for the future

- Store the advice in a dictionary, so more seasons and plants are easy to add.
- Recommend plants based on the season that was entered.
