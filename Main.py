# Sistema de Orientação de Carreiras - Future Skills Lab
# Desenvolvido para Global Solution 2025.2

class Competencia:
    """Representa uma competência profissional"""
    def __init__(self, nome, nivel):
        self.nome = nome
        self.nivel = nivel  # 1 a 5

class Perfil:
    """Representa o perfil profissional de um usuário"""
    def __init__(self, nome):
        self.nome = nome
        self.competencias = {}
    
    def adicionar_competencia(self, competencia, nivel):
        self.competencias[competencia] = nivel
    
    def calcular_media(self):
        if not self.competencias:
            return 0
        return sum(self.competencias.values()) / len(self.competencias)

class Carreira:
    """Representa uma carreira profissional"""
    def __init__(self, nome, descricao, competencias_requeridas):
        self.nome = nome
        self.descricao = descricao
        self.competencias_requeridas = competencias_requeridas  # dicionário
    
    def calcular_compatibilidade(self, perfil):
        """Calcula % de compatibilidade entre perfil e carreira"""
        if not self.competencias_requeridas:
            return 0
        
        pontos = 0
        total = 0
        
        for comp, nivel_req in self.competencias_requeridas.items():
            nivel_perfil = perfil.competencias.get(comp, 0)
            pontos += min(nivel_perfil, nivel_req)
            total += nivel_req
        
        return (pontos / total * 100) if total > 0 else 0

class SistemaCarreiras:
    """Sistema principal de recomendação de carreiras"""
    def __init__(self):
        self.perfis = []
        self.carreiras = self._carregar_carreiras()
    
    def _carregar_carreiras(self):
        """Carrega as carreiras disponíveis no sistema"""
        return [
            Carreira(
                "Desenvolvedor de Software",
                "Criação de aplicações e sistemas",
                {"logica": 5, "criatividade": 3, "adaptabilidade": 4}
            ),
            Carreira(
                "Cientista de Dados",
                "Análise e interpretação de dados",
                {"logica": 5, "colaboracao": 3, "adaptabilidade": 4}
            ),
            Carreira(
                "Designer UX/UI",
                "Design de experiências digitais",
                {"criatividade": 5, "colaboracao": 4, "adaptabilidade": 3}
            ),
            Carreira(
                "Gerente de Projetos",
                "Coordenação de equipes e projetos",
                {"colaboracao": 5, "adaptabilidade": 5, "logica": 3}
            ),
            Carreira(
                "Analista de Segurança",
                "Proteção de sistemas e dados",
                {"logica": 5, "adaptabilidade": 4, "criatividade": 2}
            )
        ]
    
    def criar_perfil(self, nome):
        """Cria um novo perfil de usuário"""
        perfil = Perfil(nome)
        self.perfis.append(perfil)
        return perfil
    
    def recomendar_carreiras(self, perfil):
        """Gera recomendações de carreiras para um perfil"""
        recomendacoes = []
        
        for carreira in self.carreiras:
            compatibilidade = carreira.calcular_compatibilidade(perfil)
            recomendacoes.append((carreira, compatibilidade))
        
        # Ordena por compatibilidade (maior para menor)
        recomendacoes.sort(key=lambda x: x[1], reverse=True)
        return recomendacoes
    
    def sugerir_melhorias(self, perfil):
        """Sugere áreas de aprimoramento"""
        competencias_ordenadas = sorted(
            perfil.competencias.items(),
            key=lambda x: x[1]
        )
        
        melhorias = []
        for comp, nivel in competencias_ordenadas[:2]:  # 2 menores
            if nivel < 4:
                melhorias.append((comp, nivel))
        
        return melhorias

def menu_principal():
    """Exibe o menu principal do sistema"""
    print("\n" + "="*50)
    print("   SISTEMA DE ORIENTAÇÃO DE CARREIRAS")
    print("   Future Skills Lab")
    print("="*50)
    print("\n1. Criar novo perfil")
    print("2. Sair")
    print("-"*50)

def coletar_competencias():
    """Coleta as competências do usuário"""
    print("\nAvalie suas competências de 1 a 5:")
    print("(1 = Iniciante, 5 = Especialista)\n")
    
    competencias = ["logica", "criatividade", "colaboracao", "adaptabilidade"]
    niveis = {}
    
    for comp in competencias:
        while True:
            try:
                nivel = int(input(f"{comp.capitalize()}: "))
                if 1 <= nivel <= 5:
                    niveis[comp] = nivel
                    break
                else:
                    print("Digite um valor entre 1 e 5!")
            except ValueError:
                print("Digite um número válido!")
    
    return niveis

def exibir_recomendacoes(recomendacoes):
    """Exibe as recomendações de carreiras"""
    print("\n" + "="*50)
    print("   CARREIRAS RECOMENDADAS PARA VOCÊ")
    print("="*50)
    
    for i, (carreira, compatibilidade) in enumerate(recomendacoes[:3], 1):
        print(f"\n{i}. {carreira.nome}")
        print(f"   Compatibilidade: {compatibilidade:.1f}%")
        print(f"   {carreira.descricao}")

def exibir_melhorias(melhorias):
    """Exibe sugestões de melhoria"""
    if melhorias:
        print("\n" + "-"*50)
        print("   ÁREAS PARA DESENVOLVER")
        print("-"*50)
        for comp, nivel in melhorias:
            print(f"• {comp.capitalize()} (Nível atual: {nivel})")

def main():
    """Função principal do programa"""
    sistema = SistemaCarreiras()
    
    while True:
        menu_principal()
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            nome = input("\nDigite seu nome: ")
            perfil = sistema.criar_perfil(nome)
            
            niveis = coletar_competencias()
            for comp, nivel in niveis.items():
                perfil.adicionar_competencia(comp, nivel)
            
            recomendacoes = sistema.recomendar_carreiras(perfil)
            melhorias = sistema.sugerir_melhorias(perfil)
            
            exibir_recomendacoes(recomendacoes)
            exibir_melhorias(melhorias)
            
            input("\nPressione ENTER para continuar...")
            
        elif opcao == "2":
            print("\nObrigado por usar o sistema!")
            break
        else:
            print("\nOpção inválida!")

if __name__ == "__main__":
    main()