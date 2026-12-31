from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Company
from .forms import CompanyForm

def view_company(request, pk):
    company = get_object_or_404(Company, pk=pk)

    context = { "company": company }
    return render(request, "companies/view_company.html", context)

@login_required(login_url="accounts:login")
def create_company(request):
    if request.method == "POST":
        form = CompanyForm(request.POST, request.FILES)

        if form.is_valid():
            company = form.save(commit=False)
            company.user = request.user
            company.save()

            return redirect("companies:view_company", company.pk)
        else:
            messages.error(request, "Company could not be registered.")

    else:
        form = CompanyForm()

    context = { "form": form }
    return render(request, "companies/create_company.html", context)

@login_required(login_url="accounts:login")
def edit_company(request, pk):
    company = get_object_or_404(Company, pk=pk)

    if request.method == "POST":
        form = CompanyForm(request.POST, instance=company)

        if form.is_valid():
            form.save()
            return redirect('companies:view_company', pk=company.pk)
    else:
        form = CompanyForm(instance=company)

    context = { "form": form, }
    return render(request, "companies/edit_company.html", context)