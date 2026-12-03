with open('input.txt') as infile:
    t = infile.read()
result = t.upper()
with open('output.txt', 'w') as outfile:
    outfile.write(result)