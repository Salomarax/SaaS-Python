from req_saas.users.models import User


def test_user_str(user: User):
    assert str(user) == user.username
