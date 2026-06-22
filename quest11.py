
subjects = ['Python', 'SQL', 'Excel', 'Tableau']


print(f"a. Complete list: {subjects}")


print(f"b. First: {subjects[0]} | Last: {subjects[-1]}")


subjects.insert(1, 'Power BI')
print(f"c. After insertion: {subjects}")


subjects.remove('Excel')
print(f"d. After deleting Excel: {subjects}")


new_subjects = subjects.copy()
print(f"e. Copied list: {new_subjects}")


new_subjects.sort()
print(f"f. Sorted list: {new_subjects}")

is_present = 'Excel' in new_subjects
print(f"g. Is Excel in the list? {is_present}")
