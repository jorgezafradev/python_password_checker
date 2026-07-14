import hashlib


class EncodingService:

    @staticmethod
    def unicode_encoding(password):
        return password.encode("utf-8")

    @staticmethod
    def sha1_encoding(password):
        return hashlib.sha1(password).hexdigest()
