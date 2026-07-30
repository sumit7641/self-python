# The original game list.
# Total number of games.
# First game.
# Last game.
# All game names in uppercase.
# All game names in lowercase.
# Games sorted alphabetically.
# Games in reverse order.
# Ask the user for a game and print:
# How many times it appears.
# Its index in the original list.
# Ask the user for one new game and add it.
# Ask the user for one game to remove.
# Print the final game list.
# Print the total number of games again.

games_names = input("Enter 5 favorite games separated by commas: ").lower()
games_names_list = games_names.split(",")
first_copy_of_orignal_games_list = games_names_list.copy()
second_copy_of_orignal_games_list =  games_names_list.copy()

print("List of your favorite games = ",games_names_list)
print("Total number of games from the list =", len(games_names_list))
print("First favorite game from the list =", games_names_list[0])
print("Last favorite game from the list =", games_names_list[-1])

games_list_upper = games_names.upper().split(",")
print("Favorite games list in uppercase =", games_list_upper)

games_list_lower = games_names.lower().split(",")
print("Favorite games list in lowercase =", games_list_lower)

games_names_list.sort()
print("Favorite games list sorted alphabetically =",games_names_list)

first_copy_of_orignal_games_list.reverse()
print("Favorite games list in reverse order",first_copy_of_orignal_games_list)

chosen_game_name_to_find = input("Enter a favorite game name fom the list: ").lower()

print("Entered favorite game name  =",chosen_game_name_to_find)
print("Favorite game name",chosen_game_name_to_find, "appeared", second_copy_of_orignal_games_list.count(chosen_game_name_to_find), "time")
print("Entered favorite game name",chosen_game_name_to_find, "is in index",second_copy_of_orignal_games_list.index(chosen_game_name_to_find), "in the list")

new_game_to_add = input("Enter a new favorite game name to add it to the list: ").lower()

second_copy_of_orignal_games_list.append(new_game_to_add)
print("New list after a new favorite game name added to the list",second_copy_of_orignal_games_list)

game_name_remover = input("Enter a favorite game name to remove from the list : ")

second_copy_of_orignal_games_list.remove(game_name_remover)
print("Final favorite games list",second_copy_of_orignal_games_list)
print("Final total number of favorite games", len( second_copy_of_orignal_games_list))