# Visitas Técnicas e Evidências

Este módulo permite o registro formal das supervisões diretas realizadas nos campos de estágio, além do acompanhamento integrado no **Calendário de Supervisão** (`/calendar`).

## Registro de Campo

Ao realizar uma visita técnica:

1. Na lista de **Estagiários**, abra o módulo de **Visitas Técnicas** do discente desejado.
2. Informe a data da visita e as observações pertinentes ao desempenho do discente no local.
3. Utilize o upload de **Foto** para anexar uma evidência visual da visita.

![Módulo de Visitas](../assets/screenshots/visits_list.png){ align=center style="border: 1px solid #e1e4e8; border-radius: 6px; margin-bottom: 20px; width: 100%" }

### Gestão de Fotos

O sistema gerencia os arquivos de imagem de forma automática:

* As fotos enviadas são salvas em `data/photos/` com nomes sanitizados (data, nome do aluno e local) para evitar conflitos e problemas de codificação.
* As evidências podem ser visualizadas diretamente na interface web ou na página de detalhes do estagiário.
* A exclusão de um registro de visita remove o arquivo de imagem associado, mantendo o armazenamento limpo.

## Operações em Massa e Exportação

Na página **Estagiários**, o menu **Dados & Relatórios** e a barra de seleção múltipla permitem agilizar rotinas de auditoria:

1. Selecione os estagiários desejados na lista (ou use o menu **Dados & Relatórios** no topo).
2. Exporte os **Relatórios (ZIP)** em lote ou a **Base completa em Excel (.xlsx)** para envio e conferência.

![Exportação e Operações em Lote](../assets/screenshots/batch_export.png){ align=center style="border: 1px solid #e1e4e8; border-radius: 6px; margin-bottom: 20px; width: 80%" }
