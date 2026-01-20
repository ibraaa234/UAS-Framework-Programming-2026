from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from rest_framework import viewsets
from .models import Kategori, Menu, Pesanan
from .serializers import KategoriSerializer, MenuSerializer, PesananSerializer

# --- API VIEWS ---
class KategoriViewSet(viewsets.ModelViewSet):
    queryset = Kategori.objects.all()
    serializer_class = KategoriSerializer

class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class PesananViewSet(viewsets.ModelViewSet):
    queryset = Pesanan.objects.all().order_by('-tanggal')
    serializer_class = PesananSerializer

# --- WEB VIEWS (PUBLIC) ---
def web_menu_list(request):
    return render(request, 'menu_list.html')

def web_login(request):
    return render(request, 'login_frontend.html')

def web_pesanan_list(request):
    pesanan = Pesanan.objects.all().order_by('-tanggal')
    return render(request, 'pesanan_list.html', {'pesanan': pesanan})

def tambah_pesanan(request, menu_id):
    menu_item = get_object_or_404(Menu, id=menu_id)
    if request.method == 'POST':
        nama_pelanggan = request.POST.get('nama')
        jumlah = request.POST.get('jumlah')
        Pesanan.objects.create(menu=menu_item, nama_pelanggan=nama_pelanggan, jumlah=jumlah)
        return redirect('web-pesanan')
    return redirect('web-menu')

def web_form_menu(request):
    return render(request, 'form_frontend.html')

# --- CRUD VIEWS (SECURE) ---
class MenuCreateView(LoginRequiredMixin, CreateView):
    model = Menu
    fields = ['kategori', 'nama', 'harga', 'deskripsi']
    template_name = 'menu_form.html'
    success_url = reverse_lazy('web-menu')

class MenuUpdateView(LoginRequiredMixin, UpdateView):
    model = Menu
    fields = ['kategori', 'nama', 'harga', 'deskripsi']
    template_name = 'menu_form.html'
    success_url = reverse_lazy('web-menu')

class MenuDeleteView(LoginRequiredMixin, DeleteView):
    model = Menu
    template_name = 'menu_confirm_delete.html'
    success_url = reverse_lazy('web-menu')