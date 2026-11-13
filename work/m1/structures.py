scores = [("Mei", 88), ("Raj", 93), ("Ann", 88), ("Tom", 75)]
scores = sorted(scores, key=lambda p: p[1], reverse=True)
for index, value in enumerate(scores, start=1):
    print(f"{index}. {value[0]} ({value[1]})")
names, marks = zip(*scores)
print(names)
print(marks)