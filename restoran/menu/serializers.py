from rest_framework import serializers
from .models import Kategori, Menu, Pesanan

class KategoriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kategori
        fields = '__all__'

class MenuSerializer(serializers.ModelSerializer):
    # TAMBAHAN: Kita buat field baru khusus untuk membaca nama kategori
    kategori_nama = serializers.CharField(source='kategori.nama', read_only=True)

    class Meta:
        model = Menu
        # Pastikan 'kategori_nama' dimasukkan ke dalam fields
        fields = ['id', 'kategori', 'kategori_nama', 'nama', 'harga', 'deskripsi']

class PesananSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pesanan
        fields = '__all__'