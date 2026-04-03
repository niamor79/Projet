from flask_wtf import FlaskForm
from wtforms import DateField, StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired

class PasteForm(FlaskForm):
    date = DateField('Date', format='%Y-%m-%d', validators=[DataRequired()])
    produit = StringField('Produit', validators=[DataRequired()])
    fruit_a_coques_quantite = StringField('Quantité Fruit à coques', validators=[DataRequired()])
    fruit_a_coques_lot = StringField('Lot Fruit à coques', validators=[DataRequired()])
    chocolat_quantite = StringField('Quantité Chocolat', validators=[DataRequired()])
    chocolat_lot = StringField('Lot Chocolat', validators=[DataRequired()])
    sucre_glace_quantite = StringField('Quantité Sucre glace', validators=[DataRequired()])
    sucre_glace_lot = StringField('Lot Sucre glace', validators=[DataRequired()])
    huile_pepin_quantite = StringField('Quantité Huile pépin', validators=[DataRequired()])
    huile_pepin_lot = StringField('Lot Huile pépin', validators=[DataRequired()])
    cacao_quantite = StringField('Quantité Cacao', validators=[DataRequired()])
    cacao_lot = StringField('Lot Cacao', validators=[DataRequired()])
    date_prod = DateField('Date de production', format='%Y-%m-%d', validators=[DataRequired()])
    nombre = IntegerField('Quantité produite', validators=[DataRequired()])
    lot_n = StringField('Numéro de lot', validators=[DataRequired()])
    dlc = DateField('DLC', format='%Y-%m-%d', validators=[DataRequired()])
    submit = SubmitField('Enregistrer')