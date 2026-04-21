from database import SessionLocal, engine, Base
import models
import datetime

# Ensure tables exist
Base.metadata.create_all(bind=engine)

db = SessionLocal()

def seed_data():
    if db.query(models.Customer).count() == 0:
        customers = [
            models.Customer(name="Acme Corp", credit_limit=50000.0, balance=0.0),
            models.Customer(name="Globex Corporation", credit_limit=25000.0, balance=0.0),
            models.Customer(name="Stark Industries", credit_limit=100000.0, balance=0.0),
            models.Customer(name="Wayne Enterprises", credit_limit=150000.0, balance=0.0)
        ]
        db.add_all(customers)
        db.commit()
        print("Sample customers added.")
    else:
        print("Database already seeded.")

if __name__ == "__main__":
    seed_data()
