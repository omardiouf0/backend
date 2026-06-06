#!/usr/bin/env python
import psycopg2
import sys

try:
    print("Connecting to database...")
    conn = psycopg2.connect('dbname=Sensante user=postgres password=passer host=localhost port=5432')
    cursor = conn.cursor()
    
    print("Updating moussa.diop@ummisco.org to admin...")
    cursor.execute('UPDATE "user" SET role = %s WHERE email = %s', ('admin', 'moussa.diop@ummisco.org'))
    conn.commit()
    
    print("Verifying update...")
    cursor.execute('SELECT id, email, role FROM "user" WHERE email = %s', ('moussa.diop@ummisco.org',))
    result = cursor.fetchone()
    
    if result:
        print(f"SUCCESS: User updated - ID: {result[0]}, Email: {result[1]}, Role: {result[2]}")
    else:
        print("WARNING: No user found with email moussa.diop@ummisco.org")
        
    conn.close()
    print("Done!")
    
except Exception as e:
    print(f"ERROR: {str(e)}")
    sys.exit(1)
