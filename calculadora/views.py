from django.shortcuts import render

def calcular_imc(request):
    resultado = None
    categoria = None
    error = None

    if request.method == "POST":
        try:
            peso = float(request.POST.get("peso"))
            altura = float(request.POST.get("altura"))

            if peso <= 0 or altura <= 0:
                error = "Peso y altura deben ser números positivos."
            else:
                resultado = peso / (altura ** 2)

                if resultado < 18.5:
                    categoria = "Bajo peso"
                elif 18.5 <= resultado <= 24.9:
                    categoria = "Peso normal"
                elif 25 <= resultado <= 29.9:
                    categoria = "Sobrepeso"
                else:
                    categoria = "Obesidad"

        except:
            error = "Ingrese valores numéricos válidos."

    return render(request, "calculadora/imc.html", {
        "resultado": resultado,
        "categoria": categoria,
        "error": error
    })
