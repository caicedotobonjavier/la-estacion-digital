from django.urls import path, re_path, include
#
from . import views

app_name = 'patrocinio_app'

urlpatterns = [
    path(
        'patrocinado/<slug:slug>/',
        views.ClickPatrocinadoView.as_view(),
        name='click_patrocinado'
    ),
]
