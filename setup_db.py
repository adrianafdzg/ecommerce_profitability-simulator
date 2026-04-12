import pandas as pd
import sqlite3

# leer CSV
df = pd.read_csv("data.csv")

# conectar a la base de datos
conn = sqlite3.connect("database.db")

# crear tabla "orders"
df.to_sql("orders", conn, if_exists="replace", index=False)

conn.close()

print("Base de datos creada correctamente")