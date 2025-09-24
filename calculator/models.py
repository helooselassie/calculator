from django.db import models

class Calculation(models.Model):
    expression = models.CharField(max_length=500)
    result = models.CharField(max_length=500)
    calc_type = models.CharField(
        max_length=20,
        choices=[("basic", "Basic"), ("scientific", "Scientific")],
        default="basic"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.calc_type}] {self.expression} = {self.result}"
