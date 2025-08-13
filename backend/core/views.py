from django.utils.timezone import now
from django.db import transaction
from django.core.mail import send_mail
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import Threat, Dossier, Note, NoteVersion, Annex, ValidationSchema, ValidationStep
from .serializers import ThreatSerializer, DossierSerializer, NoteSerializer, AnnexSerializer, ValidationSchemaSerializer

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def server_date(request):
    return Response({ 'server_time': now().isoformat() })

def _compute_deadline(role):
    # 48h conseiller, 96h coordination/cabinet
    from datetime import timedelta
    if role == 'CONSEILLER':
        return now() + timedelta(hours=48)
    elif role in ('COORDINATION','CABINET'):
        return now() + timedelta(hours=96)
    return None

class ThreatViewSet(viewsets.ModelViewSet):
    queryset=Threat.objects.all().order_by('name')
    serializer_class=ThreatSerializer

class DossierViewSet(viewsets.ModelViewSet):
    queryset=Dossier.objects.select_related('threat').all().order_by('-created_at')
    serializer_class=DossierSerializer

class ValidationSchemaViewSet(viewsets.ModelViewSet):
    queryset=ValidationSchema.objects.all()
    serializer_class=ValidationSchemaSerializer
    def perform_create(self, serializer):
        obj = serializer.save(created_by=self.request.user)
        return obj

class NoteViewSet(viewsets.ModelViewSet):
    queryset=Note.objects.select_related('author','dossier','current_schema').prefetch_related('annexes').all().order_by('-created_at')
    serializer_class=NoteSerializer

    def perform_create(self, serializer):
        with transaction.atomic():
            note = serializer.save(author=self.request.user)
            NoteVersion.objects.create(note=note, version=note.version, concern=note.concern, faits=note.faits, observations=note.observations, evaluation=note.evaluation, suggestions=note.suggestions)
            # email confirmation (console backend by default)
            try:
                send_mail(
                    subject=f"Note {note.number} enregistrée",
                    message=f"La note {note.number} a été enregistrée le {now().strftime('%A %d %B %Y %H:%M:%S')}.",
                    from_email=None,
                    recipient_list=[self.request.user.email] if self.request.user.email else [],
                    fail_silently=True
                )
            except Exception:
                pass
            return note

    @action(detail=True, methods=['post'], parser_classes=[MultiPartParser, FormParser])
    def annexes(self, request, pk=None):
        note = self.get_object()
        created = []
        for f in request.FILES.getlist('files'):
            created.append(Annex.objects.create(note=note, file=f))
        links = []
        if 'links' in request.data:
            links += [u.strip() for u in request.data.get('links','').split(',') if u.strip()]
        for key, val in request.data.items():
            if key.startswith('link_') and str(val).strip():
                links.append(str(val).strip())
        for url in links:
            created.append(Annex.objects.create(note=note, link=url))
        return Response(AnnexSerializer(created, many=True).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def resend(self, request, pk=None):
        # renvoi pour modification -> increment version
        note = self.get_object()
        note.status='RENVOYE'
        note.version += 1
        note.save(update_fields=['status','version','updated_at'])
        NoteVersion.objects.create(note=note, version=note.version, concern=note.concern, faits=note.faits, observations=note.observations, evaluation=note.evaluation, suggestions=note.suggestions)
        return Response(NoteSerializer(note).data)

    @action(detail=True, methods=['post'])
    def set_status(self, request, pk=None):
        note = self.get_object()
        status_value = request.data.get('status')
        if status_value not in dict(Note._meta.get_field('status').choices):
            return Response({'detail':'Statut invalide'}, status=400)
        note.status = status_value
        note.save(update_fields=['status','updated_at'])
        return Response(NoteSerializer(note).data)

    @action(detail=True, methods=['post'])
    def validate_with_schema(self, request, pk=None):
        # affecter un schema et avancer au step 1
        note = self.get_object()
        schema_id = request.data.get('schema_id')
        try:
            schema = ValidationSchema.objects.get(id=schema_id)
        except ValidationSchema.DoesNotExist:
            return Response({'detail':'Schema introuvable'}, status=404)
        note.current_schema = schema
        note.current_step = 1
        first = schema.steps.order_by('order').first()
        note.deadline_at = _compute_deadline(first.role) if first else None
        note.save(update_fields=['current_schema','current_step','deadline_at','updated_at'])
        return Response(NoteSerializer(note).data)

    @action(detail=True, methods=['post'])
    def advance(self, request, pk=None):
        # passe au step suivant selon le schema (escalade auto si délai expiré peut être gérée côté cron/worker)
        note = self.get_object()
        if not note.current_schema:
            return Response({'detail':'Aucun schema assigné'}, status=400)
        steps = list(note.current_schema.steps.order_by('order'))
        if note.current_step >= len(steps):
            note.status = 'ACCEPTE'
            note.save(update_fields=['status','updated_at'])
            return Response({'detail':'Note validée'}, status=200)
        note.current_step += 1
        role = steps[note.current_step-1].role
        note.deadline_at = _compute_deadline(role)
        note.save(update_fields=['current_step','deadline_at','updated_at'])
        return Response(NoteSerializer(note).data)
