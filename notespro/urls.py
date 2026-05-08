from django.urls import path
from .views import AddNote,NoteList,update_view,summarize_note,askgpt,about,contact
from .notes_view import html,css,js,genai,django,python,java,api,sql,delete_note, update_note


urlpatterns = [
    
    path('add/',AddNote , name = 'addnotes' ),
    path('noteslist',NoteList , name = 'noteslist' ),
    # path('update/<int:id>',update_view , name = 'update_note' ),
    # path('delete/<int:id>',delete_view , name = 'delete_note' ),
    path('summarydelete/<int:id>',summarize_note , name = 'summary' ),
    path('askgpt',askgpt, name = 'askgpt' ),
    path('about/',about, name = 'about'),
    path('contact/',contact, name = 'contact'),
    
    
    
    path('html/',html,name='html'),
    path('css/',css,name='css'),
    path('javascripts/',js,name='javascripts'),
    path('django/',django,name='django'),
    path('genai/',genai,name='genai'),
    path('java/',java,name='java'),
    path('api/',api,name='api'),
    path('python/',python,name='python'),
    path('sql/',sql,name='sql'),
    
    path('delete/<int:id>/',delete_note, name='delete'),
    path('update/<int:id>/',update_note, name='update'),
    
    
    
    

        
   
    
]
