from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app('development')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Création de l'admin par défaut si inexistant
        if not User.query.filter_by(username='admin').first():
            admin = User(
                username='admin', 
                password=generate_password_hash('admin123'),
                fullname='Administrateur',
                is_admin=True
            )
            db.session.add(admin)
            db.session.commit()
            
    app.run(debug=True)