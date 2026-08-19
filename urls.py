from django.contrib import admin
from django.urls import path
from django.contrib.flatpages import views as flatpage_views
from django.contrib.admin.views.decorators import staff_member_required

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', flatpage_views.flatpage, {'url': '/about/'}, name='about'),
    path('double/', flatpage_views.flatpage, {'url': '/double/'}, name='double'),
    path('admin-only/', staff_member_required(flatpage_views.flatpage), {'url': '/admin-only/'}, name='admin-only'),
    path('custom/', flatpage_views.flatpage, {'url': '/custom/'}, name='custom'),
]