from django.shortcuts import render

cultivos = [
    {'id': 1, 'nombre': 'Tomate', 'tipo': 'fruto', 'descripcion': 'El tomate es una hortaliza muy consumida.'},
    {'id': 2, 'nombre': 'Lechuga', 'tipo': 'hoja', 'descripcion': 'La lechuga es ideal para ensaladas frescas.'},
    {'id': 3, 'nombre': 'Albahaca', 'tipo': 'hoja', 'descripcion': 'La albahaca es una hierba aromática usada en cocina.'},
    {'id': 4, 'nombre': 'Zanahoria', 'tipo': 'raiz', 'descripcion': 'La zanahoria es rica en vitamina A.'},
    {'id': 5, 'nombre': 'Cilantro', 'tipo': 'hoja', 'descripcion': 'El cilantro es muy usado en la cocina latinoamericana.'},
    {'id': 6, 'nombre': 'Pimiento', 'tipo': 'fruto', 'descripcion': 'El pimiento puede ser dulce o picante.'},
]

def listar_cultivos(request):
    termino = request.GET.get('buscar', '')
    tipo = request.GET.get('tipo', '')
    cultivo_filtrados = cultivos
    if termino:
        cultivo_filtrados = [c for c in cultivo_filtrados if termino.lower() in c['nombre'].lower()]
    if tipo:
        cultivo_filtrados = [c for c in cultivo_filtrados if c['tipo'] == tipo]

    contexto = {
        'titulo':'Mi huerto',
        'mensaje':'filtra los cultivos por nombre y tipo',
        'cultivos': cultivo_filtrados,
    }
    return render(request, 'cultivos/lista_cultivos.html', contexto)

def detalle_cultivo(request, nombre):
    # Definir cultivos como un diccionario con el nombre como clave
    cultivos = {
        'Tomate': {
            'tipo': 'fruto',
            'descripcion': 'Requiere sol directo y riego moderado, muy sensible al frío.',
            'siembra': 'Agosto-Octubre',
            'cosecha': 'Noviembre-Enero'
        },
        'Lechuga': {
            'tipo': 'hoja',
            'descripcion': 'Prefiere climas frescos, riego frecuente y suelo bien drenado.',
            'siembra': 'Septiembre-Noviembre',
            'cosecha': 'Noviembre-Marzo'
        },
        'Albahaca': {
            'tipo': 'hoja',
            'descripcion': 'Necesita sol pleno, riego regular y suelo fértil.',
            'siembra': 'Abril-Junio',
            'cosecha': 'Junio-Septiembre'
        }
    }

    cultivo = cultivos.get(nombre)
    if not cultivo:
        return render(request, 'cultivos/no_encontrado.html', {'nombre': nombre})

    contexto = {
        'nombre': nombre,
        'tipo': cultivo['tipo'],
        'descripcion': cultivo['descripcion'],
        'siembra': cultivo['siembra'],
        'cosecha': cultivo['cosecha']
    }
    return render(request, 'cultivos/detalle_cultivo.html', contexto)
    
    