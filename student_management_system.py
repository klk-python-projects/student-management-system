while True:
    print("\n======== Student Management System ========")
    print("1. Add student ")
    print("2. View Students ")
    print("3. Search Student ")
    print("4. Update Student ")
    print("5. Delete Students ")
    print("6. Count Students ")
    print("7. Sort Students ")
    print("8. Exit ")
    
    choice = int(input(" Enter choice :"))

    if choice == 1:
        name = input(" Enter student name : ")
        roll_no = input(" Enter roll no : ")
        file = open(" Students.txt ", "r")
        duplicate = False
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            old_roll_no = data[1]
            if old_roll_no == roll_no:
                duplicate = True
                break
        file.close()
        if duplicate == True:
            print(" Student already exist ")
        else:
            file = open(" Students.txt ", "a")
            file.write(name + "," + roll_no + "\n")
            file.close()
            print(" Student added successfully ")

    elif choice == 2:
        file = open(" Students.txt ", "r")
        print("\n======== Student List ========")
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            name = data[0]
            roll_no = data[1]
            print(" Name : ", name)
            print(" Roll no : ", roll_no)
            print("--------------------")
        file.close()
      
    elif choice == 3:
        search_roll_no = input(" Enter roll no to search : ")
        file = open(" Students.txt ", "r")
        found = False
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            name = data[0]
            roll_no = data[1]
            if roll_no == search_roll_no:
                print("\n Student found ")
                print(" Name : ", name)
                print(" Roll no : ", roll_no)
                found = True
                break
        file.close()
        if found == False:
            print(" Student not found ")
       
    elif choice == 4:
        update_roll_no = input(" Enter roll no to update : ")
        file = open(" Students.txt ", "r")
        new_data = []
        found = False
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            name = data[0]
            roll_no = data[1]
            if roll_no == update_roll_no:
                new_name = input(" Enter new name : ")
                new_data.append(new_name + "," + roll_no + "\n")
                found = True
            else:
                new_data.append(line)
        file.close()
        file = open(" Students.txt ", "w")
        for line in new_data:
            file.write(line)
        file.close() 
        if found == True:
            print(" Student update successfully ")
        else:
            print(" Student not found ")

    elif choice == 5:
        delete_roll_no = input(" Enter roll no to delete : ")
        file = open(" Students.txt ", "r")
        new_data = []
        found = False
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            name = data[0]
            roll_no = data[1]
            if roll_no == delete_roll_no:
                found = True
            else:
                new_data.append(line)
        file.close()
        file = open(" Students.txt ", "w")
        for line in new_data:
            file.write(line)
        file.close()
        if found == True:
            print(" Student deleted successfully ")
        else:
            print(" Student not found ")

    elif choice == 6:
        file = open(" Students.txt ", "r")
        count = 0
        for line in file:
            if line.strip() != "":
                count += 1
        file.close()
        print(" Total students ", count)       

    elif choice == 7:
        file = open(" Students.txt ", "r")
        students = []
        for line in file:
            if line.strip() != "":
                data = line.strip().split(",")
                name = data[0]
                roll_no = data[1]
                students.append([name,roll_no])
        file.close()
        students.sort()
        print("\n Sorted students list ")
        for student in students:
            print(" Name : ", student[0])
            print(" Roll no : ", student[1])
            print("----------------------")
        
    elif choice == 8:
        print(" Thank You ")
        print(" Exit ")
        break

    else :
        print(" Invalid Choice ")   