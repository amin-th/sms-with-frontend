# ==========================================
# db.py  ->  Connection to the database
# ==========================================
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

# MySQL server address. Format: mysql+pymysql://USERNAME:PASSWORD@HOST:PORT
# XAMPP: username is root and the password is empty
DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/training"
#DATABASE_URL = "postgresql+psycopg2://training_db_egsr_user:dMOynkh9n6i8PQWAlubFZCGjtwhmUOR2@dpg-dc387j7lot8c739dajt0-a.oregon-postgres.render.com/training_db_egsr"

# Create the database automatically if it doesn't exist yet
# (so you don't need phpMyAdmin to create it)
# try:
#     with create_engine(DATABASE_URL).connect() as connection:
#         connection.execute(text(f"CREATE DATABASE IF NOT EXISTS {training_m1np}"))
# except Exception as error:
#     print("\n" + "=" * 60)
#     print(" ERROR: Could not connect to MySQL!")
#     print(" 1. Open XAMPP and click Start next to MySQL")
#     print(" 2. Check the username / password in SERVER_URL (db.py)")
#     print(" Details:", error)
#     print("=" * 60 + "\n")
#     raise SystemExit(1)

# Full address of our database
# DATABASE_URL = f"{DATABASE_URL}/{training_m1np}"

engine = create_engine(DATABASE_URL)
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()


# Opens a database session for each request
# and closes it when the work is done.
# Used in routers like this:  db: Session = Depends(get_db)
def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()
