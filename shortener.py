ALPHABET="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
BASE= len(ALPHABET)
def encode_base62(num):
    if num == 0:
        return ALPHABET[0]
    chars=[]
    while num> 0:
        num,remainder= divmod(num, BASE)
        chars.append(ALPHABET[remainder])
    return "".join(reversed(chars))