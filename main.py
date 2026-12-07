from flask import Flask, render_template
app = Flask(__name__)
app.config['DEBUG'] = True
@app.route('/')
def hello():
    person=""
    action="dancing"
    return render_template("index.html",
name=person,verb=action)


@app.route('/form')
def form():
    return render_template("form.html")
if __name__ == '__main__':
  app.run()