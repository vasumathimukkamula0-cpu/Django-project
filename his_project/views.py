from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "message": "Welcome to the Health Insurance System (HIS) API",
        "endpoints": {
            "token": "/api/v1/accounts/token/",
            "token_refresh": "/api/v1/accounts/token/refresh/",
            "admin": "/admin/",
            "accounts": "/api/v1/accounts/users/",
            "ar": "/api/v1/ar/applications/",
            "dc": "/api/v1/dc/",
            "ed": "/api/v1/ed/results/",
            "co": "/api/v1/co/",
            "bi": "/api/v1/bi/"
        }
    })
