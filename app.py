from flask import Flask, redirect, render_template, request, url_for
from flaskext.mysql import MySQL

app = Flask(__name__)
mysql = MySQL()

# Configuration (Step 2)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Init (Step 3)
mysql.init_app(app)

# --- ROUTE INDEX (MANQUANTE) ---
@app.route('/')
def index():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    persons = cursor.fetchall()
    cursor.close()
    conn.close()
    
    # Calcul du total pour le pied de page
    total_points = sum(p[3] for p in persons)
    
    return render_template('index.html', persons=persons, row_count=len(persons), total_points=total_points)

# --- EXO 12 : AJOUT ---
@app.route('/formAdd')
def form_add():
    return render_template('formAdd.html')

@app.route('/addPerson', methods=['POST'])
def addPerson():
    nom = request.form['nom']
    prenom = request.form['prenom']
    points = request.form['points']

    conn = mysql.connect()
    cursor = conn.cursor()

    # Récupérer le max ID
    cursor.execute("SELECT MAX(id) FROM person")
    max_id = cursor.fetchone()[0]
    new_ID = 1 if max_id is None else max_id + 1

    # Insertion
    cursor.execute("INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)", (new_ID, nom, prenom, points))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/formAdd')

# --- EXO 13 : MISE A JOUR ---
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()
  
    # CORRECTION ICI : 4 %s, et on ne modifie pas l'ID
    cursor.execute("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s", (nom, prenom, points, id))

    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/formUpdate')

# --- EXO 14 : SUPPRESSION ---
@app.route('/formDelete')
def form_delete():
    return render_template('formDelete.html')

@app.route('/deletePerson', methods=['POST'])
def delete_person():
    # Attention: votre HTML envoie 'Id' (majuscule)
    person_id = request.form['Id'] 
    
    conn = mysql.connect() # CORRECTION ICI
    cursor = conn.cursor()
    cursor.execute("DELETE FROM person WHERE id=%s", (person_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('index'))

# --- EXO 15 : JSON ---
@app.route('/dataJson')
def data_json():
    conn = mysql.connect() # CORRECTION ICI
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person")
    persons = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('dataJson.html', persons=persons)

if __name__ == '__main__':
    app.run(debug=True)