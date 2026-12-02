from django.shortcuts import render
from django.views.generic import TemplateView
from .models import CompanyTimeline
# Create your views here.



class AboutView(TemplateView):
    template_name = "about/about.html"
    

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["compony_timelines"] = CompanyTimeline.objects.filter(is_active=True,).order_by('created_at')
        return context
    

        
     