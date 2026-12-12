import mysql.connector

# Database Connection Details
def get_database_connection():

    connection = mysql.connector.connect(

    host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
    user =  "4888E8s9eCs4iH4.root",
    password = "Q36GSQrsO2b5bp5B",
    database = "student_task_manager",
    port = "4000"

    )


    return connection
