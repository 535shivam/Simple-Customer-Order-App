from django.db import models

# Create your models here.
genderChoice = [
    ('','Select'),
    ('Male','Male'),
    ('Female','Female'),
    ('Transgender','Transgender')
]

class CustomerModel(models.Model):
    name = models.CharField(max_length=50)
    sex = models.CharField(max_length=50 , choices=genderChoice)
    address = models.CharField(max_length=50)
    mobile = models.IntegerField()
    mail = models.EmailField()
    
    def __str__(self):
        return self.name
    

# Order

class OrderlistModel(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=9,decimal_places=2)
    quantity = models.IntegerField()
    orderDate = models.DateTimeField()
    total = models.DecimalField(max_digits=10 , decimal_places=2)
    customer = models.ForeignKey(CustomerModel, on_delete=models.CASCADE , null=False)

    
    def save(self, *args, **kwargs):
        self.total = self.quantity * self.price
        super().save(*args, **kwargs)