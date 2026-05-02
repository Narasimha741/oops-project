print("chooose one option below")
print("registraction")
print("login")
i=input("choose one option")


if int(i)==1:
    from patientreg import Patient
    p=Patient()
    pid=int(input("enter patientid:"))
    pname=input("patient name")
    age=input("patient age")
    disease=input("disease")

    p.register(pid,pname,age,disease)


elif int(i)==2:
    print("login successful")
    from patientreg import Patient
    p=Patient()
    from doctordetails import Doctor
    d=Doctor()
    from appoinmentbooking import Appoinment
    a=Appoinment()

    def bill_generate(pid):
        q="select admitted from patient where patient_id=%s"
        d=pid
        from dbconnect import cur_obj
        cur_obj.execute(q,d)
        data=cur_obj.fetchone()


        if data:
            if data[0]==1:
                print("bill 1000")
            else:
                print("bill 500")    
        else:
            print("patient not found")
    while True:
        print("1.add doctor ")
        print("2. Appointment Booking")
        print("3. Admit")
        print("4.Discharge")
        print("5. Bill Generation")
        print("6.search patient")
        print("exit")

        ch=input("eneter choice")

        if ch=="1":
            from doctordetails import Doctor
            d.add_doctor(
                int(input("doctor id")),
                input("name"),
                input("specialization")
            )

        elif ch=="2":
            from appoinmentbooking import Appoinment
            a.book(
                int(input("appoinment id: ")),
                int(input("patient id : ")),
                int(input("doctor id :")),
                input("date: ")
            )    
        elif ch == "3":
            p.admit(int(input("Patient ID: ")))

        elif ch == "4":
            p.discharge(int(input("Patient ID: ")))

        elif ch == "5":

            p.search(int(input("Patient ID: ")))

        elif ch == "6":
            bill_generate(int(input("Patient ID: ")))

        elif ch == "7":
            break