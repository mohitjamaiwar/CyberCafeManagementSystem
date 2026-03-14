import mysql.connector as sql

conn = sql.connect(host='localhost', user='root', password='Rootpass')
if conn.is_connected():
    print("Successfully connected")

c1 = conn.cursor()
c1.execute('USE sys')

while True:
    print("\n\n**************** AMARAVIAN CYBER CAFE WELCOMES YOU ****************")
    print("              CYBER CAFE MANAGEMENT SYSTEM")
    print("1. Customer details")
    print("2. Time Charges")
    print("3. Bill")
    print("4. Customers detail view")
    print("5. Quit")

    try:
        a = int(input("Enter your choice : "))
    except ValueError:
        print("Invalid choice! Please enter a number.\n\n")
        continue

    if a == 1:
        name = input("Enter your name : ")
        age = int(input("Enter your age : "))
        address = input("Enter your residential address : ")
        phone_no = int(input("Enter your phone number : "))
        email_id = input("Enter your Email ID : ")

        ty = "INSERT INTO Add_new_customer VALUES ('{}',{},'{}',{},'{}')".format(
            name, age, address, phone_no, email_id
        )
        c1.execute(ty)
        conn.commit()
        print("\nTHANK YOU, VISIT AGAIN\n\n")

    elif a == 2:
        time = input("Enter the time : ")
        amount = int(input("Enter the amount : "))

        ss = "INSERT INTO Time_charges VALUES ('{}',{})".format(time, amount)
        c1.execute(ss)
        conn.commit()
        print("\nTHANK YOU, VISIT AGAIN\n\n")

    elif a == 3:
        name = input("Enter your name : ")
        time = int(input("Enter the time you accessed cyber cafe in minutes : "))
        total = time * 30

        qw = "INSERT INTO Bill VALUES ('{}',{},{})".format(name, time, total)
        c1.execute(qw)
        conn.commit()

        print("Please pay Rs.", total)
        b = input("Type YES to pay your bill or NO to pay it later : ").upper()

        if b == "YES":
            print("Bill paid successfully")
        else:
            print("Bill not paid, please pay before leaving\n\n")

    elif a == 4:
        phone_no = input("Enter the phone number of the customer you want to search : ")
        ea = "SELECT * FROM Add_new_customer WHERE Phone_no=" + phone_no
        c1.execute(ea)
        data = c1.fetchall()
        if data:
            for row in data:
                print("\nName:", row[0])
                print("Age:", row[1])
                print("Address:", row[2])
                print("Phone number:", row[3])
                print("Email ID:", row[4])
        else:
            print("No customer found")

    elif a == 5:
        print("\nTHANK YOU, VISIT AGAIN\n\n")
        break

    else:
        print("Invalid choice! Please select between 1 and 5.\n\n")

conn.close()
