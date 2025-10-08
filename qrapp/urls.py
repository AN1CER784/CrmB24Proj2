from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from qrapp import views

app_name = 'qrapp'

urlpatterns = [
    path('generate-qr/', views.generate_qr, name="generate_qr"),
    path('product/', views.product, name="product"),
    path('', views.index, name="index"),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)