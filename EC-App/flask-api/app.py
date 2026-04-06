from app import create_app


app = create_app()
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


@app.route("/")
def index():
    return "test"

if __name__ == "__main__":
    app.run(debug=True,port=1234)
