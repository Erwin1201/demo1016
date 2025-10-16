from flask import Flask, render_template

app = Flask(__name__)

# 模擬資料庫
posts = [
    {
        "id": 1,
        "title": "Flask 入門教學",
        "author": "Erwin",
        "content": "這是我的第一篇 Flask 部落格文章，介紹如何建立簡單的網站！"
    },
    {
        "id": 2,
        "title": "Python 與 Web 開發",
        "author": "Erwin",
        "content": "Flask 是一個輕量級的 Python Web 框架，非常適合初學者。"
    }
]

@app.route("/")
def index():
    # 將所有文章傳入模板
    return render_template("index.html", posts=posts)

@app.route("/post/<int:post_id>")
def post_detail(post_id):
    # 根據 id 取得單篇文章
    post = next((p for p in posts if p["id"] == post_id), None)
    if post is None:
        return "找不到該文章", 404
    return render_template("post.html", post=post)

if __name__ == "__main__":
    app.run(debug=True)
