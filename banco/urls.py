from django.urls import path
from . import views

# urlpatterns = la lista de direcciones de nuestra app.
# Cada path conecta:  dirección  ->  función de views  ->  apodo (name).
urlpatterns = [
    path('registro/', views.registro, name='registro'),
]