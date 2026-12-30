from django.shortcuts import render

from companies.models import Company

def home(request):
    companies = Company.objects.order_by("-rating", "-pk")[:20]

    context = {"companies": companies}
    return render(request, "core/home.html", context)