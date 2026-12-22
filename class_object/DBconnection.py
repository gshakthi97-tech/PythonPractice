
import pyodbc

# SQL Server connection details
server = r"localhost\SQLEXPRESS"
database = "MyDatabase"

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

try:
    # Establish connection
    connection = pyodbc.connect(connection_string)

    print("Database connected successfully!")

    cursor = connection.cursor()

    # Step 1: Create table if it does not exist
    create_query = """
    IF OBJECT_ID('dbo.employees', 'U') IS NULL
    BEGIN
        CREATE TABLE dbo.employees (
            id INT IDENTITY(1,1) PRIMARY KEY,
            name VARCHAR(100),
            department VARCHAR(100)
        );
    END
    """

    cursor.execute(create_query)
    print("Table checked/created successfully!")

    # Step 2: Insert records
    insert_query = """
    INSERT INTO dbo.employees (name, department)
    VALUES (?, ?)
    """

    values = [
        ("John", "IT"),
        ("Shakthi", "DE"),
        ("Rishav", "IAS")
    ]

    cursor.executemany(insert_query, values)
    connection.commit()

    print("Records inserted successfully!")

    # Step 3: Retrieve records
    select_query = "SELECT * FROM dbo.employees"

    cursor.execute(select_query)
    result = cursor.fetchall()


    with open("employees_output.txt","w") as f:
        for row in result:
            f.write(f"{row}\n")

    # Close connection
    cursor.close()
    connection.close()

except Exception as e:
    print("Database operation failed:", e)
