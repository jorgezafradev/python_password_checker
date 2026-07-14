from services.password_service import PasswordService
import sys


passwords_to_check = sys.argv[1:]
for password in passwords_to_check:
    password_checker = PasswordService(password)
    password_checker.check_password()

