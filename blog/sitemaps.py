from django.contrib.sitemaps import Sitemap
from .models import Blog
from django.urls import reverse


class BlogSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Blog.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at
    
    def location(self, obj):
        return reverse(viewname='blog:blog_detail_page', kwargs={'slug': obj.slug})