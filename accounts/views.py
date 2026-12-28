from django.shortcuts import render


def register(request):
    """Placeholder page. Registration will be built in a later week."""
    return render(request, "accounts/register.html")


def login_page(request):
    """Placeholder page. Login will be built in a later week."""
    return render(request, "accounts/login.html")
