from django.conf import settings
from django.db import models
from catalog.models import ProductSKU


class CartItem(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.CASCADE, related_name="cart_items"
    )
    session_id = models.CharField(max_length=64, null=True, blank=True, db_index=True)
    sku = models.ForeignKey(ProductSKU, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["session_id"]),
            models.Index(fields=["user"]),
        ]

    def __str__(self) -> str:
        owner = self.user_id or self.session_id
        return f"{owner}:{self.sku_id} x{self.quantity}"


