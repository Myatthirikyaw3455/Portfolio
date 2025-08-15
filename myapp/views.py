from django.shortcuts import render
from .models import *
# Create your views here.

def HomePage(request):
    banner = BannerModel.objects.all()
    about  = AboutModel.objects.all()
    aboutdesign = AboutDesignModel.objects.all()
    aboutservice = AboutServiceModel.objects.all()

    context = {
      'banner' : banner,
      'about'  : about,
      'aboutdesign'  : aboutdesign,
      'aboutservice' : aboutservice,
    }
    return render (request, 'index.html',context)