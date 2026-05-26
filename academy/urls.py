from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('silambam/', views.service_detail, {'slug': 'silambam'}, name='silambam'),
    path('classical-dance/', views.service_detail, {'slug': 'classical-dance'}, name='classical_dance'),
    path('western-dance/', views.service_detail, {'slug': 'western-dance'}, name='western_dance'),
    path('folk-dance/', views.service_detail, {'slug': 'folk-dance'}, name='folk_dance'),
    path('lead/submit/', views.lead_submit, name='lead_submit'),
]
