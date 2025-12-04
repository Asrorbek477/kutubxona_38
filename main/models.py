from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

class Talaba(models.Model):
    ism = models.CharField(max_length=255)
    guruh = models.CharField(max_length=100, blank=True, null=True)
    kurs = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(5)])
    kitob_soni = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return self.ism

class Muallif(models.Model):
    class JINS_CHOICES(models.TextChoices):
        ERKAK = 'Erkak', 'Erkak'
        AYOL = 'Ayol', 'Ayol'

    ism = models.CharField(max_length=255)
    jins = models.CharField(max_length=20, choices=JINS_CHOICES.choices)
    t_sana = models.DateField(blank=True, null=True)
    kitob_soni = models.PositiveSmallIntegerField(blank=True, null=True)
    tirik = models.BooleanField(default=False)

    def __str__(self):
        return self.ism

class Kitob(models.Model):
    nom = models.CharField(max_length=255)
    janr = models.CharField(max_length=50, blank=True, null=True)
    sahifa = models.PositiveSmallIntegerField()
    muallif = models.ForeignKey(Muallif, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom

class Kutubxonachi(models.Model):
    class ISH_VAQTI(models.TextChoices):
        SMENA1 = '08:00-12:30', '08:00-12:30'
        SMENA2 = '12:30-17:00', '12:30-17:00'
        SMENA3 = '17:00-22:30', '17:00-22:30'
    ism = models.CharField(max_length=255)
    ish_vaqti = models.CharField(max_length=100, choices=ISH_VAQTI.choices, default=ISH_VAQTI.SMENA1[0])

    def __str__(self):
        return self.ism

class Record(models.Model):
    talaba = models.ForeignKey(Talaba, on_delete=models.CASCADE)
    kitob = models.ForeignKey(Kitob, on_delete=models.CASCADE)
    kutubxonachi = models.ForeignKey(Kutubxonachi, on_delete=models.CASCADE)
    olingan_sana = models.DateTimeField(auto_now_add=True)
    qaytargan_sana = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"Record: {self.talaba.ism}-{self.kitob.nom}"

