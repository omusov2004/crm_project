from django.urls import path
from . import views

urlpatterns = [
    path("", views.contact_list, name="home"),
    path("contacts/", views.contact_list, name="contact_list"),
    path("contacts/new/", views.contact_create, name="contact_create"),
    path("contacts/<int:pk>/", views.contact_detail, name="contact_detail"),
    path("deals/", views.deal_list, name="deal_list"),
    path("deals/new/", views.deal_create, name="deal_create"),
    path("deals/<int:pk>/", views.deal_detail, name="deal_detail"),
    path("deals/<int:pk>/won/", views.deal_mark_won, name="deal_mark_won"),
    path("deals/<int:pk>/lost/", views.deal_mark_lost, name="deal_mark_lost"),
]
