from django.db import models

class Kategori(models.Model):
    nama = models.CharField(max_length=100)
    def __str__(self): return self.nama

class Menu(models.Model):
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE, related_name='menu_items')
    nama = models.CharField(max_length=200)
    harga = models.IntegerField()
    deskripsi = models.TextField(blank=True)
    def __str__(self): return self.nama

class Pesanan(models.Model):
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE)
    nama_pelanggan = models.CharField(max_length=100)
    jumlah = models.IntegerField(default=1)
    tanggal = models.DateTimeField(auto_now_add=True)
    
    @property
    def total_harga(self):
        return self.menu.harga * self.jumlah