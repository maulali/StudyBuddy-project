from urllib import response

from django.shortcuts import render,redirect,get_object_or_404
from .models import Note
from django.contrib.auth.models import User
from ai.ai_utils import summarizer,askai,newChatbot
from django.http import HttpResponse



def AddNote(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        subject = request.POST.get('subject') # 'subjectname' ki jagah 'subject'
        content = request.POST.get('content')
        code_content = request.POST.get('code_content') # Add this
        pdf_file = request.FILES.get('pdf_file') # Use request.FILES for files

        Note.objects.create(
            # user=request.user, # Tabhi use karein agar model mein field active ho
            title = title,
            subject = subject,
            content = content,
            code_content = code_content,
            pdf_file = pdf_file
        )
        return redirect('addnotes')

    return render(request, "dashboard/addNotes.html")



# notes List
def NoteList(request):
    
    data = Note.objects.all()
    
    return render(request,'dashboard/noteslist.html',{'notes':data})
        
        

# update notes

def update_view(request,id):
    
    user = Note.objects.all()
    data = get_object_or_404(Note,id=id)
    
    if request.method =='POST':
        data.title = request.POST.get('title')
        data.content = request.POST.get('content')
        
        data.save()
        
        return redirect('noteslist')
    
    
    return render(request,'dashboard/updates.html',{'notes':user})
    



# # delete notes
# def delete_note(request, pk):
#     # 1. Note ko dhoondo ID (pk) se
#     note = get_object_or_404(Note, id=pk)
    
#     # 2. Delete operation perform karo
#     note.delete()
    
#     # 3. Wahi redirect karo jahan se delete request aayi thi (HTML/CSS/JS page)
#     # Agar referer nahi milta toh home ('/') par bhej do
#     return redirect(request.META.get('HTTP_REFERER', '/'))






        
# summarizer

def summarize_note(request,id):
    note = get_object_or_404(Note,id=id)
    
    summary = summarizer(note.content)
    
    return render(request,'dashboard/summary.html',{'note':note,'summary':summary})


#ask gpt

def askgpt(request):
    answer = None
    

    # if request.method == 'POST':
    #     questions = request.POST.get('question')
        
    #     answer = newChatbot(questions)


    # return render(request,'dashboard/askai.html',{'answer':answer})

    if request.method =='POST':
        question=request.POST.get('question')
        
    
        answer = askai(question)
    
    return render(request,'dashboard/askai.html',{'answer':answer})






def about(request):
    return render(request,'dashboard/about.html')


def contact(request):
    return render(request,'dashboard/contact.html')
