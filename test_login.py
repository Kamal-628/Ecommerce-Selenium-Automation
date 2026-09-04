import pytest
from login_page import LoginPage

# Data Driven Testing - Valid & Invalid users
@pytest.mark.parametrize("username, password, expected_url", [
    ("standard_user", "secret_sauce", "inventory.html"), # Valid
    ("locked_out_user", "secret_sauce", "saucedemo.com") # Invalid
])
def test_login(setup, username, password, expected_url):
    login_page = LoginPage(setup)
    login_page.login(username, password)
    
    # Validation
    assert expected_url in setup.current_url