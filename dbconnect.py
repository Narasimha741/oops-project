import mysql.connector

db_con_obj=mysql.connector.connect(
    host="localhost",
    user="root",
    database="narsi1",
    password="Narsi@27"
)

cur_obj=db_con_obj.cursor()
print("db connected successfully...")