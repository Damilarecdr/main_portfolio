from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from port.admin import my_admin_site

urlpatterns = [
    path("myadmin/", my_admin_site.urls),  # ✅ custom admin
    path("", include("port.urls")),
    path("summernote/", include("django_summernote.urls")),
    path('ckeditor/', include('ckeditor_uploader.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
