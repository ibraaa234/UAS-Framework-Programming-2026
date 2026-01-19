from django.contrib import admin
from .models import Kategori, Menu, Pesanan

# 1. Admin untuk Kategori
@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama')
    search_fields = ('nama',)

# 2. Admin untuk Menu
@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('nama', 'harga', 'kategori', 'deskripsi')
    list_filter = ('kategori',) # Menambah filter di sidebar kanan
    search_fields = ('nama', 'deskripsi')

# 3. Admin untuk Pesanan
@admin.register(Pesanan)
class PesananAdmin(admin.ModelAdmin):
    list_display = ('nama_pelanggan', 'menu', 'jumlah', 'total_harga_display', 'tanggal')
    list_filter = ('tanggal',)
    search_fields = ('nama_pelanggan',)
    readonly_fields = ('tanggal',) # Agar tanggal tidak bisa diedit manual

    # Fungsi kecil untuk menampilkan total harga di tabel admin
    def total_harga_display(self, obj):
        return f"Rp {obj.total_harga}"
    total_harga_display.short_description = 'Total Bayar'