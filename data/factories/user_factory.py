from faker import Faker
from frameworks.db.models.user import User

fake = Faker()

class UserFactory:
    @staticmethod
    def create_user():
        return {
            "username": fake.user_name(),
            "password": fake.password(),
            "email": fake.email()
        }

    @staticmethod
    def create_db_user():
        return User(
            username=fake.user_name(),
            email=fake.email()
        )
