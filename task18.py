#task18
#a tuple inside a tuple
record = ("BSCS-07", "Bilal",(78, 85, 90))  
roll, name, marks = record
marks = list(marks)
marks.append(88)
marks.sort(reverse=True)
print(roll, name, marks, marks[0], len(marks))