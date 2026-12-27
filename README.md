# A Ilha Misteriosa

**Site:** https://mjrovai.github.io/A-Ilha-Misteriosa/

O romance completo de Júlio Verne em português, em livro interativo.

| | |
|---|---|
| [Ler on-line](https://mjrovai.github.io/A-Ilha-Misteriosa/ler/) | Os 62 capítulos com as gravuras de Jules Férat. Em 77 delas, um toque põe a cena em movimento. O leitor guarda onde você parou |
| [Mapa da ilha Lincoln](https://mjrovai.github.io/A-Ilha-Misteriosa/mapa/) | A carta da edição original, com 17 lugares, o que aconteceu em cada um e o capítulo. Mostra só até onde você já leu |
| [Laboratório de Cyrus Smith](https://mjrovai.github.io/A-Ilha-Misteriosa/laboratorio/) | Seis experiências do livro: lente de água, altura da muralha, longitude pelo relógio, grão de trigo, eletrólise e telégrafo |
| [Filme](https://youtu.be/lp0FpZL0_3A) | O livro inteiro em 20 minutos, com legendas em português, inglês e espanhol |
| [EPUB](downloads/A-Ilha-Misteriosa.epub) · [PDF](downloads/A-Ilha-Misteriosa.pdf) · [Markdown](downloads/A-Ilha-Misteriosa.md) | O livro para baixar |

## In English

An interactive edition, in Brazilian Portuguese, of Jules Verne's *The Mysterious Island*: the full novel translated from the French, 77 engravings that come to life, a map of Lincoln Island, six hands-on experiments from the book, and a 20-minute narrated film with English subtitles.

## Como foi feito

- **Texto original:** *L'Île mystérieuse*, 1874, do [Wikisource francês](https://fr.wikisource.org/wiki/L%E2%80%99%C3%8Ele_myst%C3%A9rieuse).
- **Gravuras:** Jules Férat, gravadas por Barbant (domínio público, via Wikimedia Commons).
- **Tradução, site, mapa e experiências:** gerados pelo Claude Opus 5.6, da Anthropic, sob a direção de Marcelo Rovai.
- **Movimento das gravuras:** gerado localmente com o modelo LTX-2.5. Alguns detalhes diferem do desenho original.
- **Filme:** gerado pelo Claude Opus 5.6 sob a direção de Marcelo Rovai, com a voz dele clonada no OmniVoice. A voz do MJRoBot também é sintética.

## Refazer as páginas

O texto está em `fonte/texto/`, um arquivo por capítulo. Depois de editar:

```bash
python3 fonte/montar.py            # só o site
python3 fonte/montar.py --livros   # também capa, EPUB, PDF e Markdown (precisa de Pillow e WeasyPrint)
```

## Licença

[CC BY 4.0](LICENSE) © 2026 Marcelo Rovai. O texto original de Verne e as gravuras estão em domínio público.

Marcelo Rovai · [mjrovai.com](https://mjrovai.com)
