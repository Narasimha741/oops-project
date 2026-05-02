class Appoinment:

    def __init__(self):
        from dbconnect import cur_obj
        query="""
        create table if not exists appointment(
        appo_id int auto_increment primary key,
        patient_id int,
        doctor_id int,
        date varchar(20)
        )
    """
            
        cur_obj.execute(query)
    print("table created")


    def book(self,aid,pid,did,date):
        q="insert into appointment(appo_id,patient_id,doctor_id,date)values(%s,%s,%s,%s)"
        d=(aid,pid,did,date)
        from dbconnect import cur_obj
        cur_obj.execute(q,d)
        from dbconnect import db_con_obj
        db_con_obj.commit()