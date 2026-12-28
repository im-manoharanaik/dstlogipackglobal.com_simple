from django.db import models

# Create your models here.


class SiteSetting(models.Model):
    company_name = models.CharField(
        max_length=200,
        default="DST Logipack Global FZE"
    )
    tagline = models.CharField(
        max_length=255,
        blank=True
    )

    logo = models.ImageField(
        upload_to="site/logo/",
        blank=True,
        null=True
    )

    phone = models.CharField(max_length=30, blank=True)
    whatsapp_number = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)

    address = models.TextField(blank=True)

    website_url = models.URLField(blank=True)
    website_display = models.CharField(
        max_length=150,
        blank=True
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.company_name

    @property
    def phone_link(self):
        return "".join(
            char for char in self.phone if char.isdigit() or char == "+"
        )

    @property
    def whatsapp_link(self):
        return "".join(
            char for char in self.whatsapp_number if char.isdigit()
        )



class Enquiry(models.Model):

    SERVICE_CHOICES = [
        ("Freight forwarding", "Freight forwarding"),
        ("NVOCC", "NVOCC"),
        ("3PL & warehousing", "3PL & warehousing"),
        ("Pallets", "Pallets"),
        ("EPAL pallets", "EPAL pallets"),
        ("Packaging solutions", "Packaging solutions"),
        ("Fumigation & container care", "Fumigation & container care"),
        ("UAE company registration", "UAE company registration"),
        ("Other", "Other"),
    ]

    name = models.CharField(max_length=150)
    company = models.CharField(max_length=200, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)

    service = models.CharField(
        max_length=100,
        choices=SERVICE_CHOICES,
        default="Freight forwarding"
    )

    origin = models.CharField(max_length=150, blank=True)
    destination = models.CharField(max_length=150, blank=True)
    cargo = models.CharField(max_length=255, blank=True)

    required_date = models.DateField(
        null=True,
        blank=True
    )

    details = models.TextField(blank=True)

    STATUS_CHOICES = [
        ("NEW", "New"),
        ("CONTACTED", "Contacted"),
        ("IN_PROGRESS", "In Progress"),
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="NEW"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Website Enquiry"
        verbose_name_plural = "Website Enquiries"

    def __str__(self):
        return f"{self.name} - {self.service}"
