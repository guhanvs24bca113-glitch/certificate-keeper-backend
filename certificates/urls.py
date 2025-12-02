from django.urls import path
from .views import CertificateListCreateView
from .views import list_certificates
from .views import delete_certificate

urlpatterns = [
    path('certificates/', CertificateListCreateView.as_view()),
    path('certificates/', list_certificates, name='list-certificates'),
    path('certificates/delete/<int:file_id>/', delete_certificate),


]
