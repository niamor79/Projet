from django.db import models

class ct(models.Model):
    date_crea = models.DateField()
    reference = models.CharField(max_length=10)
    redacteur = models.CharField(max_length=10)
    verificateur = models.CharField(max_length=10)
    approbateur = models.CharField(max_length=15)
    date_maj = models.DateField()
    date_controle = models.DateField()
    produit = models.CharField(max_length=20)
    fournisseur = models.CharField(max_length=20)
    quantite = models.CharField(max_length=20)
    conforme_1 = models.BooleanField(default=False)
    conforme_2 = models.BooleanField(default=False)
    conforme_3 = models.BooleanField(default=False, blank=True)
    conforme_4 = models.BooleanField(default=False, blank=True)
    conforme_5 = models.BooleanField(default=False, blank=True)
    non_conforme_1 = models.BooleanField(default=False, blank=True)
    non_conforme_2 = models.BooleanField(default=False, blank=True)
    non_conforme_3 = models.BooleanField(default=False, blank=True)
    non_conforme_4 = models.BooleanField(default=False, blank=True)
    non_conforme_5 = models.BooleanField(default=False, blank=True)
    observation_1 = models.CharField(max_length=150, blank=True, null=True)
    observation_2 = models.CharField(max_length=150, blank=True, null=True)
    observation_3 = models.CharField(max_length=150, blank=True, null=True)
    lot = models.CharField(max_length=150, blank=True, null=True)
    dlc = models.CharField(max_length=150, blank=True, null=True)
    temperature = models.CharField(max_length=150, blank=True, null=True)
    CHOIX = [ 
        ('1','acceptation'),
        ('2','refus'),
    ]
    decision = models.CharField(max_length=1, choices=CHOIX)
    remarques = models.CharField(max_length=100, blank=True, null=True)



    
