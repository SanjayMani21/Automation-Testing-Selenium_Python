from pages.login_pages import LoginPage

valid_username ='standard_user'
valid_password ='secret_sauce'

invalid_username ='wrong_user'
invalid_password ='wrong_pass'

locked_out_user = 'locked_out_user'


def test_valid_input(Setup):
    page = LoginPage(Setup)
    page.login(valid_username,valid_password)
    assert 'inventory' in Setup.current_url
       
def test_invalid_username(Setup):
    page = LoginPage(Setup)
    page.login(invalid_username,valid_password)
    assert 'do not match' in page.get_error()
    print("Invalid username or password")

def test_invalid_password(Setup):
    page = LoginPage(Setup)
    page.login(valid_username,invalid_password)
    assert 'do not match' in page.get_error()
    print("Invalid username or password")

def test_empty_field_username(Setup):
    page = LoginPage(Setup)
    page.login("",valid_password)
    assert "Username is required" in page.get_error()
    print('Username is required')

def test_empty_field_password(Setup):
    page = LoginPage(Setup)
    page.login(valid_username,"")
    assert "Password is required" in page.get_error()
    print('Password is required')

def test_locked_out_user(Setup):
    page = LoginPage(Setup)
    page.login(locked_out_user,valid_password)
    assert 'locked out' in page.get_error()
    print('Locked out!')

def logout(Setup):
    page= LoginPage(Setup)
    page.logout()
    assert page.logout() == 'True'