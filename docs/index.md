# Intern Manager Pro

[![Release](https://img.shields.io/badge/Release-v3.1.1-005A9E?style=flat-square)](https://github.com/mellornm/Intern-Manager/releases)
[![Interface](https://img.shields.io/badge/Interface-Web_NiceGUI-005A9E?style=flat-square)](https://nicegui.io/)
[![License](https://img.shields.io/badge/License-MIT-gray?style=flat-square)](https://github.com/mellornm/Intern-Manager/blob/main/LICENSE)

---

**Sistema web de gestão acadêmica focado no acompanhamento de estágios supervisionados.**

O **Intern Manager Pro** foi desenvolvido para solucionar a fragmentação de dados no acompanhamento de discentes. A aplicação centraliza cadastros, locais de estágio, documentos obrigatórios, avaliações e auditorias de campo em uma interface web responsiva para desktop, tablet e celular.

![Visão Geral do Dashboard](assets/screenshots/dashboard_hero.png){ align=center style="border: 1px solid #e1e4e8; border-radius: 6px; margin-top: 20px; margin-bottom: 20px; width: 100%" }

## Funcionalidades do Sistema

### 1. Dashboard Interativo
Painel inicial com visão consolidada do programa de estágios.

* **Indicadores (KPIs):** Cards clicáveis com *drill-down* para filtrar instantaneamente a lista de estagiários.
* **Análises Visuais:** Gráficos de taxa de alocação em campo e conformidade documental.

### 2. Gestão de Discentes e Locais de Estágio
Módulo central para cadastro e acompanhamento da jornada acadêmica dos estagiários e dos campos de prática.

* **Indicadores de Prazo:** Alertas visuais para contratos próximos do vencimento, status ativo/inativo e progresso temporal do estágio.
* **Comunicação Direta:** Atalhos integrados para WhatsApp e E-mail diretamente na ficha ou dossiê do aluno.
* **Dossiê 360° (Quick View):** Visão rápida com métricas, documentos, notas, reuniões, visitas e ocorrências em um só lugar.
* **Locais de Estágio:** Controle de clínicas, hospitais e laboratórios com supervisores locais e filtro de ocupação.

### 3. Supervisão, Visitas e Calendário
Ferramenta de auditoria e planejamento para supervisores acadêmicos.

* **Calendário de Supervisão:** Visão mensal integrada de reuniões individuais/coletivas e visitas técnicas agendadas.
* **Registro de Evidências:** Upload e armazenamento de fotos de visitas com sanitização automática de nomes de arquivo e visualização em galeria.
* **Ocorrências e Anexos:** Registro de observações pedagógicas com marcação de intercorrência e anexo de documentos.

### 4. Controle Documental e Avaliações
Gestão de conformidade e cálculo automatizado de notas.

* **Operações em Massa:** Aprovação coletiva de documentos obrigatórios e registro de reuniões em lote para múltiplos estagiários selecionados.
* **Critérios Ponderados:** Cadastro de critérios de avaliação com pesos configuráveis e cálculo automático da média final (nota mínima de aprovação 6,0).

### 5. Geração de Relatórios e Backups
Compilação automatizada de dados para formalização do estágio e auditoria.

* **Exportação em Lote (ZIP):** Geração simultânea de múltiplos relatórios individuais em PDF compactados em arquivo `.zip`.
* **Planilha Excel e Importação CSV:** Exportação completa da base de dados em `.xlsx` e importação/atualização em massa via `.csv`.
* **Personalização e Backup:** Configuração de instituição, coordenador, cidade/UF, logotipo para os PDFs e download de cópia de segurança do banco SQLite.

---

## Stack Tecnológico

| Componente | Tecnologia | Função |
| :--- | :--- | :--- |
| **Linguagem** | Python 3.13+ | Core da aplicação. |
| **Interface Web** | NiceGUI (Quasar / Tailwind) | UI web responsiva e reativa. |
| **ORM & Migrações** | SQLAlchemy 2.0 + Alembic | Persistência relacional e evolução de schema. |
| **Banco de Dados** | SQLite 3 (WAL) | Armazenamento local com suporte a concorrência. |
| **Relatórios** | ReportLab | Engine de geração de relatórios em PDF. |
| **Planilhas** | OpenPyXL | Exportação da base de dados para Excel. |

---

<p align="center">
  <small>&copy; 2026 Rodrigo Noronha de Mello - Documentação Oficial</small>
</p>
