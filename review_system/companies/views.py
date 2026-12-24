from django.shortcuts import render

from .models import Company

def view_company(request, pk):
    company = Company.objects.get(pk=pk)

    context = { "company": company }
    return render(request, "companies/view_company.html", context)