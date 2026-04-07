from flask import Blueprint, abort, flash, render_template
from flask_login import login_required, current_user
from .forms import PasteForm
from ..models import Paste, db, User

paste_bp = Blueprint('paste', __name__)

@paste_bp.before_request
@login_required
def restrict_access():
    if not current_user.is_delivery or not current_user.is_admin:
        abort(403)

@paste_bp.route('/paste_form', methods=['GET', 'POST'])
@login_required
def paste_form():
    form = PasteForm()
    if form.validate_on_submit():
        paste = Paste(
            date=form.date.data,
            produit=form.produit.data,
            fruit_a_coques_quantite=form.fruit_a_coques_quantite.data,
            fruit_a_coques_lot=form.fruit_a_coques_lot.data,
            chocolat_quantite=form.chocolat_quantite.data,
            chocolat_lot=form.chocolat_lot.data,
            sucre_glace_quantite=form.sucre_glace_quantite.data,
            sucre_glace_lot=form.sucre_glace_lot.data,
            huile_pepin_quantite=form.huile_pepin_quantite.data,
            huile_pepin_lot=form.huile_pepin_lot.data,
            cacao_quantite=form.cacao_quantite.data,
            cacao_lot=form.cacao_lot.data,
            date_prod=form.date_prod.data,
            nombre=form.nombre.data,
            lot_n=form.lot_n.data,
            dlc=form.dlc.data
        )
        db.session.add(paste)
        db.session.commit()
        # Redirect or flash message
        flash('Données enregistrées avec succès!', 'success')
        return render_template('paste_forms.html', form=form)
           
    return render_template('paste_forms.html', form=form)