from django.contrib import admin
from .models import Note
# Register your models here.

class AdminNote(admin.ModelAdmin):
    list_display = ['title','subject','content','code_content','pdf_file','created_at']


admin.site.register(Note,AdminNote)