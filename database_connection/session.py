from database_connection.database_engine import engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

Session_Local = sessionmaker(bind=engine, autocommit=False, autoflush=False)

#Create one session for one request and inject the dependency to the endpoint using depends(db)
def get_db():
    route_db_session = Session_Local()
    try:
        yield route_db_session
    finally:
        route_db_session.close() # this makes sure after your request of the endpoint is completed the session is closed to not leave dangling sessions that can be exploited


# Base = DeclarativeBase()