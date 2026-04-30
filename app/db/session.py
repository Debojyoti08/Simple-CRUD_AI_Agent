from .database import SessionLocal

def get_db():
    """
    Dependency style DB session generator
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
            