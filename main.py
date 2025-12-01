from flask import Flask, render_template, request
import requests
from post import Post
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")

URL = 'https://api.npoint.io/c2ce5e603a4f0ad12819'
posts = requests.get(URL).json()
post_obj = []
for post in posts:
    obj = Post(post["id"], post["title"], post["date"], post["subtitle"], post["body"])
    post_obj.append(obj)



@app.route('/')
def get_all_posts():
    return render_template("index.html", all_posts=posts)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        data = request.form
        send_email(data["name"], data["email"], data["phone"], data["message"])
        return render_template("contact.html", msg_sent=True)
    return render_template("contact.html", msg_sent=False)

def send_email(name, email, phone, message):
    email_message = f"Subject:New Message\n\nName: {name}\nEmail: {email}\nPhone: {phone}\nMessage:{message}"
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(MY_EMAIL, MY_EMAIL, email_message)

@app.route("/blog/(<int:index>)")
def show_post(index):
    requested_post = None
    for post in post_obj:
        if post.id == index:
            requested_post = post
    return render_template("post.html", post=requested_post)

@app.route("/allposts")
def allposts():
    return render_template("allposts.html", all_posts=posts)

if __name__ == "__main__":
    app.run(debug=True)