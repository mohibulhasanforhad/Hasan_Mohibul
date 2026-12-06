from django.urls import path
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static

from shorts.views import (
    home,
    upload_video,
    login_view
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", login_view, name="login"),
    path("home/", home, name="home"),
    path("upload/", upload_video, name="upload"),

]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )