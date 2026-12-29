from django.contrib import admin
from .models import Klientas, Automobilis, Uzsakymas, Paslauga, PaslaugosEilute


class PaslaugosEiluteInline(admin.TabularInline):
    model = PaslaugosEilute
    extra = 0
    readonly_fields = ['line_sum']


class UzsakymasAdmin(admin.ModelAdmin):
    list_display = ['automobilis', 'data', 'total']
    readonly_fields = ['total']
    inlines = [PaslaugosEiluteInline]


class AutomobilisAdmin(admin.ModelAdmin):
    list_display = ['marke', 'modelis', 'klientas', 'valstybinis_numeris', 'VIN_kodas']
    list_filter = ['klientas', 'marke', 'modelis']
    search_fields = ['valstybinis_numeris', 'VIN_kodas']


class PaslaugaAdmin(admin.ModelAdmin):
    list_display = ['pavadinimas', 'kaina']


class PaslaugosEiluteAdmin(admin.ModelAdmin):
    list_display = ['uzsakymas', 'paslauga', 'kiekis', 'line_sum']
    readonly_fields = ['line_sum']


admin.site.register(Klientas)
admin.site.register(Automobilis, AutomobilisAdmin)
admin.site.register(Uzsakymas, UzsakymasAdmin)
admin.site.register(Paslauga, PaslaugaAdmin)
admin.site.register(PaslaugosEilute, PaslaugosEiluteAdmin)
