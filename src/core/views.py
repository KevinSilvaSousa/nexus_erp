from django.shortcuts import render
from django.http import HttpResponse



def home(request):
    nexus_erp = "Nexus ERP"

    context = {
        "company_name": nexus_erp,
        "version": " 1.0",
        "descricao": "Sistema integrado empresarial",
        "modelo_atual": "Dashboard"
    }
    
    return render(request, "core/home.html", context)