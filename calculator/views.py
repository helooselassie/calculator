from django.shortcuts import render
from django.http import JsonResponse
from .forms import CalculatorForm
from .models import Calculation
from .utils import safe_eval
import json
import math


def get_allowed_names(calc_type):
    """Return allowed functions based on calculator type."""
    if calc_type == "basic":
        return {}
    return {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "log": math.log,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "e": math.e,
        "pow": math.pow,
    }


def index(request):
    result = None
    selected_type = None

    if request.method == "POST":
        form = CalculatorForm(request.POST)
        if form.is_valid():
            expression = form.cleaned_data["expression"]
            selected_type = form.cleaned_data["calculator_type"]

            try:
                # Choose allowed functions depending on calculator type
                allowed_names = get_allowed_names(selected_type)

                # Use safe evaluation with allowed functions
                result = safe_eval(expression, allowed_names)

                # Save calculation history
                Calculation.objects.create(
                    expression=expression,
                    result=str(result),
                    calc_type=selected_type  # requires a calc_type field in your model
                )

            except Exception as e:
                result = f"Error: {str(e)}"
    else:
        form = CalculatorForm()

    # fetch last 20 calculations for history
    history = Calculation.objects.order_by("-created_at")[:20]

    return render(request, "calculator/index.html", {
        "form": form,
        "result": result,
        "selected_type": selected_type,
        "history": history,
    })


def evaluate(request):
    """AJAX endpoint for evaluating expressions."""
    if request.method != "POST":
        return JsonResponse({"ok": False, "error": "POST only"}, status=405)

    data = request.POST or json.loads(request.body.decode("utf-8"))
    print("DEBUG evaluate data:", data)

    expr = data.get("expression", "").strip()
    calc_type = data.get("calculator_type", "basic")

    if not expr:
        return JsonResponse({"ok": False, "error": "Empty expression"}, status=400)

    try:
        allowed_names = get_allowed_names(calc_type)
        result = safe_eval(expr, allowed_names)

        # store history
        Calculation.objects.create(
            expression=expr,
            result=str(result),
            calc_type=calc_type
        )
        return JsonResponse({"ok": True, "result": str(result)})
    except Exception as e:
        return JsonResponse({"ok": False, "error": str(e)}, status=400)
