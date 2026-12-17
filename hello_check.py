"""Simple starter check-in script for GitHub Practice."""

student_name = input("Enter your name: ").stripe()
sessions_planned = int(input("How many study or team sessions this week? "))

if student_name and sessions_planned > 0:
  print(f"Welcome, {student_name}! You have {sessions_planned} sessions planned.")
else:
  print("PLease enter a valid name and a session count greater than 0.")
