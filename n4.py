with open('input.txt') as infile:
    f = infile.readlines()
with open('output.txt', 'w') as outfile:
    for s in f:
        if len(s)>20:
            outfile.write(s)