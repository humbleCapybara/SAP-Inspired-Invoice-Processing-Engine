from database import SessionLocal
import models

def clear_data():
    db = SessionLocal()
    try:
        # Delete in order of dependencies
        db.query(models.Payment).delete()
        db.query(models.Invoice).delete()
        db.query(models.Customer).delete()
        db.commit()
        print("Successfully cleared all data (Customers, Invoices, Payments).")
    except Exception as e:
        print(f"Error clearing data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    clear_data()
