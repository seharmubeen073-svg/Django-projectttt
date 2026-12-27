
from django.shortcuts import render, redirect
from .models import Product, ContactMessage
from .forms import ProductForm


def home(request):
    return render(request, 'myapp/home.html')


def products(request):
    search_query = request.GET.get('search', '')

    if search_query:
        all_products = Product.objects.filter(name__icontains=search_query)
    else:
        all_products = Product.objects.all()

    return render(request, 'myapp/products.html', {
        'products': all_products,
        'search_query': search_query
    })


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('products')
    else:
        form = ProductForm()

    return render(request, 'myapp/add_product.html', {
        'form': form
    })


def shop(request):
    all_products = Product.objects.all()
    return render(request, 'myapp/shop.html', {
        'products': all_products
    })


def about(request):
    return render(request, 'myapp/about.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

        return render(request, 'myapp/contact.html', {
            'success': 'Your message has been sent successfully!'
        })

    return render(request, 'myapp/contact.html')
