from core.post.models import Posts
from core.user.models import User


def test_create_post():
    post = Posts(title="My first post", content="My first post content")
    assert post.title == 'My first post'
    assert post.content == 'My first post content'

def test_user_posts_relationship():
    user=User(
        username="user",
        email='user@email.com',
        hashed_password='password',
    )
    post = Posts(title="My first post", content="My first post content")
    assert post.author_id == user.id