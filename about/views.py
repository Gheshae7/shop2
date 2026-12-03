from django.shortcuts import render
from django.views.generic import TemplateView
from .models import CompanyTimeline, TeamMember, Skill
from django.db.models import Prefetch
from product.models import Brand
# Create your views here.



class AboutView(TemplateView):
    template_name = "about/about.html"
    

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["compony_timelines"] = CompanyTimeline.objects.filter(is_active=True,).order_by('created_at')
        context["team_members"] = TeamMember.objects.filter(is_active=True).select_related('role').prefetch_related(Prefetch('skill', queryset=Skill.objects.filter(is_active=True)))
        context['brands'] = Brand.objects.filter(is_active=True,).order_by('?')
        return context
    

        
     