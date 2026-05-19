import sys
import os
try:
    import fastapi
    import sqlmodel
    import instructor
    from app.main import app
    from app.db import init_db
    
    print("Imports successful!")
    init_db()
    print("Setup verified! Database initialized successfully.")
    
    if os.path.exists("database.db"):
        print("database.db was created successfully!")
    else:
        print("Warning: database.db not found in current directory.")
except Exception as e:
    import traceback
    print("Error:", e)
    traceback.print_exc()
