# Guilherme Yoshizawa - 11222102064
# Gustavo Yoshizawa - 11222101383
# Victor Nogueira - 11222100530
# Vitor Leon - 11222100326

from pymongo import MongoClient
from datetime import datetime

try:
    cliente = MongoClient('localhost', 27017)
    banco = cliente['restaurante_db']
    restaurantes = banco['restaurantes']
    cliente.admin.command('ping')
    print("Conectado ao MongoDB com sucesso!")
except Exception as e:
    print(f"Erro ao conectar com MongoDB: {e}")
    exit()

def incluir_restaurante():
    print("\nINCLUIR NOVO RESTAURANTE")
    nome = input("Nome: ").strip()
    
    if not nome:
        print("Nome não pode estar vazio!")
        return
        
    endereco = input("Endereço: ").strip()
    categoria = input("Categoria: ").strip()
    
    if restaurantes.find_one({"nome": nome}):
        print("Restaurante com este nome já existe!")
        return
    
    dados = {
        "nome": nome,
        "endereco": endereco,
        "categoria": categoria,
        "avaliacoes": []
    }
    
    try:
        restaurantes.insert_one(dados)
        print("Restaurante incluído com sucesso!")
    except Exception as e:
        print(f"Erro ao incluir restaurante: {e}")

def consultar_restaurantes():
    print("\nTODOS OS RESTAURANTES")
    try:
        todos = list(restaurantes.find())
        
        if not todos:
            print("Nenhum restaurante cadastrado!")
            return
        
        for restaurante in todos:
            print(f"\nNome: {restaurante.get('nome', 'N/A')}")
            print(f"Endereço: {restaurante.get('endereco', 'N/A')}")
            print(f"Categoria: {restaurante.get('categoria', 'N/A')}")
            
            avaliacoes = restaurante.get('avaliacoes', [])
            if avaliacoes:
                print(f"Número de avaliações: {len(avaliacoes)}")
                total = sum(avaliacao.get('nota', 0) for avaliacao in avaliacoes)
                media = total / len(avaliacoes)
                print(f"Média: {media:.1f}")
            else:
                print("Sem avaliações")
            print("=" * 40)
    except Exception as e:
        print(f"Erro ao consultar restaurantes: {e}")

def alterar_restaurante():
    print("\nALTERAR DADOS DO RESTAURANTE")
    nome = input("Nome do restaurante para alterar: ").strip()
    
    if not nome:
        print("Nome não pode estar vazio!")
        return
    
    try:
        restaurante = restaurantes.find_one({"nome": nome})
        if not restaurante:
            print("Restaurante não encontrado!")
            return
        
        print(f"Restaurante encontrado: {restaurante['nome']}")
        
        novo_nome = input("Novo nome (Enter para manter): ").strip()
        novo_endereco = input("Novo endereço (Enter para manter): ").strip()
        nova_categoria = input("Nova categoria (Enter para manter): ").strip()
        
        novo_nome = novo_nome if novo_nome else restaurante['nome']
        novo_endereco = novo_endereco if novo_endereco else restaurante['endereco']
        nova_categoria = nova_categoria if nova_categoria else restaurante['categoria']
        
        if novo_nome != restaurante['nome'] and restaurantes.find_one({"nome": novo_nome}):
            print("Já existe um restaurante com esse nome!")
            return
        
        restaurantes.update_one(
            {"nome": nome},
            {"$set": {
                "nome": novo_nome,
                "endereco": novo_endereco,
                "categoria": nova_categoria
            }}
        )
        print("Restaurante alterado com sucesso!")
    except Exception as e:
        print(f"Erro ao alterar restaurante: {e}")

def excluir_restaurante():
    print("\nEXCLUIR RESTAURANTE")
    nome = input("Nome do restaurante para excluir: ").strip()
    
    if not nome:
        print("Nome não pode estar vazio!")
        return
    
    try:
        restaurante = restaurantes.find_one({"nome": nome})
        if not restaurante:
            print("Restaurante não encontrado!")
            return
        
        print(f"Restaurante: {restaurante['nome']}")
        print(f"Endereço: {restaurante.get('endereco', 'N/A')}")
        print(f"Categoria: {restaurante.get('categoria', 'N/A')}")
        
        confirma = input("Tem certeza? (s/n): ").lower().strip()
        if confirma in ['s', 'sim']:
            restaurantes.delete_one({"nome": nome})
            print("Restaurante excluído!")
        else:
            print("Exclusão cancelada.")
    except Exception as e:
        print(f"Erro ao excluir restaurante: {e}")

def incluir_avaliacao():
    print("\nINCLUIR AVALIAÇÃO")
    
    try:
        todos = list(restaurantes.find())
        if not todos:
            print("Nenhum restaurante cadastrado!")
            return
            
        print("Restaurantes disponíveis:")
        for restaurante in todos:
            print(f"- {restaurante.get('nome', 'N/A')}")
        
        nome_restaurante = input("\nNome do restaurante: ").strip()
        if not nome_restaurante:
            print("Nome não pode estar vazio!")
            return
        
        restaurante = restaurantes.find_one({"nome": nome_restaurante})
        if not restaurante:
            print("Restaurante não encontrado!")
            return
        
        nome_cliente = input("Seu nome: ").strip()
        if not nome_cliente:
            print("Nome do cliente não pode estar vazio!")
            return
        
        while True:
            try:
                nota = float(input("Nota (1 a 5): "))
                if 1 <= nota <= 5:
                    break
                else:
                    print("Nota deve ser entre 1 e 5!")
            except ValueError:
                print("Digite um número válido!")
        
        comentario = input("Comentário: ").strip()
        data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")
        
        avaliacao = {
            "nome_cliente": nome_cliente,
            "nota": nota,
            "comentario": comentario,
            "data": data_atual
        }
        
        restaurantes.update_one(
            {"nome": nome_restaurante},
            {"$push": {"avaliacoes": avaliacao}}
        )
        print("Avaliação incluída com sucesso!")
    except Exception as e:
        print(f"Erro ao incluir avaliação: {e}")

def consultar_avaliacoes():
    print("\nCONSULTAR AVALIAÇÕES")
    
    try:
        todos = list(restaurantes.find())
        if not todos:
            print("Nenhum restaurante cadastrado!")
            return
            
        print("Restaurantes disponíveis:")
        for restaurante in todos:
            print(f"- {restaurante.get('nome', 'N/A')}")
        
        nome_restaurante = input("\nNome do restaurante: ").strip()
        if not nome_restaurante:
            print("Nome não pode estar vazio!")
            return
        
        restaurante = restaurantes.find_one({"nome": nome_restaurante})
        if not restaurante:
            print("Restaurante não encontrado!")
            return
        
        avaliacoes = restaurante.get('avaliacoes', [])
        
        if not avaliacoes:
            print("Este restaurante não tem avaliações.")
        else:
            print(f"\nAVALIAÇÕES DE {nome_restaurante}")
            print(f"Total: {len(avaliacoes)} avaliações")
            
            for i, avaliacao in enumerate(avaliacoes, 1):
                print(f"\nAvaliação {i}:")
                print(f"Cliente: {avaliacao.get('nome_cliente', 'N/A')}")
                print(f"Nota: {avaliacao.get('nota', 0)}/5")
                print(f"Comentário: {avaliacao.get('comentario', 'N/A')}")
                print(f"Data: {avaliacao.get('data', 'N/A')}")
                print("=" * 30)
    except Exception as e:
        print(f"Erro ao consultar avaliações: {e}")

def alterar_avaliacao():
    print("\nALTERAR AVALIAÇÃO")
    
    try:
        todos = list(restaurantes.find())
        if not todos:
            print("Nenhum restaurante cadastrado!")
            return
            
        print("Restaurantes disponíveis:")
        for restaurante in todos:
            print(f"- {restaurante.get('nome', 'N/A')}")
        
        nome_restaurante = input("\nNome do restaurante: ").strip()
        if not nome_restaurante:
            print("Nome não pode estar vazio!")
            return
        
        restaurante = restaurantes.find_one({"nome": nome_restaurante})
        if not restaurante:
            print("Restaurante não encontrado!")
            return
        
        avaliacoes = restaurante.get('avaliacoes', [])
        
        if not avaliacoes:
            print("Este restaurante não tem avaliações.")
            return
        
        print("\nAvaliações:")
        for i, avaliacao in enumerate(avaliacoes, 1):
            print(f"{i}. {avaliacao.get('nome_cliente', 'N/A')} - Nota: {avaliacao.get('nota', 0)}/5")
        
        try:
            numero = int(input("\nNúmero da avaliação para alterar: ")) - 1
            if numero < 0 or numero >= len(avaliacoes):
                print("Número inválido!")
                return
        except ValueError:
            print("Digite um número válido!")
            return
        
        avaliacao = avaliacoes[numero]
        print(f"\nAvaliação atual:")
        print(f"Cliente: {avaliacao.get('nome_cliente', 'N/A')}")
        print(f"Nota: {avaliacao.get('nota', 0)}/5")
        print(f"Comentário: {avaliacao.get('comentario', 'N/A')}")
        
        novo_nome = input("\nNovo nome (Enter para manter): ").strip()
        if novo_nome:
            avaliacoes[numero]['nome_cliente'] = novo_nome
        
        while True:
            nova_nota = input("Nova nota (Enter para manter): ").strip()
            if not nova_nota:
                break
            try:
                nota = float(nova_nota)
                if 1 <= nota <= 5:
                    avaliacoes[numero]['nota'] = nota
                    break
                else:
                    print("Nota deve ser entre 1 e 5!")
            except ValueError:
                print("Digite um número válido!")
        
        novo_comentario = input("Novo comentário (Enter para manter): ").strip()
        if novo_comentario:
            avaliacoes[numero]['comentario'] = novo_comentario
        
        avaliacoes[numero]['data'] = datetime.now().strftime("%d/%m/%Y %H:%M")
        
        restaurantes.update_one(
            {"nome": nome_restaurante},
            {"$set": {"avaliacoes": avaliacoes}}
        )
        print("Avaliação alterada com sucesso!")
    except Exception as e:
        print(f"Erro ao alterar avaliação: {e}")

def excluir_avaliacao():
    print("\nEXCLUIR AVALIAÇÃO")
    
    try:
        todos = list(restaurantes.find())
        if not todos:
            print("Nenhum restaurante cadastrado!")
            return
            
        print("Restaurantes disponíveis:")
        for restaurante in todos:
            print(f"- {restaurante.get('nome', 'N/A')}")
        
        nome_restaurante = input("\nNome do restaurante: ").strip()
        if not nome_restaurante:
            print("Nome não pode estar vazio!")
            return
        
        restaurante = restaurantes.find_one({"nome": nome_restaurante})
        if not restaurante:
            print("Restaurante não encontrado!")
            return
        
        avaliacoes = restaurante.get('avaliacoes', [])
        
        if not avaliacoes:
            print("Este restaurante não tem avaliações.")
            return
        
        print("\nAvaliações:")
        for i, avaliacao in enumerate(avaliacoes, 1):
            print(f"{i}. {avaliacao.get('nome_cliente', 'N/A')} - Nota: {avaliacao.get('nota', 0)}/5")
        
        try:
            numero = int(input("\nNúmero da avaliação para excluir: ")) - 1
            if numero < 0 or numero >= len(avaliacoes):
                print("Número inválido!")
                return
        except ValueError:
            print("Digite um número válido!")
            return
        
        avaliacao = avaliacoes[numero]
        print(f"\nAvaliação a ser excluída:")
        print(f"Cliente: {avaliacao.get('nome_cliente', 'N/A')}")
        print(f"Nota: {avaliacao.get('nota', 0)}/5")
        print(f"Comentário: {avaliacao.get('comentario', 'N/A')}")
        
        confirma = input("\nTem certeza? (s/n): ").lower().strip()
        if confirma in ['s', 'sim']:
            avaliacoes.pop(numero)
            restaurantes.update_one(
                {"nome": nome_restaurante},
                {"$set": {"avaliacoes": avaliacoes}}
            )
            print("Avaliação excluída!")
        else:
            print("Exclusão cancelada.")
    except Exception as e:
        print(f"Erro ao excluir avaliação: {e}")

def consultar_medias():
    print("\nMÉDIA DAS AVALIAÇÕES")
    
    try:
        todos = list(restaurantes.find())
        if not todos:
            print("Nenhum restaurante cadastrado!")
            return
        
        lista_medias = []
        for restaurante in todos:
            nome = restaurante.get('nome', 'N/A')
            avaliacoes = restaurante.get('avaliacoes', [])
            
            if avaliacoes:
                total = sum(avaliacao.get('nota', 0) for avaliacao in avaliacoes)
                media = total / len(avaliacoes)
                lista_medias.append({
                    'nome': nome,
                    'media': media,
                    'total': len(avaliacoes)
                })
            else:
                lista_medias.append({
                    'nome': nome,
                    'media': 0,
                    'total': 0
                })
        
        lista_medias.sort(key=lambda x: x['media'], reverse=True)
        
        print("\nRESULTADOS (ordenados por média):")
        for i, restaurante in enumerate(lista_medias, 1):
            print(f"{i}. {restaurante['nome']}")
            if restaurante['total'] > 0:
                print(f"   Média: {restaurante['media']:.1f}/5")
                print(f"   Total de avaliações: {restaurante['total']}")
            else:
                print("   Sem avaliações")
            print("=" * 30)
    except Exception as e:
        print(f"Erro ao consultar médias: {e}")

def menu():
    while True:
        print("\n" + "="*50)
        print("SISTEMA DE RESTAURANTES")
        print("="*50)
        print("1. Incluir restaurante")
        print("2. Consultar restaurantes")
        print("3. Alterar restaurante")
        print("4. Excluir restaurante")
        print("5. Incluir avaliação")
        print("6. Consultar avaliações")
        print("7. Alterar avaliação")
        print("8. Excluir avaliação")
        print("9. Consultar médias")
        print("10. Sair")
        print("="*50)
        
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == '1':
            incluir_restaurante()
        elif opcao == '2':
            consultar_restaurantes()
        elif opcao == '3':
            alterar_restaurante()
        elif opcao == '4':
            excluir_restaurante()
        elif opcao == '5':
            incluir_avaliacao()
        elif opcao == '6':
            consultar_avaliacoes()
        elif opcao == '7':
            alterar_avaliacao()
        elif opcao == '8':
            excluir_avaliacao()
        elif opcao == '9':
            consultar_medias()
        elif opcao == '10':
            print("\nSaindo... Tchau!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()