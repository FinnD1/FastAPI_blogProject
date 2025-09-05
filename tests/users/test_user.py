from core.user.models import User

def create_user():
    user = User(
        username="user",
        email='user@email.com',
        hashed_password='password',
    )
    assert user.username == 'user'
    assert user.email == 'user@email.com'
    assert user.hashed_password == 'password'