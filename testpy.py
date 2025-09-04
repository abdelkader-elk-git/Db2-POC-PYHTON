import os
os.add_dll_directory(
    # à modifier
    r"C:\Users\Lenovo\PycharmProjects\PythonProject\.venv\Lib\site-packages\clidriver\bin"
)
import ibm_db

hostname = "<host>"
port = 32733
database = "bludb"
username = "<username>"
password = "<password>"

conn_str = f"DATABASE={database};HOSTNAME={hostname};PORT={port};PROTOCOL=TCPIP;UID={username};PWD={password};SECURITY=SSL;"

try:
    conn = ibm_db.connect(conn_str, "", "")
    print("Connexion réussie à DB2 Cloud!")

    query = "SELECT name FROM device where id=1"
    stmt = ibm_db.exec_immediate(conn, query)
    result = ibm_db.fetch_both(stmt)
    print(f"le nom du device est : {result[0]}")

    ibm_db.close(conn)

except Exception as e:
    print(f"Erreur de connexion : {e}")