try:
    with open('input.txt') as infile:
        t = infile.readlines()

    if len(t) == int(t[0])+1:
        a = 'YES'
    else:
        a = 'NO'

except ValueError:
    a = 'ERROR'
with open('output.txt', 'w') as outfile:
    outfile.write(a)
