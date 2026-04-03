from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy() 

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    fullname = db.Column(db.String(150), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    is_delivery = db.Column(db.Boolean, default=False)
    
class Paste(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    produit = db.Column(db.String(100), nullable=False)
    fruit_a_coques_quantite = db.Column(db.String(20), nullable=False)
    fruit_a_coques_lot = db.Column(db.String(20), nullable=False)
    chocolat_quantite = db.Column(db.String(20), nullable=False)
    chocolat_lot = db.Column(db.String(20), nullable=False)
    sucre_glace_quantite = db.Column(db.String(20), nullable=False)
    sucre_glace_lot = db.Column(db.String(20), nullable=False)
    huile_pepin_quantite = db.Column(db.String(20), nullable=False)
    huile_pepin_lot = db.Column(db.String(20), nullable=False)
    cacao_quantite = db.Column(db.String(20), nullable=False)
    cacao_lot = db.Column(db.String(20), nullable=False)
    date_prod = db.Column(db.Date, nullable=False)
    nombre = db.Column(db.Integer, nullable=False)
    lot_n = db.Column(db.String(20), nullable=False)
    dlc = db.Column(db.Date, nullable=False)