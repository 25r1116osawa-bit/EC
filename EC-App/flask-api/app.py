from app import create_app, db

import os
print("実行場所:", os.getcwd())

app = create_app()

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)