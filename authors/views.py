from django.http import Http404
from django.shortcuts import redirect, render
from django.contrib import messages

from .forms import RegisterForm

def register_view(request):
    register_from_data = request.session.get('register_form_data', None)
    form = RegisterForm(register_from_data)
    return render(request, 'authors/pages/register_view.html', {
        'form': form,
    })

def register_create(request):
    if not request.POST:
        raise Http404()
        
    POST = request.POST
    request.session['register_form_data'] = POST 
    form = RegisterForm(POST)
    
    if form.is_valid():
        user = form.save(commit=False) # foi salva na variavel mas n foi salva na base de dados
        user.set_password(user.password)
        user.save() # agora sim foi salvo na base de dados
        messages.success(request, 'Your user is created, please log in.')
        
        del(request.session['register_form_data'])
        
    return redirect('authors:register')