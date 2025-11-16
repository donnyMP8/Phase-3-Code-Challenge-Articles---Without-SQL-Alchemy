

def ensure_str(value, message="Value must be a non-empty string"):
    if not isinstance(value, str) or len(value.strip()) == 0:
        raise Exception(message)
    return value

def ensure_type(value, expected_type, message=None):
    if not isinstance(value, expected_type):
        if message is None:
            message = f"Value must be of type {expected_type.__name__}"
        raise Exception(message)
    return value
