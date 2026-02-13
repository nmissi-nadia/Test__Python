# laison entre client et key 
import os
from dotenv import load_dotenv
load_dotenv()
API_KEYS = {
    os.getenv("TENANTA_KEY"): "clientA",
    os.getenv("TENANTB_KEY"): "clientB",
}

def get_tenant_from_key(api_key: str) -> str | None:
    return API_KEYS.get(api_key)