



import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

class DBManager:
    def __init__(self):
        # Connect to PostgreSQL using credentials from .env
        self.conn = psycopg2.connect(os.getenv("DATABASE_URL"))
        self.create_table()

    def create_table(self):
        """Creates the registration table automatically if it doesn't exist."""
        query = """
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(100),
            email VARCHAR(100) UNIQUE,
            phone VARCHAR(20),
            dob DATE,
            address TEXT
        );
        """
        with self.conn.cursor() as cur:
            cur.execute(query)
            self.conn.commit()

    # --- CRUD Operations ---
    
    def create_user(self, full_name, email, phone, dob, address):
        query = """
        INSERT INTO users (full_name, email, phone, dob, address)
        VALUES (%s, %s, %s, %s, %s) RETURNING id;
        """
        try:
            with self.conn.cursor() as cur:
                cur.execute(query, (full_name, email, phone, dob, address))
                user_id = cur.fetchone()[0]
                self.conn.commit()
                return f"Success: User registered with ID {user_id}"
        except Exception as e:
            self.conn.rollback()
            return f"Error: {str(e)}"

    def get_user(self, email):
        query = "SELECT * FROM users WHERE email = %s;"
        with self.conn.cursor() as cur:
            cur.execute(query, (email,))
            return cur.fetchone()

    def update_user_phone(self, email, new_phone):
        query = "UPDATE users SET phone = %s WHERE email = %s;"
        with self.conn.cursor() as cur:
            cur.execute(query, (new_phone, email))
            rows_affected = cur.rowcount # Check if any row was actually touched
            self.conn.commit()
            
            if rows_affected > 0:
                return "Success: Phone number updated."
            else:
                return "Error: No user found with that email to update."

    def delete_user(self, email):
        query = "DELETE FROM users WHERE email = %s;"
        with self.conn.cursor() as cur:
            cur.execute(query, (email,))
            rows_affected = cur.rowcount # Check if any row was actually touched
            self.conn.commit()
            
            if rows_affected > 0:
                return "Success: User deleted."
            else:
                return "Error: No user found with that email to delete."
            







            
# import psycopg2
# import os
# from dotenv import load_dotenv

# load_dotenv()

# class DBManager:
#     def __init__(self):
#         # Connect to PostgreSQL using credentials from .env
#         self.conn = psycopg2.connect(os.getenv("DATABASE_URL"))
#         self.create_table()

#     def create_table(self):
#         """Creates the registration table automatically if it doesn't exist."""
#         query = """
#         CREATE TABLE IF NOT EXISTS users (
#             id SERIAL PRIMARY KEY,
#             full_name VARCHAR(100),
#             email VARCHAR(100) UNIQUE,
#             phone VARCHAR(20),
#             dob DATE,
#             address TEXT
#         );
#         """
#         with self.conn.cursor() as cur:
#             cur.execute(query)
#             self.conn.commit()

#     # --- CRUD Operations ---
    
#     def create_user(self, full_name, email, phone, dob, address):
#         query = """
#         INSERT INTO users (full_name, email, phone, dob, address)
#         VALUES (%s, %s, %s, %s, %s) RETURNING id;
#         """
#         try:
#             with self.conn.cursor() as cur:
#                 cur.execute(query, (full_name, email, phone, dob, address))
#                 user_id = cur.fetchone()[0]
#                 self.conn.commit()
#                 return f"Success: User registered with ID {user_id}"
#         except Exception as e:
#             self.conn.rollback()
#             return f"Error: {str(e)}"

#     def get_user(self, email):
#         query = "SELECT * FROM users WHERE email = %s;"
#         with self.conn.cursor() as cur:
#             cur.execute(query, (email,))
#             return cur.fetchone()

#     def update_user_phone(self, email, new_phone):
#         query = "UPDATE users SET phone = %s WHERE email = %s;"
#         with self.conn.cursor() as cur:
#             cur.execute(query, (new_phone, email))
#             self.conn.commit()
#             return "Success: Phone number updated."

#     def delete_user(self, email):
#         query = "DELETE FROM users WHERE email = %s;"
#         with self.conn.cursor() as cur:
#             cur.execute(query, (email,))
#             self.conn.commit()
#             return "Success: User deleted."