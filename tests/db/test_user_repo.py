import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from frameworks.db.models.user import Base, User
from testcontainers.postgres import PostgresContainer

@pytest.fixture(scope="module")
def postgres_container():
    with PostgresContainer("postgres:15.2") as postgres:
        yield postgres

@pytest.fixture(scope="module")
def db_session(postgres_container):
    engine = create_engine(postgres_container.get_connection_url())
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()

@pytest.mark.db
def test_create_user(db_session):
    new_user = User(username="testuser", email="test@example.com")
    db_session.add(new_user)
    db_session.commit()
    
    user_from_db = db_session.query(User).filter_by(username="testuser").first()
    assert user_from_db is not None
    assert user_from_db.email == "test@example.com"
