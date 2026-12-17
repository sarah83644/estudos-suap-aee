from .models import PEI, Estudante, ItemPEI
from .exceptions import PEIAprovado, PEIInexistente, ItemInexistente
from django.core.exceptions import ObjectDoesNotExist

class PEIServices:
    @staticmethod
    def listar_peis():
        return PEI.objects.all()

    @staticmethod
    def aprovar_pei(pei_id: int, estudante: Estudante):
        estudante_pei = PEI.objects.filter(id=pei_id, estudante=estudante).first()
        if not estudante_pei:
            raise ObjectDoesNotExist("Esse estudante ainda não possui plano de educação")
        if estudante_pei.status == "Aprovado":
            raise PEIAprovado("O estudante já possui um plano aprovado.") 
        p = PEI.objects.filter(id=pei_id).first()
        if not p:
            raise PEIInexistente("Plano inexistente") # exceção provisória
        # passando de toda essa validação, pei pode ser aprovado
        p.status = "Aprovado"
        p.save()
        return f"Plano aprovado com sucesso!"

    @staticmethod
    def editar_item_pei(item_id: int, descricao: str, prazo: str, estudante: Estudante):
        estudante_pei = PEI.objects.filter(estudante=estudante).first()
        if not estudante_pei:
            raise ObjectDoesNotExist("Esse estudante ainda não possui plano de educação")
        if estudante_pei.status == "Aprovado":
            # cria um novo PEI com o rascunho
            nova_versao = estudante_pei.versao + 1
            rascunho_pei = PEI(estudante=estudante, status="Rascunho", versao=nova_versao)
            rascunho_pei.save()
            itens_pei = ItemPEI.objects.filter(id=item_id, pei=estudante_pei)
            for it in itens_pei:
                i = ItemPEI(pei=rascunho_pei, descricao=it.descricao, prazo=it.prazo)
                i.save()
            raise PEIAprovado("Não é possível editar um plano já aprovado. Criando rascunho...") 
        item = ItemPEI.objects.filter(id=item_id, pei=estudante_pei).first()
        if not item:
            raise ItemInexistente("Item inexistente")
        # nao sei como verificar o formato da data
        item.descricao = descricao
        item.prazo = prazo
        item.save()
        return f"Plano editado com sucesso!"

    @staticmethod
    def criar_pei(estudante: Estudante):
        pei = PEI(estudante=estudante, status="Rascunho", versao=1)
        pei.save()
        return pei


    @staticmethod
    def criar_item_pei(descricao: str, prazo: str, estudante: Estudante):
        pei = PEI.objects.filter(estudante=estudante, status="Rascunho").first()
        if not pei:
            pei = PEIServices.criar_pei(estudante)
        item = ItemPEI(pei=pei, descricao=descricao, prazo=prazo)
        item.save()
        return item

class EstudanteService:
    @staticmethod
    def buscar_estudante_por_id(estudante_id: int):
        pass