from app import db
from sqlalchemy import func
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.ext.hybrid import hybrid_property


class UserM(db.Model,UserMixin):
    __tablename__ = "userM"
    userID = db.Column(db.String(10),primary_key=True)      # ユーザーID
    password = db.Column(db.String(255))                    # パスワード　ハッシュ化後は長くなるため、文字数を多めに（128〜255）
    userName = db.Column(db.String(50))                     # 名前
    role = db.Column(db.Integer)                            # 権限
    delFlg = db.Column(db.Boolean, default=False, nullable=False)   # 削除フラグ
    updDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  # 更新日付
    insDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  # 登録日付

    # リレーションの設定(子供を指定)
    #cartT = db.relationship("CartT", backref="userM", uselist=False)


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
    




class OrderH(db.Model):
    __tablename__ = "orderH"
    orderId = db.Column(db.String(10),primary_key=True)     # 発注ID 
    orderDate = db.Column(db.String(10))                    # 注文日付
    userName = db.Column(db.String(50))                     # お客様名
    orderAddress = db.Column(db.String(50))                 # お届け先住所
    phone = db.Column(db.String(20))                        # 電話番号
    shipFlg = db.Column(db.Boolean, default=False)          # 発送フラグ
    price = db.Column(db.Float, default=0)                  # 小計（税別）
    tax = db.Column(db.Float, default=0)                    # 消費税
    shipping  = db.Column(db.Float, default=0)              # 送料
    total = db.Column(db.Float, default=0)                  # 合計
    delFlg = db.Column(db.Boolean, default=False, nullable=False)   # 削除フラグ
    updDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  # 更新日付
    insDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  # 登録日付

    # リレーション：1つの注文に複数の明細(OrderD)がある
    order_details = db.relationship(
        "OrderD",
        back_populates="order",
        cascade="all, delete-orphan"
        )  
    
    
    
    # 辞書型で取得
    def getData(self):
        return{
            "orderId": str(self.orderId),
            "orderDate": str(self.orderDate),
            "userName": str(self.userName),
            "orderAddress": str(self.orderAddress),
            "shipFlg": bool(self.shipFlg),
            "price": float(self.price),
            "tax": float(self.tax),
            "shipping": float(self.shipping),
            "total": float(self.total),
            "delFlg": bool(self.delFlg),
            "updDate": self.updDate.strftime('%Y/%m/%d %H:%M:%S') if self.updDate else None,
            "insDate": self.insDate.strftime('%Y/%m/%d %H:%M:%S') if self.insDate else None,
            "details": [d.getData() for d in self.order_details]  # 子明細も含める
            
        }

    @hybrid_property
    def subtotal_with_tax(self):
        """DB上の明細を合計した税込み小計"""
        return sum(d.total_with_tax for d in self.order_details)

    @hybrid_property
    def total_including_shipping(self):
        """明細の税込み合計 + 送料"""
        return sum(d.total_with_tax for d in self.order_details) + int(round(self.shipping))
    

class OrderD(db.Model):
    __tablename__ = "orderD"
    orderId = db.Column(db.String(10), db.ForeignKey('orderH.orderId',name='fk_orderD_orderH'), primary_key=True)    # 発注ID 複合キー
    lineNo = db.Column(db.Integer,primary_key=True)         # 行番号 複合キー
    itemId = db.Column(db.Integer, db.ForeignKey('itemM.itemId'))                      # 商品ID
    amount = db.Column(db.Integer, default=0)               # 数量
    price = db.Column(db.Float, default=0)                  # 単価（税抜き）
    tax = db.Column(db.Float, default=0)                    # 消費税
    delFlg = db.Column(db.Boolean, default=False, nullable=False)   # 削除フラグ
    updDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  # 更新日付
    insDate = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  # 登録日付

    order = db.relationship("OrderH", back_populates="order_details")  # OrderD は1つの OrderH に属する
    item = db.relationship("ItemM", backref="order_details") #13:25ここを追加
    # 辞書型で取得
    def getData(self):
        return{
            "userID": str(self.userID),
            # → OrderD に userID は存在しない
            "lineNo": int(self.lineNo),
            "itemId": str(self.ItemId),
            # → 大文字 I は間違い。itemId です
            "amount": int(self.amount),
            "price": float(self.price),
            "tax": float(self.tax),
            "delFlg": bool(self.delFlg),
            "updDate": self.updDate.strftime('%Y/%m/%d %H:%M:%S') if self.updDate else None,
            "insDate": self.insDate.strftime('%Y/%m/%d %H:%M:%S') if self.insDate else None
        }
    @hybrid_property
    def total_with_tax(self):
   
        tax_rate = self.item.taxRate if self.item else 0
        return int(round(self.price * (1 + tax_rate) * self.amount))
    
