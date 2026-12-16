<div align="center">

# Dino Game

**Protótipo de jogo de corrida infinita**

![Status](https://img.shields.io/badge/Status-Prot%C3%B3tipo-2563EB?style=flat-square) ![Categoria](https://img.shields.io/badge/Categoria-Game%20Dev-334155?style=flat-square)

</div>

---

## Visão geral

Proposta de um jogo inspirado no gênero de corrida infinita, em que um personagem precisa superar obstáculos e acumular pontos. O primeiro protótipo utiliza HTML, CSS e JavaScript, sem bibliotecas externas.

> **Estado atual:** protótipo jogável com salto, obstáculos, colisão, pontuação, recorde local, pausa manual por botão ou Esc ou automática ao trocar de aba, dificuldade progressiva e reinício.

## Funcionalidades do protótipo

| Funcionalidade | Descrição |
| :--- | :--- |
| Personagem | Salto para desviar de obstáculos. |
| Cenário | Percurso lateral com obstáculos sucessivos. |
| Pontuação | Um ponto por obstáculo superado. |
| Recorde | Maior pontuação entre as partidas concluídas. |
| Pausa | Pause com **Pausar**, **Esc** ou trocando de aba. Use **Retomar** para voltar à mesma partida. |
| Dificuldade | Aumento gradual do desafio. |
| Reinício | Possibilidade de iniciar uma nova partida. |

## Roteiro de desenvolvimento

- [x] Definir a linguagem e as ferramentas de desenvolvimento.
- [x] Construir o protótipo do personagem e do cenário.
- [x] Implementar obstáculos e detecção de colisão.
- [x] Adicionar pontuação, dificuldade e reinício.
- [x] Documentar o protótipo e verificar a lógica do motor (salto, colisão e pontuação).
- [ ] Realizar testes completos em navegadores e dispositivos.
- [ ] Aprimorar a arte, a acessibilidade e a variedade de obstáculos.

O recorde só é atualizado no fim da partida. Fechar ou recarregar a página antes disso não registra a pontuação daquela partida. Se o navegador permitir salvar o recorde localmente, ele volta a aparecer ao reabrir a página; se o armazenamento estiver bloqueado, o novo recorde não persiste depois que a página é fechada ou recarregada.

## Como executar

1. Clone ou baixe este repositório.
2. Abra [`index.html`](index.html) em um navegador moderno.
3. Clique em **Iniciar** e use Espaço, seta para cima ou **Pular** para saltar.
4. Use **Pausar** ou pressione **Esc** para pausar sem sair da aba. Use **Retomar** (com clique ou Enter quando o botão estiver em foco) para continuar com a mesma pontuação.
5. Trocar de aba também pausa o jogo; voltar à aba não o retoma automaticamente.

Não é necessário instalar dependências ou iniciar um servidor. O jogo não está publicado como site neste momento.

### Teste opcional da pausa

Com Python 3 e Playwright, execute na raiz do repositório:

```bash
python -m pip install playwright
python -m playwright install chromium
python tests/test_pausa.py
```

O teste verifica que segurar Enter não retoma a partida sozinho. Também cobre Esc, Espaço e o botão de pausa em tela com toque emulado. A instalação acima é só para testar; o jogo continua sem dependências.

## Objetivos de aprendizado

Praticar lógica de jogos, controle de estados, eventos, organização de código e desenvolvimento incremental.

---

<div align="center">

Desenvolvido por [Paulo César](https://github.com/paulocdsrju) · Portfólio de estudos e projetos

</div>
