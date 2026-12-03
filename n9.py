import os

if not os.path.exists('simple'):
    os.makedirs('simple')
with open("input.txt") as infile:
    t = infile.readlines()
with open(os.path.join("simple", "output.txt"), "w") as outfile:
    for i in range(1, len(t), 2):
        outfile.write(t[i])