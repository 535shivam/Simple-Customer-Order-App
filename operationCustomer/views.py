from django.shortcuts import render , redirect , get_object_or_404
from .models import CustomerModel , OrderlistModel
from .forms import CustomerForm , OrderForm
from django.db.models import Sum

# Create your views here.

#READ
def customer_list_view(request):
    customer = CustomerModel.objects.all()
    return render(request,'home.html',{'customer':customer})

#create and update

def customer_view(request ,pk=None):
    if pk:
        customer = get_object_or_404(CustomerModel,pk=pk)
    else:
        customer = None

    form = CustomerForm(request.POST or None , instance=customer)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('customerlist')
        
    else:
        data = {
            'form':form,
            'customer':customer
        }
        return render(request,'create.html',data)

#DELETE

def customer_delete_view(request,pk):
    customer = get_object_or_404(CustomerModel,pk=pk)
        #form = CustomerForm(request.POST or None , instance=customer)
    if request.method == 'POST':
        customer.delete()
        return redirect('customerlist')
    return redirect('customerlist')



#ORDER CRUD OPERATION
def order_list_view(request, customer_id):
    customer = get_object_or_404(CustomerModel, pk=customer_id)
    orders = OrderlistModel.objects.filter(customer=customer)
    grand_total = orders.aggregate(Sum('total'))['total__sum'] or 0
    return render(request, 'orderHome.html', {
        'orders': orders,
        'customer': customer,
        'grand_total': grand_total
    })


def order_create_View(request, customer_id=None, pk=None):
    if pk:
        orders = get_object_or_404(OrderlistModel, pk=pk)
        customer = orders.customer
    else:
        orders = None
        customer = get_object_or_404(CustomerModel, pk=customer_id)

    form = OrderForm(request.POST or None, instance=orders)

    if request.method == 'POST':
        if form.is_valid():
            order = form.save(commit=False)
            order.customer = customer  
            order.save()
            return redirect('orderlist', customer_id=customer.id)

    return render(request, 'orderCreate.html', {
        'orders': orders,
        'form': form,
        'customer': customer
    })

#delete
def order_delete_view(request, pk):
    order = get_object_or_404(OrderlistModel, pk=pk)
    if request.method == 'POST':
        customer_id = order.customer.id
        order.delete()
        return redirect('orderlist', customer_id=customer_id)
    return redirect('orderlist', customer_id=order.customer.id)




    