profile_manager = {
    "Username": "Sumit",
    "Favorite game": "Valorant",
    "Level": 204,
    "Coins": "1000 vp",
    "Country": "India"
}

# Prints orignal dictuonsry 
# Prints username
# Prints favorite game
# Prints level coins
# Prints coins
# Prints the country
# prints keys from dictuonsry
# Prints values from dictuonsry
# Prints all the items from dictuonsry
# Prints the length of dictuonsry
# Prints updated level's values then adds rank and value
# Prints the added key and value using setdefault()
# Prints removes country from dictuonsry
# Makes a copy of dictuonsry
# Then prints copyed dictuonsry
# clears orignal dictuonsry
# Prints cleared dictuonsry

print("Gamer profile", profile_manager)
print("Nmae", profile_manager["Username"])
print("Favorite game", profile_manager["Favorite game"])
print("Level", profile_manager["Level"])
print("Coins", profile_manager["Coins"])
print("Countery", profile_manager["Country"])
print("Keys",profile_manager.keys())
print("Valuse",profile_manager.values())
print("Items", profile_manager.items())
print("Total number of items", len(profile_manager))
profile_manager.update({"Level": 209,"Rank": "silver 3"})
profile_manager.setdefault("Clan", "black bull")
profile_manager.pop("Country")

copy_profile = profile_manager.copy()
print("Copy of the profile", copy_profile)

profile_manager.clear()
print("Cleared profile",profile_manager)