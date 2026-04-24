from validation import validate_password,validate_username
import mysql.connector
from dotenv import load_dotenv
import os


load_dotenv()

def get_connection():
    
# Create DB
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS user_management")
    conn.close()

# Connect to DB
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database="user_management"  
    )
    
    return conn

# get_connection()


def create_user(username, password):
    if not validate_username(username):
        return "Invalid username"

    if not validate_password(password):
        return "Invalid password"
    
    conn=get_connection()
    cursor=conn.cursor()
    
    create_table = """
    CREATE TABLE IF NOT EXISTS users (
        username VARCHAR(50) UNIQUE,
        password VARCHAR(100)
    )
    """
    cursor.execute(create_table)
    
    
    insert_user_query="INSERT INTO users (username, password) VALUES (%s, %s)"
    try:
        cursor.execute(insert_user_query,(username,password))
        conn.commit()
        return "User created successfully"
    
    except mysql.connector.Error as err:
        if "Duplicate entry" in str(err):
            return "Username already exists"
        return "Database error"

    finally:
        cursor.close()
        conn.close() 

# create_user("Harsh","Vinayak@123")

def login_user(username, password):
    conn=get_connection()
    cursor=conn.cursor()
    
    cursor.execute("SELECT password from users WHERE username= %s",(username,))
    result=cursor.fetchone()
    
    if not result:
        return None, "Username does not exist"
    
    if password != result[0]:
        return None, "Incorrect password"
    
    return username, "Login successful"


# login_user("Harsh","Harsh@123")


def update_user(username, new_username=None, new_password=None):
    conn= get_connection()
    cursor=conn.cursor()
    
    
    if  new_username: 
        if not validate_username(new_username):
            return username, "Invalid username"
        cursor.execute("SELECT * FROM users WHERE username=%s",(new_username,))
        if cursor.fetchone():
            return username, "Username already exists"
        
        cursor.execute("UPDATE users SET username = %s WHERE username =%s", (new_username,username))
        username = new_username 
    
    if new_password:
        if not validate_password(new_password):
           return username, "Invalid password"
        cursor.execute("UPDATE users SET password = %s WHere username =%s ", (new_password,username))

    conn.commit()
    cursor.close()
    conn.close()
    return username, "Update successful"
        

        
def delete_user(username,confirm=False): 
    
    if not confirm:
        return "Deletion cancelled"
    
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM users WHERE username =%s",(username,))
    conn.commit()
    cursor.close()
    conn.close()
    return "Account deleted"
    
        



