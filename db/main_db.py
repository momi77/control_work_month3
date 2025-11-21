import sqlite3
from db import queries
from config import path_db

def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_SHOP)
    print("Database initialized.")
    conn.commit()
    conn.close()        

def add_shop(shop):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.INSERT_SHOP, (shop,))
    shop_id = cursor.lastrowid
    conn.commit()   
    conn.close()
    return shop_id

def get_shops(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    
    if filter_type == "completed":
        cursor.execute(queries.SELECT_SHOP_COMPLETED)
    elif filter_type == "uncompleted":
        cursor.execute(queries.SELECT_SHOP_UNCOMPLETED)
    else:
        cursor.execute(queries.SELECT_SHOPS)
    shops = cursor.fetchall()
    conn.close()
    return shops    

def update_shop(shop_id, new_shop=None, completed=None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if new_shop is not None:
        cursor.execute(queries.UPDATE_SHOP, (new_shop, shop_id))

    if completed is not None:
        cursor.execute(
            "UPDATE shops SET completed = ? WHERE id = ?",
            (completed, shop_id)
        )
        
    conn.commit()
    conn.close()

def delete_shop(shop_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_SHOP, (shop_id,))
    conn.commit()
    conn.close()
