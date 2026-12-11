from database import connect

try:
    db = connect()
    print("Database connection successful!")
    db.close()

except Exception as error:
    print("Database connection error:")
    print(error)