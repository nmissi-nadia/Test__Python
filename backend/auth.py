# laison entre client et key 

API_KEYS= {
    "tenantA_key":"clientA",
    "tenantB_key":"clientB",
}

def get_tenant_from_key(api_key: str) -> str | None:
    return API_KEYS.get(api_key)