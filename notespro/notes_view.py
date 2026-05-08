from django.shortcuts import render,redirect,get_object_or_404
from .models import Note

def html(request):
    subject_name = "HTML" # Ya aap dynamic handle kar sakte hain
    
    data = Note.objects.filter(subject="HTML").order_by('-created_at')
    
    return render(request, 'notes/html.html', {'notes': data, 'subject': subject_name})


def css(request):
    subject_name = "CSS"
    
    data = Note.objects.filter(subject='CSS').order_by('-created_at')
    
    return render(request,'notes/css.html',{'notes':data,'subject':subject_name})


def java(request):
    
    subject_name = "JAVA"
    data = Note.objects.filter(subject='JAVA').order_by('-created_at')
    
    return render(request,'notes/java.html',{'notes':data,'subject':subject_name})

    
    
def django(request):
    
    subject_name = "DJANGO"
    
    data = Note.objects.filter(subject='DJANGO').order_by('-created_at')
    
    return render(request,'notes/django.html',{'notes':data,'subject':subject_name})

    
def api(request):
    
    subject_name = "API"
    
    data = Note.objects.filter(subject='API').order_by('-created_at')
    
    return render(request,'notes/api.html',{'notes':data,'subject':subject_name})

    

def js(request):

    subject_name = "JAVASCRIPT"
    
    data = Note.objects.filter(subject='JAVASCRIPTS').order_by('-created_at')
    
    return render(request,'notes/js.html',{'notes':data,'subject':subject_name})

    

def python(request):
    
    subject_name = "PYTHON"
    
    data = Note.objects.filter(subject='PYTHON').order_by('-created_at')
    
    return render(request,'notes/python.html',{'notes':data,'subject':subject_name})

    

def genai(request):
    
    subject_name = "GenAI"
    
    data = Note.objects.filter(subject='GENAI').order_by('-created_at')
    
    return render(request,'notes/genai.html',{'notes':data,'subject':subject_name})

    

def sql(request):

    subject_name = "SQL"
    
    data = Note.objects.filter(subject='SQL').order_by('-created_at')
    
    return render(request,'notes/sql.html',{'notes':data,'subject':subject_name})

    

def update_note(request, id):
    # 1. Sabse pehle wo note fetch karo jise update karna hai
    note = get_object_or_404(Note, id=id)
    
    if request.method == 'POST':
        # 2. Form se naya data uthao
        new_title = request.POST.get('title')
        new_subject = request.POST.get('subject') # Ye "HTML", "CSS", ya "PYTHON" hoga
        new_content = request.POST.get('content')
        new_code = request.POST.get('code_content')
        
        # 3. Database mein changes save karo
        note.title = new_title
        note.subject = new_subject # Yahan subject update ho raha hai
        note.content = new_content
        note.code_content = new_code
        
        if request.FILES.get('pdf_file'):
            note.pdf_file = request.FILES.get('pdf_file')
            
        note.save()

        # 4. DYNAMIC REDIRECT (Ye hai asli magic)
        # Maan lijiye aapka URL name aapke subject ke naam par hai
        # Agar HTML dashboard ka URL name 'html_notes' hai, toh hum use dynamic banayenge
        
        # Sabse safe tarika: Agar aapne har subject ke liye alag view/URL banaya hai:
        # e.g., redirect('html_notes') ya redirect('python_notes')
        
        target_page = new_subject.lower() # 'HTML' -> 'html', 'PYTHON' -> 'python'
        return redirect(target_page) 

    return render(request, 'dashboard/updates.html', {'note': note})
    
# delete notes
def delete_note(request, id):
    note = get_object_or_404(Note, id=id)
    
    note.delete()
    
    # 3. Wahi redirect karo jahan se delete request aayi thi (HTML/CSS/JS page)
    # Agar referer nahi milta toh home ('/') par bhej do
    return redirect(request.META.get('HTTP_REFERER', '/'))


