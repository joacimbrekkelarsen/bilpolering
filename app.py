from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from config import Config
import os

# --- Sørg for at data-mappen finnes før vi initierer databasen ---
basedir = os.path.abspath(os.path.dirname(__file__))
data_path = os.path.join(basedir, "data")
if not os.path.exists(data_path):
    os.makedirs(data_path)

# Opprett Flask-app
app = Flask(__name__)
app.config.from_object(Config)

# Opprett database
db = SQLAlchemy(app)

# --- Modell for kontaktskjema ---
class Kontakt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    navn = db.Column(db.String(100), nullable=False)
    epost = db.Column(db.String(120), nullable=False)
    melding = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f"<Kontakt {self.navn}>"

# --- Lag tabeller hvis de ikke finnes ---
with app.app_context():
    db.create_all()
    print("Database og tabeller er opprettet eller finnes allerede!")

# --- Ruter ---
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/om-oss")
def om_oss():
    return render_template("om-oss.html")

@app.route("/kontakt", methods=["GET", "POST"])
def kontakt():
    if request.method == "POST":
        navn = request.form.get("navn")
        epost = request.form.get("epost")
        melding = request.form.get("melding")

        if navn and epost and melding:
            # Lagre i database
            ny_melding = Kontakt(navn=navn, epost=epost, melding=melding)
            db.session.add(ny_melding)
            db.session.commit()

            flash("Meldingen din er sendt!", "success")
            return redirect(url_for("kontakt"))
        else:
            flash("Vennligst fyll ut alle feltene.", "error")
            return redirect(url_for("kontakt"))

    return render_template("kontakt.html")

# --- Start server ---
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
