import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'frota_manutencao.settings')
django.setup()

from orcamento_kanban.models import Orcamento

orcamentos_iniciais = [
    {
        "placa": "RHO5E10",
        "modelo": "FIAT DUCATO",
        "filial": "CGR",
        "fornecedor": "MVK DIESEL",
        "servico": "Veiculo veio de campo grande, esta com problema no motor e a demora no reparo e devido a falta de peça, sendo necessario aguardando disponibilidade das peças diretamente da fabrica. Monategm cambio e embreagem, reparo suspensao e bico injetor.",
        "valor_original": 0.00,
        "valor_final": None,
        "status": "oficina"
    },
    {
        "placa": "RHS8D34",
        "modelo": "FIAT FIORINO",
        "filial": "GOI",
        "fornecedor": "BIRA AUTO CENTER",
        "servico": "Motor de partida do veiculo falhando. verificando reparo do modulo de injeção.",
        "valor_original": 0.00,
        "valor_final": None,
        "status": "oficina"
    },
    {
        "placa": "RHL1D81",
        "modelo": "RENAULT MASTER",
        "filial": "LDB",
        "fornecedor": "MVK DIESEL",
        "servico": "Veiculo com problema em turbina. estava fumaciando e perdendo força, Sera realizado a troca da turbina.",
        "valor_original": 0.00,
        "valor_final": None,
        "status": "oficina"
    },
    {
        "placa": "TAP3G60",
        "modelo": "SPRINTER MERCEDES",
        "filial": "LDB",
        "fornecedor": "CONCESSIONARIA LONDRINA",
        "servico": "Inicialmente era problema de pane eletrica, mas foi diagnosticado que é problema de bomba e bico.",
        "valor_original": 0.00,
        "valor_final": None,
        "status": "oficina"
    },
    {
        "placa": "SEJ9J51",
        "modelo": "SPRINTER MERCEDES",
        "filial": "CGB",
        "fornecedor": "PEREIRA DIESEL",
        "servico": "Verificando sistema de arla, sexta marcha não entrando, veiculo muito lento, sem força e tambem ja verificar a bateria.",
        "valor_original": 0.00,
        "valor_final": None,
        "status": "oficina"
    },
    {
        "placa": "SEP8G12",
        "modelo": "FIAT STRADA",
        "filial": "CGB",
        "fornecedor": "AGUARDANDO AVALIAÇÃO",
        "servico": "Possivel pt, veiculo batida forte frontal em rodovia, amassou a frente/ motor e estourou airbags, aguardando chegar na filial cgb para verificação tecnica.",
        "valor_original": 0.00,
        "valor_final": None,
        "status": "pendente"
    },
    {
        "placa": "SDV8E51",
        "modelo": "SPRINTER MERCEDES",
        "filial": "CGB",
        "fornecedor": "OFICINA - MARCELO WILLIAM DAMACENO DIAS",
        "servico": "Veiculo esta com perca de força, ja foi trocado todos os filtros para originais e mesmo assim ainda apresenta mesmo problema. Piscando a luz da injeção e perdendo força.",
        "valor_original": 0.00,
        "valor_final": None,
        "status": "oficina"
    }
]

print("Adicionando registros...")
for base in orcamentos_iniciais:
    Orcamento.objects.create(**base)
print(f"{len(orcamentos_iniciais)} registros inseridos com sucesso!")
