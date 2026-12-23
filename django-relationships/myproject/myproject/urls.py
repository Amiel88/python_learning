from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import (SpectacularAPIView,
                                   SpectacularSwaggerView)

urlpatterns = [
    path("admin/", admin.site.urls),
    # API documentation (must come before the versioned API)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"),
         name="swagger-ui"),
    # the API itself, with the version in the address: /api/v1/...
    path("api/<str:version>/", include("myapp.api_urls")),
    # the HTML pages from Parts 1 to 3
    path("", include("myapp.urls")),
]