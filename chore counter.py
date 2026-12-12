total =  3
chore1 = 1
while chore1 <= total:
    if chore1 == 1:
     task = "wash the dishes"
    elif chore1 == 2:
      task = "Clean your room"
    else:
      task = "Feed the dog"
    Solution = input(f"Have you completed the {task}")
    if Solution == "yes":
      chore1 =  chore1 + 1
    else: print("Complete this task")  