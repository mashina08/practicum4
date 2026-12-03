with open('input.txt') as infile:
    t = infile.readlines()
with open('output.txt', 'w') as outfile:
    for s in t:
        outfile.write(s[0])