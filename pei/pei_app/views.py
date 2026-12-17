from django.shortcuts import render
from django.views import View
from .services import PEIServices, EstudanteService
from .forms import FormsItemPEI

class ListarPEIsView(View):
    def get(self, request):
        peis = PEIServices.listar_peis()
        return render(request, 'templates/index.html', {'peis' : peis})

class CriarPEIsView(View):
    def get(self, request):
        pass
        
    def post(self, request):
        pass

class CriarItemPEI(View):
    def get(self, request):
        pass

    def post(self, request):
        form = FormsItemPEI(request.POST)
        estudante = EstudanteService.buscar_estudante_por_id(request.estudante_id)
        item = PEIServices.criar_item_pei(form.descricao, form.prazo, estudante)
        pass