from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

# Create your views here.

def index(request):
    if request.method == "POST":
        name = request.POST.get('name')
        mail = request.POST.get('mail')
        a = request.POST.get('a')
        sub = 'Sorry for the inconvenience'
        body = f"Dear {name},\n\nWe apologize for the inconvenience caused by the issue you reported: {a}.\n\nOur team is actively working to resolve this matter as quickly as possible. We appreciate your patience and understanding during this time.\n\nIf you have any further questions or concerns, please don't hesitate to reach out to us.\n\nBest regards,\n Khaleefa"
        sender_mail = settings.EMAIL_HOST_USER
        reciever = [mail]
        try:
            send_mail(sub,body,sender_mail,reciever,fail_silently=False)
            messages.error(request,"Mail sent succesfully")
        except:
            messages.error(request,"mail not sent")
    return render(request,'index.html')
