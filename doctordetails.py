class Doctor:
    def __init__(self):
        from dbconnect import cur_obj
        query = """create table if not exists doctor1(
        doc_id int primary key,
        name varchar(20),
        specialization varchar(20)
        )
        """
        cur_obj.execute(query)
    print("create doctor table")

    def add_doctor(self, did, name, spec):
        q = "insert into doctor(doc_id,name,specialization) values(%s,%s,%s)"
        d = (did, name, spec)
        from dbconnect import cur_obj
        cur_obj.execute(q, d)
        from dbconnect import db_con_obj
        db_con_obj.commit()
        print("doctor details inserted")