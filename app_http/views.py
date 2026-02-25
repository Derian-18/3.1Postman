from django.shortcuts import render
from.models import Pizza
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
def index(request):
    return render(request,'app_http/index.html')

# Peticion get
@csrf_exempt
def get_pizzas(request):
    if request.method != "GET":
        return JsonResponse({"error": "Método no permitido"}, status=405)

    pizzas = Pizza.objects.all()
    data = list(pizzas.values())
    return JsonResponse(data, safe=False)


@csrf_exempt
def get_pizza(request, id):
    if request.method != "GET":
        return JsonResponse({"error": "Método no permitido"}, status=405)

    try:
        pizza = Pizza.objects.get(id=id)
        data = {
            "id": pizza.id,
            "nombre": pizza.nombre,
            "descripcion": pizza.descripcion,
            "precio_base": float(pizza.precio_base),
        }
        return JsonResponse(data)
    except Pizza.DoesNotExist:
        return JsonResponse({"error": "Pizza no encontrada"}, status=404)


# Peticion post
@csrf_exempt
def create_pizza(request):
    if request.method != "POST":
        return JsonResponse({"error": "Método no permitido"}, status=405)

    data = json.loads(request.body)

    pizza = Pizza.objects.create(
        nombre=data.get("nombre"),
        descripcion=data.get("descripcion", ""),
        precio_base=data.get("precio_base"),
    )

    return JsonResponse({
        "id": pizza.id,
        "nombre": pizza.nombre,
        "descripcion": pizza.descripcion,
        "precio_base": float(pizza.precio_base)
    }, status=201)


#peticion put
@csrf_exempt
def update_pizza(request, id):
    if request.method != "PUT":
        return JsonResponse({"error": "Método no permitido"}, status=405)

    try:
        pizza = Pizza.objects.get(id=id)
    except Pizza.DoesNotExist:
        return JsonResponse({"error": "Pizza no encontrada"}, status=404)

    data = json.loads(request.body)

    pizza.nombre = data.get("nombre", pizza.nombre)
    pizza.descripcion = data.get("descripcion", pizza.descripcion)
    pizza.precio_base = data.get("precio_base", pizza.precio_base)
    pizza.save()

    return JsonResponse({
        "id": pizza.id,
        "nombre": pizza.nombre,
        "descripcion": pizza.descripcion,
        "precio_base": float(pizza.precio_base)
    })

# Peticion delete
@csrf_exempt
def delete_pizza(request, id):
    if request.method != "DELETE":
        return JsonResponse({"error": "Método no permitido"}, status=405)

    try:
        pizza = Pizza.objects.get(id=id)
        pizza.delete()
        return JsonResponse({
            "id": pizza.id,
            "nombre": pizza.nombre,
            "descripcion": pizza.descripcion,
            "precio_base": float(pizza.precio_base),
            "mensaje": "Pizza eliminada"})
    except Pizza.DoesNotExist:
        return JsonResponse({"error": "Pizza no encontrada"}, status=404)