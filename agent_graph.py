import os
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool
from db_manager import DBManager
from dotenv import load_dotenv
import re

load_dotenv()

# Initialize Database Connection
db = DBManager()

# --- Define Tools (With Validation) ---

@tool
def register_user(full_name: str, email: str, phone: str, dob: str, address: str):
    """
    Use this tool to create a new user registration.
    You MUST have all 5 arguments: full_name, email, phone, dob, and address.
    """
    # 1. Validate Email Format
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return "Error: Invalid email format."
    
    # 2. Validate Phone (Digits only)
    clean_phone = re.sub(r'\D', '', phone) 
    if len(clean_phone) < 10:
        return "Error: Phone number invalid. Must be at least 10 digits."

    # 3. Proceed to DB
    return db.create_user(full_name, email, phone, dob, address)

@tool
def get_user_details(email: str):
    """Use this tool to read or fetch existing registration details using an email address."""
    user = db.get_user(email)
    if user:
        return f"User Found: ID: {user[0]}, Name: {user[1]}, Email: {user[2]}, Phone: {user[3]}, DOB: {user[4]}, Address: {user[5]}"
    return "User not found."

@tool
def update_phone_number(email: str, new_phone: str):
    """Use this tool to update a user's phone number."""
    # Validate Phone before sending to DB
    clean_phone = re.sub(r'\D', '', new_phone) 
    if len(clean_phone) < 10:
        return "Error: New phone number invalid. Must be at least 10 digits."
        
    return db.update_user_phone(email, new_phone)

@tool
def delete_registration(email: str):
    """Use this tool to delete a user's registration data permanently."""
    return db.delete_user(email)

tools = [register_user, get_user_details, update_phone_number, delete_registration]

# --- Setup the Groq Model ---
model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

# --- Create the Agent ---
# FIX: Removed 'state_modifier' and 'messages_modifier' to prevent errors.
agent_executor = create_react_agent(model, tools)





# import os
# from langchain_groq import ChatGroq
# from langgraph.prebuilt import create_react_agent
# from langchain_core.tools import tool
# from db_manager import DBManager
# from dotenv import load_dotenv

# import re
# load_dotenv()

# # Initialize Database Connection
# db = DBManager()

# # --- Define Tools (The Agent's Hands) ---


# @tool
# def register_user(full_name: str, email: str, phone: str, dob: str, address: str):
#     """
#     Use this tool to create a new user registration.
#     """
#     # 1. Validate Email Format (Regex)
#     if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
#         return "Error: Invalid email format. Please provide a valid email like user@example.com."
    
#     # 2. Validate Phone (Digits only)
#     # This removes dashes/spaces to check if the rest are numbers
#     clean_phone = re.sub(r'\D', '', phone) 
#     if len(clean_phone) < 10:
#         return "Error: Phone number looks invalid. Please provide at least 10 digits."

#     # 3. Proceed to DB
#     return db.create_user(full_name, email, phone, dob, address)

# @tool
# def get_user_details(email: str):
#     """Use this tool to read or fetch existing registration details using an email address."""
#     user = db.get_user(email)
#     if user:
#         return f"User Found: ID: {user[0]}, Name: {user[1]}, Email: {user[2]}, Phone: {user[3]}, DOB: {user[4]}, Address: {user[5]}"
#     return "User not found."

# @tool
# def update_phone_number(email: str, new_phone: str):
#     """Use this tool to update a user's phone number."""
#     return db.update_user_phone(email, new_phone)

# @tool
# def delete_registration(email: str):
#     """Use this tool to delete a user's registration data permanently."""
#     return db.delete_user(email)

# tools = [register_user, get_user_details, update_phone_number, delete_registration]

# # --- Setup the Groq Model ---
# model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

# # --- Create the Agent ---
# agent_executor = create_react_agent(model, tools)