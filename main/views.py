from django.shortcuts import render

# Create your views here.

from .models import SiteSetting

def home(request):
    site_settings = SiteSetting.objects.first()

    return render(request, "website/home.html", {
        "site_settings": site_settings,
    })

from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import EnquiryForm


def submit_enquiry(request):

    if request.method == "POST":

        form = EnquiryForm(request.POST)

        if form.is_valid():
            enquiry = form.save()

            messages.success(
                request,
                "Thank you! Your enquiry has been submitted successfully. "
                "Our team will contact you shortly."
            )

            return redirect("home")

        messages.error(
            request,
            "Please check the form and correct the highlighted fields."
        )

    return redirect("home")
