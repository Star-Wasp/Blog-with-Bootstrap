from flask import Flask, render_template
import requests
from post import Post

app = Flask(__name__)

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


@app.route("/contact")
def contact():
    return render_template("contact.html")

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