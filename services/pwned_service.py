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
                return pwned_tail, count
        return tail, 0

    def check_password_exists(self):
        first_five = self.__processed_password[:5]
        tail = self.__processed_password[5:]
        self.response = PwnedAPI.request_password(first_five)
        tail, count = PwnedService.__check_existence(self, tail)
        if count:
            print("Your password has been pawned, please change it right away")
        else:
            print("Your password is save :)")
        return
