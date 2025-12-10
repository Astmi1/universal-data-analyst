import os
import random
from datetime import datetime, timedelta
from sqlalchemy import create_engine, Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# Konfiguracja SQLite
DB_FOLDER = "data"
DB_NAME = "database.db"
if not os.path.exists(DB_FOLDER):
    os.makedirs(DB_FOLDER)

DATABASE_URL = f"sqlite:///{os.path.join(DB_FOLDER, DB_NAME)}"

engine = create_engine(DATABASE_URL, echo=False)
Base = declarative_base() 

# Definicje modeli
class Employee(Base):
    __tablename__ = 'employees'

    id = Column(Integer, primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    position = Column(String, nullable=False)
    salary = Column(Integer)
    email = Column(String)

    sales = relationship("Sale", back_populates="employee")

class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    price = Column(Float)
    stock_quantity = Column(Integer)

    sales = relationship("Sale", back_populates="product")

class Sale(Base):
    __tablename__ = 'sales'

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey('products.id'))
    employee_id = Column(Integer, ForeignKey('employees.id'))
    sale_date = Column(Date)
    quantity = Column(Integer)
    total_amount = Column(Float)

    product = relationship("Product", back_populates="sales")
    employee = relationship("Employee", back_populates="sales") 

# Seeding bazy danych
def seed_database():
    if os.path.exists(os.path.join(DB_FOLDER, DB_NAME)):
        os.remove(os.path.join(DB_FOLDER, DB_NAME))
        
    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    session = Session()

    print("START: Seeding bazy danych ...")

    employees_list = [
        ("Jan", "Kowalski", "Sales Manager", 12000, "jan.kowalski@gmail.com"),
        ("Michał", "Nowak", "Sales Representative", 7200, "michal.nowak@gmail.com"),
        ("Cezary", "Pazura", "Sales Representative", 7200, "cezary.pazura@gmail.com"),
        ("Adam", "Adamowicz", "Sales Manager", 15000, "adam.adamowicz@gmail.com")
    ]

    db_employees = []
    for e in employees_list:
        emp = Employee(
            first_name=e[0],
            last_name=e[1],
            position=e[2],
            salary=e[3],
            email=e[4]
        )
        db_employees.append(emp)

    session.add_all(db_employees)
    session.commit()

    products_list = [
        ("Laptop Gamingowy", "Laptopy", 4500.00),
        ("Mysz Bezprzewodowa Pro", "Akcesoria", 150.00),
        ("Monitor 4K Ultra", "Monitory", 1200.00),
        ("Klawiatura Mechaniczna RGB", "Akcesoria", 350.00),
        ("Słuchawki Noise Cancelling", "Audio", 800.00),
        ("Smartfon Galaxy S69", "Smartfony", 3200.00),
        ("Serwer Rack 1U", "Infrastruktura", 15000.00),
        ("Licencja Software BI", "Software", 5000.00),
    ]

    db_products = []
    for p in products_list:
        prod = Product(
            name=p[0],
            category=p[1],
            price=p[2],
            stock_quantity=random.randint(5, 100)
        )
        db_products.append(prod)

    session.add_all(db_products)
    session.commit()

    sales_entries = []
    all_emps = session.query(Employee).all()
    all_prods = session.query(Product).all()

    for i in range(200):
        emp = random.choice(all_emps)
        prod = random.choice(all_prods)
        
        qty = random.randint(1, 5)

        days_ago = random.randint(1, 90)
        date = datetime.now() - timedelta(days=days_ago)

        sale = Sale(
            product_id=prod.id,
            employee_id=emp.id,
            sale_date=date.date(),
            quantity=qty,
            total_amount=qty * prod.price
        )
        sales_entries.append(sale)

    session.add_all(sales_entries)
    session.commit()

    print(f"Udało się dodać {len(db_employees)} pracowników, {len(db_products)} produktów i {len(sales_entries)} transakcji!")
    session.close()

if __name__ == "__main__":
    seed_database()