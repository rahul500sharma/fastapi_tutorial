try:
    from .database import engine, Base
    from . import model
except ImportError:
    from database import engine, Base
    import model

Base.metadata.create_all(bind=engine)
