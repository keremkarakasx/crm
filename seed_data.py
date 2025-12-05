from app import create_app
from models import db, User, Customer, Order, Contact
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import random

app = create_app()
app.app_context().push()

def seed():
    db.drop_all()
    db.create_all()
    # Users
    admin = User(username='admin', password_hash=generate_password_hash('adminpass'), role='admin')
    teacher = User(username='teacher', password_hash=generate_password_hash('teacherpass'), role='teacher')
    employee = User(username='employee', password_hash=generate_password_hash('employee'), role='employee')
    db.session.add_all([admin, teacher, employee])
    db.session.commit()

    # Customers
    customers = []
    for i in range(1,13):
        c = Customer(
            name=f'Kunde {i}',
            email=f'kunde{i}@example.com',
            phone=f'+43-660-000{i:03d}',
            address=f'Straße {i}, 1010 Wien'
        )
        customers.append(c)
    db.session.add_all(customers)
    db.session.commit()

    # Orders (>=50)
    orders = []
    for i in range(1,61):
        cust = random.choice(customers)
        amount = round(random.uniform(50,5000),2)
        created = datetime.utcnow() - timedelta(days=random.randint(0,900))
        o = Order(customer_id=cust.id, amount=amount, created_at=created, description=f'Bestellung #{i}')
        orders.append(o)
    db.session.add_all(orders)
    db.session.commit()

    # Contacts (>=50)
    contacts = []
    kinds = ['email','phone','meeting']
    for i in range(1,61):
        cust = random.choice(customers)
        created = datetime.utcnow() - timedelta(days=random.randint(0,900))
        ct = Contact(customer_id=cust.id, kind=random.choice(kinds), note=f'Kontakt Ereignis {i}', created_at=created)
        contacts.append(ct)
    db.session.add_all(contacts)
    db.session.commit()
    print('Seeding complete. Admin login: admin/adminpass, teacher/teacherpass, employee/employee')

if __name__=='__main__':
    seed()
