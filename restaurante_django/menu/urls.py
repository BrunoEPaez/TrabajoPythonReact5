from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from menu.views import PlatoViewSet, VentaViewSet, toggle_maintenance, checkout # IMPORTAR CHECKOUT

router = DefaultRouter()
router.register(r'platos', PlatoViewSet) 
router.register(r'sales', VentaViewSet)   

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/', include(router.urls)),
    path('api/settings/maintenance/', toggle_maintenance),
    
    # Esta ruta debe coincidir con axios.post de React
    path('api/checkout', checkout), 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)