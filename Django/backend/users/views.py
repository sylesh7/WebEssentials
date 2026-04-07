from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import User

@csrf_exempt
def signup(request):
    if request.method == 'OPTIONS':
        return JsonResponse({}, status=200)

    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            username = data.get('username')
            password = data.get('password')

            User.objects.create(username=username, password=password)

            return JsonResponse({"message": "User registered successfully"})
        
        except Exception as e:
            print("ERROR:", e)   # 👈 debug
            return JsonResponse({"error": "Server error"}, status=500)

    return JsonResponse({"error": "Invalid request"}, status=400)

@csrf_exempt
def login(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        username = data.get('username')
        password = data.get('password')

        user = User.objects.filter(username=username, password=password).first()

        if user:
            return JsonResponse({"message": "Login successful"})
        else:
            return JsonResponse({"message": "Invalid credentials"}, status=401)

    return JsonResponse({"error": "Invalid request"}, status=400)