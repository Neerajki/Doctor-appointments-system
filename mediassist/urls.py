from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/', include('apps.accounts.urls')),
    path("api/doctors/", include("apps.doctors.urls")),
    path("api/availability/", include("apps.availability.urls")),
    path("api/appointments/", include("apps.appointments.urls")),



]

