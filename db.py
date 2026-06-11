import psycopg2

def get_connection():

    conn = psycopg2.connect(
        host="localhost",
        database="resume_db",
        user="postgres",
        password="sanskruti"
    )

    return conn