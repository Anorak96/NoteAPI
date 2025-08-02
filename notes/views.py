from rest_framework import views, serializers, status, response
from .models import Note
from datetime import timedelta
from django.utils import timezone
from django.utils.timesince import timesince

class  NoteSerializer(serializers.ModelSerializer):
    title = serializers.CharField(max_length=100, required=True, allow_blank=True)
    body = serializers.CharField(required=True, allow_blank=True)
    created = serializers.SerializerMethodField()

    def get_created(self, obj):
        now = timezone.now()
        delta = now - obj.created

        if delta < timedelta(days=1):
            return timesince(obj.created) + ' ago'
        else:
            return obj.created.strftime('%b %d, %Y %I:%M %p')

    class Meta:
        model = Note
        fields = '__all__'

class NoteListView(views.APIView):
    serializer_class = NoteSerializer
    
    def get(self, request):
        notes = Note.objects.all()
        serializer = NoteSerializer(notes, many=True)
        return response.Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            note = serializer.save()
            return response.Response(self.serializer_class(note).data, status=status.HTTP_201_CREATED)
        return response.Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class NoteDetailView(views.APIView):
    serializer_class = NoteSerializer
    
    def get(self, request, pk):
        try:
            note = Note.objects.get(pk=pk)
            serializer = NoteSerializer(note)
            return response.Response(serializer.data, status=status.HTTP_200_OK)
        except Note.DoesNotExist:
            return response.Response({'error': 'Note not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        try:
            note = Note.objects.get(pk=pk)
            serializer = NoteSerializer(note, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return response.Response(serializer.data, status=status.HTTP_200_OK)
            return response.Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Note.DoesNotExist:
            return response.Response({'error': 'Note not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        try:
            note = Note.objects.get(pk=pk)
            note.delete()
            return response.Response(status=status.HTTP_204_NO_CONTENT)
        except Note.DoesNotExist:
            return response.Response({'error': 'Note not found'}, status=status.HTTP_404_NOT_FOUND)
