from django.db import models

class PagesData(models.Model):
    title = models.CharField("Titel", max_length=50)
    full_text = models.TextField("Text")
    data = models.DateTimeField("Data")

    def __str__(self):
        return str(self.title)

    class Meta:
        verbose_name = "Page Data"
        verbose_name_plural = "Pages Data"
