game_Profile = {
    "Game": "Minecraft",
    "Level": 101,
    "Coins": 1200,
    "Lives": 2
}
# prints dictuonsry then name of the game then coins 
# then updates coin values 
# then adds a new key and value 
# then removes lives from key and value 
# then prints final updated dictuonsry 

print("Game Profile", game_Profile)
print("Game",game_Profile["Game"])
print("Game coins", game_Profile["Coins"])
game_Profile.update({"Coins": 6000, "Rank": "plat"})
game_Profile.pop("Lives")
print("Final game profile", game_Profile)
