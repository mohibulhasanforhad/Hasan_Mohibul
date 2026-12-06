from django.shortcuts import redirect
from django.urls import reverse


class AuthenticationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # Cleaned up list of paths that do not require authentication
        self.login_exempted_paths = [
            "/",
            "/admin",
        ]

    def __call__(self, request):
        path = request.path

        # 1. Check if the path is exempted from login
        if path in self.login_exempted_paths:
            print("Login exempted path found.")
            return self.get_response(request)  # Added 'return' here

        # 2. Check if the user is authenticated
        # Using getattr safely handles cases where request.user might not be set
        if getattr(request, 'user', None) and request.user.is_authenticated:
            print("Authenticated user found.")
            return self.get_response(request)

        # 3. If neither condition is met, redirect to the login page
        print("Session isn't valid, redirecting to the login page.")
        return redirect("/login/")


