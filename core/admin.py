from django.contrib import admin

#from .models import Post

# desabilitei para usar o AUTH_USER .. de custom usuario do app USUAROS
'''
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', '_autor', '_date') # o que sera mostrado na pagina de listar admins, la no /admin, ao clicar em users
    exclude = ['autor'] # para nao mostrar o campo autor na hora de cria o novo post


    def _autor(self, instance):
        #return f'{instance.autor.get_full_name()}'
        return f'{instance.autor.get_username()}'
    
    def _date(self, instance):
        return f'{instance.created_at.strftime("%d/%m/%Y %H:%M")}'
    
    # essa funcao faz so mente os posts, (qs) aparecerem somente os que forem criados pelo autor logado que esta olhando na maquian atual
    # def get_queryset(self, request):
    #    qs = super(PostAdmin, self).get_queryset(request)
    #    return qs.filter(autor=request.user)
    # nesse caso acima, foi uma sobrescrevida de metodo, poque o metodo get_queryset ja existe e funciona o padrao, se nao alterarmos ele 
    # do jeito acima, se nao escrever ele, o que vai rodar é o padrao

    def save_model(self, request, obj, form, change):
        obj.autor = request.user # aqui é para considerar o autor logado como o autor criador do post na hora de criar ele
        # ja que removermos a caixinha de selecionar o autor
        
        super().save_model(request, obj, form, change)

'''