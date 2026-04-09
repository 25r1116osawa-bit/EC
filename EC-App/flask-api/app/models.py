from app import db
from sqlalchemy import func
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy import Numeric

class ItemM(db.Model):
    __tablename__ = "itemM"
    item_id = db.Column(db.Integer, primary_key=True)    
    item_name = db.Column(db.String(150),nullable=False)                
    item_detail = db.Column(db.String(500))              
    price = db.Column(Numeric(10, 2), default=0)           
    tax_rate = db.Column(Numeric(5, 2), default=0)            
    stock = db.Column(db.Integer, default=0)            
    recmd_flg = db.Column(db.Boolean,default=False)                    
    image_name = db.Column(db.String(200))               
    del_flg = db.Column(db.Boolean, default=False, nullable=False)       
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(),onupdate=func.now())  

    def price_with_tax(self):
        return self.price * (1 + self.tax_rate)
    
    @classmethod
    def get_active(cls):
        return cls.query.filter_by(del_flg=False)
    


class UserM(db.Model,UserMixin):
    __tablename__ = "userM"
    id = db.Column(db.Integer,primary_key=True )
    user_id = db.Column(db.String(10),unique=True)     
    user_name = db.Column(db.String(50))                    
    password = db.Column(db.String(255))  
    email = db.Column(db.String(100),unique=True,nullable=False)                  
    del_flg = db.Column(db.Boolean, default=False, nullable=False)  
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now()) 
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now()) 
    last_login_at = db.Column(db.DateTime(timezone=True), nullable=True) 

    # パスワードをハッシュ化してセットする
    def set_password(self, password):
        self.password = generate_password_hash(password)

    # 入力されたパスワードとハッシュ値を照合する
    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    def get_id(self):
        return str(self.user_id)

class OrderH(db.Model):
    __tablename__ = "orderH"
    order_id = db.Column(db.String(10),primary_key=True)      
    order_date = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())      
    user_id = db.Column(db.String(10))               
    user_name = db.Column(db.String(50),nullable=False)                     
    order_address = db.Column(db.String(50),nullable=False)                 
    phone = db.Column(db.String(20),nullable=False)                        
    ship_flg = db.Column(db.Boolean, default=False)          
    price = db.Column(Numeric(10, 2), default=0)                  
    tax = db.Column(Numeric(5, 2), default=0)                    
    shipping  = db.Column(Numeric(10, 2), default=0)              
    total = db.Column(Numeric(10, 2), default=0)                   
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(),onupdate=func.now())  

    # リレーション：1つの注文に複数の明細(OrderD)がある
    order_details = db.relationship(
        "OrderD",
        back_populates="order",
        cascade="all, delete-orphan"
        )  

    @hybrid_property
    def subtotal_with_tax(self):
        """DB上の明細を合計した税込み小計"""
        return sum(d.total_with_tax for d in self.order_details)

    @hybrid_property
    def total_including_shipping(self):
        """明細の税込み合計 + 送料"""
        return sum(d.total_with_tax for d in self.order_details) + self.shipping

class OrderD(db.Model):
    __tablename__ = "orderD"
    order_id = db.Column(db.String(10), db.ForeignKey('orderH.order_id',name='fk_orderD_orderH'), primary_key=True)    # 発注ID 複合キー
    line_no = db.Column(db.Integer,primary_key=True)         
    item_id = db.Column(db.Integer, db.ForeignKey('itemM.item_id'))                     
    amount = db.Column(db.Integer,nullable=False)               
    price = db.Column(Numeric(10, 2), default=0)                  
    tax = db.Column(Numeric(5, 2), default=0)                    
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())  
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(),onupdate=func.now())  

    order = db.relationship("OrderH", back_populates="order_details")  
    item = db.relationship("ItemM", backref="order_details") 
   
    @hybrid_property
    def total_with_tax(self):
   
        tax_rate = self.item.tax_rate if self.item else 0
        return self.price * (1 + tax_rate) * self.amount
    
