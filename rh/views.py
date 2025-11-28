from django.shortcuts import redirect, render
from .models import Funcionarios, Produtos, Clientes
from .forms import ContatoModelForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User


# -----------------------------
# PÁGINAS PRINCIPAIS
# -----------------------------

def home(request):
    products = Produtos.objects.filter(em_estoque=True, promocao=True)
    return render(request, 'home.html', {'products': products})


def produtos(request):
    lista_produtos = Produtos.objects.filter(em_estoque=True)
    return render(request, 'produtos.html', {'produtos': lista_produtos})


def clientes(request):
    lista_clientes = Clientes.objects.all()
    return render(request, 'clientes.html', {'clientes': lista_clientes})


def contatos(request):
    return render(request, 'contatos.html')


def funcionarios(request):
    funcionarios = Funcionarios.objects.filter(status=True)
    return render(request, 'funcionarios.html', {'funcionarios': funcionarios})


# -----------------------------
# FORMULÁRIO DE CONTATO
# -----------------------------

def formulario_contato_view(request):
    if request.method == 'POST':
        form = ContatoModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contato_sucesso')
    else:
        form = ContatoModelForm()

    return render(request, 'contato/contatos.html', {'form': form})


def contato_sucesso_view(request):
    return render(request, 'contato/contato_sucesso.html')


# -----------------------------
# LOGIN / LOGOUT / REGISTRO
# -----------------------------

# LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')  # Redireciona após login
        else:
            messages.error(request, "Usuário ou senha inválidos")

    return render(request, 'login.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')


# REGISTRO
def register_view(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Verifica senhas
        if password1 != password2:
            messages.error(request, "As senhas não conferem")
            return render(request, 'register.html')

        # Verifica usuário
        if User.objects.filter(username=username).exists():
            messages.error(request, "Esse nome de usuário já está em uso")
            return render(request, 'register.html')

        # Verifica email
        if User.objects.filter(email=email).exists():
            messages.error(request, "Esse email já está registrado")
            return render(request, 'register.html')

        # Criar usuário
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )
        user.save()

        messages.success(request, "Conta criada com sucesso! Faça login.")
        return redirect('login')

    return render(request, 'register.html')
