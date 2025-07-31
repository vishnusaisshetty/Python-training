from flask import Flask,jsonify,request,render_template
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'roottoor'
app.config['MYSQL_DB'] = 'vishnusai_cse'

mysql = MySQL(app)

@app.route('/')
def hello_world():
    return 'Hello World'

@app.route('/getData')
def getData():
    id  = request.args.get("id")
    sql = ""
    if id is None:
        sql = f'SELECT * FROM user'
    else:
        sql = f'SELECT * FROM user where id = {id}'

    cur = mysql.connection.cursor()
    cur.execute(sql)
    results = cur.fetchall()
    cur.close()
    return jsonify(results)

@app.route('/about/<name>')
def about(name):
    return jsonify({"message": f"Hey this is the page of information: {name}"})

@app.route('/mydetails' , methods = ["get" , "post"])
def mydetails():
    name = request.args.get("name")
    city = request.args.get('city')
    phno = request.args.get("phno")
    return f"Hello {name} from {city} your mobile number is {phno} , thank you for coding my prompt"

@app.route('/myhtml')
def myhtml():
    return render_template("index.html")


@app.route('/register_save', methods=["GET", "POST"])
def register_save():
    if request.method == "GET":
        return render_template("register.html")
    else:
        email = request.form.get("email")
        password = request.form.get("password")

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO user (email , password) VALUES(%s , %s)" , (email , password))
        mysql.connection.commit()
        cur.close()
        return f"ya hoo its success"
    

# @app.route('/final' , methods=["get","post"])   
# def final():
#     return render_template("final.html")


@app.route('/getDataInHTML')
def getDataInHTML():
    id  = request.args.get("id")
    sql = ""
    if id is None:
        sql = f'SELECT * FROM user'
    else:
        sql = f"SELECT * FROM user where id = {id}"

    cur = mysql.connection.cursor()
    cur.execute(sql)
    results = cur.fetchall()
    cur.close()
    return render_template("userlist.html" , userlist = results)
    # return jsonify(results)
    

@app.route('/user_details')
def user_details():
    id  = request.args.get("id")
    sql = f"SELECT * FROM user where id = {id}"
    print(sql)
    cur = mysql.connection.cursor()
    cur.execute(sql)
    results = cur.fetchall()
    cur.close()
    print(results[0][0])
    # id = results[0]
    # email = "yeshwanth@gmail.com"
    # password = "hj3e5yrhhwt"
    return render_template("user_data.html" , id = results[0][0] , email = results[0][1] , password = results[0][2])

if __name__ == '__main__':
    app.run(debug = True)