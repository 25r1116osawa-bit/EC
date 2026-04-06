from app.extensions import db
from sqlalchemy import func
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash



class ItemM(db.Model):
    __tablename__ = "itemM"
    itemId = db.Column(db.Integer, primary_key=True)    # 商品ID
    categoryName = db.Column(db.String(30))             # カテゴリ名
    itemName = db.Column(db.String(100))                # 商品名
    itemDetail = db.Column(db.String(100))              # 商品詳細
    price = db.Column(db.Integer, default=0)            # 単価
    taxRate = db.Column(db.Float, default=0)            # 消費税率
    stock = db.Column(db.Integer, default=0)            # 在庫数
    recmdFlg = db.Column(db.Boolean)                    # おすすめフラグ
    imageName = db.Column(db.String(100))               # イメージ図名称
    delFlg = db.Column(db.Boolean, default=False, nullable=False)       # 削除フラグ
    # onupdate=func.now() 追加

    updDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(),onupdate=func.now())  # 更新日付
    insDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(),onupdate=func.now())  # 登録日付

    # 辞書型で取得
    def to_dict(self):
        return {
            "itemId": self.itemId,
            "categoryName": self.categoryName,
            "itemName": self.itemName,
            "itemDetail": self.itemDetail,
            "price": self.price,             
            "taxRate": self.taxRate,
            "stock": self.stock,
            "recmdFlg": self.recmdFlg,
            "imageName": self.imageName,
            "delFlg": self.delFlg,
            "updDate": self.updDate.strftime('%Y/%m/%d %H:%M:%S') if self.updDate else None,
            "insDate": self.insDate.strftime('%Y/%m/%d %H:%M:%S') if self.insDate else None,
            "priceWithTax": self.price_with_tax()
        }

    def price_with_tax(self):
        return int(self.price * (1 + self.taxRate))
    
    @classmethod
    def get_active(cls):
        return cls.query.filter_by(delFlg=False)
    





class UserM(db.Model,UserMixin):
    __tablename__ = "userM"
    userID = db.Column(db.String(10),primary_key=True)      # ユーザーID
    password = db.Column(db.String(255))                    # パスワード　ハッシュ化後は長くなるため、文字数を多めに（128〜255）
    userName = db.Column(db.String(50))                     # 名前
    role = db.Column(db.Integer)                            # 権限
    delFlg = db.Column(db.Boolean, default=False, nullable=False)   # 削除フラグ
    updDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  # 更新日付
    insDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  # 登録日付


    # 辞書型で取得
    def getData(self):
        return{
            "userID": str(self.userID),
            "password": str(self.password),
            "userName": str(self.userName),
            "role": int(self.role),
            "delFlg": bool(self.delFlg),
            "updDate": self.updDate.strftime('%Y/%m/%d %H:%M:%S') if self.updDate else None,
            "insDate": self.insDate.strftime('%Y/%m/%d %H:%M:%S') if self.insDate else None
        }

    # パスワードをハッシュ化してセットする
    def set_password(self, password):
        self.password = generate_password_hash(password)

    # 入力されたパスワードとハッシュ値を照合する
    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    def get_id(self):
        return str(self.userID)