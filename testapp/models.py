from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import User


class Calculation(models.Model):
    """
    Represents a single calculation performed by the user.
    Stores the input numbers, operation, and the result.
    """
    first_number = models.DecimalField(max_digits=20, decimal_places=10, validators=[MinValueValidator(0)])
    second_number = models.DecimalField(max_digits=20, decimal_places=10, validators=[MinValueValidator(0)])
    operation = models.CharField(
        max_length=10,
        choices=[
            ('add', 'Addition'),
            ('subtract', 'Subtraction'),
            ('multiply', 'Multiplication'),
            ('divide', 'Division'),
        ]
    )
    result = models.DecimalField(max_digits=20, decimal_places=10, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calculations')

    def __str__(self):
        return f"{self.first_number} {self.operation} {self.second_number} = {self.result}"

    def save(self, *args, **kwargs):
        """
        Override the save method to perform the calculation before saving.
        """
        try:
            if self.operation == 'add':
                self.result = self.first_number + self.second_number
            elif self.operation == 'subtract':
                self.result = self.first_number - self.second_number
            elif self.operation == 'multiply':
                self.result = self.first_number * self.second_number
            elif self.operation == 'divide':
                if self.second_number == 0:
                    raise ValueError("Division by zero is not allowed.")
                self.result = self.first_number / self.second_number
        except ValueError as e:
            raise e
        super().save(*args, **kwargs)