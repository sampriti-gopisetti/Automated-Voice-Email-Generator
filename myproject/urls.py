from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('visualizations/', views.visualization_view, name='visualizations'),
    path('process_speech/', views.process_speech, name='process_speech'),
    path('listen_for_command/', views.listen_for_command, name='listen_for_command'),
    # Other URL patterns
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
