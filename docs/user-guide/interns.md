# Cadastro e Gestão de Discentes

O módulo de **Estagiários** (`/interns`) é o núcleo do sistema. Aqui você centraliza as informações contratuais, documentais e acadêmicas de cada discente.

![Lista de Discentes](../assets/screenshots/main_list.png){ align=center style="border: 1px solid #e1e4e8; border-radius: 6px; margin-bottom: 20px; width: 100%" }

## Fluxo de Cadastro

Para registrar um novo estagiário no sistema:

1. Clique no botão **Novo Estagiário**.
2. Preencha os dados principais:
   * **Identificação:** Nome completo, número de matrícula, e-mail, telefone e status (Ativo/Inativo).
   * **Vigência:** Datas de início e término, dias e horários de estágio.
   * **Alocação:** Selecione o local de estágio (*Venue*) ou deixe sem alocação inicial.
3. Salve o registro. Os documentos obrigatórios padrão são criados automaticamente.

![Formulário de Cadastro](../assets/screenshots/intern_form.png){ align=center style="border: 1px solid #e1e4e8; border-radius: 6px; margin-bottom: 20px; width: 80%" }

## Ações Rápidas e Dossiê 360°

Cada linha ou cartão de estagiário oferece acesso rápido a todos os módulos vinculados:

* **Dossiê 360° (Quick View):** Visão consolidada com métricas, progresso temporal, atalhos de contato (WhatsApp/E-mail) e resumo de pendências.
* **Lançar Notas:** Registro de avaliações por critérios ponderados com cálculo automático da média em tempo real.
* **Documentos:** Gestão individual do status de entrega e aprovação dos documentos obrigatórios.
* **Reuniões e Visitas Técnicas:** Histórico de supervisões e evidências de campo.
* **Observações:** Registro de anotações pedagógicas, ocorrências e anexos.
* **Relatório Final (PDF):** Geração direta do relatório individual para download.

![Ações do Menu](../assets/screenshots/context_menu.png){ align=center style="border: 1px solid #e1e4e8; border-radius: 6px; margin-bottom: 20px; width: 50%" }

## Operações em Lote e Importação

* **Seleção Múltipla:** Ao marcar um ou mais estagiários na lista, a barra de ações em lote é exibida para **Aprovar Documento** coletivamente ou gerar **Relatórios (ZIP)**.
* **Reunião Coletiva:** Registre uma mesma reunião de supervisão para múltiplos discentes simultaneamente.
* **Dados & Relatórios:** Menu dedicado para **Importar CSV** (cadastro/atualização em massa), **Exportar Base (Excel)** e **Exportar Relatórios (ZIP)**.

!!! info "Filtros Inteligentes"
    Você pode filtrar a listagem por busca textual, status do estagiário (Ativo/Inativo), local de estágio, status documental ou situação de vencimento do contrato.
