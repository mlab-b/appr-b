import hmac


def check_token(token, expected):
    return hmac.compare_digest(token, expected)
