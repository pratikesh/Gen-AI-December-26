a = {"Python", "Java"}
b = {"Python", "SQL"}

print(a | b)  # Union  {'Python', 'Java', 'SQL'}
print(a & b)  # Intersection {'Python'}
print(a - b)  # Difference {'Java'} #why java is printed because it is present in set a but not in set b