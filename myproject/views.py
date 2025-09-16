from django.http import HttpResponse

def handler404(request, exception):
    return HttpResponse("<h1>Dear user, the page your are looking for does not exist.</h1>", status = 404)