
from urllib.parse import urlencode
from django.core.signing import Signer, BadSignature
from django.http import HttpResponseBadRequest
from django.shortcuts import render
from django.urls import reverse
from integration_utils.bitrix24.bitrix_user_auth.main_auth import main_auth
from integration_utils.bitrix24.exceptions import BitrixApiError
from qrapp.services.bitrix import build_snapshot
from qrapp.services.qr import make_qr_base64


@main_auth(on_start=True, set_cookie=True)
def index(request):
    return render(request, 'qrapp/index.html', locals())


@main_auth(on_cookies=True)
def generate_qr(request):
    token = request.bitrix_user_token
    if request.method == 'POST':
        try:
            prod_id = int(request.POST.get('id'))
        except ValueError:
            return HttpResponseBadRequest("Некорректный id")
        try:
            prod = token.call_api_method('crm.product.get', params={"id": prod_id})["result"]
        except BitrixApiError:
            return HttpResponseBadRequest("Ошибка, товар с таким id не найден")
        snapshot = build_snapshot(prod=prod)
        signer = Signer()
        crypted = signer.sign_object(snapshot)

        prod_path = reverse('qrapp:product')
        prod_url = f"{prod_path}?{urlencode({'id': crypted})}"
        absolute_prod_url = request.build_absolute_uri(prod_url)

        prod['qr'] = make_qr_base64(url=absolute_prod_url)
        prod['qr_url'] = absolute_prod_url
        return render(request, 'qrapp/qr_generation.html', {'product': prod})
    return render(request, 'qrapp/qr_generation.html', locals())


def product(request):
    crypted = request.GET.get('id')
    if not crypted:
        return HttpResponseBadRequest("В запросе отсутствует id")

    signer = Signer()
    try:
        prod = signer.unsign_object(crypted)
    except BadSignature:
        return HttpResponseBadRequest("Неверный id")
    return render(request, 'qrapp/product.html',
                  context={'product': prod})
