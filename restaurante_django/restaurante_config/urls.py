from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
# Importamos 'checkout' desde views
from menu.views import PlatoViewSet, VentaViewSet, toggle_maintenance, checkout 

# 1. Configuramos el Router para las APIs automáticas
router = DefaultRouter()
router.register(r'platos', PlatoViewSet) # Crea /api/platos/
router.register(r'sales', VentaViewSet)   # Crea /api/sales/

urlpatterns = [
    path('admin/', admin.site.urls),

    # --- AUTENTICACIÓN ---
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # --- API ---
    path('api/', include(router.urls)), # Esto incluye platos y sales
    path('api/settings/maintenance/', toggle_maintenance), 
    
    # --- RUTA DE COMPRA (CHECKOUT) ---
    # Es fundamental que no tenga la barra '/' al final para coincidir con React
    path('api/checkout', checkout), 
]

# Servir archivos multimedia (fotos de platos) en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)