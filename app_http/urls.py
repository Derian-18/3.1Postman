from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path("pizzas/", views.get_pizzas),
    path("pizzas/<int:id>/", views.get_pizza),
    path("pizzas/crear/", views.create_pizza),
    path("pizzas/actualizar/<int:id>/", views.update_pizza),
    path("pizzas/eliminar/<int:id>/", views.delete_pizza),
]