from django.shortcuts import render
from app.models import *
from django.db.models.functions import Length

# Create your views here.
def display_topics(request):
    QSLTO=Topic.objects.all()
    d={'QSLTO':QSLTO}
    return render(request,'display_topics.html',d)

def display_webpages(request):
    # QSLWO=Webpage.objects.all()

    QSLWO=Webpage.objects.filter(topic_name='FootBall')
    QSLWO=Webpage.objects.filter(topic_name='Cricket')
    QSLWO=Webpage.objects.filter(topic_name='Kabaddi')

    QSLWO=Webpage.objects.all().order_by('name')
    QSLWO=Webpage.objects.all().order_by('-name')
    QSLWO=Webpage.objects.all().order_by(Length('name'))
    QSLWO=Webpage.objects.all().order_by(Length('name').desc())

    QSLWO=Webpage.objects.all().order_by('name')[1:3:]
    QSLWO=Webpage.objects.all()[1:3:]
    QSLWO=Webpage.objects.all()[3:6:]

    QSLWO=Webpage.objects.all()
    QSLWO=Webpage.objects.filter(name__startswith='g')
    QSLWO=Webpage.objects.filter(name__endswith='i')
    QSLWO=Webpage.objects.filter(name__contains='a')
    QSLWO=Webpage.objects.filter(name__regex='^S\w+')
    QSLWO=Webpage.objects.all()


    d={'QSLWO':QSLWO}
    return render(request,'display_webpages.html',d)

def display_access(request):
    QSLAO=Webpage.objects.all()
    d={'QSLAO':QSLAO}
    return render(request,'display_access.html',d)

def update_webpages(request):
    Webpage.objects.filter(name='msd').update(email='msd10@gmail.com')
    Webpage.objects.filter(name='Abhi').update(email='abhi16@gmail.com')
    Webpage.objects.filter(name='Subh').update(email='subh340@gmail.com')
    CTO=Topic.objects.get(topic_name='Cricket')
    CTO=Topic.objects.get(topic_name='Boxing')
    Webpage.objects.update_or_create(name='Subha', defaults={'email': 'subha340@gmail.com', 'topic_name': CTO, 'url': 'https://www.subha.com'})
    Webpage.objects.filter(name='Subh').update(mobile=9935647897)
    Webpage.objects.update_or_create(name='Hitesh', defaults={'topic_name': CTO, 'email': 'hitesh123@gmail.com','url' : 'https://www.hitesh.com'})
    QSLWO=Webpage.objects.all()
    d={'QSLWO':QSLWO}

    return render(request,'display_webpages.html',d)

def delete_webpages(request):
    QSLTO=Webpage.objects.all()
    Webpage.objects.filter(name='Abhi').delete()
    d={'QSLTO' : QSLTO}
    return render(request,'display_webpages.html',d)



