# App de Comissionamento: protótipo PWA (v0.1.0)

O app web abre no celular e no tablet e funciona sem internet. Ele segue o Plano de Comissionamento TEG-0000-COM-PG-PNT-0001 R04.
Nesta versão, os dados ficam salvos no próprio aparelho (IndexedDB). A ligação com o SharePoint da empresa está preparada, mas ainda não está ativa.

## Arquivos
| Arquivo | Para que serve |
| --- | --- |
| `app.html` | Código do app (telas, regras, armazenamento). É o único arquivo que a IA edita no dia a dia. |
| `index.html` | Versão instalável, gerada por `python3 build.py` a partir de `app.html`. |
| `manifest.webmanifest`, `icon.svg` | Permitem "Adicionar à tela inicial" no celular e no tablet. |
| `sw.js` | Guarda o app no aparelho para abrir sem internet. |
| `.github/workflows/pages.yml` | Publica o app no GitHub Pages a cada mudança aprovada. |

## O que já funciona
- Cadastro de TAGs agrupados por Sistema › Subsistema, com cor de custódia e fase atual.
- Protocolos criados a partir de modelos. Cada item recebe OK, Não OK ou N/A, com medições (o resultado é sugerido pelos limites), observação e foto (comprimida e com data, hora e autor gravados na imagem).
- Assinaturas de execução, verificação e aprovação. Cada uma grava nome, papel, data e hora e um código SHA-256 do conteúdo do protocolo.
- Regras do procedimento: R08 (quem aprova em cada fase), R09 (só aprova sem pendência aberta), R10 (liberação para a fase C), R04 (categorias A/B/M, e M exige o nº de alteração de escopo) e R13 (troca de custódia com quem entrega e quem recebe).
- Pendências com fotos e tratativa: Aberta → Corrigida → Fechada.
- Relatório do protocolo pronto para imprimir ou salvar em PDF, e exportação de todos os dados em JSON.
- Importação dos modelos de protocolo no formato padrão (veja abaixo).

## Formato padrão dos modelos de protocolo
```json
{
  "codigo": "PC-CFTV-TEL-B", "titulo": "CFTV · Completação", "versao": "1",
  "tipoEquipamento": "CFTV", "disciplina": "Telecom", "fase": "B",
  "secoes": [{ "titulo": "Instalação", "itens": [
    { "id": "1.1", "descricao": "Câmera fixada conforme projeto", "criterio": "Campo de visão conforme layout", "tipo": "check" },
    { "id": "1.2", "descricao": "Tensão PoE", "criterio": "44 a 57 V", "tipo": "medicao", "unidade": "V", "min": 44, "max": 57 }
  ]}]
}
```
- O `tipo` de cada item pode ser `check`, `medicao` ou `texto`.
- `tipoEquipamento` precisa ser igual ao tipo do TAG. Use `"Geral"` para valer para todos os tipos.
- Um arquivo pode conter um modelo ou uma lista de modelos. Se o código já existir, o modelo novo substitui o antigo.

## Como publicar no GitHub Pages (sem depender do TI)
O código fica num repositório do GitHub. A cada mudança aprovada, o GitHub Actions gera o `index.html` (com `build.py`) e publica o app no GitHub Pages. O workflow já está pronto em `.github/workflows/pages.yml`.

**Plano do GitHub:**
- No plano **gratuito**, o GitHub Pages só funciona com repositório **público**. Só o código fica visível: os dados de campo ficam no aparelho e no SharePoint, nunca no repositório. Mesmo assim, não coloque no repositório planilhas de TAGs, nomes de pessoas nem documentos da empresa.
- Para um repositório **privado**, é preciso um plano pago (GitHub Pro, Team ou Enterprise).

**Passos (uma única vez):**
1. Crie o repositório no GitHub (por exemplo `comissionamento-app`).
2. Conecte sua conta em https://claude.ai/connect-github, para a IA enviar os arquivos desta pasta.
3. No repositório, abra Settings › Pages e, em "Source", escolha **GitHub Actions**.
4. Depois da primeira publicação, o app fica em `https://<seu-usuario>.github.io/comissionamento-app/`. Abra esse endereço no tablet e use "Adicionar à tela inicial".

**No dia a dia:** a IA propõe cada mudança como pull request, você aprova (merge) e o app se atualiza sozinho nos aparelhos na próxima vez que estiverem online.

## Próximo passo: gravar no SharePoint
O TI precisa:
1. Registrar o app no Entra ID como "aplicativo de página única", com o endereço publicado como URI de redirecionamento.
2. Conceder as permissões delegadas `Sites.ReadWrite.All` (ou `Sites.Selected`, só para o site do comissionamento) e `User.Read`.
3. Criar o site "Comissionamento – Netuno".

Depois disso, a IA ativa o login (MSAL) e o envio da fila para o site:
- Listas **TAGs** e **Pendências**.
- Bibliotecas **Protocolos** (PDF assinado com as colunas TAG, Sistema, Fase, Disciplina e Status, em pastas por Sistema), **Relatórios Fotográficos**, **Modelos** e **Dossiês**.
