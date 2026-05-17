# Principais RDBMS e Quando Usar cada um

RDBMS significa *Relational Database Management System* (Sistema de Gerenciamento de Banco de Dados Relacional).

## Exemplos Populares

### 1. SQLite
- **O que é:** Um banco de dados baseado em arquivo, que não requer um servidor separado.
- **Vantagens:** Extremamente leve, zero configuração, ótimo para desenvolvimento, testes e aplicativos móveis.
- **No Python:** Já vem nativo na biblioteca padrão (`import sqlite3`).

### 2. PostgreSQL
- **O que é:** Um dos bancos de dados de código aberto mais avançados e robustos.
- **Vantagens:** Suporte excelente para tipos de dados complexos, alta performance em sistemas grandes e extensibilidade.
- **Uso:** Recomendado para quase todos os projetos web em produção.

### 3. MySQL / MariaDB
- **O que é:** Muito popular, especialmente em ambientes PHP e infraestruturas web tradicionais.
- **Vantagens:** Simplicidade de uso e uma comunidade gigante.

### 4. Oracle e SQL Server
- **O que é:** Opções comerciais (pagas) focadas no mercado corporativo.
- **Vantagens:** Suporte dedicado e integração profunda com ecossistemas específicos (como o .NET no caso do SQL Server).

---

## Por que usar Bancos Relacionais?

1. **Integridade de Dados:** Através de restrições (constraints) e chaves, garantem que os dados sejam consistentes.
2. **ACID:** Garantem transações seguras (Atomicidade, Consistência, Isolamento e Durabilidade).
3. **Escalabilidade:** Embora bancos NoSQL escalem horizontalmente com mais facilidade, bancos relacionais modernos suportam volumes massivos de dados com excelente performance.
