import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.poolmanager import PoolManager
import ssl

class SSLAdapter(HTTPAdapter):
    def init_poolmanager(self, *args, **kwargs):
        context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
        context.load_cert_chain(cert_reqs='CERT_REQUIRED', ca_certs=None)
        kwargs['ssl_context'] = context
        return super(SSLAdapter, self).init_poolmanager(*args, **kwargs)

def get_status():
    url = 'https://10.0.0.5/api/status'
    session = requests.Session()
    session.mount('https://', SSLAdapter())
    response = session.get(url)
    response.raise_for_status()
    return response.json()
