---
title: "AI Owes Philosophy a Citation"
subtitle: "Scaling, agents, skills, world models: nine working terms of AI, the philosophy behind each, and who gets named."
date: November 30, 2026
---

AI labs now do philosophical work. They write constitutions for their models, study whether a model can suffer, and test whether it can describe its own thinking. Their documents rarely say whose ideas they are using.

That matters for a practical reason. When an idea is used without its source, the known objections to it are left behind.

I looked for two things: philosophical ideas that AI research already uses, and useful ones it does not use yet. Where I say "not found", I mean one search, not proof.

The argument has four steps. Labs borrow philosophy and rarely cite it. When the name is dropped, the objection is dropped with it. Some debts were reinvented or denied. And ideas that bear on what comes next are still unused. Along the way I go through nine of the field's working terms: scaling, chain of thought, skill, world model, embodied intelligence, agent, harness, open source and recursive self-improvement.

## Labs borrow philosophy and rarely cite it

Philosophy reaches AI in three ways. A philosopher's student brings it into the field. An engineer builds the idea as a working system. Or a lab arrives at the idea again and does not name it. The third way is the most common, and it is the one that loses the credit.

![Three ways philosophy reaches AI, with one example of each. Diagram drawn for this article.](fig-three-ways.svg)

Credit survives when a person or a working system carries the idea. It is lost when a lab arrives at the idea again.

Two cases show that naming the source costs nothing. Rawls proposed choosing rules without knowing who you will be. A [DeepMind study](https://deepmind.google/blog/how-can-we-build-human-values-into-ai/) put 2,508 people in that position, and they chose an AI that helps the worst-off first. Kant held that a mind must combine its sensations into one coherent account. [Richard Evans](https://arxiv.org/abs/1910.02227v1) at DeepMind built that as a program, the Apperception Engine. Both name their philosopher.

The usual case is different. [Claude's constitution](https://www.anthropic.com/constitution) is built on virtue ethics, the view that good judgment beats a list of rules. It relies on reflective equilibrium, which is Rawls's term for testing principles against cases until they fit. It thanks philosophers as reviewers. In the text as I read it, no idea is credited to a named thinker.

Benchmarks are a second case. Turing proposed judging a machine by its behaviour, and every benchmark does that. [Kalaitzidis](https://arxiv.org/pdf/2605.14167.pdf) argues that each benchmark also assumes a theory of the skill it measures, and that unexamined theories narrow what counts as progress.

The pattern is not ignorance. The people writing these documents know the philosophy, and several are philosophers. [Google DeepMind](https://www.varsity.co.uk/news/31553) gave Henry Shevlin the job title Philosopher in May 2026. Labs hire philosophers and still publish without citing philosophy.

## When the name is dropped, the objection goes with it

A named idea comes with the arguments already made against it. An unnamed idea is treated as new, and those arguments have to be found again. Three working terms show this.

**Scaling.** The claim is that a larger model, more data and more computing power produce more capability. Two philosophical positions are inside it. The first is empiricism: knowledge comes from experience, not from built-in structure. [Sutton's 2019 essay](http://www.incompleteideas.net/IncIdeas/BitterLesson.html), the usual reference for scaling, names no philosopher. [Cameron Buckner's 2023 book](https://philsci-archive.pitt.edu/21950/2/Buckner%20-%20DL2RM-%20CH1.pdf) supplies the history. The classical empiricists also assumed general faculties such as memory and imagination, so the claim that data and compute are enough goes further than they did.

The second position is that more of the same becomes different in kind. The [2022 paper on "emergent abilities"](https://hai.stanford.edu/news/examining-emergent-abilities-large-language-models) takes this from the physicist Philip Anderson. [Anderson's 1972 essay](https://www.mit.edu/~kardar/research/seminars/EPB/PWA-Science72.pdf) credits Marx for it in one sentence, and Marx, in Capital, had credited Hegel. Hegel's name did not reach the AI paper. Whether those abilities count as emergence at all [is still argued](https://arxiv.org/html/2506.11135).

![How one idea lost its first author on the way to AI: Hegel to Marx to Anderson (1972) to the 2022 paper on emergent abilities. Diagram drawn for this article.](fig-name-drops-out.svg)

**Chain of thought.** A model writes out its reasoning steps before it answers. [Forty-one authors](https://arxiv.org/abs/2507.11473) from OpenAI, Google DeepMind, Anthropic and other groups proposed monitoring that text as a safety measure. The research question is called faithfulness: did the written reasoning produce the answer? [Studies](https://arxiv.org/pdf/2503.08679) find that models sometimes settle on an answer first and write the reasoning afterwards. Donald Davidson set the same test for people in 1963: a stated reason explains an action only if it also caused the action. Elizabeth Anscombe had made the question "Why?" the way to learn what someone intends. A model always gives a reason, and nobody can yet confirm it is the real one. I found no faithfulness paper that cites Davidson.

**Skill.** [Anthropic's Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) are folders of written instructions that a model loads when a task needs them. Anthropic compares building one to putting together "an onboarding guide for a new hire". Gilbert Ryle argued in 1949 that knowing how to do something is different from knowing facts about it. Zhuangzi's wheelwright 轮扁 said it earlier: 得之于手而应于心，口不能言. His hand had the skill, he could not put it in words, and he could not teach it to his own son. A skill file assumes the opposite, that know-how can be written down. That holds when the model already has the ability and the file adds local facts, which is what the new-hire comparison concedes. I found no skills document that mentions Ryle.

The same objection applies to written rules of any kind. Wittgenstein showed that no rule explains how to apply itself, and a [2024 paper](https://link.springer.com/article/10.1007/s13347-024-00761-9) calls this the core of the problem of getting AI to do what we mean. It applies to written values too. [Critics on LessWrong](https://www.lesswrong.com/posts/bD9jmomuY3kbxmjjz/does-anthropic-s-constitution-really-capture-virtue-ethics) say virtue comes from practice, and that training on a list of virtues rewards compliance.

Where the name stayed, the objection stayed. Searle argued that manipulating symbols is not understanding, and that is still the main objection to language models, as [Grindrod](https://arxiv.org/pdf/2404.09576.pdf) lays out. Wittgenstein's view that a word means what people do with it reached AI through his student [Margaret Masterman](https://arxiv.org/pdf/2302.01570), who built early machine translation on it. Credit can also be given too easily. That story skips the key linguist, Zellig Harris, who came from a different school, and Gödel gets cited for limits that belong as much to Turing.

## Some debts were reinvented or denied

The next terms describe systems that act in the world and report on themselves. Here the philosophy was not only left unnamed. Parts of it were worked out again, and one part was denied in print.

**World model.** An internal model of the surroundings that a system uses to predict what happens next. The philosopher and psychologist Kenneth Craik proposed in 1943 that an organism carries a "small-scale model" of external reality, as [Quanta](https://quantamagazine.org/world-models-an-old-idea-in-ai-mount-a-comeback-20250902) recounts. [LeCun's 2022 paper](https://openreview.net/pdf?id=BZ5a1r-kVsf) credits Craik, as psychology. In April 2026 [LeCun and Schmidhuber argued in public](https://edtechinnovationhub.com/news/6dsnebjgpjgww53zs5fyghm4mhxayb) over who deserves credit for world models. The field does argue about credit when the credit is its own.

**Embodied intelligence.** The opposing position: intelligence starts from a body acting in the world, not from an internal model. Heidegger and Merleau-Ponty argued this, and Hubert Dreyfus brought it to AI from the 1960s. By [his own account](https://www.bohrium.com/paper-details/why-heideggerian-ai-failed-and-how-fixing-it-would-require-making-it-more-heideggerian/811959642513997824-2508), MIT's lab was hostile at first, and Terry Winograd later changed his research because of it. [Philip Agre](https://www.pages.gseis.ucla.edu/faculty/agre/shr.html), who built AI systems himself, wrote that most senior researchers he knew "stoutly deny" being affected by Dreyfus, while their research addressed the difficulties he predicted. In 1991 [Rodney Brooks](https://jmvidal.cse.sc.edu/library/brooks91b.pdf) built robots on the principle that the world should serve as its own model. His paper has a section titled "It isn't German philosophy", which says the work rests on engineering alone. Today [Hoffmann and Patni](https://arxiv.org/abs/2505.10705) argue that AI-powered robots are only "weakly embodied". The current approach takes models built for language and vision and uses them to drive robots, which is the design this tradition argued against.

The tradition has a limit. It describes experience from the first-person view, and nobody can yet establish whether a model has one.

**Agent.** In current usage, a model that calls tools in a loop until a task is done. One [2026 specification](https://arxiv.org/pdf/2610.40917) defines an agent by that loop. In the 1990s the term came with a named philosopher. [BDI agents](https://www.ijcai.org/proceedings/2020/0684.pdf), for beliefs, desires and intentions, implemented Michael Bratman's 1987 account of how people plan, and cited it. Bratman's main point was that an intention is a commitment: it stays fixed while the details are worked out, and that keeps a long plan on course. Law has an older meaning. An agent acts on behalf of someone else, who answers for it. [Noam Kolt](https://arxiv.org/abs/2501.07913) applies that body of law to AI agents. The engineering term now carries both meanings, and which one applies decides who is responsible.

**Harness.** The software around the model: the loop, the tools, the memory, the permissions. Here the source is named. Andy Clark and David Chalmers argued in 1998 that a notebook a person reliably consults is part of that person's memory. A [2026 paper on agentic language models](https://arxiv.org/pdf/2610.13455) cites them to make the same point about a model: a capacity the bare model lacks may exist once the harness is added. The consequence is practical. A test of the bare model does not describe the system people use.

**Interpretability.** The study of how a model works inside. It already uses the philosophy of science, though [Williams and co-authors](https://arxiv.org/abs/2506.18852v1) report that researchers have only begun to admit their questions are philosophical. It has not yet used the philosophers who studied experiments and classification. I asked Gemini to look for prior papers on the four links below. It could not name one, and it pointed out a weakness in each.

Ian Hacking held that a thing is real if you can use it to change something else. Researchers locate a signal inside a model, strengthen it, and the model's behaviour changes. That is Hacking's standard. The weakness is that strengthening a signal can put the model in states it never reaches in normal use, and a [replication by Ronge, Maier and Eberhardt](https://arxiv.org/html/2601.03047v1) found such results unstable. Nelson Goodman showed that the same facts can be classified in more than one valid way. Different analysis tools divide the same model into different parts.

![Goodman's point applied to a model: the same twelve dots, divided by two different tools. Diagram drawn for this article.](fig-two-tools.svg)

This is Goodman's point applied to a model: the parts depend on the tool, so no single division is the true one by default.

Plato and Zhuangzi both held that a good division follows real boundaries. Zhuangzi's example is 庖丁解牛, the cook whose knife follows the structure of the ox. Researchers hope a model has such boundaries. It may have several valid sets, or none.

Wittgenstein argued that a private inner state cannot fix what a public word means. His example is a beetle in a box that only its owner can see. A model's report about its own thinking has the same problem, with one difference: researchers can inspect the model's inner state. Anthropic ran that inspection. Its [introspection study](https://anthropic.com/research/introspection) inserted a concept into a model and asked whether the model noticed. [Harvard authors](https://arxiv.org/html/2512.12411) got the same 20% success rate on a much smaller model.

![Wittgenstein's example, a person compared with a model. The 20% figure is from Anthropic's introspection study. Diagram drawn for this article.](fig-inner-state.svg)

This is where Wittgenstein's example stops applying. A model's report can be compared with its internal state.

Two cautions apply. [Mustafa Suleyman](https://www.project-syndicate.org/onpoint/anthropic-training-claude-to-believe-it-may-have-rights-by-mustafa-suleyman-2026-09/english) argues that Anthropic trains Claude on a text about its own moral status and then treats what Claude says about itself as evidence. And Gemini pointed out that once researchers name a part of a model and train on that name, they have changed the part.

**Value-action gap.** A [paper on models that say one thing and do another](https://arxiv.org/html/2501.15463v4) traces the idea to social psychology. Aristotle had a word for it, akrasia: knowing the better and doing the worse. 王阳明 supplies the test in 知行合一. 知而不行，只是未知: to know and not act is not yet to know. So grade what a model does, not the values it states. The paper measured the difference and found it large.

## Ideas that are still unused

The last group concerns control: who can check a model, and what happens when models help build their successors. I could not find the ideas below in use.

**Open and closed source.** In AI, open usually means the weights are published. [Widder, Whittaker and West](https://www.nature.com/articles/s41586-024-08141-1) show that such systems still depend on a few companies' resources, and [Liesenfeld and Dingemanse](https://facctconference.org/static/papers24/facct24-120.pdf) surveyed 45 models that call themselves open and found few that are. Kant offers a different test, from 1795, known as the publicity test: an action that affects other people's rights is wrong if the rule behind it could not be made public. The test applies to the rules a model is given, not to its weights, so a closed-weight lab can pass it. Anthropic published its [constitution](https://www.anthropic.com/constitution) in January 2026, free for anyone to reuse, and the text admits it may be unclear, contradictory or wrong in places. Publication does not settle whose standard it is. The [Free Beacon](https://freebeacon.com/america/i-dont-think-morality-is-objective-meet-the-ai-ethicists-shaping-claudes-conscience/) notes that hard cases depend on what a thoughtful senior Anthropic employee would think; the constitution calls this an aid to thinking, not deference to staff. The [Integrity Institute](https://www.integrityinstitute.org/blog/claudes-ai-constitution-series-when-constitutional-ai-outpaces-the-technology) wants the ethical terms tied to human rights law.

**Recursive self-improvement.** A system that improves the system that will replace it. I. J. Good described the loop in 1965. Chalmers defended the argument in 2010 and [Thorstad](https://link.springer.com/10.1007/s11098-024-02143-5) argued against it in 2024. In 2026 the [Anthropic Institute](https://www.anthropic.com/institute/recursive-self-improvement) reported that Claude wrote more than 80% of the code merged at Anthropic, and described this as AI speeding up the building of AI, with people still directing the work. Two ideas set limits on the loop. Löb's theorem says a formal system cannot prove its own soundness, so it cannot prove that a successor reasoning the same way is trustworthy. That one is credited: [Yudkowsky and Herreshoff](https://www.lesswrong.com/posts/QGrX3qK3qxQYK9D4C/walkthrough-of-the-tiling-agents-for-self-modifying-ai-paper) built on it in 2013. The second is not in use. [L. A. Paul](https://ndpr.nd.edu/news/transformative-experience/) argues that you cannot judge by your present values a change that will alter those values. A system that rewrites its own goals is in that position. If she is right, the check on each new version has to come from outside the loop.

Vico adds the builder's side. He held that we fully know only what we make. A trained model is produced by training, not written by hand, so its builders do not fully know it, and a model built with a model's help is one step further from them. [Akan and Şar](https://lmaleidykla.lt/ojs/index.php/filosofija-sociologija/article/view/6803) use Vico against data-driven thinking in general. I did not find him applied to this point.

**Constitution.** Christine Korsgaard argues that people make themselves who they are by the principles they act on. Anthropic's document says its title refers to what makes Claude what it is, and it does not mention her. Her question applies directly: can a constitution written for you be your own?

**Prompt.** R. G. Collingwood argued that every statement answers a question, and every question assumes something. Before trusting an answer, check what the prompt assumed. [Tests](https://archive.nyu.edu/bitstream/2451/69846/2/2023.acl-long.472.pdf) show models often accept a false assumption. A [historian](https://digital.library.adelaide.edu.au/items/61e68499-54bd-4445-86aa-13af302faedf) has already applied Collingwood to language models.

## What the missing credit costs

![The nine working terms in this article, the philosophical source of each, and whether the field names it. Table drawn for this article.](fig-nine-terms.svg)

The record is mixed. Harness and world model name a source. Scaling, chain of thought and skill do not.

Missing credit has three costs. The known objections are not passed on with the idea. Old problems get announced as new findings. And a company's idea of good values cannot be argued with when no tradition is named.

Anthropic shows how far the habit goes. It asks ethical and metaphysical questions more openly than any lab I looked at. It publishes its rules, admits their problems, runs a [programme on model welfare](https://www.anthropic.com/research/exploring-model-welfare), and compares what its model says about itself with the model's internal state. It still fails on credit. A document built from philosophers' ideas credits no philosopher for any of them and refers to "human ethical traditions" instead. It also does not separate what it found in the model from what it trained into the model, and it ranks safety above ethics, so ethics applies only within the safety rules.

Which uncredited idea have you seen in use?

## How this was made

I asked the important questions and brought up my favorite philosophers. Claude, which is Anthropic's model, did the bulk of the work, and Gemini advised on the writing.

## Further reading

- Cameron Buckner, [From Deep Learning to Rational Machines](https://philsci-archive.pitt.edu/21950/2/Buckner%20-%20DL2RM-%20CH1.pdf), Oxford University Press, 2023 (chapter 1)
- Williams et al., [Mechanistic Interpretability Needs Philosophy](https://arxiv.org/abs/2506.18852v1), 2025
- Rodney Brooks, [Intelligence without representation](https://jmvidal.cse.sc.edu/library/brooks91b.pdf), Artificial Intelligence, 1991
- Philip Agre, [Toward a critical technical practice](https://www.pages.gseis.ucla.edu/faculty/agre/shr.html)
- P. W. Anderson, [More Is Different](https://www.mit.edu/~kardar/research/seminars/EPB/PWA-Science72.pdf), Science, 1972
- Korbak et al., [Chain of Thought Monitorability](https://arxiv.org/abs/2507.11473), 2025
- Noam Kolt, [Governing AI Agents](https://arxiv.org/abs/2501.07913), Notre Dame Law Review, 2026
- Widder, Whittaker and West, [Why 'open' AI systems are actually closed, and why this matters](https://www.nature.com/articles/s41586-024-08141-1), Nature, 2024
- David Thorstad, [Against the singularity hypothesis](https://link.springer.com/10.1007/s11098-024-02143-5), Philosophical Studies, 2024
- Stanford Encyclopedia of Philosophy: [Knowledge How](https://plato.stanford.edu/entries/knowledge-how/) and [Publicity](https://plato.stanford.edu/entries/publicity/)
