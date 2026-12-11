# 🛡️ GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto desenvolvido como desafio prático da **DIO**, focado na construção de um agente especialista em **Application Security (AppSec)** capaz de identificar falhas de segurança em código-fonte, mapear riscos com base no **OWASP Top 10** e sugerir remediações automatizadas.

## 📋 Etapas Implementadas

1. **Conhecendo o DIO Agent & Hermes:** Estruturação da arquitetura de agente inteligente voltado para automação e análise técnica.
2. **Construindo o GuardAI Especialista em AppSec:** Definição da persona e regras de análise estática (SAST) para auditoria de código.
3. **Extensão de Segurança Personalizada:** Criação de motor de inspeção baseado em expressões regulares para detecção de segredos expostos, injeções e funções inseguras.
4. **Ensinando Fundamentos de Segurança ao GuardAI:** Integração de base de conhecimento mapeada para o padrão **OWASP Top 10** com instruções práticas de correção.

## 🚀 Como Executar

1. Clone o repositório:
   ```bash
   git clone [https://github.com/SEU-USUARIO/guardai-appsec-agent.git](https://github.com/SEU-USUARIO/guardai-appsec-agent.git)
   cd guardai-appsec-agent

   python guardai_scanner.py .

   ---

-- Vulnerabilidades Detectadas pelo Agente --
Hardcoded Secrets (A07:2021 - Identification and Authentication Failures)

SQL Injection (A03:2021 - Injection)

Cross-Site Scripting / XSS (A03:2021 - Injection)

Insecure Deserialization / Code Execution (A08:2021 - Software and Data Integrity Failures)

Weak Cryptography (MD5 / SHA-1) (A02:2021 - Cryptographic Failures)

### Passo 2: Subir no GitHub

1. Acesse [github.com](https://github.com) e crie um novo repositório público chamado `guardai-appsec-agent`.
2. Envie os três arquivos (`guardai_scanner.py`, `exemplo_vulneravel.py` e `README.md`) para o repositório.
3. Copie a URL completa do seu repositório (ex.: `[https://github.com/seu-usuario/guardai-appsec-agent](https://github.com/seu-usuario/guardai-appsec-agent)`).

---

### Passo 3: Preencher a Entrega na DIO (conforme o 2º print)

Na janela **Entrega do Projeto** da segunda imagem:

1. **Repositório do projeto:** Cole o link completo do seu repositório no GitHub.
2. **Descrição:** Copie e cole o texto abaixo no campo de descrição:

> Implementação do agente GuardAI voltado para cibersegurança e análise estática de vulnerabilidades (AppSec). O projeto conta com uma extensão de segurança personalizada para detecção automatizada de falhas críticas em código-fonte — incluindo exposição de credenciais (Hardcoded Secrets), SQL Injection, Cross-Site Scripting (XSS), execução/desserialização insegura e uso de criptografia fraca (MD5/SHA-1). Além da identificação, o agente possui uma base de conhecimento fundamentada no OWASP Top 10 para classificar a severidade de cada ocorrência e recomendar a remediação adequada.

3. Marque a caixa **"Estou de acordo com os Termos de Uso..."** e clique no botão verde **ENTREGAR**.
