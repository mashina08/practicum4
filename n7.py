with open('input.txt') as infile:
    t = infile.readlines()
with open('input.txt', 'w') as infile:
    for line in t:
        if '100' not in line:
            infile.write(line)


