import os
from flask import Flask, render_template, request, redirect
import firebase_admin
from firebase_admin import credentials, db
import uuid

app = Flask(__name__)

# ✅ Get absolute path of current folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ✅ Full path to firebase_config.json
firebase_path = os.path.join(BASE_DIR, "firebase_config.json")

# ✅ Initialize Firebase safely
cred = credentials.Certificate(firebase_path)

firebase_admin.initialize_app(cred, {
    "databaseURL": "https://online-notes-d1e06-default-rtdb.firebaseio.com/"
})

# Reference to notes in database
ref = db.reference("notes")


# ✅ Home page – show notes
@app.route("/")
def index():
    notes = ref.get()
    return render_template("index.html", notes=notes)


# ✅ Add note
@app.route("/add", methods=["POST"])
def add_note():
    title = request.form.get("title")
    content = request.form.get("content")

    note_id = str(uuid.uuid4())

    ref.child(note_id).set({
        "title": title,
        "content": content
    })

    return redirect("/")


# ✅ Delete note
@app.route("/delete/<note_id>")
def delete_note(note_id):
    ref.child(note_id).delete()
    return redirect("/")


# ✅ Run app
if __name__ == "__main__":
    app.run(debug=True)