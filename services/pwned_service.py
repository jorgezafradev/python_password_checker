from middleware.pwned_api import PwnedAPI


class PwnedService:

    def __init__(self, password):
        self.response = None
        self.__processed_password = password

    def __check_existence(self, tail):
        text = self.response.data
        lines = text.splitlines()
        pwned_list = [line.split(":") for line in lines]
        for pwned_tail, count in pwned_list:
            if pwned_tail == tail:
                return count
        return 0

    def check_password_exists(self):
        first_five = self.__processed_password[:5]
        tail = self.__processed_password[5:]
        self.response = PwnedAPI.request_password(first_five)
        count = PwnedService.__check_existence(self, tail)
        return count
