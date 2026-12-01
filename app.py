from flask import Flask,request,redirect,url_for,render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(100))
    data_joined = db.Column(db.DateTime)
    orders = db.relationship('Order',back_populates='user')

order_product = db.Table('order_product',
    db.Column('order_id',db.ForeignKey('order.id'),primary_key=True),
    db.Column('product_id',db.ForeignKey('product.id'),primary_key=True)
    )

class Order(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    total = db.Column(db.Integer)
    user_id = db.Column(db.ForeignKey('user.id'))
    user = db.relationship('User',back_populates='orders')
    products = db.relationship('Product',secondary='order_product',back_populates='orders')

class Product(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(100))
    orders = db.relationship('Order',secondary='order_product',back_populates='products')

@app.route('/')
def index():
    return render_template('index.html',page_name='index',page_num= 2)
@app.route('/home',methods=['get'])
def home():
    return render_template('home.html',number = 5,data=[{'key':'value1'},{'key' : 'value2'},{'key':'value3'}])

# @app.route('/json')
# def json():
#     return {"element" : "Json values","myList" : [1,2,3,4,5]}

@app.get('/json')
def json():
    return {"element" : "Json values","myList" : [1,2,3,4,5]}
@app.route('/dynamic',defaults={'user_input' : 'default'})
@app.route('/dynamic/<user_input>')
def dynamic(user_input):
    return f"<h3>User entered some text : {user_input}</h3>"

@app.route('/query')
def query():
    first = request.args.get("first")
    second = request.args.get("second")
    return f"<h1>Query string contain : {first} and {second}<h1>"

@app.route('/form',methods=['GET','POST'])
def form():
    if request.method == "POST":
        # user_input = request.form.get("user_input")
        # return f"<h1>{user_input}</h1>"
        user_input = request.form['user_input']
        print(user_input)
        return redirect(url_for('home'))
    return '<form method="POST"><input type="text" name="user_input" /><input type="submit"/></form>'

@app.route('/acceptjson')
def acceptjson():
    json_data = request.get_json()
    api_input = json_data['myList']
    hello = json_data['hello']
    return {'api_input' : api_input,'hello' : hello}



@app.route('/error')
def error():
    return 1/0

def insert_data():
    from datetime import datetime
    python_user = User(name='Python user',data_joined=datetime.now())
    flask_user = User(name='flask user',data_joined=datetime.now())
    javaScript_user = User(name='javaScript user',data_joined=datetime.now())
    db.session.add_all([python_user,flask_user,javaScript_user])
    db.session.commit()
    first_order = Order(total=99,user=python_user)
    second_order = Order(total=20,user=python_user)
    third_order = Order(total=199,user=flask_user)
    db.session.add_all([first_order,second_order,third_order])
    db.session.commit()
def update_first_user():
    user = User.query.first()
    user.name = 'Flask user'
    db.session.commit()

def delete_first_user():
    user = User.query.first()
    db.session.delete(user)
    db.session.commit()

def query_tables():
    first_user = User.query.first()
    print('First user')
    for order in first_user.orders:
        print(f'Order ID: {order.id}, Total : {order.total} ')

    second_user = User.query.filter_by(id=2).first()
    print('Second user')
    for order in second_user.orders:
        print(f'Order ID: {order.id}, Total : {order.total} ')

def add_product_to_order():
    first_product = Product(name='first')
    second_product = Product(name='second')
    third_product = Product(name='third')
    db.session.add_all([first_product,second_product,third_product])

    first_order = Order.query.first()
    first_order.products.append(first_product)
    first_order.products.append(second_product)

    db.session.commit()

def query_order_products():
    first_order = Order.query.filter_by(id=1).first()
    second_order = Order.query.filter_by(id=2).first()
    print('first product')
    for product in first_order.products:
        print(f'Product name : {product.name}')
    print('second name')
    for product in second_order.products:
        print(f'Product name : {product.name}')

def get_all_user():
    users = User.query.all()
    for user in users:
        print(f'user name: {user.name}')
    user_count = User.query.count()
    print(f'user count : {user_count}')
if __name__ == "__main__":
    app.run(debug=True)