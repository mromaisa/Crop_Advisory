from sqlalchemy import URL, create_engine, text

DATABASE_URL = URL.create(
    "mssql+pyodbc",
    host=r"localhost\SQLEXPRESS01",
    port=1433,
    database="Crop_Advisory",
    query={
        "driver": "ODBC Driver 18 for SQL Server",
        "TrustServerCertificate": "yes",  # Often needed for local/self-signed certs
    },
)

engine = create_engine(DATABASE_URL)

#Testing the Connection for our app with the database
#Uncomment this commented code to test your connection with your database

# with engine.connect() as conn:
#     # 1. Add parentheses () to execute the method
#     val = conn.execute(text("SELECT 1")).scalar()
#     print("Query result:", val)

#     # 2. Check the active database name (and server instance)
#     info = conn.execute(text("SELECT @@SERVERNAME, DB_NAME()")).fetchone()
#     print(f"Connected to server: {info[0]}, database: {info[1]}")