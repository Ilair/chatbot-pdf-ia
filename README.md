## ⚙️ Processo de Desenvolvimento

1. Os textos presentes na pasta `inputs` são utilizados como base de conhecimento.
2. Cada sentença é transformada em um vetor numérico (embedding).
3. Esses vetores são armazenados em uma estrutura de busca vetorial.
4. Quando o usuário faz uma pergunta, o sistema:
   - Converte a pergunta em embedding
   - Busca os textos mais semelhantes
   - Envia o contexto recuperado para o modelo de linguagem
5. A IA gera uma resposta fundamentada nos documentos analisados.

---

## 💡 Insights Obtidos
- A utilização de embeddings permite representar o significado semântico do texto de forma eficiente.
- A busca vetorial melhora significativamente a qualidade das respostas, reduzindo alucinações.
- A técnica RAG (Retrieval-Augmented Generation) possibilita o uso de conhecimento proprietário.
- Esse tipo de solução é extremamente útil em contextos acadêmicos e corporativos.

---

## 🚀 Possibilidades de Evolução
- Suporte à leitura direta de arquivos PDF
- Uso de bancos vetoriais como FAISS ou Azure AI Search
- Interface web interativa com Streamlit
- Integração com APIs de modelos de linguagem
- Controle de histórico de conversas

---

## 🧠 Aprendizados
Durante o desenvolvimento deste projeto, foi possível aprender:
- Conceitos fundamentais de IA generativa
- Como funcionam embeddings e buscas vetoriais
- O padrão arquitetural RAG
- Boas práticas de organização e documentação de projetos
- Como criar um chatbot baseado em conhecimento específico