from django.db import models


class Contact_FormData(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name  # 返回对象的可读表示，用于在管理界面显示


class Service_Post_FormData(models.Model):
    # 发件人信息
    sender_name = models.CharField(max_length=100)
    sender_company = models.CharField(max_length=100, blank=True)
    sender_phone = models.CharField(max_length=20)
    sender_address = models.CharField(max_length=200)

    # 收件人信息
    recipient_phone = models.CharField(max_length=20, blank=True)
    recipient_address = models.CharField(max_length=200, blank=True)

    # 货物信息
    item_description = models.TextField()
    item_quantity = models.PositiveIntegerField()
    item_weight = models.CharField(max_length=20)

    # 特殊要求/备注
    special_requests = models.TextField()

    def __str__(self):
        return self.sender_name
