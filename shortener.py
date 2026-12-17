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
from urllib.parse import urlparse
def is_valid_url(url):
    parts= urlparse(url)
    return parts.scheme in ("http","https") and bool(parts.netloc)
class URLShortener:
    def __init__(self):
        self.code_to_url={}
        self.url_to_code={}
        self.clicks={}
        self.next_id=1
    def shorten(self, url):
        if not is_valid_url(url):
            raise ValueError("URL must start with http:// or https://")
        if url in self.url_to_code:
            return self.url_to_code[url]
        code = encode_base62(self.next_id)
        self.next_id+=1
        self.code_to_url[code]=url
        self.url_to_code[url]=code
        self.clicks[code]=0
        return code
    def resolve(self, code ):
        url = self.code_to_url.get(code)
        if url is not None:
            self.clicks[code]+=1
        return url
    def states(self,code):
        if code not in self.code_to_url:
            return None
        return {
            "code":code,
            "url":self.code_to_url[code],
            "clicks":self.clicks[code],
        }