students=[{"id":1,"Name":"Ram","Class":"A"},
              {"id":2,"Name":"Nical","Class":"B"},
              {"id":3,"Name":"Roci","Class":"A"}
               ]

while True:
  print("\n\t---Menu---")   
  print("\n\t1.Add student")
  print("\t2.Search student")
  print("\t3.View student")
  print("\t4.Delete Student")
  print("\t5.Exit")

  choice=int(input("Enter your choice:"))

  if choice == 1:           
         
        id=int(input("Enter id:"))
        Name=(input("Enter name:"))
        Class=(input("Enter Class:"))

        students.append(
                  {
                    "id":id,
                    "Name":Name,
                    "Class":Class
                            }
                              )
  elif choice == 2:

    
      student_id=int(input("Enter Student_id to Search:"))

      for student in students:
          if student["id"] == student_id:
               print("\nStudent Found SuccessFully")
               print("id:",student["id"])
               print("Name:",student["Name"])
               print("Class:",student["Class"])
        
               break
    
      else:
            print("\nStudent Not Found")


  elif choice == 3:
      print(students)


  elif choice == 4:
       delete_id=int(input("Enter Student_id to Delete:"))
       for student in students:
          if student["id"] == delete_id:
                students.remove(student)
                print("\nStudent Deleted Successfully")
                break
          else:
                 print("\nStudent Not Found")


  elif choice == 5:
      print("Thank You")
      break 