from django.contrib import admin
from .models import Threat, Dossier, Note, NoteVersion, Annex, ValidationSchema, ValidationStep

@admin.register(Threat)
class ThreatAdmin(admin.ModelAdmin): list_display=('id','name','created_at')

@admin.register(Dossier)
class DossierAdmin(admin.ModelAdmin): list_display=('id','title','threat','status','created_at')

class AnnexInline(admin.TabularInline): model=Annex; extra=0

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display=('id','number','author','status','dossier','created_at')
    inlines=[AnnexInline]

@admin.register(NoteVersion)
class NoteVersionAdmin(admin.ModelAdmin): list_display=('id','note','version','created_at')

@admin.register(ValidationSchema)
class ValidationSchemaAdmin(admin.ModelAdmin): list_display=('id','name','created_by','created_at')

@admin.register(ValidationStep)
class ValidationStepAdmin(admin.ModelAdmin): list_display=('id','schema','order','role')
