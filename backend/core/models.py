from django.db import models


class Language(models.Model):
    """Language model for multilingual support"""
    code = models.CharField(max_length=10, unique=True, verbose_name="Sprachcode")
    name = models.CharField(max_length=100, verbose_name="Name")
    native_name = models.CharField(max_length=100, verbose_name="Eigenname")
    flag = models.CharField(max_length=10, verbose_name="Flagge", help_text="Emoji-Flagge")
    is_default = models.BooleanField(default=False, verbose_name="Standard")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    order = models.IntegerField(default=0, verbose_name="Reihenfolge")

    class Meta:
        verbose_name = "Sprache"
        verbose_name_plural = "Sprachen"
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.flag} {self.name}"

    def save(self, *args, **kwargs):
        # Ensure only one default language
        if self.is_default:
            Language.objects.filter(is_default=True).exclude(pk=self.pk).update(is_default=False)
        super().save(*args, **kwargs)
