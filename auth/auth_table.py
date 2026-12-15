try:
    from .auth_database import engine, Base
    from . import models
except ImportError:
    from auth_database import engine, Base
    import fastapi_tutorial.auth.models as models

Base.metadata.create_all(bind=engine)
