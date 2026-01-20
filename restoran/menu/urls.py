from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'kategori', views.KategoriViewSet)
router.register(r'menu', views.MenuViewSet)
router.register(r'pesanan', views.PesananViewSet)

urlpatterns = [
    # API
    path('api/', include(router.urls)),
    # Web Public
    path('', views.web_menu_list, name='web-menu'),
    path('pesanan/', views.web_pesanan_list, name='web-pesanan'),
    path('tambah-pesanan/<int:menu_id>/', views.tambah_pesanan, name='tambah-pesanan'),
    # Login
    path('login-frontend/', views.web_login, name='login-frontend'),
    # Form
    path('form-frontend/', views.web_form_menu, name='form-frontend'),
    # CRUD Secure
    path('menu/baru/', views.MenuCreateView.as_view(), name='menu-create'),
    path('menu/<int:pk>/edit/', views.MenuUpdateView.as_view(), name='menu-update'),
    path('menu/<int:pk>/hapus/', views.MenuDeleteView.as_view(), name='menu-delete'),
]