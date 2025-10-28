def main():
  tasks = []

  while True:
    print("\n======TO-DO-LIST======")
    print("\n1. Add Task to TO-DO-LIST")
    print("\n2. Show Task in TO-DO-LIST")
    print("\n3.Mark Task as Completed in TO-DO-LIST")
    print("\n4.Exit TO-DO-LIST")

    choice = input("\nEnter your choice:")

    if choice == '1':
      print()
      no_of_task=int(input("\nEnter No. of Task you want to Add:"))

      for i in range(no_of_task):
        task = input("\nEnter the Task:")
        tasks.append({"Task": task ,"Completed":False})
        print("\nTask Added Successfully")

    elif choice == '2':
      print("\nTasks:")
      for index, task in enumerate(tasks):
        status = "Completed" if task["Completed"] else "Pending"
        print(f"{index + 1}. {task['Task']} - {status}")

    elif choice == '3':
      task_idx = int(input("\nEnter the number of task to mark as Completed:")) - 1
      if 0 <= task_idx < len(tasks):
        tasks[task_idx]["Completed"] = True
        print("\nTask Marked as Completed")
      else:
        print("\nInvalid Task Number!!!")

    elif choice == '4':
      print("\nExiting the TO-DO-LIST")
      break

    else:
      print("\nInvalid Choice!!")

if __name__ == "__main__":
  main()