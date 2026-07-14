import requests

from models.pwned_data import PwnedData


class PwnedAPI:
    __URL = "https://api.pwnedpasswords.com/range/"

    @staticmethod
    def request_password(first_five):
        res = requests.get(f"{PwnedAPI.__URL}{first_five}")
        data = PwnedData(res.status_code, res.text)
        return data
