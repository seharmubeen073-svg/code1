#task5
subjects = ["English", "Math"]
subjects.append("physics")
print(subjects)
subjects.insert(1, "Urdu") 
print(subjects)
#extend with tuples
subjects.extend(("Chemistry", "Biology"))
print(subjects)
#extend with list then print the length of the list

subjects.extend(["Islamiyat"])
print(subjects)
print(len(subjects))