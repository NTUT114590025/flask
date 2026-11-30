from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Variables to pass to the HTML template
    title = "我的個人網頁"
    name = "賴宏翔"
    description = "我的名字叫賴宏翔，就讀台北科技大學，目前是二年級，若有需要可連繫我:t114590025@ntut.org.tw"
    items = ["Python", "C/C++", "js"]

    # Render the template and pass the variables
    return render_template('index.html', title=title,name=name, description=description, items=items)

if __name__ == '__main__':
    app.run(debug=True)
