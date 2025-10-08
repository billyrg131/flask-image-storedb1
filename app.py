from flask import Flask, render_template, request, Response, flash, redirect, url_for
from werkzeug.utils import secure_filename

from db import db_init, db  
from models import Img


app = Flask(__name__)
app.secret_key="hsjh2672674626"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///img.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db_init(app)

@app.route("/")
def index():
    images = Img.query.all()
    return render_template("index.html", images=images)


@app.route("/upload", methods=['POST'])
def upload():
    pic = request.files['pic']
    if not pic:
        flash("No pic uploaded")
        return redirect(url_for("index"))

    filename = secure_filename(pic.filename)
    mimetype = pic.mimetype
    print(filename, mimetype)

    imgObj = Img(img=pic.read(), name=filename, mimetype=mimetype)
    db.session.add(imgObj)
    db.session.commit()
    flash("Upload successful")
    return redirect(url_for("index"))


@app.route('/<int:id>')
def show_img(id):
    img = Img.query.filter_by(id=id).first()
    if not img:
        return "Image not found", 404

    return Response(img.img, mimetype= img.mimetype)

@app.route("/update/<int:id>", methods=["POST", "GET"])
def update(id):
    img = Img.query.filter_by(id=id).first()
    if request.method == "POST":
        db.session.delete(img)
        db.session.commit()
        if img:
            update_image = request.files["pic"]
            update_filename = secure_filename(update_image.filename)
            update_mimetype = update_image.mimetype
            new_img = Img(img=update_image.read(), name=update_filename, mimetype=update_mimetype)
            db.session.add(new_img)
            db.session.commit()
            flash("Updated product info")

    return render_template("edit.html", img=img)

@app.route("/delete/<int:id>", methods=["POST","GET"])
def delete(id):
    img = Img.query.filter_by(id=id).first()
    if request.method == 'POST':
        if img:
            db.session.delete(img)
            db.session.commit()
            flash("Info deleted")
            return redirect(url_for("index"))
    return render_template("delete.html")


if __name__ == "__main__":
    app.run(debug=True)
