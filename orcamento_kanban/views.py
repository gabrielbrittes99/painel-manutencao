import json
from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from .models import Orcamento

def kanban_view(request):
    # Renderiza o arquivo html raiz
    return render(request, 'kanban_orcamentos.html')

@require_http_methods(["GET", "POST"])
def api_orcamentos(request):
    if request.method == "GET":
        orcamentos = Orcamento.objects.all().order_by('-data_criacao')
        data = [{
            "id": o.id,
            "placa": o.placa,
            "modelo": o.modelo,
            "filial": o.filial,
            "fornecedor": o.fornecedor,
            "servico": o.servico,
            "valor_original": str(o.valor_original),
            "valor_final": str(o.valor_final) if o.valor_final is not None else "",
            "status": o.status,
            "economia": float(o.economia),
            "data_criacao": o.data_criacao.isoformat(),
        } for o in orcamentos]
        return JsonResponse(data, safe=False)
        
    elif request.method == "POST":
        try:
            body = json.loads(request.body)
            novo_orcamento = Orcamento.objects.create(
                placa=body.get('placa'),
                modelo=body.get('modelo'),
                filial=body.get('filial'),
                fornecedor=body.get('fornecedor'),
                servico=body.get('servico'),
                valor_original=body.get('valor_original'),
                valor_final=body.get('valor_final') if body.get('valor_final') else None,
                status=body.get('status', 'pendente')
            )
            return JsonResponse({"id": novo_orcamento.id, "status": "success"}, status=201)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

@require_http_methods(["PATCH", "DELETE"])
def api_orcamento_detalhe(request, orcamento_id):
    try:
        orcamento = Orcamento.objects.get(id=orcamento_id)
    except Orcamento.DoesNotExist:
        return JsonResponse({"error": "Orçamento não encontrado"}, status=404)
        
    if request.method == "PATCH":
        try:
            body = json.loads(request.body)
            # Atualiza apenas os campos enviados (ex: mudar de coluna atualiza apenas status)
            for attr, value in body.items():
                if hasattr(orcamento, attr):
                    if value == "": # Lida com valor vazio p/ valor_final
                        value = None
                    setattr(orcamento, attr, value)
            orcamento.save()
            return JsonResponse({"status": "success"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
            
    elif request.method == "DELETE":
        orcamento.delete()
        return HttpResponse(status=204)
