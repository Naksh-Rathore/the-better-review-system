from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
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

    if request.user != company.user and not request.user.is_superuser:
        return HttpResponse("You cannot edit this object.")

    if request.method == "POST":
        form = CompanyForm(request.POST, instance=company)

        if form.is_valid():
            form.save()
            return redirect('companies:view_company', pk=company.pk)
    else:
        form = CompanyForm(instance=company)

    context = { "form": form, }
    return render(request, "companies/edit_company.html", context)

@login_required(login_url="accounts:login")
def delete_company(request, pk):
    company = get_object_or_404(Company, pk=pk)

    if request.user != company.user and not request.user.is_superuser:
        return HttpResponse("You cannot delete this object.")

    # The method is "POST" instead of "DELETE" due to the fact that HTML forms cannot have "DELETE" as a valid method
    if request.method == "POST":
        company.delete()
    else:
        obj = company.name

    context = { "obj": obj }
    return render(request, "delete.html", context)