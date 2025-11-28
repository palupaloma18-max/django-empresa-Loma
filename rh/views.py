from django.shortcuts import redirect, render
from .models import Funcionarios, Produtos, Clientes  # <-- ADICIONEI Clientes
from .forms import ContatoModelForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Página inicial: apenas produtos em promoção
def home(request):
    # Pega apenas os produtos em estoque **e** em promoção
    products = Produtos.objects.filter(em_estoque=True, promocao=True)

    context = {
        'products': products  # o template espera "products"
    }
    return render(request, 'home.html', context)



# Página de produtos: todos os produtos em estoque
def produtos(request):
    lista_produtos = Produtos.objects.filter(em_estoque=True)
    context = {
        'produtos': lista_produtos
    }
    return render(request, 'produtos.html', context)


# Página de clientes: agora puxando do banco
def clientes(request):
    lista_clientes = Clientes.objects.all()  # <-- BUSCA DO BANCO
    context = {
        'clientes': lista_clientes
    }
    return render(request, 'clientes.html', context)


# Página de contatos
def contatos(request):
    return render(request, 'contatos.html')


# Página de funcionários
def funcionarios(request):
    funcionarios = Funcionarios.objects.filter(status=True)
    context = {
        'funcionarios': funcionarios
    }
    return render(request, 'funcionarios.html', context)



# View do formulário de contato
def formulario_contato_view(request):

    if request.method == 'POST':
        form = ContatoModelForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('contato_sucesso')

    else:
        form = ContatoModelForm()

    return render(request, 'contato/contatos.html', {'form': form})



# Página de sucesso após enviar o formulário
def contato_sucesso_view(request):
    return render(request, 'contato/contato_sucesso.html')

#Login e Logout

# LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # redireciona para home após login
        else:
            messages.error(request, "Usuário ou senha inválidos")

    return render(request, 'login.html')  # garante que o template existe

# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')  # redireciona para a tela de login