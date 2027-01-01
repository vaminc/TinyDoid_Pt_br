# TinyDoid_Pt_br

**Tradução não oficial da interface do Tinydroid 0.11.5 para Português do Brasil (pt-BR).**

<p align="center">
  <a href="images/home-pt-br.png"><img src="images/home-pt-br.png" alt="Tela inicial do Tinydroid em português do Brasil" width="300"></a>
  <a href="images/configuracoes-pt-br.png"><img src="images/configuracoes-pt-br.png" alt="Configurações do Tinydroid em português do Brasil" width="300"></a>
</p>

<p align="center"><sub>Capturas feitas em um perfil novo do Tinydroid 0.11.5, sem apps de terceiros.</sub></p>

> [!WARNING]
> **Projeto comunitário e não oficial.** Não é afiliado, patrocinado ou endossado por zhinea nem pelo Tinydroid. O Tinydroid é © The Tinydroid Authors e está licenciado sob a **PolyForm Noncommercial License 1.0.0** (gratuita para uso pessoal; uso comercial exige licença paga). Este repositório **não contém nem redistribui** o executável do Tinydroid, a imagem do Android nem dados de usuários.

## Sobre

O Tinydroid 0.11.5 fala inglês, indonésio e chinês simplificado; não tem tradução para português do Brasil. Este projeto fornece uma tradução local de **359 textos** da interface (tela inicial, Configurações, instalação de APK, permissões, arquivos, atalhos, mensagens de erro e dicas) e um script que a aplica ao executável oficial.

**Como o patch funciona:** o executável traz as tabelas de idioma embutidas. O script valida o SHA-256 do `tinydroid-v0.11.5.exe` original, localiza a tabela `zh-CN` embutida e a substitui por uma tabela `pt-BR` do mesmo tamanho. Nesta cópia traduzida:

- português do Brasil e indonésio funcionam;
- chinês simplificado não fica disponível (a tabela dele foi substituída);
- o restante do programa não é modificado e o executável de entrada é preservado.

## Requisitos

- **Tinydroid 0.11.5 para Windows**, baixado do release oficial e com o ZIP inteiro extraído.
- **Python 3.8+** no Windows para rodar o script (somente biblioteca padrão).
- Windows 10 64 bits (1803 ou mais novo), conforme os requisitos do Tinydroid.

## Como aplicar

1. Baixe o ZIP oficial da versão 0.11.5 em <https://github.com/zhinea/tinydroid/releases/tag/v0.11.5> e extraia **todo** o conteúdo para uma pasta.
2. Baixe este repositório (`git clone https://github.com/vaminc/TinyDoid_Pt_br.git` ou **Code → Download ZIP**).
3. Na pasta deste repositório, execute:

```powershell
python scripts/aplicar-ptbr.py --exe "C:\Tinydroid\tinydroid-v0.11.5.exe"
```

O script grava `tinydroid-v0.11.5-ptbr.exe` ao lado do original e mostra o SHA-256 da saída. Abra o arquivo `-ptbr.exe`. Para outro destino, use `--out CAMINHO\saida.exe`; para sobrescrever uma saída existente, `--forcar`.

Se o Python não for reconhecido no Windows, tente `py -3` no lugar de `python`.

### Se algo der errado
- Use somente o ZIP oficial v0.11.5. O script recusa qualquer outro executável.
- O executável de entrada nunca é alterado; para voltar ao original, basta usar o arquivo original.
- Como o programa não é assinado, o Windows SmartScreen pode avisar. O executável modificado também não é assinado; confira os hashes abaixo.

## Verificação

| Arquivo | SHA-256 |
|---|---|
| `tinydroid-v0.11.5.exe` original (release oficial) | `2035c381c9cf29477d0e88c756f5b0a9f5a50f51f13d9f76e729f3fa45cb31f0` |
| Saída com o `lang/pt-BR.txt` deste repositório | `88aa9a9378b4fb0dec90b1518791c223546f2ebb81cb2e470ae266721c57e81d` |

O executável traduzido tem o mesmo tamanho do original: **17.172.480 bytes**. Esse resultado foi reproduzido a partir do executável original com o script deste repositório.

O `lang/pt-BR.txt` tem 359 pares e é validado pelo script: placeholders (`{0}`, `{1|item|itens}` etc.) iguais aos do texto em inglês, sem aspas, `<` ou `&` nas traduções, e tamanho dentro da tabela original.

## Reverter e atualizar

- **Reverter:** feche o Tinydroid e volte a executar o `tinydroid-v0.11.5.exe` original.
- **Atualizar o Tinydroid:** novas versões não são suportadas por este patch sem adaptação. Baixe a nova versão, guarde seus `storage` e apps, e verifique se a tradução/estrutura ainda se aplicam; o executável novo vem em inglês.
- O patch é específico para o build Windows `v0.11.5` (não para Linux, WebAssembly ou macOS).

## Limitações

- Traduz somente a interface do **Tinydroid**. Apps de terceiros continuam com o idioma deles; textos do sistema Android seguem o idioma do dispositivo.
- O log, o console e `--help` continuam em inglês, como no projeto original.
- Textos mantidos iguais por serem siglas, nomes ou já usuais: `OK`, `Apps`, `Menu`, `Downloads`, `SMS` e `Volume {0}%`.
- Esta cópia local substitui a tabela chinesa; para manter o chinês, seria preciso um executável com as três tabelas (mudança de código no upstream).

## Estrutura do repositório

```text
lang/pt-BR.txt               tradução: 359 pares inglês → português do Brasil
scripts/aplicar-ptbr.py      aplica o patch ao executável oficial v0.11.5
images/                      capturas limpas usadas neste README
LICENSE                      GNU GPL v3.0 (script e documentação própria)
LICENSES/                    textos de licença do Tinydroid e Apache 2.0
NOTICE.md                    avisos de terceiros, escopo das licenças e créditos
CITATION.cff                 metadados de citação (inclui referência ao Tinydroid)
```

## Privacidade e dados

- Este repositório **não contém**: executável do Tinydroid, imagem Android, `storage`, logs, backups, preferências de apps ou dados de dispositivos.
- As capturas foram feitas em um **perfil novo**, sem apps de terceiros e sem contas; mostram apenas a interface do Tinydroid e informações genéricas do sistema.
- O script não acessa a rede: ele apenas lê o executável e `lang/pt-BR.txt` e grava uma cópia local.

## Licença

- O **script** `scripts/aplicar-ptbr.py` e a **documentação autoral** deste repositório estão sob a [GNU General Public License v3.0](LICENSE) (`GPL-3.0-only`).
- A **tradução** (`lang/pt-BR.txt`) é oferecida também sob a [Apache License 2.0](LICENSES/Apache-2.0.txt), nos termos do `CONTRIBUTING.md` do Tinydroid, para que possa ser incorporada ao projeto upstream.
- O **Tinydroid** e seus textos, nomes, ícones e interface continuam sob a [PolyForm Noncommercial License 1.0.0](LICENSES/Tinydroid-LICENSE.txt). As capturas de tela mostram a interface do Tinydroid e são usadas apenas para documentação não comercial. Nada neste repositório altera ou amplia a licença do Tinydroid.
- O texto em inglês usado como chave de busca em `lang/pt-BR.txt` vem do Tinydroid v0.11.5 e permanece de seus autores; os direitos sobre a tradução são oferecidos na forma acima.

## Créditos e citações

- **Tinydroid** — criado por **zhinea** e desenvolvido por The Tinydroid Authors. Projeto: <https://github.com/zhinea/tinydroid>. Versão usada: 0.11.5 (29/12/2026). Licença: PolyForm Noncommercial 1.0.0.
- **Documentação consultada do upstream:** `README.md`, `docs/usage.md`, `docs/building.md`, `CONTRIBUTING.md` (seção “Translating”) e `lang/id.txt` (formato dos arquivos de idioma), na tag `v0.11.5`.
- **Formato dos arquivos de idioma:** baseado em `lang/id.txt` e `lang/zh-CN.txt` do Tinydroid; obrigado aos autores e tradutores do projeto.
- **Android** é marca registrada da Google LLC. Este projeto é independente e não tem vínculo com a Google, com zhinea ou com o Tinydroid.

### Como citar

Se este projeto ou a tradução forem úteis em um trabalho, cite o repositório e o Tinydroid:

> VAMINC. **TinyDoid_Pt_br**: tradução pt-BR da interface do Tinydroid 0.11.5. GitHub, 2027. Disponível em: <https://github.com/vaminc/TinyDoid_Pt_br>. Acesso em: 1 jan. 2027.
>
> ZHINEA. **Tinydroid**: an entire Android emulator in 50 MB of RAM. Versão 0.11.5. GitHub, 2026. Disponível em: <https://github.com/zhinea/tinydroid>. Acesso em: 1 jan. 2027.

Metadados prontos para citação automática estão em [`CITATION.cff`](CITATION.cff).

Licenças completas: [`LICENSE`](LICENSE), [`LICENSES/Tinydroid-LICENSE.txt`](LICENSES/Tinydroid-LICENSE.txt), [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt) e [`NOTICE.md`](NOTICE.md).
