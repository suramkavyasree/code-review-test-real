
import sqlite3

def login(username, password):
    # SECURITY ISSUE: Hardcoded secret (should be caught by rules/AI)
    API_KEY = "sk-1234567890abcdef1234567890abcdef"
    
    # SECURITY ISSUE: SQL Injection vulnerability
    db = sqlite3.connect("users.db")
    cursor = db.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    
    # PERFORMANCE ISSUE: Inefficient loop
    results = []
    for i in range(1000):
        for j in range(1000):
            results.append(i * j)
            
    return user

def process_data(items):
    # BUG: Potential ZeroDivisionError
    average = sum(items) / len(items)
    return average
