from django.shortcuts import render
from django.views.generic import TemplateView
# Create your views here.



class AboutView(TemplateView):
    template_name = "about/about.html"
    
    def get_context_data(self, **kwargs):
        pass
    
    def get_queryset(self):
        pass