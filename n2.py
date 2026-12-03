with open('input.txt', 'r') as infile:
    t = infile.readlines()
with open('output.txt', 'w') as outfile:
    for s in t:
        if s.startswith('A'):
            outfile.write(s)