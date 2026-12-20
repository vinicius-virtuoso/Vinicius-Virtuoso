<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,60:15803d,100:5eff9c&height=120&section=header" />

<h1 align="center">Oi, eu sou o Vinicius Virtuoso 👋</h1>

<p align="center">
  <img alt="Desenvolvedor Full Stack Júnior · TypeScript · NestJS · Next.js" src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&pause=1200&color=16A34A&center=true&vCenter=true&width=640&lines=Desenvolvedor+Full+Stack+J%C3%BAnior;TypeScript+%C2%B7+NestJS+%C2%B7+Next.js;APIs%2C+bancos+de+dados+e+integra%C3%A7%C3%B5es;Sistemas+internos+em+produ%C3%A7%C3%A3o" />
</p>

<p align="center">
  <a href="https://viniciusvirtuoso.com">Portfólio</a> ·
  <a href="https://www.linkedin.com/in/vinicius-virtuoso/">LinkedIn</a> ·
  <a href="https://viniciusvirtuoso.com/cv/curriculo-vinicius-virtuoso.pdf">Currículo</a>
</p>

<p align="center">
  <b>Buscando minha primeira vaga como Desenvolvedor Full Stack Júnior</b>, inclusive remota.
</p>

## 🙋 Sobre mim

Sou Assistente de TI no setor automotivo e estudante de Análise e Desenvolvimento de Sistemas. Além do suporte técnico, identifico problemas, proponho soluções e implemento sistemas internos, integrações e automações. Meu objetivo é migrar para uma posição de desenvolvimento Full Stack, onde eu possa me dedicar à construção e à evolução de aplicações.

## 🗂️ O que eu faço

| Área | Como atuo |
|---|---|
| **Backend** | APIs REST, autenticação JWT e OAuth, PostgreSQL, Redis e workers (em evolução) |
| **Frontend** | React e Next.js |
| **BI e integrações** | Power BI Embedded, sistemas fiscais, ERP e automações com n8n |
| **Infra** | Docker, Linux, Nginx e CI com GitHub Actions |

## 🧰 Stack

<p>
  <img src="https://skillicons.dev/icons?i=ts,nodejs,nestjs,nextjs,react,postgres,redis,docker,linux,git,github&perline=11" alt="Tecnologias" />
  <img height="48" src="https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logoColor=black" alt="Power BI" />
</p>

## 🧭 Como eu gosto de construir

- **Segurança desde o início:** hash de senha com Argon2, cookies httpOnly e validação de toda entrada.
- **Testes que dão confiança:** integração com banco real, não só mocks.
- **Decisões documentadas:** explico os trade-offs antes de mudar uma escolha técnica.
- **Dados em primeiro lugar:** em produção, prefiro backup e plano de recuperação antes de qualquer mudança arriscada.

## 📌 Projetos pessoais em destaque

### [Lumen](https://github.com/vinicius-virtuoso/Lumen) · [ver no ar](https://lumen.viniciusvirtuoso.com)

Portal onde administradores e gestores decidem quem vê cada relatório e acompanham as atualizações dos dados. A demonstração usa dados sintéticos.

<a href="https://lumen.viniciusvirtuoso.com">
  <img width="720" alt="Lumen: relatório com indicador e gráficos" src="https://raw.githubusercontent.com/vinicius-virtuoso/Lumen/main/docs/screenshots/relatorio.jpg" />
</a>

- **Acesso:** três papéis e permissão por grupo e individual, com auditoria de quem mudou o quê.
- **Sessão:** token de acesso de 15 minutos e renovação rotativa; reusar um token já girado revoga a sessão inteira.
- **Arquitetura:** monorepo (pnpm + Turborepo), Next.js 16 como BFF, API NestJS 11 e PostgreSQL 16.
- **Qualidade:** testes de integração com PostgreSQL real e CI que também sobe a API compilada.
- **Deploy:** Vercel, Render e Neon.

### [Stackmap](https://github.com/vinicius-virtuoso/stackmap) · [ver no ar](https://stackmap.viniciusvirtuoso.com)

Cada pessoa monta o próprio perfil técnico, escolhe tecnologias de um catálogo, define nível e experiência e publica tudo num endereço público (`/u/seu-nome`).

<a href="https://stackmap.viniciusvirtuoso.com">
  <img width="720" alt="Demonstração do Stackmap" src="https://raw.githubusercontent.com/vinicius-virtuoso/stackmap/main/docs/demo.gif" />
</a>

- **Arquitetura:** monorepo (pnpm + Turborepo) com front Next.js 16 e API NestJS separados, PostgreSQL com Drizzle e schemas zod compartilhados.
- **Segurança:** senhas com Argon2, cookies httpOnly, refresh token rotativo, rate limit e validação de toda entrada.
- **Qualidade:** testes de integração com PostgreSQL real e CI no GitHub Actions (typecheck, lint, testes e build).
- **Deploy:** Vercel, Render e Neon.

### Em andamento: Synapse

Plataforma multi-tenant de gerenciamento de projetos, começando pelo serviço de identidade (NestJS, Drizzle, Redis e BullMQ, com outbox transacional para o envio de e-mails). O código ainda é privado.

## 📈 Contribuições

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/vinicius-virtuoso/vinicius-virtuoso/output/puzzle-bobble-contribution-graph-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/vinicius-virtuoso/vinicius-virtuoso/output/puzzle-bobble-contribution-graph.svg">
  <img alt="Puzzle Bobble estourando meu gráfico de contribuições" src="https://raw.githubusercontent.com/vinicius-virtuoso/vinicius-virtuoso/output/puzzle-bobble-contribution-graph.svg">
</picture>

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,60:15803d,100:5eff9c&height=100&section=footer" />
