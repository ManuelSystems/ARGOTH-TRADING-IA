import json

with open(
    "games.json",
    "r",
    encoding="utf-8"
) as file:

    game_database = json.load(file)

print(game_database)