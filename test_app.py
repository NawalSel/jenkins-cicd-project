from app import welcome

def test_welcome():
    assert welcome() == "Welcome to Jenkins CI/CD!"