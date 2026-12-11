from django.db import models

class Product(models.Model):
    name=models.CharField(max_length=100,default="Nike shoes")
    price=models.IntegerField(default=1999)
    description=models.TextField(default="Comfortable sports shoes for daily use")
    stock=models.IntegerField(default=10)

    def __str__(self):
        return self.name
class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    total_amount = models.IntegerField()
    payment_status = models.CharField(max_length=20, default="Pending")
    order_status = models.CharField(max_length=20, default="Placed",
    choices=[("Placed", "Order Placed"),
             ("Processing","Processing"),
             ("Shipped", "Shipped"),
             ("Delivered", "Delivered"),
             ("Cancelled", "Cancelled"),
            ]
    )
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    price = models. IntegerField()
    def __str__(self):
        return self.product.name
