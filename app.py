#Importing modules
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3


#app creation & config
app = Flask(__name__)
app.secret_key = "super_secret_blog_key"
DB_Name = "BLOG.db"


#Database Intialization
def init_db():
    """ Create the table blogs if it doesn't exist. """
    with sqlite3.connect(DB_Name) as conn:
        cursor = conn.cursor()
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS blogs(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       blogTitle TEXT NOT NULL UNIQUE,
                       description TEXT NOT NULL,'
                       blogImage BLOB NOT NULL,
                       Author TEXT NOT NULL,
                       created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
        ''')
        conn.commit()
#routing and functionality
@app.route("/")
def index():
    try:
        conn = sqlite3.connect(DB_Name)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM blogs ORDERBY DESC")
        bloglist = cursor.fetchall()
        flash(f'✨Blogs retrived successfully', "success")
    except Exception as e:
        flash(f'❌ Error in retrving the blogs! ', "Danger")
        bloglist = []
    return render_template("index.html", blogslist = bloglist)


@app.route("/add", methods=['PoST'])
def add():
    bTitle = request.form.get('BTitle', "").strip()
    BDesc = request.form.get('BDesc', "").strip()
    BAt = request.form.get('BAt', "").strip()
    BImg = request.form.get('BTmg', "").strip()
    if bTitle and BDesc and BImg and BAt:
        try:
            conn = sqlite3.connect(DB_Name)
            cursor = conn.cursor()
            cursor.execute("""UPDATE blogs SET blogTitle=?, descripyion=?,blogImage=?, Author WHERE id=?""", (bTitle, BDesc, BImg, BAt, id))
            flash(f'✨Blogs created successfully', "primary")
        except Exception as e:
            flash(f'❌ Error in creating the blogs! ', "Danger")
        return redirect(url_for('index'))

    

@app.route("/edit/<int:id>")
def edit(id):
    try:
        conn = sqlite3.connect(DB_Name)
        cursor = conn.cursor()
        cursor.execute("")
        flash(f'✨Blogs updated successfully', "info")
    except Exception as e:
        flash(f'❌ Error in updating the blogs! ', "Danger")
    return redirect(url_for('index'))


@app.route("/delete/<int:id>")
def delete(id):
    try:
        conn = sqlite3.connect(DB_Name)
        cursor = conn.cursor()
        cursor.execute("")
        flash(f'✨Blogs deleted successfully', "warning")
    except Exception as e:
        flash(f'❌ Error in deleting the blogs! ', "Danger")
    return redirect(url_for('index'))


#Execution
if __name__ == "__main__":
    app.run(debug=True, port=4000)
    init_db()
