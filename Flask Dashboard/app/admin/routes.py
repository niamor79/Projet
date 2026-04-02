from flask import Blueprint, render_template, redirect, url_for, request, flash, abort
from flask_login import login_required, current_user
from werkzeug.security import generate_password_hash
from ..models import db, User  # On remonte d'un dossier pour trouver models

# Définition du Blueprint
admin_bp = Blueprint('admin', __name__)

# Protection globale : Seul l'admin accède à ces routes
@admin_bp.before_request
@login_required
def restrict_to_admin():
    if not current_user.is_admin:
        abort(403)

@admin_bp.route('/admin/users', methods=['GET', 'POST'])
def admin_users():
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'create':
            new_user = request.form['username']
            new_pass = request.form['password']
            new_fullname = request.form['fullname']
            is_admin = 'is_admin' in request.form
            is_delivery = 'is_delivery' in request.form
        
            hashed_pw = generate_password_hash(new_pass, method='scrypt')
        
            if User.query.filter_by(username=new_user).first():
                flash('Cet utilisateur existe déjà !', 'warning')
            else:
                u = User(username=new_user, password=hashed_pw, fullname=new_fullname, 
                         is_admin=is_admin, is_delivery=is_delivery)
                db.session.add(u)
                db.session.commit()
                flash(f'Utilisateur {new_user} ajouté', 'success')
        
        return redirect(url_for('admin.admin_users'))

    users = User.query.all()
    return render_template('admin_users.html', users=users)

@admin_bp.route('/admin/delete/<int:id>')
def delete_user(id):
    user = User.query.get_or_404(id)
    if user.username == 'admin':
        flash('Impossible de supprimer l\'admin principal', 'danger')
    else:
        db.session.delete(user)
        db.session.commit()
        flash('Utilisateur supprimé', 'info')
    return redirect(url_for('admin.admin_users'))

@admin_bp.route('/admin/edit/<int:id>', methods=['POST'])
def edit_user(id):
    user = User.query.get_or_404(id)
    if user.username != 'admin':
        user.is_admin = 'is_admin_edit' in request.form
        user.is_delivery = 'is_delivery_edit' in request.form
        db.session.commit()
        flash(f'Utilisateur {user.username} modifié', 'success')
    return redirect(url_for('admin.admin_users'))