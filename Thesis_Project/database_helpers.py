
from databaseConnectionSequence import db


#LOGIN HELPERS#
##########################################################################################################
def login_verification(username,password):
    cursor = db.cursor()
    cursor.execute(f"SELECT password FROM users.user_login WHERE username = '{username}';")
    result = cursor.fetchone()
    cursor.close()
    try:
        verified_password = result[0]
    except:
        return 2
    if password == verified_password:
        return 0
    else: 
        return 1
    
def existing_username(username):
    cursor = db.cursor()
    cursor.execute(f"SELECT EXISTS(SELECT 1 FROM users.user_login WHERE username = '{username}');")
    result = cursor.fetchone()
    cursor.close()
    return result[0]

def add_userlogin(name,username,password):
    cursor = db.cursor()
    cursor.execute(
        f'''INSERT INTO users.user_login(name,username,password)
            VALUES('{name}','{username}','{password}');''')
    
    db.commit()
    cursor.close()
    #verify user now exists in table
    result = existing_username(username)
    if result == 1:
        print("Profile added successfully")
    else:
        print("Error: Profile was not added successfully.")

def return_userid(username):
    cursor = db.cursor()
    cursor.execute(f"SELECT user_id FROM users.user_login WHERE username = '{username}'")
    result= cursor.fetchone()
    cursor.close()
    return result[0]

def return_name_fromuserid(user_id):
    cursor = db.cursor()
    cursor.execute(f"SELECT name FROM users.user_login WHERE user_id = '{user_id}'")
    result= cursor.fetchone()
    cursor.close()
    return result[0]


##########################################################################################################
#Product Helpers
##########################################################################################################

#Inventory Helpers
def retrieve_inventory_by_userid(user_id):
    cursor = db.cursor()
    cursor.execute(f"SELECT * FROM users.inventory WHERE user_id ={user_id}")
    result = cursor.fetchall()
    cursor.close()
    return result

def retrieve_inventory_by_allcategories(user_id,sku_number,category,color,size):
    cursor = db.cursor()
    cursor.execute(
        f'''SELECT * 
            FROM users.inventory 
            WHERE user_id ={user_id}
                AND sku_number LIKE '{sku_number}'
                AND category LIKE '{category}'
                AND color LIKE '{color}'
                AND size LIKE '{size}';''')
    result = cursor.fetchall()
    cursor.close()
    return result

def retrieve_inventory_by_inventory_id(inventory_id):
    cursor = db.cursor()
    cursor.execute(f"SELECT * FROM users.inventory WHERE inventory_id ={inventory_id}")
    result = cursor.fetchall()
    cursor.close()
    return result[0]

def retrieve_alloptions_bycolumn(user_id,column,inventory = 'users.inventory'):
    cursor = db.cursor()
    cursor.execute(f'''SELECT DISTINCT {column}
                   FROM {inventory}
                   WHERE user_id = {user_id};''')
    result = cursor.fetchall()
    cursor.close()
    return result

def edit_inventory_quantity_byinventoryid(inventoryid,value):
    cursor = db.cursor()
    cursor.execute(f'''UPDATE users.inventory
                   SET quantity = {value}
                   WHERE inventory_id = '{inventoryid}'
                   ''')
    db.commit()
    cursor.close()
    return 

def delete_inventoryitem_byinventoryid(inventory_id):
    cursor = db.cursor()
    cursor.execute(f'''DELETE FROM users.inventory
                   where inventory_id = {inventory_id}''')
    db.commit()
    cursor.close()
    return

def new_inventoryitem_byallcategories(user_id,sku_number,category,color,size,quantity):
    cursor = db.cursor()
    cursor.execute(f'''INSERT INTO users.inventory(user_id,sku_number,category,color,size,quantity)
                   VALUES('{user_id}','{sku_number}','{category}','{color}','{size}','{quantity}')''')
    db.commit()
    cursor.close()
    return

#Product Helpers

def retrieve_product_by_sku(user_id,sku_number):
    cursor = db.cursor()
    cursor.execute(f"SELECT * FROM users.products WHERE sku_number ='{sku_number}' and user_id = {user_id}")
    result = cursor.fetchall()
    cursor.close()
    return result[0]

def new_product_byallcategories(user_id, name, sku_number,description):
    cursor = db.cursor()
    cursor.execute(f'''INSERT INTO users.products(user_id,name,sku_number, description)
                   VALUES({user_id},'{name}','{sku_number}','{description}')''')
    db.commit()
    cursor.close()
    return

def edit_product_byallcategories(user_id,name,sku_number,description):
    cursor = db.cursor()
    cursor.execute(f'''UPDATE users.products
                   SET name = '{name}',
                   description = '{description}'
                   WHERE sku_number = '{sku_number}' and user_id = {user_id}
                   ''')
    db.commit()
    cursor.close()
    return 




