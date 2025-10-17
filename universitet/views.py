from django.shortcuts import render, get_object_or_404
from .serializers import *
from .models import *
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Q
from rest_framework import status
from django.http import FileResponse
from drf_yasg.utils import swagger_auto_schema


# class LanguageView(APIView):
#     def get(self, request):
#         languages = Language.objects.all()
#         serializer = LanguageSerializer(languages, many=True)
#         return Response(serializer.data)

# class PageModelsView(APIView):
#     def get(self, request):
#         page = PageModels.objects.all()
#         serializer = PageModelsSerializer(page, many=True)
#         return Response(serializer.data)
    
#     def post(self, request, pk):
#         page = PageModels.objects.filter(Q(lang__id=pk) & Q(lang__id=1)).order_by('position')
#         serializer = PageModelsSerializer(page, many=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def put(self, request, pk):
#         try:
#             page = get_object_or_404(PageModels, pk=pk)
#         except PageModels.DoesNotExist:
#             return Response({"error": "Page not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         serializer = PageModelsSerializer(page, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self, request, pk):
#         try:
#             page = PageModels.objects.get(pk=pk)
#         except PageModels.DoesNotExist:
#             return Response({"error": "Page not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         page.delete()
#         return Response({"message": "Page deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

# class ContentView(APIView):
#     def get(self, request):
#         content = Content.objects.all()
#         serializer = ContentSerializer(content, many=True)
#         return Response(data=serializer.data)
    
#     def post(self, request, pk):        
#         serializer = ContentSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def put(self, request, pk):
#         try:
#             content = get_object_or_404(Content, pk=pk)
#         except Content.DoesNotExist:
#             return Response({"error": "Content not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         serializer = ContentSerializer(content, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self, request, pk):
#         try:
#             content = Content.objects.get(pk=pk)
#         except Content.DoesNotExist:
#             return Response({"error": "Content not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         content.delete()
#         return Response({"message": "Content deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
# class ContentTextView(APIView):
#     def get(self, request):
#         content_text = ContentText.objects.all()
#         serializer = ContentTextSerializer(content_text, many=True)
#         return Response(data=serializer.data)
    
#     def post(self, request, pk):
#         serializers = ContentTextSerializer(data=request.data)
#         if serializers.is_valid():
#             serializers.save()
#             return Response(data=serializers.data, status=status.HTTP_201_CREATED)
#         return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def put(self, request, pk):
#         try:
#             content_text = get_object_or_404(ContentText, pk=pk)
#         except ContentText.DoesNotExist:
#             return Response({"error": "ContentText not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         serializer = ContentTextSerializer(content_text, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self, request, pk):
#         try:
#             content_text = ContentText.objects.get(pk=pk)
#         except ContentText.DoesNotExist:
#             return Response({"error": "ContentText not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         content_text.delete()
#         return Response({"message": "ContentText deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
# class ContentFileView(APIView):
#     def get(self, request):
#         content_file = ContentFile.objects.all()
#         serializer = ContentFileSerializer(content_file, many=True)
#         return Response(data=serializer.data)
    
#     def post(self, request, pk):
#         serializers = ContentFileSerializer(data=request.data)
#         if serializers.is_valid():
#             serializers.save()
#             return Response(data=serializers.data, status=status.HTTP_201_CREATED)
#         return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def put(self, request, pk):
#         try:
#             content_file = get_object_or_404(ContentFile, pk=pk)
#         except ContentFile.DoesNotExist:
#             return Response({"error": "ContentFile not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         serializer = ContentFileSerializer(content_file, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self, request, pk):
#         try:
#             content_file = ContentFile.objects.get(pk=pk)
#         except ContentFile.DoesNotExist:
#             return Response({"error": "ContentFile not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         content_file.delete()
#         return Response({"message": "ContentFile deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
# class ContentImageView(APIView):
#     def get(self, request):
#         content_image = ContentImage.objects.all()
#         serializer = ContentImageSerializer(content_image, many=True)
#         return Response(data=serializer.data)
    
#     def post(self, request, pk):
#         serializers = ContentImageSerializer(data=request.data)
#         if serializers.is_valid():
#             serializers.save()
#             return Response(data=serializers.data, status=status.HTTP_201_CREATED)
#         return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def put(self, request, pk):
#         try:
#             content_image = get_object_or_404(ContentImage, pk=pk)
#         except ContentImage.DoesNotExist:
#             return Response({"error": "ContentImage not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         serializer = ContentImageSerializer(content_image, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self, request, pk):
#         try:
#             content_image = ContentImage.objects.get(pk=pk)
#         except ContentImage.DoesNotExist:
#             return Response({"error": "ContentImage not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         content_image.delete()
#         return Response({"message": "ContentImage deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
# class ContentVideoView(APIView):
#     def get(self, request):
#         content_video = ContentVideo.objects.all()
#         serializer = ContentVideoSerializer(content_video, many=True)
#         return Response(data=serializer.data)
    
#     def post(self, request, pk):
#         serializers = ContentVideoSerializer(data=request.data)
#         if serializers.is_valid():
#             serializers.save()
#             return Response(data=serializers.data, status=status.HTTP_201_CREATED)
#         return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def put(self, request, pk):
#         try:
#             content_video = get_object_or_404(ContentVideo, pk=pk)
#         except ContentVideo.DoesNotExist:
#             return Response({"error": "ContentVideo not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         serializer = ContentVideoSerializer(content_video, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self, request, pk):
#         try:
#             content_video = ContentVideo.objects.get(pk=pk)
#         except ContentVideo.DoesNotExist:
#             return Response({"error": "ContentVideo not found"}, status=status.HTTP_404_NOT_FOUND)
        
#         content_video.delete()
#         return Response({"message": "ContentVideo deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
class LanguageDetailView(APIView):
    @swagger_auto_schema(
        operation_description="Get all languages or one by ID",
        responses={200: LanguageSerializer(many=True)},
    )
    def get(self, request, pk=None):
            if pk:
                lang = Language.objects.get(pk=pk)
                serializer = LanguageSerializer(lang)
            else:
                langs = Language.objects.all()
                serializer = LanguageSerializer(langs, many=True)
            return Response(serializer.data)
    
    def post(self, request):    
            serializer = LanguageSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
            lang = Language.objects.get(pk=pk)
            serializer = LanguageSerializer(lang, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors)

    def delete(self, request, pk):
            lang = Language.objects.get(pk=pk)
            lang.delete()
            return Response({"message": "Language deleted"})
        
class PageModelsDetailView(APIView):
    def get(self, request, pk=None):
            if pk:
                page = PageModels.objects.get(pk=pk)
                serializer = PageModelsSerializer(page)
            else:
                pages = PageModels.objects.all()
                serializer = PageModelsSerializer(pages, many=True)
            return Response(serializer.data)
    
    def post(self, request):
            serializer = PageModelsSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors)

    def put(self, request, pk):
            page = PageModels.objects.get(pk=pk)
            serializer = PageModelsSerializer(page, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors)
    
    def delete(self, request, pk):
            page = PageModels.objects.get(pk=pk)
            page.delete()
            return Response({"message": "Page deleted"})

class ContentDetailView(APIView):
    @swagger_auto_schema(
        operation_description="Get all contents or one by ID",
        responses={200: ContentSerializer(many=True)},
    )
    def get(self, request, pk=None):
            if pk:
                content = Content.objects.get(pk=pk)
                serializer = ContentSerializer(content)
            else:
                contents = Content.objects.all()
                serializer = ContentSerializer(contents, many=True)
            return Response(serializer.data)

    def post(self, request):
            serializer = ContentSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors)

    def put(self, request, pk):
            content = Content.objects.get(pk=pk)
            serializer = ContentSerializer(content, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors)

    def delete(self, request, pk):
            content = Content.objects.get(pk=pk)
            content.delete()
            return Response({"message": "Content deleted"})


    # ------------------- SUB CATEGORY -------------------
class ContentTextDetailView(APIView):
    @swagger_auto_schema(
        operation_description="Get all content texts or one by ID",
        responses={200: ContentTextSerializer(many=True)},
    )
    def get(self, request, pk=None):
            if pk:
                txt = ContentText.objects.get(pk=pk)
                serializer = ContentTextSerializer(txt)
            else:
                texts = ContentText.objects.all()
                serializer = ContentTextSerializer(texts, many=True)
            return Response(serializer.data)


    def post(self, request):
            serializer = ContentTextSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors)

    def put(self, request, pk):
            txt = ContentText.objects.get(pk=pk)
            serializer = ContentTextSerializer(txt, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors)

    def delete(self, request, pk):
            txt = ContentText.objects.get(pk=pk)
            txt.delete()
            return Response({"message": "Subcategory deleted"})


    # ------------------- VIDEO STREAM -------------------
class ContentVideoDetailView(APIView):
    @swagger_auto_schema(
        operation_description="Get all videos or one by ID",
        responses={200: ContentVideoSerializer(many=True)},
    )
    def get(self, request, pk=None):
        # Foydalanuvchilar GET orqali ko‘radi
            if pk:
                try:
                    video = ContentVideo.objects.get(pk=pk)
                    file = video.file.open('rb')
                    response = FileResponse(file, content_type='video/mp4')
                    response['Content-Disposition'] = f'inline; filename="{video.file.name}"'
                    return response
                except ContentVideo.DoesNotExist:
                    return Response({"error": "Video not found"}, status=404)
            else:
                videos = ContentVideo.objects.all()
                serializer = ContentVideoSerializer(videos, many=True)
                return Response(serializer.data)

        # Faqat admin video qo‘shadi
    def post(self, request):
        if not request.user.is_staff:
            return Response({"error": "Faqat admin video yuklay oladi!"}, status=403)
        serializer = ContentVideoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

