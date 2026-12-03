try:
    with open('input.txt') as infile:
        x, y, z = map(int, infile.read().split())
    result = x/y + z
    with open('output.txt', 'w') as outfile:
        outfile.write(str(result))

except ValueError:
    with open('output.txt', 'w') as outfile:
        outfile.write('data error')

except ZeroDivisionError:
    with open('output.txt', 'w') as outfile:
        outfile.write('division by 0')