from django.shortcuts import render


def submit(request):
    """Placeholder page. Order submission will be built in a later week."""
    return render(request, "orders/submit.html")
