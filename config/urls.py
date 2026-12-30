"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from django.contrib.sitemaps.views import sitemap
from home.sitemaps import StaticViewSitemap
from product.sitemaps import ProductSitemap
from blog.sitemaps import BlogSitemap


urlpatterns = [
    path("admin/", admin.site.urls),
    # packages
    path('captcha/', include('captcha.urls')),
    path('summernote/', include('django_summernote.urls')),
    # apps
    path('', include('home.urls')),
    path('account/', include('account.urls')),
    path('products/', include('product.urls')),
    path('newsletter/', include('newsletter.urls')),
    path('contact/', include('contact.urls')),
    path('blogs/', include('blog.urls')),
    path('order/', include('order.urls')),
    path('about-us/', include('about.urls')),
    
]

if settings.DEBUG:
    from debug_toolbar.toolbar import debug_toolbar_urls
    urlpatterns += debug_toolbar_urls()

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


from rest_framework.authtoken import views
urlpatterns += [
    path('get-token/', views.obtain_auth_token, name='get_token'),
]

urlpatterns += [
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui',),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'),name='redoc',),
]


sitemaps = {
    "static": StaticViewSitemap,
    'product': ProductSitemap,
    'blog': BlogSitemap,
    } 

urlpatterns += [
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap_for_about"),
]

urlpatterns += [re_path(r'^robots\.txt', include('robots.urls'))]


if not settings.DEBUG:
    handler404 = 'home.views.custom_404_view'
    handler500 = 'home.views.custom_500_view'
    handler403 = 'home.views.custom_403_view'
    handler400 = 'home.views.custom_400_view'