from flask import Flask, render_template, redirect, url_for, request, send_file, flash
from flask_migrate import Migrate
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Customer, Order, Contact
from config import Config
from werkzeug.security import generate_password_hash, check_password_hash
from io import StringIO
import csv
from datetime import datetime, timedelta

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    migrate = Migrate(app, db)
    login = LoginManager(app)
    login.login_view = 'login'

    @login.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @app.route('/')
    @login_required
    def index():
        # three areas: customers overview (search), orders (global chrono), contacts (global chrono)
        q = request.args.get('q','')
        customers = Customer.query.filter(Customer.name.ilike(f'%{q}%')).limit(50).all()
        orders = Order.query.order_by(Order.created_at.desc()).limit(50).all()
        contacts = Contact.query.order_by(Contact.created_at.desc()).limit(50).all()
        return render_template('index.html', customers=customers, orders=orders, contacts=contacts, q=q)

    @app.route('/customer/<int:id>')
    @login_required
    def customer_detail(id):
        customer = Customer.query.get_or_404(id)
        # KPIs
        total = sum([float(o.amount) for o in customer.orders])
        one_year_ago = datetime.utcnow() - timedelta(days=365)
        last_year = sum([float(o.amount) for o in customer.orders if o.created_at and o.created_at >= one_year_ago])
        recent_orders = Order.query.filter_by(customer_id=customer.id).order_by(Order.created_at.desc()).limit(10).all()
        recent_contacts = Contact.query.filter_by(customer_id=customer.id).order_by(Contact.created_at.desc()).limit(10).all()
        return render_template('customer_detail.html', customer=customer, total=total, last_year=last_year, recent_orders=recent_orders, recent_contacts=recent_contacts)

    @app.route('/export_orders/<int:customer_id>')
    @login_required
    def export_orders(customer_id):
        customer = Customer.query.get_or_404(customer_id)
        si = StringIO()
        cw = csv.writer(si)
        cw.writerow(['order_id','amount','created_at','description'])
        for o in customer.orders:
            cw.writerow([o.id, str(o.amount), o.created_at.isoformat() if o.created_at else '', o.description])
        si.seek(0)
        return send_file(
            StringIO(si.getvalue()),
            mimetype='text/csv',
            as_attachment=True,
            download_name=f'orders_customer_{customer_id}.csv'
        )

    @app.route('/login', methods=['GET','POST'])
    def login():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            user = User.query.filter_by(username=username).first()
            if user and check_password_hash(user.password_hash, password):
                login_user(user)
                return redirect(url_for('index'))
            flash('Login fehlgeschlagen', 'danger')
        return render_template('login.html')

    @app.route('/logout')
    def logout():
        logout_user()
        return redirect(url_for('login'))

    # Simple chatbot endpoint (bonus)
    @app.route('/chatbot', methods=['POST'])
    @login_required
    def chatbot():
        q = request.json.get('q','').lower()
        if 'wie sehe ich einen kunden' in q or 'kunde sehen' in q:
            return {'answer': 'Klicke in der Startseite auf den Kundennamen oder suche nach dem Kunden in der Suchleiste.'}
        if 'export' in q or 'csv' in q:
            return {'answer': 'Öffne die Kundendetailseite und klicke auf "CSV exportieren".'}
        return {'answer': 'Sorry, das weiß ich nicht. Probiere "wie sehe ich einen kunden" oder "csv export".'}

    return app

if __name__=='__main__':
    app = create_app()
    app.run(debug=True)
