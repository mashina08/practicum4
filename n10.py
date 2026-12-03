with open("input.txt") as infile:
    t = infile.readlines()
day_now, month_now = map(int, t[0].split('.'))
c = int(t[1])
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open("output.txt", 'w') as outfile:
    for i in t[2:]:
        num, daymonth = i.split()
        day, month = daymonth.split('.')
        if day_now - int(day) > 3:
            outfile.write(num+'\n')
        elif month_now > int(month) and days[int(month)-1]-int(day) + day_now >3:
            outfile.write(num+'\n')