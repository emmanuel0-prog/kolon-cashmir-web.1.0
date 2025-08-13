from django.conf import settings
from django.db import models
from django.utils import timezone

class Threat(models.Model):
    name=models.CharField(max_length=200, unique=True)
    description=models.TextField(blank=True, default='')
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class Dossier(models.Model):
    STATUS=[('OPEN','OUVERT'),('CLOSED','CLOTURE')]
    title=models.CharField(max_length=255)
    threat=models.ForeignKey(Threat, on_delete=models.PROTECT, related_name='dossiers')
    status=models.CharField(max_length=10, choices=STATUS, default='OPEN')
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title

class ValidationSchema(models.Model):
    name=models.CharField(max_length=200, unique=True)
    created_by=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class ValidationStep(models.Model):
    ROLES=[('CONSEILLER','Conseiller'),('COORDINATION','Coordination'),('CABINET','Cabinet'),('BOSS','Boss'),('AP','AP'),('CM','CM')]
    schema=models.ForeignKey(ValidationSchema, on_delete=models.CASCADE, related_name='steps')
    order=models.PositiveIntegerField()
    role=models.CharField(max_length=20, choices=ROLES)
    class Meta:
        ordering=['order']
        unique_together=('schema','order')
    def __str__(self): return f"{self.schema.name} - {self.order} - {self.role}"

class Note(models.Model):
    STATUS=[('A_TRAITER','À TRAITER'),('ACCEPTE','ACCEPTÉ'),('RENVOYE','RENVOYÉ'),('SANS_BASE','SANS BASE'),('REJETE','REJETÉ'),('SUSPENDU','SUSPENDU'),('CLOTURE','CLÔTURÉ')]
    number=models.CharField(max_length=64, unique=True)
    author=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='notes')
    dossier=models.ForeignKey(Dossier, on_delete=models.PROTECT, related_name='notes', null=True, blank=True)
    concern=models.CharField(max_length=300)
    faits=models.TextField()
    observations=models.TextField()
    evaluation=models.TextField()
    suggestions=models.TextField()
    status=models.CharField(max_length=16, choices=STATUS, default='A_TRAITER')
    version=models.PositiveIntegerField(default=1)
    current_schema=models.ForeignKey(ValidationSchema, on_delete=models.SET_NULL, null=True, blank=True)
    current_step=models.PositiveIntegerField(default=1)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    deadline_at=models.DateTimeField(null=True, blank=True)  # calculé selon rôle (48h, 96h)
    def __str__(self): return self.number

class NoteVersion(models.Model):
    note=models.ForeignKey(Note, on_delete=models.CASCADE, related_name='versions')
    version=models.PositiveIntegerField()
    concern=models.CharField(max_length=300)
    faits=models.TextField()
    observations=models.TextField()
    evaluation=models.TextField()
    suggestions=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.note.number} v{self.version}"

def annex_upload_to(instance, filename):
    return f"annexes/{instance.note.number}/{filename}"

class Annex(models.Model):
    note=models.ForeignKey(Note, on_delete=models.CASCADE, related_name='annexes')
    file=models.FileField(upload_to=annex_upload_to, blank=True, null=True)
    link=models.URLField(blank=True, null=True)
    uploaded_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Annex for {self.note.number}"
