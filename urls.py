from django.contrib import admin
from django.urls import path
from reporting.views import report_issue, success_page
from tracking.views import track_status

urlpatterns = [
    path('admin/', admin.site.urls),
    path('report/', report_issue, name='report'),
    path('report/success/', success_page, name='success'),
    path('track/', track_status, name='track'),
]