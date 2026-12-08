
from django.http import HttpResponse

def hello(request):
    return HttpResponse("WELCOME TO AGRICONNECT!")
