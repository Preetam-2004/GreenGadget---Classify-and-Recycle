import os
import MySQLdb
from flask import Flask, session, url_for, redirect, render_template, request, abort, flash
import tensorflow as tf
import base64
import matplotlib.pyplot as plt
from werkzeug.utils import secure_filename
import numpy as np
import joblib
import numpy as np
from flask import Flask, redirect, url_for, request, render_template
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.preprocessing import image
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from PIL import Image
from database import *
from sendmail import *
from pathlib import Path
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
app = Flask(__name__)
app.secret_key = os.urandom(24)
 
app.config['UPLOAD_FOLDER'] = 'static/uploads'

@app.route("/")
def home():
    return render_template("main.html")
@app.route("/cd")
def cdhome():
    return render_template("coins_d.html")
@app.route("/bhome")
def bhome():
    return render_template("bhome.html")
@app.route("/shome")
def sbhome():
    return render_template("shome.html")
@app.route("/bl")
def bl():
    return render_template("blogin.html")
@app.route("/br")
def br():
    return render_template("breg.html")
@app.route("/sl")
def sl():
    return render_template("slogin.html")
@app.route("/sr")
def sr():
    return render_template("sreg.html")
@app.route("/ac")
def ac():
    return render_template("add_coins.html")
@app.route("/VED")
def VED():
    data=view1(session['username'])
    print("done",data)
    return render_template("VED.html",data=data)
@app.route("/VED2")
def VED2():
    data=view2(session['username'])
    print("done",data)
    return render_template("VED2.html",data=data)
@app.route("/buyerlocs")
def show_map():
    locations = viewbuyers()
    return render_template('viewbuyer.html', locations=locations)
@app.route("/log")
def log():
    return render_template("main.html")


@app.route("/bregister",methods=['POST','GET'])
def signup():
    if request.method=='POST':
        username=request.form['username']
        email=request.form['email']
        password=request.form['password']
        add=request.form['Location']
        ph=request.form['Phone no']
        status = Buyer_reg(username,email,password,add,ph) 
        if status == 1:
            return render_template("blogin.html")
        else:
            return render_template("breg.html",m1="failed")        
    

@app.route("/blogin",methods=['POST','GET'])
def login():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        status = Buyer_loginact(request.form['username'], request.form['password'])
        print(status)
        if status == 1: 
            session['username'] = request.form['username']                                     
            return render_template("bhome.html", m1="sucess")
        else:
            return render_template("blogin.html", m1="Login Failed")



@app.route("/sregister",methods=['POST','GET'])
def vsignup():
    if request.method=='POST':
        username=request.form['username']
        email=request.form['email']
        password=request.form['password']
        add=request.form['Location']
        ph=request.form['Phone no']
        status = S_reg(username,email,password,add,ph)
        if status == 1:
            return render_template("slogin.html")
        else:
            return render_template("sreg.html",m1="failed")        
    

@app.route("/slogin",methods=['POST','GET'])
def vlogin():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        status = S_loginact(request.form['username'], request.form['password'])
        print(status)
        if status == 1: 
            session['username'] = request.form['username']                                     
            return render_template("shome.html", m1="sucess")
        else:
            return render_template("slogin.html", m1="Login Failed")


@app.route("/vb")
def show_map2():
    print(session['username'])
    rs=locv(session['username'])[0]
    s = request.args.get('param1')
    print(s)
    return render_template('map.html',d=s,s=rs)


@app.route("/booking")
def book():
    bname= request.args.get('param1')
    return render_template('booking.html', bname=bname)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}

@app.route('/book', methods=['POST'])
def upload_file():
    if 'image' not in request.files:
        return redirect(request.url)
    
    file = request.files['image']
    if file.filename == '':
        return redirect(request.url)

    if file and allowed_file(file.filename):
        seller_name =session['username']
        buyer_name = request.form['bname']
        time=request.form['time']
        # Create a new filename with the seller's name
        original_filename = secure_filename(file.filename)
        filename = f"{seller_name}_{original_filename}"
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        do_insert(seller_name, buyer_name, filename,time)
        return render_template("shome.html", m1="sucess")
    
    return render_template("shome.html", m1="sucess")


@app.route('/add_coins', methods=['GET', 'POST'])
def add_coins():
    if request.method == 'POST':
        username = session['username']
        coins_to_add = request.form['coins']
        success, message = update_coins(username, coins_to_add)
        if success:
            return render_template('add_coins.html', message=message)
        else:
            return render_template('add_coins.html', message=f"Error: {message}")

    return render_template('add_coins.html')

# Load the saved model
model = load_model('dam.h5')

# Define class labels (update according to your dataset)
CLASS_LABELS = ['0','1','2','3','4','5']
def classify_image(model_path, image_path):
    img_width, img_height = 224, 224  # Use same size as training
    img = image.load_img(image_path, target_size=(img_width, img_height))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0  # Normalize

    # Predict
    predictions = model.predict(img_array)
    predicted_class_index = np.argmax(predictions[0])
    predicted_class = CLASS_LABELS[predicted_class_index]
    print(predicted_class)
    return predicted_class




# Define the mapping dictionary
mapping = {
    0: "bl",
    1: "bp",
    2: "bt",
    3: "l",
    4: "p",
    5: "t"
}

# Function to convert number to text based on the mapping
def convert_number_to_text(number):
    print("ddsdsdsdsssssssssssssss")
    print(number)
    return mapping.get(int(number), "Invalid number")
def get_coins(code):
    data = [
        {"Item": "Mobile", "Condition": "Normal", "Value (Coins)": 3},
        {"Item": "Mobile", "Condition": "Damage", "Value (Coins)": 1},
        {"Item": "Laptop", "Condition": "Normal", "Value (Coins)": 8},
        {"Item": "Laptop", "Condition": "Damage", "Value (Coins)": 3},
        {"Item": "Tab", "Condition": "Normal", "Value (Coins)": 5},
        {"Item": "Tab", "Condition": "Damage", "Value (Coins)": 2}
    ]
    
    code_mappings = {
        "bl": {"item": "Laptop", "condition": "Damage"},
        "bp": {"item": "Mobile", "condition": "Damage"},
        "bt": {"item": "Tab", "condition": "Damage"},
        "l": {"item": "Laptop", "condition": "Normal"},
        "p": {"item": "Mobile", "condition": "Normal"},
        "t": {"item": "Tab", "condition": "Normal"}
    }
    
    if code not in code_mappings:
        return "Invalid code"
    
    item_condition = code_mappings[code]
    item = item_condition["item"]
    condition = item_condition["condition"]
    
    for entry in data:
        if entry["Item"].lower() == item.lower() and entry["Condition"].lower() == condition.lower():
            return entry["Value (Coins)"]
    
    return "Item or condition not found"
def get_item_type(code):
    code_mappings = {
        "bl": {"item": "Laptop", "condition": "Damage"},
        "bp": {"item": "Mobile", "condition": "Damage"},
        "bt": {"item": "Tab", "condition": "Damage"},
        "l": {"item": "Laptop", "condition": "Normal"},
        "p": {"item": "Mobile", "condition": "Normal"},
        "t": {"item": "Tab", "condition": "Normal"}
    }

    if code in code_mappings:
        item_type = code_mappings[code]["item"]
        item_condition = code_mappings[code]["condition"]
        return item_type,item_condition
    else:
        return "Invalid code", None
    

code_to_re = {
    "bl": 8,
    "bp": 6,
    "bt": 7,
    "l": 9,
    "p": 7,
    "t": 6
}



@app.route("/checkp")
def checking():
    pid = request.args.get('param1')
    imagename = request.args.get('param2')  # Corrected key from 'p2' to 'param2'
    print(imagename)
    if imagename is None:
        return "Image name is missing", 400  # Return an error response if imagename is None
    
    image_path = os.path.join('static', 'uploads', imagename)
    model_path = 'dam.h5'
    
    number = classify_image(model_path, image_path)  # Assuming classify_image is defined elsewhere
    print("ggggggggggggggggggggggggggggggg")
    print(int(number))
    ch=convert_number_to_text(int(number))
    print("777777777777777777777777777")
    print(ch)
    coins = get_coins(ch)
    print("dddddddddddddddddddddd")
    print(coins)
    c,seller_email, seller_otp=update_status_and_coins(pid , coins)
    can_recycle= code_to_re.get(ch)
    cant_recycle=10-can_recycle
    item_type,c=get_item_type(ch)
    insert_into_dam(session['username'], coins, cant_recycle, item_type)
    try:
        sendotp2(str(seller_email),str(seller_otp),str(pid),str(coins))
    except Exception as e:
        return str(e)
    return render_template('test.html', item_type=item_type,can_recycle=can_recycle,cant_recycle=cant_recycle, pid=pid, imagename=imagename,c=c)



@app.route('/pc')
def generate_graphs():
    if 'username' not in session:
        return redirect(url_for('login'))

    # Data retrieval for logged-in user
    username = session['username']
    mobile_can_recycle = pg(username, 'Mobile')
    mobile_cant_recycle = pg2(username, 'Mobile')
    laptop_can_recycle = pg(username, 'Laptop')
    laptop_cant_recycle = pg2(username, 'Laptop')
    tab_can_recycle = pg(username, 'Tab')
    tab_cant_recycle = pg2(username, 'Tab')

    # Pass data to the HTML template
    return render_template('pie.html', 
                           mobile_can_recycle=mobile_can_recycle,
                           mobile_cant_recycle=mobile_cant_recycle,
                           laptop_can_recycle=laptop_can_recycle,
                           laptop_cant_recycle=laptop_cant_recycle,
                           tab_can_recycle=tab_can_recycle,
                           tab_cant_recycle=tab_cant_recycle)
@app.route("/getotp")
def getotp():
    username = session.get('username')
    if not username:
        return "User not logged in", 401
    
    item_id = request.args.get('param1')
    if not item_id:
        return "Item ID is missing", 400

    try:
        c, conn = db_connect()

        # Fetch item details including seller_name, buyer_name, sotp
        fetch_item_query = """
        SELECT seller_name, buyer_name, sotp, coins 
        FROM items 
        WHERE id = %s
        """
        c.execute(fetch_item_query, (item_id,))
        item_result = c.fetchone()

        if not item_result:
            return "Item not found", 404

        seller_name, buyer_name, seller_otp, coins = item_result

        if seller_name != username:
            return "Unauthorized action", 403

        # Fetch seller's email
        fetch_seller_email_query = """
        SELECT email 
        FROM suser 
        WHERE username = %s
        """
        c.execute(fetch_seller_email_query, (seller_name,))
        seller_email_result = c.fetchone()

        if not seller_email_result:
            return "Seller not found", 404

        seller_email = seller_email_result[0]

        # Send OTP email
        sendotp(seller_email, seller_otp, item_id, coins)
        return render_template('redeem.html',item_id=item_id)

    except Exception as e:
        return str(e)
    finally:
        conn.close()
@app.route("/redeem", methods=["POST"])
def redeem():
    item_id = request.form.get('item_id')
    otp = request.form.get('otp')
    
    if not item_id or not otp:
        return "Item ID or OTP is missing", 400

    try:
        c, conn = db_connect()

        # Fetch the item's stored OTP and coins, and verify the OTP
        fetch_item_query = """
        SELECT sotp, coins
        FROM items 
        WHERE id = %s
        """
        c.execute(fetch_item_query, (item_id,))
        result = c.fetchone()
        
        if not result:
            return "Item not found", 404

        stored_otp, coins = result

        if otp != stored_otp:
            return "Invalid OTP", 403

        # Convert coins to int
        try:
            coins = int(coins)
        except ValueError:
            return "Invalid coins value", 400

        # Update the item's status to 'redeem'
        update_status_query = """
        UPDATE items 
        SET status = 'redeem' 
        WHERE id = %s
        """
        c.execute(update_status_query, (item_id,))
        conn.commit()

        # Calculate cash value
        cash = coins * 100

        return render_template('coingot.html',item_id=item_id,cash=cash)
    except Exception as e:
        return str(e)
    finally:
        conn.close()


if __name__ == "__main__":
    app.run(debug=True)

     
     