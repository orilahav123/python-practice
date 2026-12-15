python_course = ["Noam", "Mor", "Tom", "Dana", "Ori"]
sql_course = ["Mor", "Ori", "Shir", "Avi"]

print(set(python_course) & set(sql_course))
print(set(python_course) - set(sql_course))
print(len(set(python_course) & set(sql_course)))
