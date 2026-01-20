from django.shortcuts import render
def index(request):
    bill = 0
    message = "Welcome to order pizza"
    size = request.POST.get("size", "").upper()           # S, R, L
    extra = request.POST.get("extra", "N").upper()       # Y or N
    item = request.POST.get("item", "")                  # 1,2,3
    extra_item = request.POST.get("extra_item", "N").upper()  # Y or N
    taste_enhancer = request.POST.get("taste_enhancer", "")   # 1,2,3

    if size == "S":
        bill = 10
    elif size == "R":
        bill = 20
    elif size == "L":
        bill = 30
    else:
        message = "Please enter a valid pizza size"

    if extra == "Y":
        if item == "1":
            bill = bill + 2
        elif item == "2":
            bill = bill + 5
        elif item == "3":
            bill = bill + 4
        else:
            message += " | Extra item not selected correctly"

    if extra_item == "Y":
        if taste_enhancer == "1":
            bill = bill + 2
        elif taste_enhancer == "2":
            bill = bill + 3
        elif taste_enhancer == "3":
            bill = bill + 5
        else:
            message += " | Taste enhancer not selected"

    return render(request,"pizzaDesign.html",{"bill": bill,"message": message})

# Create your views here.
