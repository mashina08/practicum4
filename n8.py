with open('input.txt', 'r') as infile:
    t = infile.readlines()
if len(t) == 366:
    feb = 29
else:
    feb = 28
days = [31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
s = 0
c = 0
m = 0
with open('output.txt', 'w') as outfile:
    for line in t:
        c += 1
        s += int(line.strip())
        if c == days[m]:
            aver = str(s/c)
            outfile.write(f'{aver}\n')
            c = 0
            s = 0
            m += 1
