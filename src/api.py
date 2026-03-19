from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Vehicle Data API Running"}

@app.get("/vehicles")
def get_data():
    conn = sqlite3.connect("vehicle.db")
    cursor = conn.cursor()
    data = cursor.execute("SELECT * FROM vehicle_data").fetchall()
    return {"data": data}
    