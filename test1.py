#Define a list of integers representing scores of a game.
# Write a program that prints out maximum and minimum of the ```scores```.

score = [10,40,55,100,65,20]
order = sorted(score)
minimum = order[0]
maximum = order[-1]
print(f"scores: min: {minimum}, max: {maximum}")