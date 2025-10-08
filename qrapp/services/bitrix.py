from typing import Any, Dict, Optional
from uuid import uuid4


def extract_product_image_url(prod: Dict[str, Any], portal_base_url: str) -> Optional[str]:
    # prod['PROPERTY_51'] -> [{ 'value': { 'downloadUrl': '/...'} }]
    val = prod.get('PROPERTY_51', [])[0]['value']
    download_url = val.get('downloadUrl')
    if not download_url:
        return None
    return portal_base_url.rstrip('/') + str(download_url)


def build_snapshot(prod: Dict[str, Any]) -> Dict[str, Any]:
    image_url = extract_product_image_url(prod=prod, portal_base_url="https://b24-rdjb43.bitrix24.ru")
    return {
        "id": prod.get("ID"),
        "name": prod.get("NAME"),
        "price": prod.get("PRICE"),
        "currency": prod.get("CURRENCY_ID"),
        "description": prod.get("DESCRIPTION"),
        "image": image_url,
        "nonce": str(uuid4())
    }
