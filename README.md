# Ransomware e Keylogger

> **Finalidade exclusivamente educacional.** Este repositório reúne exemplos didáticos para estudar, em ambiente próprio e controlado, conceitos associados à criptografia de arquivos, recuperação de dados e captura de eventos do teclado. Não utilize os exemplos para monitorar outras pessoas, coletar credenciais ou afetar arquivos/sistemas sem consentimento explícito.

## Sobre o projeto

O projeto contém pequenos scripts em Python que abordam dois temas de segurança:

- **Criptografia de arquivos:** exemplo que utiliza a biblioteca `cryptography` e Fernet para proteger arquivos de teste, acompanhado de um script de descriptografia.
- **Eventos de teclado:** exemplos com `pynput` que demonstram a captura de eventos do teclado e, em um dos arquivos, a estrutura de envio de mensagens por e-mail.

O objetivo é compreender os conceitos, reconhecer riscos e discutir formas de prevenção. Este repositório não é uma ferramenta pronta para uso operacional.

## Arquivos do repositório

| Arquivo | Descrição |
|---|---|
| `ransomware.py` | Exemplo didático de criptografia de arquivos em uma pasta de teste, geração de uma chave Fernet e criação de uma mensagem informativa. |
| `descriptografar.py` | Exemplo complementar que lê a chave armazenada e tenta recuperar os arquivos de teste. |
| `keylogger.py` | Demonstração de captura de eventos do teclado e gravação local em `keylog.txt`. |
| `keylogger_email.py` | Exemplo conceitual que combina eventos do teclado com componentes de envio de e-mail. Os campos de configuração são ilustrativos. |
| `senhas.txt` | Arquivo de texto usado como exemplo de dados de autenticação. Não publique senhas reais. |
| `dados_confidenciais.txt` | Arquivo de exemplo que representa informações privadas. Utilize somente dados fictícios. |

## Ambiente e dependências

- Python 3
- `cryptography` — utilizada no exemplo de criptografia de arquivos.
- `pynput` — utilizada nos exemplos de eventos de teclado.

Os módulos `os`, `smtplib`, `email` e `threading` fazem parte da biblioteca padrão do Python. O comportamento dos exemplos pode variar conforme o sistema operacional e as permissões disponíveis.

## Organização do laboratório

Mantenha os testes em uma máquina virtual ou diretório descartável, com arquivos fictícios criados especificamente para a atividade. Faça cópias de segurança dos dados de teste antes de qualquer experimento com criptografia.

**Não utilize documentos pessoais, arquivos de terceiros ou dados reais.** Não execute os scripts em computadores compartilhados ou dispositivos de outras pessoas.

## Cuidados e limitações

- A chave Fernet é armazenada em um arquivo separado. Se ela for perdida, os arquivos protegidos pelo exemplo poderão não ser recuperáveis.
- O exemplo de criptografia procura arquivos na pasta de teste; mantenha o escopo restrito a dados descartáveis.
- Os exemplos de captura de teclado podem registrar informações digitadas. Estude-os somente em ambiente próprio, com entradas fictícias e consentimento explícito.
- O script de e-mail contém campos de configuração ilustrativos. Não coloque senhas de e-mail, tokens ou outras credenciais diretamente no código ou no repositório.
- Os arquivos de texto incluídos podem conter informações sensíveis. Substitua qualquer dado real por conteúdo fictício antes de compartilhar o projeto publicamente.

## Recomendações de segurança

- Utilize dados sintéticos e máquinas virtuais isoladas.
- Restrinja permissões de leitura e escrita aos diretórios do laboratório.
- Mantenha cópias de segurança dos arquivos importantes.
- Não armazene credenciais em arquivos versionados.
- Mantenha o sistema atualizado e monitore comportamentos inesperados de acesso a arquivos e entrada de teclado.
- Em aplicações legítimas, obtenha consentimento informado e documente claramente o que será coletado e por quê.

## Aviso de uso

Este material foi elaborado **exclusivamente para fins educacionais, estudo acadêmico e conscientização em cibersegurança**. A execução deve ocorrer apenas em ambiente controlado, com arquivos fictícios e em dispositivos pertencentes ao estudante ou cujo uso tenha sido expressamente autorizado.

Não utilize nem adapte estes exemplos para vigilância não autorizada, coleta de senhas, exfiltração de informações, extorsão ou alteração de dados de terceiros. Interrompa os testes caso exista risco de afetar dados ou sistemas fora do escopo.

## Licença

MIT License.
