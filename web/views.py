from django.http import HttpResponse
from django.template import loader

def home(request):
     template = loader.get_template('home.html')
     return HttpResponse(template.render())

def haar_cascades(request):
    template = loader.get_template('page_haar_cascades.html')
    return HttpResponse(template.render())

def feature_detection(request):
    template = loader.get_template('page_feature_detection.html')
    return HttpResponse(template.render())

