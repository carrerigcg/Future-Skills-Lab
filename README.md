# Sistema de Orientação de Carreiras - Future Skills Lab

# integrantes: 
- Guilherme Carreri Giampietro - RM: 565676
- Arthur Souza Matos Dias - RM : 566068

## 📋 Descrição do Projeto

Sistema desenvolvido em Python para ajudar profissionais a identificarem carreiras adequadas ao seu perfil de competências. O programa analisa habilidades técnicas e comportamentais e recomenda as melhores opções de carreira, além de sugerir áreas para desenvolvimento.

**Propósito:** Conectar lógica de programação ao desenvolvimento profissional, preparando pessoas para o trabalho do futuro através de recomendações personalizadas baseadas em competências.

## 🎯 Funcionalidades

- Cadastro de perfil profissional
- Avaliação de competências (lógica, criatividade, colaboração, adaptabilidade)
- Análise de compatibilidade com carreiras
- Recomendações personalizadas
- Sugestões de áreas para aprimoramento

## 🚀 Como Executar

### Requisitos
- Python 3.6 ou superior

### Instruções

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/sistema-carreiras.git
cd sistema-carreiras
```

2. Execute o programa:
```bash
python main.py
```

3. Siga as instruções no menu interativo

## 📁 Estrutura do Projeto

```
sistema-carreiras/
│
├── main.py          # Arquivo principal com todas as classes e lógica
└── README.md        # Documentação do projeto
```

## 🏗️ Estrutura de Classes

### Classe `Competencia`
Representa uma competência profissional com nome e nível.

### Classe `Perfil`
Armazena informações do usuário e suas competências.
- **Atributos:** nome, competencias (dicionário)
- **Métodos:** adicionar_competencia(), calcular_media()

### Classe `Carreira`
Representa uma carreira profissional.
- **Atributos:** nome, descricao, competencias_requeridas (dicionário)
- **Métodos:** calcular_compatibilidade()

### Classe `SistemaCarreiras`
Sistema principal que gerencia perfis e recomendações.
- **Atributos:** perfis (lista), carreiras (lista)
- **Métodos:** criar_perfil(), recomendar_carreiras(), sugerir_melhorias()

## 💡 Como Funciona

1. O usuário cria um perfil informando seu nome
2. Avalia suas competências de 1 a 5
3. O sistema calcula a compatibilidade com cada carreira
4. Apresenta as 3 carreiras mais compatíveis
5. Sugere áreas para desenvolvimento

## 🎓 Carreiras Disponíveis

- Desenvolvedor de Software
- Cientista de Dados
- Designer UX/UI
- Gerente de Projetos
- Analista de Segurança

## 📊 Exemplo de Uso

```
Digite seu nome: João Silva

Avalie suas competências de 1 a 5:
Lógica: 4
Criatividade: 3
Colaboração: 4
Adaptabilidade: 5

CARREIRAS RECOMENDADAS:
1. Cientista de Dados (Compatibilidade: 92%)
2. Desenvolvedor de Software (Compatibilidade: 87%)
3. Gerente de Projetos (Compatibilidade: 85%)

ÁREAS PARA DESENVOLVER:
• Criatividade (Nível atual: 3)
```

## 🛠️ Tecnologias Utilizadas

- Python 3
- Programação Orientada a Objetos
- Estruturas de dados: listas, tuplas e dicionários
- Interface CLI (Command Line Interface)

## 👨‍💻 Desenvolvimento

Projeto desenvolvido para a Global Solution 2025.2 - Future at Work
- **Disciplina:** Pensamento Computacional e Automação com Python
- **Instituição:** FIAP
- **Curso:** Ciência da Computação - 1º ano

## 📝 Observações

- Código documentado e organizado
- Uso de boas práticas de programação
- Interface simples e intuitiva
- Algoritmo de compatibilidade baseado em matching de competências

---

**Desenvolvido com 💙 para ajudar profissionais a encontrarem seu caminho no futuro do trabalho**