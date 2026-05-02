class Patient:
    
    def __init__(self):
        from dbconnect import cur_obj
        query = """
        CREATE TABLE IF NOT EXISTS patients(
            patient_id INT PRIMARY KEY,
            name VARCHAR(50),
            age INT,
            disease VARCHAR(50),
            admitted BOOLEAN
        )
        """
        cur_obj.execute(query)
        print("patient table created")

    def register(self,pid,pname,age,disease):
        q="insert into patients (patient_id,name,age,disease,admitted) values(%s,%s,%s,%s,%s)"
        d=(pid,pname,age,disease,False)
        from dbconnect import cur_obj
        cur_obj.execute(q,d)
        from dbconnect import db_con_obj
        db_con_obj.commit()
        print("registered successfully")

    def admit(self, pid):
        q = "UPDATE patients SET admitted=1 WHERE patient_id=%s"
        from dbconnect import cur_obj
        cur_obj.execute(q, (pid,))
        from dbconnect import db_con_obj
        db_con_obj.commit()
        print("Patient Admitted")

    def discharge(self, pid):
        q="UPDATE patients SET admitted=0 WHERE patient_id=%s"
        d=(pid,)   
        from dbconnect import cur_obj
        cur_obj.execute(q,d)
        from dbconnect import db_con_obj
        db_con_obj.commit()
        print("Patient Discharged")

    def search(self, pid):
        q="SELECT * FROM patients WHERE patient_id=%s"
        d=(pid,)   
        from dbconnect import cur_obj
        cur_obj.execute(q,d)
        data = cur_obj.fetchone()
        print(data)