from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

# задание №1. обработчики ошибок
handler404 = 'pages.views.page_not_found'
handler500 = 'pages.views.server_error'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pages/', include('pages.urls')),
    path('', include('blog.urls')),

    # задание №2. работа с пользователями
    path('auth/', include('django.contrib.auth.urls')),
    path('auth/', include('users.urls')),
]

# задание №4. изображения при локальной разработке
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
    )
