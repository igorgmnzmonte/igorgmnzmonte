<a href="https://igorgmnzmonte.github.io/Portfolio/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="Igor Monte, estudante de Engenharia de Software no IFPB, em busca de estágio em front-end, back-end, full stack ou QA. João Pessoa, PB." src="assets/hero-dark.svg" width="100%">
  </picture>
</a>

<p>
  <a href="https://igorgmnzmonte.github.io/Portfolio/"><strong>Portfólio</strong></a> &nbsp;|&nbsp;
  <a href="https://linkedin.com/in/igorgmnzmonte"><strong>LinkedIn</strong></a> &nbsp;|&nbsp;
  <a href="mailto:igorgmnzmonte@gmail.com"><strong>igorgmnzmonte@gmail.com</strong></a>
</p>

Oi, me chamo Igor. Estudo Engenharia de Software no IFPB (3º período) e sou técnico em Comércio, então costumo olhar para um sistema pelos dois lados: o código e o processo de negócio que ele precisa resolver.

Hoje desenvolvo aplicações web com **TypeScript, Next.js e Python**, me importo com código limpo e com testes que realmente pegam bugs. Estou procurando estágio para trabalhar em um time ágil e construir software que vai para produção.

## O que estou fazendo agora

- **Pesquisador extensionista no InovaAF** (IFPB / FEESC), em formação para a equipe de Quality Assurance: planejamento de testes, automação e validação de requisitos.
- **Equipe de projetos da UniSigma Consultoria**, a empresa júnior do IFPB. Levanto requisitos com clientes reais, planejo entregas com Scrum e Kanban e também ajudo na prospecção.

## Projetos

### [SIRA](https://sira-jet.vercel.app) &nbsp;·&nbsp; reserva de salas e equipamentos do IFPB

`Next.js 16` `React 19` `TypeScript` `Supabase` `Tailwind CSS` `Vitest` `Playwright` `Vercel`

Aplicação full stack em produção para gerenciar os ativos acadêmicos do campus, com controle de acesso por papéis (RBAC), autenticação em dois fatores (TOTP) e reservas com hold temporário.

- Desenvolvi a **Central de Notificações** e o **Painel Administrativo de KPIs**, com agregações via RPCs no Postgres do Supabase, revalidação de cache e estado global com TanStack Query e Zustand.
- Pipeline de CI/CD com GitHub Actions e Husky, com testes unitários, BDD com Cucumber, E2E com Playwright e checagem de acessibilidade WCAG 2.2 AA.

[Acessar o SIRA](https://sira-jet.vercel.app) &nbsp;|&nbsp; [Repositório](https://github.com/igorgmnzmonte/SIRA)

### [GlyphGrab](https://igorgmnzmonte.github.io/glyphgrab/) &nbsp;·&nbsp; OCR de tela para acesso remoto

`Electron` `Node.js` `tesseract.js` `Wayland/X11` `GitHub Actions` `MIT`

App de bandeja open source para Windows e Linux que copia texto de qualquer área da tela via OCR. Feito para abas do Guacamole, VMs e consoles remotos onde o Ctrl+C está bloqueado: aperte Ctrl+Shift+X, arraste sobre o texto e cole.

- OCR 100% offline em inglês e português, sem nuvem e sem telemetria.
- Captura de tela por plataforma no Windows, Wayland (Hyprland, KDE, GNOME) e X11, em monitores com escalas diferentes.
- Electron endurecido (isolamento de contexto, sandbox), testes automatizados e pipeline no GitHub Actions que gera instalador, `.exe` portátil, AppImage e `.pacman` a cada release.

[Site do GlyphGrab](https://igorgmnzmonte.github.io/glyphgrab/) &nbsp;|&nbsp; [Repositório](https://github.com/igorgmnzmonte/glyphgrab) &nbsp;|&nbsp; [Baixar](https://github.com/igorgmnzmonte/glyphgrab/releases/latest)

### [WorthMyTime](https://igorgmnzmonte.github.io/WorthMyTime) &nbsp;·&nbsp; quanto do seu tempo custa uma compra

`HTML5` `CSS3` `JavaScript puro` `zero dependências`

Painel de educação financeira que converte preços, financiamentos e assinaturas em horas, dias ou meses de trabalho, a partir do seu salário e da sua escala real (5x2, 6x1, 12x36).

- Simulador de financiamento com juros compostos (Tabela Price), separando o custo do bem do custo dos juros.
- Comparação de poder de compra entre países e controle de assinaturas, tudo rodando no navegador.
- **Extensão para Chrome (v2.0)** que mostra o custo em tempo ao lado de cada preço na Amazon, Mercado Livre, Shopee e AliExpress.

[Usar o WorthMyTime](https://igorgmnzmonte.github.io/WorthMyTime) &nbsp;|&nbsp; [Repositório](https://github.com/igorgmnzmonte/WorthMyTime) &nbsp;|&nbsp; [Extensão](https://github.com/igorgmnzmonte/WorthMyTimeExtension)

### [Porygon Lab](https://github.com/Jose-Carlos-Abreu/porygon-lab) &nbsp;·&nbsp; Pokédex e montador de times

`Python` `Flask` `SQLAlchemy` `JavaScript` `HTML5/CSS3`

Primeiro projeto full stack, feito em equipe no 1º período. Arquitetura em camadas com Flask e SQLAlchemy, ingestão de dados via CSV, autenticação com rotas protegidas, favoritos e CRUD de times com validação de regras de negócio. Requisitos modelados com casos de uso em UML.

[Repositório](https://github.com/Jose-Carlos-Abreu/porygon-lab)

## Ferramentas

| | |
|---|---|
| **Linguagens** | <img src="https://skillicons.dev/icons?i=ts,js,py,java,html,css" height="40" alt="TypeScript, JavaScript, Python, Java, HTML5, CSS3"> |
| **Front-end e desktop** | <img src="https://skillicons.dev/icons?i=react,nextjs,tailwind,electron" height="40" alt="React, Next.js, Tailwind CSS, Electron"> &nbsp; TanStack Query, Zustand |
| **Back-end e dados** | <img src="https://skillicons.dev/icons?i=nodejs,supabase,postgres,flask,sqlite" height="40" alt="Node.js, Supabase, PostgreSQL, Flask, SQLite"> &nbsp; SQLAlchemy, REST APIs, RLS |
| **Testes e qualidade** | <img src="https://skillicons.dev/icons?i=vitest" height="40" alt="Vitest"> &nbsp; Playwright, Cucumber (BDD), Node Test Runner, ESLint, Prettier, WCAG 2.2 |
| **DevOps e rotina** | <img src="https://skillicons.dev/icons?i=git,github,githubactions,vercel,linux,vscode" height="40" alt="Git, GitHub, GitHub Actions, Vercel, Linux, VS Code"> &nbsp; Husky |

Também estudo engenharia de requisitos, banco de dados, POO com Java, estrutura de dados, redes, UML e gestão de processos de negócio.

## Trajetória

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trajetoria-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/trajetoria-light.svg">
  <img alt="Linha do tempo: estágio de atendimento na Dimex (08 a 12/2024), Técnico em Comércio (2024), jovem aprendiz na AeC, operação Mercado Livre (04 a 09/2025), equipe de projetos da UniSigma Consultoria (desde 07/2026) e pesquisador extensionista em QA no InovaAF (desde 11/2026)." src="assets/trajetoria-dark.svg" width="100%">
</picture>

Antes da programação, trabalhei com atendimento e suporte operacional, inclusive na logística reversa da operação Mercado Livre. Foi ali que aprendi a priorizar chamados, investigar problemas com calma e entender o que o usuário realmente precisa.

## Formação e certificados

- **Bacharelado em Engenharia de Software**, IFPB. 3º período, conclusão prevista para 2029.
- **Técnico em Comércio**, ECIT João Roberto Borges de Souza. Concluído em 2024.
- **Fundamentos de Python para Data Science** (64h), Data Science Academy. Aproveitamento de 93%.
- **Linux Essentials**, NDG / Cisco Networking Academy.
- Português nativo e inglês intermediário.

## Vamos conversar

Se você tem uma vaga de estágio, um projeto ou só quer trocar ideia sobre desenvolvimento e qualidade de software, me chama no [LinkedIn](https://linkedin.com/in/igorgmnzmonte) ou por [e-mail](mailto:igorgmnzmonte@gmail.com).
