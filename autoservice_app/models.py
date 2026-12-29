
from django.db import models


class Klientas(models.Model):
    vardas = models.CharField(max_length=100)
    pavarde = models.CharField(max_length=100)
    telefono_numeris = models.CharField(max_length=20)

    class Meta:
        verbose_name = "Klientas"
        verbose_name_plural = "Klientai"

    def __str__(self):
        return f"{self.vardas} {self.pavarde}"


class Automobilis(models.Model):
    marke = models.CharField(max_length=100)
    modelis = models.CharField(max_length=100)
    metai = models.IntegerField()
    valstybinis_numeris = models.CharField(max_length=10)
    VIN_kodas = models.CharField(max_length=17)
    klientas = models.ForeignKey(to=Klientas, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Automobilis"
        verbose_name_plural = "Automobiliai"

    def __str__(self):
        return f"{self.marke} {self.modelis} {self.valstybinis_numeris}"


class Uzsakymas(models.Model):
    data = models.DateField()
    statusas = models.CharField(max_length=50)
    automobilis = models.ForeignKey(to=Automobilis, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Užsakymas"
        verbose_name_plural = "Užsakymai"

    def total(self):
        return round(sum(eilute.line_sum() for eilute in self.paslaugoseilute_set.all()), 2)

    total.short_description = "Bendra suma"

    def __str__(self):
        return f"{self.automobilis} - {self.data}"


class Paslauga(models.Model):
    pavadinimas = models.CharField(max_length=100)
    kaina = models.FloatField()

    class Meta:
        verbose_name = "Paslauga"
        verbose_name_plural = "Paslaugos"

    def __str__(self):
        return self.pavadinimas


class PaslaugosEilute(models.Model):
    kiekis = models.IntegerField()
    uzsakymas = models.ForeignKey(to=Uzsakymas, on_delete=models.CASCADE)
    paslauga = models.ForeignKey(to=Paslauga, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Paslaugos eilutė"
        verbose_name_plural = "Paslaugų eilutės"

    def line_sum(self):
        return round(self.kiekis * self.paslauga.kaina, 2)

    line_sum.short_description = "Eilutės suma"

    def __str__(self):
        return f"{self.paslauga} - {self.kiekis}"
