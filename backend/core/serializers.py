from rest_framework import serializers
from django.contrib.auth.models import User, Group
from .models import Threat, Dossier, Note, NoteVersion, Annex, ValidationSchema, ValidationStep

class UserSerializer(serializers.ModelSerializer):
    class Meta: model=User; fields=['id','username','first_name','last_name']

class ThreatSerializer(serializers.ModelSerializer):
    class Meta: model=Threat; fields='all' if False else ['id','name','description','created_at']

class DossierSerializer(serializers.ModelSerializer):
    threat=ThreatSerializer(read_only=True)
    threat_id=serializers.PrimaryKeyRelatedField(source='threat', queryset=Threat.objects.all(), write_only=True)
    class Meta: model=Dossier; fields=['id','title','status','created_at','threat','threat_id']

class AnnexSerializer(serializers.ModelSerializer):
    class Meta: model=Annex; fields=['id','file','link','uploaded_at']

class NoteSerializer(serializers.ModelSerializer):
    annexes=AnnexSerializer(many=True, read_only=True)
    author=UserSerializer(read_only=True)
    dossier=DossierSerializer(read_only=True)
    dossier_id=serializers.PrimaryKeyRelatedField(source='dossier', queryset=Dossier.objects.all(), write_only=True, allow_null=True, required=False)
    class Meta:
        model=Note
        fields=['id','number','author','dossier','dossier_id','concern','faits','observations','evaluation','suggestions','status','version','annexes','created_at','updated_at','deadline_at','current_step']

class ValidationStepSerializer(serializers.ModelSerializer):
    class Meta: model=ValidationStep; fields=['order','role']

class ValidationSchemaSerializer(serializers.ModelSerializer):
    steps=ValidationStepSerializer(many=True, read_only=True)
    class Meta: model=ValidationSchema; fields=['id','name','steps','created_by','created_at']
