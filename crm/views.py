from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum, Avg
from .models import Contact, Deal
from .forms import ContactForm, DealForm


@login_required
def contact_list(request):
    contacts = Contact.objects.filter(owner=request.user).order_by("-created_at")
    query = request.GET.get("q")
    if query:
        contacts = contacts.filter(name__icontains=query)
    return render(request, "crm/contact_list.html", {"contacts": contacts})


@login_required
def contact_create(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.owner = request.user
            contact.save()
            return redirect("contact_list")
    else:
        form = ContactForm()
    return render(request, "crm/contact_form.html", {"form": form})


@login_required
def contact_detail(request, pk):
    contact = get_object_or_404(Contact, pk=pk, owner=request.user)
    return render(request, "crm/contact_detail.html", {"contact": contact})


@login_required
def deal_list(request):
    deals = Deal.objects.filter(owner=request.user).order_by("-created_at")

    total_value = deals.aggregate(total=Sum("value"))["total"] or 0
    won_count = deals.filter(stage="won").count()
    lost_count = deals.filter(stage="lost").count()
    open_count = deals.exclude(stage__in=["won", "lost"]).count()
    avg_value = deals.aggregate(avg=Avg("value"))["avg"] or 0

    context = {
        "deals": deals,
        "total_value": total_value,
        "won_count": won_count,
        "lost_count": lost_count,
        "open_count": open_count,
        "avg_value": avg_value,
    }
    return render(request, "crm/deal_list.html", context)


@login_required
def deal_create(request):
    if request.method == "POST":
        form = DealForm(request.POST, user=request.user)
        if form.is_valid():
            deal = form.save(commit=False)
            deal.owner = request.user
            deal.save()
            return redirect("deal_list")
    else:
        form = DealForm(user=request.user)
    return render(request, "crm/deal_form.html", {"form": form})


@login_required
def deal_detail(request, pk):
    deal = get_object_or_404(Deal, pk=pk, owner=request.user)
    return render(request, "crm/deal_detail.html", {"deal": deal})


@login_required
def deal_mark_won(request, pk):
    deal = get_object_or_404(Deal, pk=pk, owner=request.user)
    deal.stage = "won"
    deal.save()
    return redirect("deal_detail", pk=pk)


@login_required
def deal_mark_lost(request, pk):
    deal = get_object_or_404(Deal, pk=pk, owner=request.user)
    deal.stage = "lost"
    deal.save()
    return redirect("deal_detail", pk=pk)


def profile_redirect(request):
    return redirect("contact_list")
