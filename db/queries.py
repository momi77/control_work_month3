CREATE_SHOP = """
    CREATE TABLE IF NOT EXISTS shops (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        shop TEXT NOT NULL,
        completed INTEGER DEFAULT 0
        
    )
"""

INSERT_SHOP = 'INSERT INTO shops (shop) VALUES (?)'

SELECT_SHOPS = 'SELECT id, shop, completed FROM shops'

SELECT_SHOP_COMPLETED = 'SELECT id, shop, completed FROM shops WHERE completed = 1'
SELECT_SHOP_UNCOMPLETED = 'SELECT id, shop, completed FROM shops WHERE completed = 0'

UPDATE_SHOP = 'UPDATE shops SET shop = ? WHERE id = ?'

DELETE_SHOP = 'DELETE FROM shops WHERE id = ?'
