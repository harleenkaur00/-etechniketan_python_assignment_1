attendance = True
assignment_submitted = False

result_true = attendance or assignment_submitted
print(f"a. Operator for True: 'or' -> {attendance} or {assignment_submitted} = {result_true}")

result_false = attendance and assignment_submitted
print(f"b. Operator for False: 'and' -> {attendance} and {assignment_submitted} = {result_false}")

result_not = not attendance
print(f"c. Operator for 'attendance' False: 'not' -> not {attendance} = {result_not}")
