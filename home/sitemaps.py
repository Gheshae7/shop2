from django.contrib import sitemaps
from django.urls import reverse


class StaticViewSitemap(sitemaps.Sitemap):
    priority = 0.5
    changefreq = "daily"

    def items(self):
        return ["home:home_page", "about_page", "contact:contact_us_page"]

    def location(self, item):
        return reverse(item)