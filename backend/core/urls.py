from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ThreatViewSet, DossierViewSet, NoteViewSet, ValidationSchemaViewSet
router = DefaultRouter()
router.register(r'threats', ThreatViewSet, basename='threats')
router.register(r'dossiers', DossierViewSet, basename='dossiers')
router.register(r'notes', NoteViewSet, basename='notes')
router.register(r'schemas', ValidationSchemaViewSet, basename='schemas')
urlpatterns = [ path('', include(router.urls)), ]
