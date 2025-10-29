import sqlite3
import hashlib
import datetime
import MySQLdb
from flask import session
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np
import argparse
import cv2
import os
import numpy as np
 
import os
 
import cv2
import pandas as pd


from sendmail import *
import random
import string
def generate_otp(length=6):
    # Define characters to use for generating OTP
    characters = string.digits

    # Generate OTP using random.choice() for each character
    otp = ''.join(random.choice(characters) for _ in range(length))

    return otp
 
 
 
 

def db_connect(): 
    _conn = MySQLdb.connect(host="localhost", user="root",
                            passwd="root", db="ewaste")
    c = _conn.cursor()

    return c, _conn

# -------------------------------register-----------------------------------------------------------------
def Buyer_reg(username,email,password,add,ph):
    try:
        status=Buyer_loginact(username, password)
        if status==1:
            return 0
        c, conn = db_connect()
        print(username, password, email)
        j = c.execute("INSERT INTO buser(username, email, password, ph,location) VALUES (%s, %s, %s, %s, %s)", 
               (username, email, password, ph, add))
        conn.commit()
        conn.close()
        print(j)
        return j
    except Exception as e:
        print(e)
        return(str(e))
    
     
# -------------------------------------Login --------------------------------------
def Buyer_loginact(username, password):
    try:
        c, conn = db_connect()
        j = c.execute("select * from buser where username='" +
                      username+"' and password='"+password+"'")
        data = c.fetchall()
        print(data)     
       
        c.fetchall()
        conn.close()
        return j
    except Exception as e:
        return(str(e))


# -------------------------------register-----------------------------------------------------------------
def S_reg(username,email,password,add,ph):
    try:
        status=S_loginact(username, password)
        if status==1:
            return 0
        c, conn = db_connect()
        print(username, password, email)
        j = c.execute("INSERT INTO suser(username, email, password, ph,location) VALUES (%s, %s, %s, %s, %s)", 
               (username, email, password, ph, add))
        conn.commit()
        conn.close()
        print(j)
        return j
    except Exception as e:
        print(e)
        return(str(e))
    
     
# -------------------------------------Login --------------------------------------
def S_loginact(username, password):
    try:
        c, conn = db_connect()
        j = c.execute("select * from suser where username='" +
                      username+"' and password='"+password+"'")
        data = c.fetchall()
        print(data)     
       
        c.fetchall()
        conn.close()
        return j
    except Exception as e:
        return(str(e))






def viewbuyers():
    try:
        c, conn = db_connect()
        c.execute("select * from buser")
        result=c.fetchall()
        conn.commit()
        conn.close()
        print(result)
        return result 
    except Exception as e:
        return(str(e))   

def locv(username):
    try:
        c, conn = db_connect()
        c.execute("select location from suser where username='" +
                      username+"'")
        result=c.fetchall()
        conn.commit()
        conn.close()
        print(result)
        return result 
    except Exception as e:
        return(str(e))  
    


def do_insert(seller_name, buyer_name, image_name,time):
    try:
        # Establish the database connection
        c, conn = db_connect()
        otp1=generate_otp()
        opt2=generate_otp()
        # Insert the record into the ewd table
        j = c.execute("INSERT INTO items (seller_name, buyer_name, image_name,sotp,time) VALUES (%s, %s, %s, %s,%s)",
                      (seller_name, buyer_name, image_name,otp1,time))
        conn.commit()
        conn.close()
        
        print(j)
        return j
    except Exception as e:
        print(e)
        return str(e)

def update_coins(username, coins_to_add):
    try:
        c, conn = db_connect()
        
        # Retrieve current coins
        c.execute("SELECT coins FROM buser WHERE username = %s", (username,))
        current_coins = c.fetchone()[0]
        
        # Calculate new total coins
        new_coins = int(current_coins) + (int(coins_to_add)/100)
        
        # Update coins in the database
        c.execute("UPDATE buser SET coins = %s WHERE username = %s", (new_coins, username))
        conn.commit()
        conn.close()

        return True, f"Added {coins_to_add} coins successfully to {username}'s account."
    
    except Exception as e:
        return False, str(e)

def view1(username):
    try:
        c, conn = db_connect()
        query = "SELECT * FROM items WHERE seller_name=%s"
        c.execute(query, (username,))
        result = c.fetchall()
        conn.commit()
        conn.close()
        print(result)
        return result 
    except Exception as e:
        return str(e)

def view2(username):
    try:
        c, conn = db_connect()
        query = "SELECT * FROM items WHERE buyer_name=%s"
        c.execute(query, (username,))
        result = c.fetchall()
        conn.commit()
        conn.close()
        print(result)
        return result 
    except Exception as e:
        return str(e) 

def update_status_and_coins(item_id, coins):
    try:
        c, conn = db_connect()

        # Fetch seller email, seller OTP, and buyer name from items table
        fetch_query = """
        SELECT s.email, i.sotp, i.buyer_name
        FROM items i 
        JOIN suser s ON i.seller_name = s.username 
        WHERE i.id = %s
        """
        c.execute(fetch_query, (item_id,))
        result = c.fetchone()
        
        if not result:
            return "Item not found or seller not found"
        
        seller_email, seller_otp, buyer_name = result
        print(seller_email, seller_otp)
        # Fetch current coins from buyer's account
        fetch_buyer_coins_query = "SELECT coins FROM buser WHERE username = %s"
        c.execute(fetch_buyer_coins_query, (buyer_name,))
        buyer_result = c.fetchone()
        
        if not buyer_result:
            return "Buyer not found"
        
        buyer_coins = int(buyer_result[0])
        
        if buyer_coins < coins:
            return "Insufficient coins in buyer's account"

        # Deduct coins from buyer's account
        new_buyer_coins = buyer_coins - coins
        update_buyer_coins_query = "UPDATE buser SET coins = %s WHERE username = %s"
        c.execute(update_buyer_coins_query, (new_buyer_coins, buyer_name))

        # Update the items table
        update_query = "UPDATE items SET status='checked', coins=%s WHERE id=%s"
        c.execute(update_query, (coins, item_id))
        
        conn.commit()
        conn.close()
        # Return the fetched details
        return True,seller_email, seller_otp # Assuming success
    except Exception as e:
        return str(e)
def insert_into_dam(buyername, can_recycle, cant_recycle, item_type):
    try:
        c, conn = db_connect()
        query = """
        INSERT INTO dam (buyername, can_recycle, cant_recycle, item_type)
        VALUES (%s, %s, %s, %s)
        """
        c.execute(query, (buyername, can_recycle, cant_recycle, item_type))
        conn.commit()
        conn.close()
        return True  # Assuming success
    except Exception as e:
        return str(e)


def pg(buyername, item_type):
    try:
        c, conn = db_connect()
        
        # Using placeholders to prevent SQL injection
        c.execute("SELECT can_recycle FROM dam WHERE buyername = %s AND item_type = %s", (buyername, item_type))

        result = c.fetchall()
        
        # Extracting can_recycle values and converting to integers
        can_recycle_values = [int(row[0]) for row in result]
        
        # Calculating the sum of can_recycle values
        total_can_recycle = sum(can_recycle_values)
        print(total_can_recycle)
        conn.commit()
        conn.close()
        
        return total_can_recycle
        
    except Exception as e:
        return str(e)

def pg2(buyername, item_type):
    try:
        c, conn = db_connect()
        
        # Using placeholders to prevent SQL injection
        c.execute("SELECT cant_recycle FROM dam WHERE buyername = %s AND item_type = %s", (buyername, item_type))

        result = c.fetchall()
        
        # Extracting can_recycle values and converting to integers
        can_recycle_values = [int(row[0]) for row in result]
        
        # Calculating the sum of can_recycle values
        total_can_recycle = sum(can_recycle_values)
        print(total_can_recycle)
        conn.commit()
        conn.close()
        
        return total_can_recycle
        
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    print(db_connect())
