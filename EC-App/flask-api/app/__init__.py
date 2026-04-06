from flask import Flask
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()  # ← DBの道具を生成

def create_app():
    app = Flask(__name__) # Flask本体の作成
    app.config.from_object('config.Config')

    db.init_app(app)  # ← Flaskに紐付け

    from app.routes import main # 循環参照を避けるためにここで読み込み
    app.register_blueprint(main) # ルーティングをアプリに登録

    return app