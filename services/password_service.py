from services.encoding_service import EncodingService
from services.pwned_service import PwnedService


class PasswordService:

    def __init__(self, password):
        self.__password = password
        self.__processed_password = None

    @property
    def password(self):
        return self.__password

    @property
    def processed_password(self):
        return self.__processed_password

    def __process_password(self):
        unicode_pass = EncodingService.unicode_encoding(self.password)
        hash1_pass = EncodingService.sha1_encoding(unicode_pass).upper()
        self.__processed_password = hash1_pass
        return

    def check_password(self):
        PasswordService.__process_password(self)
        pwned_service = PwnedService(self.__processed_password)
        pwned_times = pwned_service.check_password_exists()
        if pwned_times:
            print(f'{self.password} needs to be changed, it was found {pwned_times} times')
        else:
            print(f'{self.password} is secure! you can use it')
        return

