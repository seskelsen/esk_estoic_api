# Auditoria das fontes - `authentic_quotes.py`

> **Situação (v1.6.0):** os dois conjuntos antigos foram substituídos. O novo `src/data/quotes.py` tem 366 citações: as 108 verificadas deste relatório que ficaram após remover repetições, mais 258 trechos escolhidos diretamente das mesmas edições. Todas passaram pela mesma verificação literal contra o texto da obra no trecho citado. Este relatório documenta o conjunto antigo.

Data: 2026-12-10. Escopo: as 368 entradas de `src/data/authentic_quotes.py` (349 textos distintos). O conjunto em uso pela API (`src/data/quotes.py`) não tem campo de fonte e não foi auditado: a recomendação é substituí-lo.

## Resumo

| Veredito | Entradas | Textos distintos | O que significa |
|---|---:|---:|---|
| Verificada | 114 | 100 | O texto corresponde ao trecho citado (tradução fiel ou próxima). |
| Paráfrase | 29 | 29 | A ideia está no trecho citado, mas a redação é livre ou acrescenta algo. |
| Referência errada | 30 | 30 | O trecho existe, mas em outro lugar da obra ou em outra obra do mesmo autor. |
| Autor errado | 15 | 14 | A frase é de outra pessoa. |
| Não encontrada | 180 | 176 | Nenhum trecho correspondente nos textos de referência. Provável frase moderna ou atribuição popular sem fonte. |
| **Total** | **368** | **349** | |

- **Aproveitáveis como estão:** 114 entradas verificadas. Com as paráfrases revisadas, 143 entradas.
- **Corrigíveis:** 30 entradas com referência errada e 15 com autor errado. Entre as de autor errado, 5 são de outro estoico do conjunto (basta corrigir autor e fonte); as demais devem sair.
- **A substituir:** 180 entradas sem correspondência.
- **Datas sem citação:** 04-18, 10-17. **Datas com mais de uma citação:** 04-17, 05-05, 06-14, 08-19.
- **Textos repetidos:** 14 textos aparecem em mais de uma data (19 entradas a mais). Há também muitas variantes da mesma frase com redação diferente: por exemplo, 10 entradas citam Enchiridion 5.

## Método

1. **Textos de referência**, traduções em domínio público publicadas pela Standard Ebooks:
   - Marco Aurélio, *Meditações* (George Long);
   - Epicteto, *Diatribes*, *Enchiridion* e *Fragmentos* (George Long);
   - Sêneca, *Cartas a Lucílio* (Richard M. Gummere) e *Diálogos*, incluindo *Sobre os Benefícios* e *Sobre a Clemência* (Aubrey Stewart).
2. **Busca semântica:** cada texto em inglês foi comparado com todos os trechos de 1 a 3 frases dessas obras (85 mil trechos, modelo de embeddings `BAAI/bge-small-en-v1.5`). Para cada citação: o trecho mais parecido no local citado e os mais parecidos no restante da obra do autor.
3. **Leitura manual:** cada um dos 349 textos distintos foi lido ao lado dos trechos encontrados, e o veredito foi dado à mão. Em casos específicos, a frase foi procurada literalmente nos textos.

**Limites:**

- As traduções de referência são do século XIX e início do XX, e as citações usam redação moderna. A fronteira entre *Verificada* e *Paráfrase* envolve julgamento.
- *Não encontrada* quer dizer que não há trecho correspondente nas obras acima. Uma frase pode existir em outra obra não coberta (por exemplo, *Questões Naturais* de Sêneca), mas nenhuma das entradas cita essas obras.
- Os vereditos de *Autor errado* para frases de outros autores (Pascal, Shakespeare, Franklin etc.) vêm de conhecimento geral e não foram conferidos nas obras originais desses autores.
- A numeração de Long nas *Meditações* foi aproximada pela ordem dos parágrafos; referências podem variar em 1 ou 2 seções entre edições.
- As traduções em português não foram auditadas: devem ser revisadas depois de corrigir o texto em inglês.

## Recomendação

1. Manter as entradas **Verificadas** e revisar as **Paráfrases**, aproximando a redação do original.
2. Corrigir a referência das entradas com **Referência errada** usando a coluna *Correção* abaixo.
3. Remover as entradas com **Autor errado** e **Não encontrada**. Repor com citações tiradas diretamente das obras de referência, com a referência anotada na hora.
4. Eliminar repetições e variantes da mesma frase, e cobrir as 366 datas.
5. Adicionar um teste de integridade dos dados (datas únicas, fonte em formato válido, sem textos repetidos).

## Resultado por entrada

Ordenado por data. A coluna *Texto* traz o início do texto em inglês.

| Data | Autor | Fonte citada | Veredito | Correção / observação | Texto |
|---|---|---|---|---|---|
| 01-01 | Epictetus | Enchiridion, 5 | Não encontrada |  | Begin the year with the understanding that all external events are indifferent, and tha... |
| 01-02 | Marcus Aurelius | Meditations, 4.24 | Verificada |  | Most of what we say and do is unnecessary. Ask yourself at every moment: 'Is this neces... |
| 01-03 | Marcus Aurelius | Meditations, 12.1 | Paráfrase |  | It is not death that a man should fear, but rather he should fear never beginning to live. |
| 01-04 | Epictetus | Discourses, 3.24 | Não encontrada |  | We make ourselves miserable when we desire things beyond our control. |
| 01-05 | Seneca | Letters to Lucilius, 75 | Autor errado | Epicteto, Fragmentos 114 | No one is free who is not master of himself. |
| 01-06 | Marcus Aurelius | Meditations, 8.47 | Verificada |  | If you are distressed by anything external, the pain is not due to the thing itself, bu... |
| 01-07 | Epictetus | Discourses, 3.23 | Verificada |  | First say to yourself what you would be; and then do what you have to do. |
| 01-08 | Seneca | On Benefits, 7.1 | Não encontrada | atribuição popular a Sêneca, sem fonte | Luck is what happens when preparation meets opportunity. |
| 01-09 | Marcus Aurelius | Meditations, 12.15 | Não encontrada | atribuição popular a Marco Aurélio, sem fonte | Everything we hear is an opinion, not a fact. Everything we see is a perspective, not t... |
| 01-10 | Epictetus | Enchiridion, 5 | Verificada |  | People are not disturbed by things, but by the view they take of them. |
| 01-11 | Seneca | Letters to Lucilius, 104 | Verificada |  | It is not because things are difficult that we do not dare; it is because we do not dar... |
| 01-12 | Marcus Aurelius | Meditations, 7.27 | Verificada |  | Focus on being grateful for what you have, rather than thinking of what you lack. |
| 01-13 | Epictetus | Fragments, 179 | Não encontrada |  | The strong mind bears everything with tranquility, because it is prepared for everything. |
| 01-14 | Seneca | Letters to Lucilius, 2 | Verificada |  | It is not the man who has too little, but the man who craves more, that is poor. |
| 01-15 | Marcus Aurelius | Meditations, 4.17 | Verificada |  | Do not act as if you were going to live ten thousand years. Death hangs over you. While... |
| 01-16 | Epictetus | Enchiridion, 8 | Verificada |  | Do not seek for things to happen as you wish, but wish for things to happen as they do... |
| 01-17 | Seneca | On the Shortness of Life, 2 | Não encontrada |  | Those who are occupied in worldly affairs have no time to take care either of the body... |
| 01-18 | Marcus Aurelius | Meditations, 4.7 | Verificada |  | Erase the impression, 'I am harmed.' Then the harm itself is erased. 'I am harmed' is n... |
| 01-19 | Epictetus | Discourses, 2.17 | Verificada |  | It is impossible for a man to learn what he thinks he already knows. |
| 01-20 | Seneca | Letters to Lucilius, 1 | Verificada |  | While we are postponing, life speeds by. |
| 01-21 | Marcus Aurelius | Meditations, 7.9 | Não encontrada | frase moderna popular | You have power over your mind - not outside events. Realize this, and you will find str... |
| 01-22 | Epictetus | Enchiridion, 46 | Paráfrase | paráfrase moderna de Enchiridion 46 | Don't explain your philosophy. Embody it. |
| 01-23 | Epictetus | Enchiridion, 12 | Verificada |  | If you want to improve, abandon reasonings like: 'If I neglect my affairs, I will have... |
| 01-24 | Marcus Aurelius | Meditations, 6.6 | Verificada |  | The best revenge is not to become like your enemy. |
| 01-25 | Marcus Aurelius | Meditations, 8.47 | Verificada |  | It is not external events that disturb us, but our judgments about them; and these judg... |
| 01-26 | Seneca | Letters to Lucilius, 74 | Não encontrada |  | The only true fear should be the fear of doing something contrary to human nature: not... |
| 01-27 | Marcus Aurelius | Meditations, 12.15 | Não encontrada | atribuição popular a Marco Aurélio, sem fonte | Everything we hear is an opinion, not a fact. Everything we see is a perspective, not t... |
| 01-28 | Epictetus | Discourses, 1.2 | Não encontrada |  | If something is not in your control, why trouble yourself about it? There is nothing sh... |
| 01-29 | Seneca | Letters to Lucilius, 2 | Verificada |  | Poverty consists not in having little, but in wanting more. |
| 01-30 | Marcus Aurelius | Meditations, 4.17 | Verificada |  | Do not live as if you were going to live thousands of years. The inevitable is hanging... |
| 01-31 | Epictetus | Discourses, 3.2 | Não encontrada |  | The wise man does not gain wisdom by chance or luck, but through constant self-discipli... |
| 02-01 | Seneca | On Providence, 2.4 | Não encontrada |  | Patience is a balm that soothes the pain. |
| 02-02 | Epictetus | Discourses, 1.1 | Não encontrada |  | The wise man is content with his lot, whatever it may be. |
| 02-03 | Seneca | On the Happy Life, 5 | Não encontrada |  | True happiness is to enjoy the present without anxious dependence upon the future. |
| 02-04 | Seneca | Letters to Lucilius, 76 | Verificada |  | No one becomes wise by chance. |
| 02-05 | Epictetus | Discourses, 2.17 | Verificada |  | It is impossible for a man to learn what he thinks he already knows. |
| 02-06 | Marcus Aurelius | Meditations, 4.1 | Não encontrada |  | If a man knows not to be disturbed by anything, he knows how to live. |
| 02-07 | Epictetus | Discourses, 3.26 | Não encontrada |  | Virtue does not depend on wealth or poverty, but on individual will. |
| 02-08 | Seneca | On the Shortness of Life, 10 | Verificada |  | Life is divided into three periods: that which has been, that which is, that which will... |
| 02-09 | Epictetus | Discourses, 1.15 | Não encontrada |  | Philosophy is not a profession or entertainment, but a way of life. |
| 02-10 | Epictetus | Discourses, 3.13 | Não encontrada |  | Clean the vessel before you pour anything into it. |
| 02-11 | Seneca | Letters to Lucilius, 87 | Não encontrada |  | All excess is a departure from nature. |
| 02-12 | Epictetus | Enchiridion, 5 | Verificada |  | Men are not disturbed by things, but by the views which they take of things. |
| 02-13 | Seneca | Letters to Lucilius, 113 | Não encontrada |  | He who has many vices has many masters. |
| 02-14 | Marcus Aurelius | Meditations, 5.6 | Não encontrada |  | Generosity consists of giving freely, without expecting anything in return. |
| 02-15 | Marcus Aurelius | Meditations, 5.1 | Não encontrada | versão popular inventada a partir de Meditações 5.1 | When you arise in the morning, think of what a privilege it is to be alive - to breathe... |
| 02-16 | Marcus Aurelius | Meditations, 10.5 | Verificada |  | Whatever may happen to you has been prepared for you from all eternity; and the implica... |
| 02-17 | Marcus Aurelius | Meditations, 6.37 | Paráfrase | 6.37 tem a ideia; "nada de novo sob o sol" é do Eclesiastes | All that is, has been, and will be repeatedly, now and forever; for the same pattern mu... |
| 02-18 | Marcus Aurelius | Meditations, 4.7 | Verificada |  | Choose not to be harmed—and you won't feel harmed. Don't feel harmed—and you haven't been. |
| 02-19 | Epictetus | Discourses, 4.1 | Não encontrada |  | A soul disturbed by passions cannot be free, any more than a state occupied with wars c... |
| 02-20 | Seneca | On Firmness, 6.2 | Não encontrada |  | The elevated soul concerns itself with neither praise nor criticism, for it knows its o... |
| 02-21 | Seneca | Letters to Lucilius, 98 | Não encontrada |  | A man who fears death will never do anything worthy of a living man. |
| 02-22 | Marcus Aurelius | Meditations, 11.18 | Não encontrada |  | The happy man is he who recognizes the limitations of his mind, but the unhappy man is... |
| 02-23 | Seneca | Letters to Lucilius, 83 | Não encontrada |  | Vice always begins with pleasure, but ends in pain. |
| 02-24 | Seneca | On Consolation to Helvia, 17 | Verificada |  | It is better to conquer grief than to deceive it. |
| 02-25 | Epictetus | Discourses, 1.10 | Autor errado | Blaise Pascal, Pensamentos | Nothing is so unbearable for man as to be in absolute rest, without passions, without o... |
| 02-26 | Epictetus | Discourses, 1.8 | Não encontrada |  | An untrained mind that has not been instructed is often deceived. |
| 02-27 | Marcus Aurelius | Meditations, 7.67 | Referência errada | Meditações 9.29 | Don't wait for Plato to improve; make the simple and feel as though you already have al... |
| 02-28 | Seneca | Letters to Lucilius, 48 | Não encontrada |  | Every place is a place to philosophize. |
| 02-29 | Seneca | On the Shortness of Life, 9 | Verificada |  | The greatest obstacle to living is expectancy. It makes you dependent on tomorrow and l... |
| 03-01 | Seneca | Letters to Lucilius, 76 | Verificada |  | Virtue is the only true good. |
| 03-02 | Marcus Aurelius | Meditations, 10.2 | Não encontrada |  | Man, if you do everything according to right reason, without any other purpose, you wil... |
| 03-03 | Seneca | Letters to Lucilius, 37 | Não encontrada |  | Wisdom is nothing else than a liberation from folly. |
| 03-04 | Epictetus | Enchiridion, 5 | Verificada |  | People are disturbed, not by things, but by the opinions they have about things. |
| 03-05 | Seneca | Letters to Lucilius, 13 | Paráfrase |  | Don't torment yourself about the future; if it is to torment you, you will know when th... |
| 03-06 | Seneca | Letters to Lucilius, 24 | Não encontrada |  | Put before your eyes the worst scenarios, but expect the best. |
| 03-07 | Marcus Aurelius | Meditations, 6.16 | Não encontrada |  | I am not a slave to my thoughts, but their guide. |
| 03-08 | Epictetus | Enchiridion, 13 | Verificada |  | If you want to improve, be content to be thought foolish and stupid with regard to exte... |
| 03-09 | Seneca | On Providence, 4.16 | Verificada |  | A tree does not become strong without winds shaking it, just as virtue without trials. |
| 03-10 | Seneca | Letters to Lucilius, 87 | Não encontrada |  | Greatness consists not in receiving honors, but in deserving them. |
| 03-11 | Epictetus | Discourses, 2.23 | Não encontrada |  | Don't talk too much about what you know, but know well what you talk about. |
| 03-12 | Marcus Aurelius | Meditations, 7.22 | Não encontrada |  | Don't consider painful what is useful to you. |
| 03-13 | Epictetus | Discourses, 4.8 | Referência errada | Enchiridion 13 | If you want to be wise, first learn to appear foolish in the eyes of the world. |
| 03-14 | Seneca | Letters to Lucilius, 13 | Paráfrase |  | Most of what we worry about never happens. |
| 03-15 | Seneca | Letters to Lucilius, 13 | Verificada |  | We suffer more in imagination than in reality. |
| 03-16 | Epictetus | Discourses, 1.1 | Não encontrada |  | Suffering comes from the non-acceptance of what really is. |
| 03-17 | Seneca | Letters to Lucilius, 61 | Não encontrada | ideia de Platão (Fédon), difundida por Cícero | The life of a wise man is all preparation for death. |
| 03-18 | Marcus Aurelius | Meditations, 8.47 | Verificada |  | If you are pained by any external thing, it is not this thing that disturbs you, but yo... |
| 03-19 | Seneca | Letters to Lucilius, 98 | Não encontrada |  | The man who fears death will never do anything worthy of a living man. |
| 03-20 | Seneca | On the Happy Life, 3.4 | Paráfrase |  | The virtuous life is one that flows in harmony with universal nature. |
| 03-21 | Marcus Aurelius | Meditations, 7.29 | Paráfrase |  | Don't let yourself be carried away by irrelevant thoughts; help the present time the be... |
| 03-22 | Epictetus | Fragments, 15 | Não encontrada |  | It is the soul, not the body, that makes us rich or poor. |
| 03-23 | Seneca | On Tranquility of Mind, 9.2 | Não encontrada |  | Tranquility comes when we eliminate the unnecessary and focus only on the essential. |
| 03-24 | Seneca | On Anger, 1.1 | Paráfrase | Sêneca cita "a ira é uma loucura breve"; a segunda frase é inventada | Anger is a brief madness; control your passion or it will control you. |
| 03-25 | Epictetus | Discourses, 1.18 | Não encontrada |  | If you want to know what a man really is, give him power. |
| 03-26 | Marcus Aurelius | Meditations, 5.16 | Verificada |  | The soul takes on the color of our thoughts. |
| 03-27 | Seneca | Letters to Lucilius, 24 | Não encontrada |  | Do you want to overcome fear? Then don't do anything fearful. Fear only what deserves t... |
| 03-28 | Seneca | Letters to Lucilius, 104 | Verificada |  | We do not dare to do many things because they are difficult, but they are difficult bec... |
| 03-29 | Seneca | Letters to Lucilius, 71 | Verificada |  | No wind favors the man who doesn't know where he wants to go. |
| 03-30 | Marcus Aurelius | Meditations, 7.59 | Verificada |  | Look within. Within is the fountain of good, and it will ever bubble up, if you will ev... |
| 03-31 | Marcus Aurelius | Meditations, 3.10 | Verificada |  | Consider how brief is life, how small the corner of the earth wherein we live it. |
| 04-01 | Epictetus | Discourses, 4.5 | Não encontrada |  | The wise man adapts himself to circumstances as water shapes itself to the vessel that... |
| 04-02 | Marcus Aurelius | Meditations, 4.31 | Verificada |  | Love the humble art which you have learned, and find in it your rest. |
| 04-03 | Seneca | On Providence, 2.4 | Verificada |  | It's not what we endure, but how we endure, that matters. |
| 04-04 | Epictetus | Enchiridion, 5 | Verificada |  | Events do not disturb men, but the opinions they have about them. |
| 04-05 | Seneca | Letters to Lucilius, 98 | Verificada |  | The man who suffers before it is necessary, suffers more than is necessary. |
| 04-06 | Marcus Aurelius | Meditations, 8.47 | Verificada |  | If you are distressed by anything external, the pain is not due to the thing itself, bu... |
| 04-07 | Epictetus | Enchiridion, 5 | Verificada |  | Men are disturbed not by things, but by the views which they take of things. |
| 04-08 | Seneca | Letters to Lucilius, 80 | Não encontrada |  | We want to be happy, yet we do precisely the things that lead to unhappiness. |
| 04-09 | Marcus Aurelius | Meditations, 5.1 | Não encontrada | versão popular inventada a partir de Meditações 5.1 | When you arise in the morning, think of what a privilege it is to be alive - to breathe... |
| 04-10 | Epictetus | Enchiridion, 33 | Verificada |  | If someone reports that so-and-so speaks ill of you, don't defend yourself against what... |
| 04-11 | Seneca | On the Shortness of Life, 2 | Verificada |  | Life is long if you know how to use it. |
| 04-12 | Marcus Aurelius | Meditations, 12.25 | Verificada |  | Throw out opinion, and you are saved. Who then prevents you from throwing it out? |
| 04-13 | Epictetus | Discourses, 3.23 | Verificada |  | First say to yourself what you would be; and then do what you have to do. |
| 04-14 | Seneca | Letters to Lucilius, 7 | Não encontrada |  | The crowd is a guarantee of error. Seek what is best, not what is common. |
| 04-15 | Marcus Aurelius | Meditations, 7.69 | Verificada |  | Live each day as if it were your last, without frenzy, without apathy, without pretense. |
| 04-16 | Seneca | Letters to Lucilius, 104 | Verificada |  | It is not because things are difficult that we do not dare; it is because we do not dar... |
| 04-17 | Marcus Aurelius | Meditations, 7.9 | Não encontrada | frase moderna popular | You have power over your mind – not outside events. Realize this, and you will find str... |
| 04-17 | Marcus Aurelius | Meditations, 5.21 | Não encontrada |  | It is not adverse events that define us, but how we respond to them that reveals our ch... |
| 04-19 | Epictetus | Discourses, 1.12 | Não encontrada |  | Two things remove common worry from man: the acceptance of death and the rejection of a... |
| 04-20 | Epictetus | Enchiridion, 8 | Verificada |  | Don't seek for events to happen as you wish, but wish for events to happen as they do h... |
| 04-21 | Seneca | Letters to Lucilius, 13 | Não encontrada |  | The wise man considers both the beginning and the end of his journey through life. |
| 04-22 | Marcus Aurelius | Meditations, 5.5 | Não encontrada |  | The hour for me to be content is the hour when I was not born with a weak character. |
| 04-23 | Seneca | Letters to Lucilius, 98 | Não encontrada |  | He who fears death will never do anything worthy of a living man. |
| 04-24 | Seneca | On the Shortness of Life, 10 | Não encontrada |  | It is difficult to find a man who gives himself to himself for a year. |
| 04-25 | Epictetus | Discourses, 4.1 | Não encontrada |  | If you progressively abandon what you are attached to: your house, your furniture, your... |
| 04-26 | Epictetus | Discourses, 1.1 | Não encontrada |  | The wise man is content with his lot, whatever it may be, and that is why he is happy. |
| 04-27 | Seneca | Letters to Lucilius, 19 | Não encontrada |  | The noblest part of human nature is to escape the vices of the crowd. |
| 04-28 | Marcus Aurelius | Meditations, 12.1 | Paráfrase |  | It is not death that a man should fear, but he should fear never beginning to live. |
| 04-29 | Epictetus | Discourses, 1.2 | Não encontrada |  | Greatness is not in being this or that, but in being yourself. |
| 04-30 | Seneca | On the Shortness of Life, 10 | Verificada |  | Life is divided into three periods: that which has been, that which is, that which will... |
| 05-01 | Seneca | Letters to Lucilius, 10 | Verificada |  | Live with men as if God saw you; speak with God as if men heard you. |
| 05-02 | Marcus Aurelius | Meditations, 3.5 | Não encontrada |  | Let your words not be empty, nor your actions without purpose. |
| 05-03 | Seneca | Letters to Lucilius, 35 | Não encontrada |  | The most important part of wisdom is constancy. |
| 05-04 | Marcus Aurelius | Meditations, 2.5 | Verificada |  | At every hour, devote yourself steadfastly, as a Roman and a man, to fulfilling what is... |
| 05-05 | Epictetus | Enchiridion, 5 | Verificada |  | Man is disturbed not by things, but by the view he takes of them. |
| 05-05 | Epictetus | Discourses, 1.4 | Não encontrada |  | Serenity arises when we live in accordance with nature rather than fighting against it. |
| 05-06 | Epictetus | Enchiridion, 13 | Verificada |  | If you want to improve, be content to be thought foolish and stupid with regard to exte... |
| 05-07 | Seneca | Letters to Lucilius, 44 | Autor errado | Chamfort (variante de "é difícil encontrar a felicidade em nós e impossível encontrá-la em outro lugar") | It is difficult to find happiness within oneself, if we seek it elsewhere. |
| 05-08 | Marcus Aurelius | Meditations, 7.13 | Referência errada | Meditações 7.74 (sentido alterado) | Don't grow weary of receiving benefits from those you love, but give them yourself. |
| 05-09 | Epictetus | Enchiridion, 28 | Não encontrada |  | Don't trouble yourself with what others think of you. Concern yourself with yourself. |
| 05-10 | Seneca | Letters to Lucilius, 76 | Verificada |  | No one becomes wise by chance. |
| 05-11 | Marcus Aurelius | Meditations, 8.19 | Não encontrada |  | The light of the sun doesn't know how to do harm; its superiority consists in doing good. |
| 05-12 | Marcus Aurelius | Meditations, 4.10 | Verificada |  | Everything that happens, happens justly. |
| 05-13 | Epictetus | Discourses, 2.1 | Referência errada | Enchiridion 5 (texto alterado: "Sócrates" virou "sabedoria universal") | Death is not terrible, or it would have seemed so to the universal wisdom that created... |
| 05-14 | Epictetus | Enchiridion, 5 | Verificada |  | Men are not disturbed by things, but by the opinion they have of things. |
| 05-15 | Marcus Aurelius | Meditations, 5.20 | Paráfrase | paráfrase moderna de Meditações 5.20 | Obstacles do not block the path, they are the path. |
| 05-16 | Epictetus | Enchiridion, 5 | Autor errado | Shakespeare, Hamlet | Nothing is good or bad, but thinking makes it so. |
| 05-17 | Seneca | Letters to Lucilius, 101 | Verificada |  | Begin at once to live, and count each day as a separate life. |
| 05-18 | Marcus Aurelius | Meditations, 9.29 | Verificada |  | Don't wait for Plato's ideal Republic; be yourself an example of moderation, dignity, s... |
| 05-19 | Seneca | Letters to Lucilius, 120 | Verificada |  | Nature has given us the seeds of knowledge, not knowledge itself. |
| 05-20 | Epictetus | Discourses, 2.17 | Verificada |  | It is impossible for a man to learn what he thinks he already knows. |
| 05-21 | Marcus Aurelius | Meditations, 7.17 | Referência errada | Meditações 5.34 | Happiness is good flow of life. |
| 05-22 | Marcus Aurelius | Meditations, 5.8 | Referência errada | Meditações 10.5 | What happens to you was prepared for you from all eternity. |
| 05-23 | Epictetus | Discourses, 1.2 | Não encontrada |  | The nature of men is such that whatever they see others doing, they imagine themselves... |
| 05-24 | Seneca | Letters to Lucilius, 2 | Paráfrase | distorce Cartas 2 (frase de Epicuro citada por Sêneca) | Poverty is a source of great contentment. |
| 05-25 | Seneca | On Providence, 2.4 | Verificada |  | What matters is not what we endure, but how we endure it. |
| 05-26 | Seneca | Letters to Lucilius, 45 | Não encontrada |  | The greatest good is the greatness of soul that endures misfortunes. |
| 05-27 | Seneca | Letters to Lucilius, 70 | Verificada |  | The wise man lives as long as he ought, not as long as he can. |
| 05-28 | Marcus Aurelius | Meditations, 7.61 | Verificada |  | The art of living is more like wrestling than dancing, in so far as it stands ready and... |
| 05-29 | Epictetus | Fragments, 33 | Não encontrada |  | While the ignorant man strives to appear what he is not, the wise man is what he appear... |
| 05-30 | Seneca | Letters to Lucilius, 24 | Não encontrada |  | Death follows us; why, then, do we flee from it? If it cannot be avoided, why do we fea... |
| 05-31 | Seneca | Letters to Lucilius, 23 | Referência errada | Cartas a Lucílio 31 | There is only one good that provides a happy life: trust in the honesty of one's own soul. |
| 06-01 | Seneca | Letters to Lucilius, 80 | Não encontrada |  | You are much more than you think you are. |
| 06-02 | Epictetus | Discourses, 2.24 | Não encontrada |  | Wisdom consists in knowing what to do and what to avoid. |
| 06-03 | Seneca | Letters to Lucilius, 98 | Verificada |  | The man who suffers before it is necessary, suffers more than is necessary. |
| 06-04 | Marcus Aurelius | Meditations, 11.1 | Não encontrada |  | Reason does not accept the false or the obscure. |
| 06-05 | Epictetus | Discourses, 3.24 | Não encontrada |  | Don't let yourself be pulled by what doesn't belong to you, nor by what you are not. |
| 06-06 | Seneca | On the Shortness of Life, 2 | Referência errada | Sobre a Brevidade da Vida 1 | Life is long enough, and it has been given in sufficient measure to allow the accomplis... |
| 06-07 | Seneca | On Providence, 2.1 | Não encontrada |  | Constancy in the face of adversity is the true mark of wisdom. |
| 06-08 | Epictetus | Discourses, 1.4 | Referência errada | Enchiridion 8 | Don't seek for things to happen as you wish, but wish for things to happen as they do h... |
| 06-09 | Seneca | Letters to Lucilius, 27 | Referência errada | Sobre a Ira 2.10 (a primeira frase é inventada) | Great men can make mistakes. No one is born wise, but becomes wise. |
| 06-10 | Epictetus | Enchiridion, 17 | Verificada |  | Remember that you are an actor in a play, of the sort that the playwright wants: short,... |
| 06-11 | Seneca | Letters to Lucilius, 105 | Não encontrada |  | Do you want to be feared? Fear yourself above all. |
| 06-12 | Marcus Aurelius | Meditations, 8.47 | Verificada |  | If you are pained by any external thing, it is not this thing that disturbs you, but yo... |
| 06-13 | Epictetus | Enchiridion, 11 | Verificada |  | Never say that you have lost anything, but that you have given it back. Your child is d... |
| 06-14 | Seneca | Letters to Lucilius, 2 | Não encontrada |  | It is not poverty that makes us unhappy, but insatiable desire. |
| 06-14 | Seneca | On Benefits, 1.5 | Referência errada | Sobre os Benefícios 1.6 | Generosity consists not in what is given, but in the spirit in which it is given. |
| 06-15 | Marcus Aurelius | Meditations, 4.3 | Verificada |  | Men seek retreats for themselves - in the country, by the sea, in the mountains... But... |
| 06-16 | Seneca | Letters to Lucilius, 14 | Referência errada | Cartas a Lucílio 92 (primeira frase) e 14 (segunda) | No one is free who is a slave to the body. For not only are our masters many, but our s... |
| 06-17 | Marcus Aurelius | Meditations, 8.52 | Verificada |  | He who does not know what the world is, does not know where he is. And he who does not... |
| 06-18 | Epictetus | Discourses, 1.6 | Não encontrada |  | It is during the periods of greatest adversity that the greatest opportunities arise. |
| 06-19 | Marcus Aurelius | Meditations, 4.24 | Verificada |  | Most of what we say and do is unnecessary. Remove it, and you will have more time and l... |
| 06-20 | Seneca | On the Constancy of the Wise, 5.4 | Não encontrada |  | The happy man is not he who does not feel the changes of fortune, but he who is not ups... |
| 06-21 | Seneca | Letters to Lucilius, 1 | Referência errada | Cartas a Lucílio 24 | You are dying daily, daily losing a part of life; and even while we are growing, our li... |
| 06-22 | Marcus Aurelius | Meditations, 5.6 | Não encontrada |  | Suppose that you are dignified not by what you receive, but by what you give. |
| 06-23 | Seneca | Letters to Lucilius, 78 | Verificada |  | Two elements must be rooted out: the fear of future suffering, and the recollection of... |
| 06-24 | Seneca | On the Shortness of Life, 3 | Verificada |  | How much time do we have left? We live as if we were eternal, but human frailty is forg... |
| 06-25 | Epictetus | Enchiridion, 21 | Verificada |  | Let death and exile, and all other things which appear terrible, be daily before your e... |
| 06-26 | Marcus Aurelius | Meditations, 11.18 | Não encontrada |  | When you are angry, remember that not only is it bad to act under the impulse of anger,... |
| 06-27 | Seneca | On Anger, 2.14 | Não encontrada |  | It is much better to repress anger than to be swept along by it. Learn to subdue it, no... |
| 06-28 | Seneca | Letters to Lucilius, 13 | Paráfrase |  | Most of the things we fear never materialize. |
| 06-29 | Marcus Aurelius | Meditations, 4.10 | Verificada |  | Consider that everything that happens, happens justly. Observe carefully and you will f... |
| 06-30 | Epictetus | Fragments, 36 | Não encontrada |  | Happy is he who learns from the mistakes of others. |
| 07-01 | Seneca | Letters to Lucilius, 33 | Autor errado | Oliver Wendell Holmes | The mind that opens to a new idea never returns to its original size. |
| 07-02 | Marcus Aurelius | Meditations, 2.1 | Não encontrada |  | Of all social bonds, the most important is that which binds us to humanity. |
| 07-03 | Epictetus | Discourses, 2.17 | Verificada |  | It is impossible for a man to learn what he thinks he already knows. |
| 07-04 | Seneca | Letters to Lucilius, 71 | Verificada |  | There is no favorable wind for the sailor who doesn't know where to go. |
| 07-05 | Marcus Aurelius | Meditations, 9.12 | Não encontrada |  | What impedes action impedes growth. |
| 07-06 | Seneca | Letters to Lucilius, 98 | Verificada |  | The man who suffers before it is necessary, suffers more than is necessary. |
| 07-07 | Epictetus | Discourses, 4.4 | Não encontrada |  | Don't be dragged along by what doesn't belong to you, but choose what is best and hold... |
| 07-08 | Seneca | On the Shortness of Life, 1 | Não encontrada |  | Most of the time we think we're gaining, we're actually losing. |
| 07-09 | Marcus Aurelius | Meditations, 5.16 | Verificada |  | Your mind will take the color of your thoughts. |
| 07-10 | Epictetus | Discourses, 1.15 | Verificada |  | Philosophy does not promise to secure anything external for man. |
| 07-11 | Seneca | Letters to Lucilius, 2 | Verificada |  | It is not the man who has too little, but the man who craves more, that is poor. |
| 07-12 | Marcus Aurelius | Meditations, 8.33 | Verificada |  | Receive without pride, let go without attachment. |
| 07-13 | Epictetus | Discourses, I.1 | Não encontrada | referência "Discourses, I.1" inválida | Real power is not having everything we want, but wanting only what we have. |
| 07-14 | Seneca | On Anger, 2.5 | Referência errada | Sobre a Vida Feliz 3 | All cruelty springs from weakness. |
| 07-15 | Marcus Aurelius | Meditations, 6.51 | Não encontrada |  | A life well-lived is long. |
| 07-16 | Epictetus | Discourses, 1.24 | Verificada |  | Circumstances don't make the man, they reveal him. |
| 07-17 | Seneca | On the Happy Life, 1.2 | Paráfrase |  | We live not according to reason, but according to imitation. |
| 07-18 | Marcus Aurelius | Meditations, 5.31 | Não encontrada |  | Endurance during adversities is a characteristic of the educated mind. |
| 07-19 | Seneca | On Anger, 3.13 | Paráfrase |  | It is no small gain if you practice self-control during anger. |
| 07-20 | Epictetus | Enchiridion, 17 | Verificada |  | Remember that you are an actor in a play, of the sort the author wants: short, if he wa... |
| 07-21 | Marcus Aurelius | Meditations, 5.9 | Não encontrada |  | What will prevent me from following nature without slipping? And if I slip, I will reme... |
| 07-22 | Epictetus | Discourses, 4.4.1 | Não encontrada |  | What are we seeking? Tranquility. So look: do you become more tranquil by fighting? |
| 07-23 | Seneca | On Benefits, 3.30 | Referência errada | Sobre a Brevidade da Vida 15 | We don't choose our parents, but we can choose how we relate to them. |
| 07-24 | Seneca | Letters to Lucilius, 95 | Verificada |  | Life without purpose is wandering without direction. |
| 07-25 | Seneca | Letters to Lucilius, 70 | Paráfrase | provérbio que Sêneca cita para contestar | Where there is life, there is hope. |
| 07-26 | Marcus Aurelius | Meditations, 11.34 | Não encontrada |  | Be prepared to lose without sorrow what you will eventually have to surrender. |
| 07-27 | Epictetus | Discourses, 1.19 | Não encontrada |  | You cannot change the human condition, but you can change how you view it. |
| 07-28 | Seneca | Letters to Lucilius, 2 | Não encontrada |  | Wealth consists not in having great possessions, but in having few wants. |
| 07-29 | Marcus Aurelius | Meditations, 6.6 | Verificada |  | The best revenge is to not be like your enemy. |
| 07-30 | Seneca | Letters to Lucilius, 71 | Verificada |  | No wind is favorable for the sailor who doesn't know to which port he is sailing. |
| 07-31 | Epictetus | Discourses, 4.7 | Não encontrada |  | Times change, the wise adapt. |
| 08-01 | Seneca | On Anger, 3.30 | Não encontrada |  | The angry man wishes for what he will not obtain. |
| 08-02 | Epictetus | Discourses, 4.12 | Não encontrada |  | You will only master your destiny when you have mastered yourself. |
| 08-03 | Marcus Aurelius | Meditations, 8.29 | Não encontrada |  | The first rule is to keep the soul tranquil. The second is to confront things face to f... |
| 08-04 | Seneca | Letters to Lucilius, 71 | Não encontrada |  | Wisdom lies in knowing what should be done; virtue, in doing it. |
| 08-05 | Epictetus | Discourses, 2.16 | Não encontrada |  | Three things we should always keep in mind: what we are doing, how we are doing it, and... |
| 08-06 | Seneca | Letters to Lucilius, 39 | Referência errada | Sobre a Tranquilidade da Alma 9 | All excess is a defect. |
| 08-07 | Marcus Aurelius | Meditations, 7.47 | Verificada |  | Observe the movement of the stars as if you were revolving with them, and constantly re... |
| 08-08 | Epictetus | Fragments, 14 | Referência errada | Fragmentos 142 | Nature gave us one tongue and two ears so we could hear twice as much as we speak. |
| 08-09 | Marcus Aurelius | Meditations, 7.57 | Verificada |  | Love only what happens to you and what is destined for you. For what could more aptly f... |
| 08-10 | Seneca | On Providence, 4.5 | Não encontrada |  | When the storm catches the sailor at sea, he does not occupy himself with cursing the s... |
| 08-11 | Seneca | Letters to Lucilius, 92 | Autor errado | Marco Aurélio, Meditações 4.41 (e com o sentido invertido) | You are not a soul carrying a corpse, as Epictetus used to say, but a body carried by t... |
| 08-12 | Epictetus | Enchiridion, 17 | Verificada |  | Remember that you are merely an actor in a play, which the director has chosen. |
| 08-13 | Seneca | On the Firmness of the Wise Man, 9.3 | Não encontrada |  | Let the force of your spirit carry you to higher regions and place you above what is in... |
| 08-14 | Marcus Aurelius | Meditations, 4.39 | Não encontrada |  | If someone wants to hurt you, let them do so. You only concern yourself with not doing... |
| 08-15 | Seneca | Letters to Lucilius, 9 | Paráfrase |  | There is no happiness for one who does not feel happy. |
| 08-16 | Epictetus | Discourses, 2.18 | Não encontrada |  | True victory lies not in conquering others, but in conquering our own passions. |
| 08-17 | Epictetus | Discourses, 1.25 | Paráfrase |  | Why do you torment yourself with what is not in your control? |
| 08-18 | Seneca | Letters to Lucilius, 95 | Não encontrada |  | Reason, once it has adopted a course, proceeds steadily. |
| 08-19 | Seneca | Letters to Lucilius, 76 | Verificada |  | No one becomes wise by accident. |
| 08-19 | Seneca | On Clemency, 3.2 | Não encontrada | referência inválida: Sobre a Clemência tem só 2 livros | Good deeds are the only things that never lose their value, no matter how much time pas... |
| 08-20 | Marcus Aurelius | Meditations, 11.18 | Não encontrada |  | Conquering anger is harder than moving a heavy stone. |
| 08-21 | Epictetus | Discourses, 4.1 | Não encontrada |  | What does it mean to lose? To have what one possessed taken away. But you have the powe... |
| 08-22 | Seneca | Letters to Lucilius, 104 | Verificada |  | It is not because things are difficult that we do not dare; it is because we do not dar... |
| 08-23 | Marcus Aurelius | Meditations, 5.3 | Não encontrada |  | Your strength lies in being master of yourself, not servant to others. |
| 08-24 | Marcus Aurelius | Meditations, 7.69 | Não encontrada |  | To live each day as if it were your last does not mean feverish haste and restlessness,... |
| 08-25 | Epictetus | Discourses, 2.1 | Referência errada | Enchiridion 5 | Death is not terrible; what is terrible is the opinion that death is terrible. |
| 08-26 | Seneca | On Tranquility of Mind, 13.2 | Não encontrada |  | To understand the things you cannot change is to understand yourself. |
| 08-27 | Seneca | Letters to Lucilius, 37 | Não encontrada |  | Where there is reason, there is freedom. |
| 08-28 | Marcus Aurelius | Meditations, 7.68 | Não encontrada |  | Keep your eyes fixed on the goal ahead and not on the distractions around you. |
| 08-29 | Seneca | Letters to Lucilius, 27 | Referência errada | Sobre a Vida Feliz 12 | When modesty is lost, it never returns. |
| 08-30 | Epictetus | Fragments, 24 | Não encontrada |  | The wise man does not follow the crowd; the crowd follows the wise man. |
| 08-31 | Marcus Aurelius | Meditations, 9.3 | Não encontrada |  | He who fears death will live as a slave all his life. |
| 09-01 | Seneca | Letters to Lucilius, 33 | Não encontrada |  | You don't know what you're capable of until you try. |
| 09-02 | Seneca | On Benefits, 3.1 | Referência errada | Cartas a Lucílio 81 | Nothing is more honorable than a grateful heart. |
| 09-03 | Marcus Aurelius | Meditations, 6.50 | Não encontrada |  | To know the worth of a man, observe how he treats his inferiors, not his equals. |
| 09-04 | Seneca | On Providence, 4.3 | Não encontrada |  | Higher is the one who stands tall in the face of adversity than the one who has never f... |
| 09-05 | Marcus Aurelius | Meditations, 6.21 | Verificada |  | If someone is able to show me and prove to me that I do not think or act right, I will... |
| 09-06 | Seneca | Letters to Lucilius, 104 | Verificada |  | It is not because things are difficult that we do not dare; it is because we do not dar... |
| 09-07 | Marcus Aurelius | Meditations, 10.16 | Verificada |  | Waste no more time arguing about what a good man should be. Be one. |
| 09-08 | Seneca | Letters to Lucilius, 7 | Paráfrase |  | He who teaches learns twice. |
| 09-09 | Seneca | Letters to Lucilius, 71 | Verificada |  | No wind is favorable to a ship without destination. |
| 09-10 | Marcus Aurelius | Meditations, 8.48 | Verificada |  | The mind that is free from passions is a fortress: no man has a more secure place of re... |
| 09-11 | Seneca | Letters to Lucilius, 9 | Verificada |  | If you want to be loved, love. |
| 09-12 | Seneca | Letters to Lucilius, 108 | Não encontrada |  | It is of no use to pass among men, if we pass without improving either ourselves or oth... |
| 09-13 | Epictetus | Discourses, 4.9 | Não encontrada |  | Do what you will, and say what you will, with sincerity of heart. |
| 09-14 | Marcus Aurelius | Meditations, 6.31 | Não encontrada |  | The taste of life is in the struggle, not in the victory. |
| 09-15 | Seneca | Letters to Lucilius, 82 | Não encontrada |  | We need to learn many things in order to avoid having to learn them from direct experie... |
| 09-16 | Epictetus | Discourses, 1.4 | Não encontrada |  | He who controls himself controls his destiny. |
| 09-17 | Epictetus | Enchiridion, 48 | Verificada |  | The signs of a proficient in philosophical life are: he censures no one, he praises no... |
| 09-18 | Seneca | Letters to Lucilius, 2 | Não encontrada |  | Wealth consists not in having great possessions, but in having few wants. |
| 09-19 | Epictetus | Fragments, 28 | Não encontrada |  | The words of the wise are few, but heavy as gold. |
| 09-20 | Marcus Aurelius | Meditations, 8.51 | Não encontrada |  | The cause of man's unhappiness is not in external things, but within himself; likewise,... |
| 09-21 | Seneca | Letters to Lucilius, 90 | Paráfrase |  | Nature does not give virtue; we become good by effort. Virtue is not something that can... |
| 09-22 | Epictetus | Discourses, 3.13 | Não encontrada |  | If you want to be happy, live according to nature. |
| 09-23 | Marcus Aurelius | Meditations, 7.26 | Verificada |  | Every time someone does me harm, I discuss with myself whether the offender knows or do... |
| 09-24 | Marcus Aurelius | Meditations, 4.19 | Não encontrada |  | How vain and futile it is to seek applause, when we can cultivate tranquility within ou... |
| 09-25 | Seneca | Letters to Lucilius, 94 | Não encontrada |  | The resistance of most comes from lack of faith in themselves. |
| 09-26 | Epictetus | Fragments, 52 | Não encontrada |  | Envy is an admission of inferiority. |
| 09-27 | Seneca | On Anger, 2.12 | Não encontrada |  | Strength of character consists not in bringing down your adversary, but in containing y... |
| 09-28 | Marcus Aurelius | Meditations, 9.40 | Não encontrada |  | Avoid placing possessions, positions, or people too high in your mind, for when you los... |
| 09-29 | Epictetus | Discourses, 1.12 | Não encontrada |  | The more complex our lives become, the less likely we are to live well. |
| 09-30 | Seneca | Letters to Lucilius, 108 | Não encontrada |  | Let each one exercise the art for which he has a natural aptitude. |
| 10-01 | Marcus Aurelius | Meditations, 10.18 | Não encontrada |  | Autumn teaches us that even falling can be beautiful. |
| 10-02 | Epictetus | Discourses, 1.17 | Referência errada | Diatribes 1.12 | Everything that happens, happens as it should. |
| 10-03 | Seneca | Letters to Lucilius, 107 | Paráfrase |  | The wise man allows each thing to follow its nature, except those things that are in hi... |
| 10-04 | Marcus Aurelius | Meditations, 4.36 | Verificada |  | Don't be perturbed. The nature of the whole is change. Nothing is so loved by nature as... |
| 10-05 | Epictetus | Discourses, 3.2 | Verificada |  | There are three areas in which someone who is going to be good and noble must be traine... |
| 10-06 | Seneca | Letters to Lucilius, 8 | Não encontrada |  | The body needs food, not delicacies. The feet don't need golden sandals, but protection. |
| 10-07 | Marcus Aurelius | Meditations, 8.22 | Não encontrada |  | Don't be overwhelmed by the amount you still have to read, but take the book in hand an... |
| 10-08 | Epictetus | Fragments, 89 | Verificada |  | A ship should not be held by a single anchor, nor life by a single hope. |
| 10-09 | Seneca | Letters to Lucilius, 42 | Paráfrase |  | The most important part of personal elevation is to evolve beyond the things that don't... |
| 10-10 | Marcus Aurelius | Meditations, 7.28 | Não encontrada |  | Withdraw into yourself, especially when you are forced to be among a crowd. |
| 10-11 | Marcus Aurelius | Meditations, 4.49 | Verificada |  | A man should be like a rock, against which the waves continually break, but it stands f... |
| 10-12 | Epictetus | Discourses, 3.23 | Não encontrada |  | Don't be concerned if others don't appreciate you; be concerned if you don't appreciate... |
| 10-13 | Seneca | Letters to Lucilius, 89 | Referência errada | Cartas a Lucílio 34 | The best part of human goodness is the constant striving for improvement. |
| 10-14 | Seneca | On Providence, 5.2 | Não encontrada |  | It is in adversity that we discover whether we truly seek wisdom or merely its rewards. |
| 10-15 | Marcus Aurelius | Meditations, 6.52 | Não encontrada |  | He who concerns himself with others' opinion puts himself under their power. |
| 10-16 | Marcus Aurelius | Meditations, 9.31 | Não encontrada |  | Prudence teaches us what to do and what to avoid; justice, how to act honorably in soci... |
| 10-18 | Marcus Aurelius | Meditations, 10.8 | Não encontrada |  | Actions speak louder than words. |
| 10-19 | Seneca | On Providence, 4.1 | Paráfrase |  | Calamities reveal character. Prosperity conceals it. |
| 10-20 | Epictetus | Discourses, A2.14 | Não encontrada | referência "Discourses, A2.14" inválida | Better to teach by example than by precept. |
| 10-21 | Seneca | Letters to Lucilius, 119 | Não encontrada |  | Feel need for the necessary and no need for the superfluous. |
| 10-22 | Seneca | On Tranquility of Mind, 3.3 | Não encontrada |  | When we are alone, let us call it peace and not loneliness. |
| 10-23 | Epictetus | Discourses, 3.7 | Não encontrada |  | The wise man is not subject to either error, or remorse, or the need to change. |
| 10-24 | Marcus Aurelius | Meditations, 4.41 | Não encontrada |  | Those who have given to the body, have given to the grave. Those who have given to the... |
| 10-25 | Epictetus | Discourses, 3.22 | Não encontrada |  | Don't worry about what others think of you. Worry about what you think of yourself. |
| 10-26 | Seneca | Letters to Lucilius, 65 | Referência errada | Sobre o Ócio 5 | Nature has given us an inquiring spirit and made us spectators of the world's spectacle. |
| 10-27 | Seneca | Letters to Lucilius, 66 | Verificada |  | Virtue is nothing else than right reason. |
| 10-28 | Marcus Aurelius | Meditations, 6.30 | Não encontrada |  | When attacked by evil, I oppose to myself the principles of virtue. |
| 10-29 | Epictetus | Fragments, 11 | Não encontrada |  | The difference between the prince and the slave is only one: one begins to do for himse... |
| 10-30 | Marcus Aurelius | Meditations, 5.6 | Autor errado | Epicteto, Fragmentos 88 | The sun does not wait for prayers or invocations to rise; but immediately shines and is... |
| 10-31 | Seneca | Letters to Lucilius, 71 | Verificada |  | No wind blows in favor of the ship that doesn't know to which port it is heading. |
| 11-01 | Seneca | Letters to Lucilius, 95 | Referência errada | Sobre a Vida Feliz 8 (sentido alterado) | To live according to nature is the same as to live according to virtue. |
| 11-02 | Epictetus | Enchiridion, 8 | Verificada |  | Don't seek for events to happen as you wish, but wish them to happen as they actually d... |
| 11-03 | Marcus Aurelius | Meditations, 2.12 | Autor errado | Epicteto, Enchiridion 5 | Death is not terrible, only the opinion about death, which makes it seem terrible. |
| 11-04 | Seneca | On Providence, 4.7 | Não encontrada |  | Just as the earth loves the rain, the wise soul loves challenge. |
| 11-05 | Epictetus | Discourses, 4.8 | Autor errado | Jiddu Krishnamurti | It is no demonstration of health to be well in a sick society. |
| 11-06 | Marcus Aurelius | Meditations, 4.26 | Autor errado | Benjamin Franklin | Lost time is never found again. |
| 11-07 | Seneca | On Providence, 2.2 | Não encontrada |  | No one becomes strong without resistance. What doesn't challenge you, doesn't change you. |
| 11-08 | Epictetus | Discourses, 1.4 | Referência errada | Enchiridion 8 | Do not try to make events happen as you want them to, but make your will conform to eve... |
| 11-09 | Marcus Aurelius | Meditations, 12.1 | Paráfrase |  | Be unconcerned with everything except living honorably and performing just actions. |
| 11-10 | Seneca | Letters to Lucilius, 44 | Autor errado | Chamfort | It is difficult to find happiness within ourselves, and impossible to find it anywhere... |
| 11-11 | Marcus Aurelius | Meditations, 4.3 | Verificada |  | The universe is transformation; life is opinion. |
| 11-12 | Epictetus | Discourses, 2.10 | Paráfrase |  | Examine who you are, what you have come to do here, and from whom you have learned; div... |
| 11-13 | Marcus Aurelius | Meditations, 7.68 | Referência errada | Meditações 9.42 | In any situation, remember to look within yourself and see what virtue nature has given... |
| 11-14 | Epictetus | Enchiridion, 50 | Não encontrada |  | What others think or say about me is not my concern, but rather what I myself do. |
| 11-15 | Seneca | Letters to Lucilius, 16 | Não encontrada |  | True wisdom lies in being prepared for whatever change fortune may bring. |
| 11-16 | Marcus Aurelius | Meditations, 7.9 | Não encontrada | frase moderna popular | You have power over your mind - not outside events. Realize this, and you will find str... |
| 11-17 | Epictetus | Discourses, 4.3 | Não encontrada |  | Constancy is the foundation of all virtues; without it, no wisdom can be built. |
| 11-18 | Epictetus | Discourses, 2.1 | Não encontrada |  | If you want to acquire knowledge, be willing to appear ignorant. |
| 11-19 | Seneca | Letters to Lucilius, 104 | Não encontrada |  | Do not say that something is impossible until you have tried and failed. |
| 11-20 | Seneca | Letters to Lucilius, 90 | Referência errada | Cartas a Lucílio 75 | The most powerful person is the one who has mastery over themselves. |
| 11-21 | Marcus Aurelius | Meditations, 11.5 | Não encontrada |  | Since we have everything we need for greatness, now is the time to make use of it. |
| 11-22 | Seneca | Letters to Lucilius, 2 | Verificada |  | It is not the man who has little who is poor, but he who craves more. |
| 11-23 | Seneca | On the Happy Life, 4 | Não encontrada |  | Wisdom is finding the balance between necessity and desire. |
| 11-24 | Epictetus | Discourses, 3.2 | Não encontrada |  | A serene mind produces balance, and from balance wisdom is born. |
| 11-25 | Seneca | On Providence, 2.1 | Paráfrase |  | Every adversity is an exercise to strengthen us, not a punishment to destroy us. |
| 11-26 | Seneca | On the Shortness of Life, 9.1 | Verificada |  | The greatest obstacle to living is expectancy, which depends on tomorrow and wastes today. |
| 11-27 | Seneca | On the Shortness of Life, 2 | Verificada |  | Each of our lives is long enough if we know how to use it well. |
| 11-28 | Epictetus | Discourses, 1.1 | Não encontrada |  | Wisdom consists in knowing how to distinguish between what we can change and what we ca... |
| 11-29 | Marcus Aurelius | Meditations, 7.67 | Não encontrada |  | Happiness depends more on virtue than on fortune. |
| 11-30 | Seneca | Letters to Lucilius, 20 | Paráfrase |  | Let your words not be empty, but full of meaning; and let your actions reflect your words. |
| 12-01 | Seneca | Letters to Lucilius, 18 | Não encontrada |  | Winter teaches us the art of going inward and reflection. |
| 12-02 | Epictetus | Discourses, 3.13 | Autor errado | Marco Aurélio, Meditações 3.13 | Just as physicians have their instruments ready for emergencies, so have ready principl... |
| 12-03 | Marcus Aurelius | Meditations, 4.3 | Não encontrada |  | The soul finds its place in stillness. Observe how tranquil nature is during winter. |
| 12-04 | Epictetus | Discourses, 2.11 | Não encontrada |  | As the year ends, lose the habit of saying 'I am ignorant of this matter' and you will... |
| 12-05 | Seneca | Letters to Lucilius, 27 | Não encontrada |  | Looking back on the year, celebrate virtue, not wealth; and know that joy lies in the a... |
| 12-06 | Marcus Aurelius | Meditations, 10.18 | Referência errada | Meditações 4.3 | All that we see will change and soon cease to exist. Think of how many changes you have... |
| 12-07 | Seneca | On the Shortness of Life, 9 | Não encontrada |  | The time for preparation for the future is ending. Today is the time to act. |
| 12-08 | Epictetus | Fragments, 115 | Não encontrada |  | The good man is not concerned with the passing of years, for virtue does not diminish w... |
| 12-09 | Seneca | On Anger, 3.36 | Verificada |  | Before sleep, review the day that has passed: what evil have I avoided? what good have... |
| 12-10 | Marcus Aurelius | Meditations, 4.21 | Não encontrada |  | Everything changes, nothing perishes. Death is transformation, not destruction. |
| 12-11 | Seneca | Letters to Lucilius, 107 | Não encontrada |  | No storm lasts forever. Learn to bear patiently what you cannot avoid. |
| 12-12 | Epictetus | Discourses, 1.26 | Não encontrada |  | The man who makes no mistakes learns nothing. Consider your mistakes as lessons, not as... |
| 12-13 | Epictetus | Discourses, 4.1 | Não encontrada |  | True freedom is being master of your own choices. |
| 12-14 | Marcus Aurelius | Meditations, 7.69 | Não encontrada |  | Each day is a new life for the wise. |
| 12-15 | Seneca | On the Shortness of Life, 1 | Autor errado | Hipócrates (aforismo que Sêneca cita em Sobre a Brevidade da Vida 1) | Life is short, art is long, opportunity fleeting. |
| 12-16 | Epictetus | Enchiridion, 6 | Não encontrada |  | It's not what you have, but how you think about what you have that matters. |
| 12-17 | Marcus Aurelius | Meditations, 5.16 | Não encontrada |  | The mind at peace with itself is at peace with the world. |
| 12-18 | Seneca | On Providence, 1.4 | Referência errada | Sobre a Ira 3.12 | Time reveals the truth of all things. |
| 12-19 | Epictetus | Discourses, 3.15 | Referência errada | Diatribes 4.1 (redação moderna) | Freedom is not doing what you want, but wanting what you do. |
| 12-20 | Marcus Aurelius | Meditations, 7.27 | Não encontrada |  | True wealth is the absence of unnecessary desires. |
| 12-21 | Seneca | On the Happy Life, 20.2 | Não encontrada |  | At the end of each cycle, evaluate not what you have gained, but how you have behaved. |
| 12-22 | Epictetus | Discourses, 2.17 | Paráfrase |  | Wisdom begins with accepting one's own ignorance. |
| 12-23 | Marcus Aurelius | Meditations, 8.48 | Paráfrase |  | The tranquil mind is stronger than any fortress. |
| 12-24 | Seneca | On the Shortness of Life, 8 | Não encontrada |  | Life is a gift, use it wisely. |
| 12-25 | Marcus Aurelius | Meditations, 6.38 | Autor errado | filme Gladiador (2000) | What we do in the present echoes in eternity; each virtuous action leaves its mark on t... |
| 12-26 | Marcus Aurelius | Meditations, 11.18 | Paráfrase |  | True strength lies in gentleness and calmness. |
| 12-27 | Marcus Aurelius | Meditations, 10.30 | Verificada |  | Consider when you are annoyed with someone: What is my own evil? In what way do I have... |
| 12-28 | Epictetus | Discourses, 4.1 | Autor errado | Epicteto, Fragmentos 114 | No one is free who is not master of himself. |
| 12-29 | Marcus Aurelius | Meditations, 3.9 | Não encontrada |  | Perfectly in accord with itself is the soul that acts truthfully without distortion. |
| 12-30 | Seneca | Letters to Lucilius, 45 | Verificada |  | It is quality rather than quantity that matters. Long speeches often exceed understanding. |
| 12-31 | Epictetus | Discourses, 1.1 | Não encontrada |  | At the end of each year, examine what you can control and accept what you cannot. There... |
