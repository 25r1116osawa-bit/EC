## config.py DB接続設定
## app/__init__.py Flask＋DB初期化
## app/models.py テーブル定義
## app routes.py API・画面処理

考慮する点：テーブルが増えてきたら、以下の構成を検討

models/ 
└user.py
└product.py
└order.py

