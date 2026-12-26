# Can a fast photon also resist opposite frequency drift?

[19-page note](proof.pdf) · [Text](proof.md) · [Research record](log.md) · [26 technical records](trace.jsonl)

Two qubits exchange an excitation via two cavities and a one-way link. Each internal exchange coupling may have either sign and can reach one quarter of the cavity energy decay rate. If a shared slow bias shifts the qubit frequencies in opposite directions, is the fastest matched photon also the most accurate at small noise? The exact conjecture is in §§1–3. The pulse is based on Cirac et al. and Batool et al.; see §19.

![Pulse and first variation](pulse.png)

Our proposed reduction to an attained, noise-independent variational minimum is in §§4–14, with an independent-noise comparison in §15. The equality of that minimum with the trial coefficient remains open to our knowledge. A slower or signed matched wave with a rigorously smaller cost would refute it.

## Reproduce the interval check

Python 3.12.3, with the current directory set to this folder:

```sh
python -m pip install python-flint==0.9.0
python bounds.py example.json
python reject.py
```

Expect certification of **29.4497955633 < J_fast < 29.4497955635** for the specified pulse, and 14 rejected inputs. The JSON object must have exactly three fields: pulse equal to "critical", lower and upper finite positive decimal strings below 100 (one or two digits before the decimal point without superfluous leading zeros, 1–18 after). The decimal comparison uses rational arithmetic. The check recomputes its own Taylor bounds with Arb, as described in §§16–17. It cannot validate another pulse or prove that this pulse is a global optimum. Failure to enclose is inconclusive.

For independent numerical and symbolic diagnostics and the figure, run without disabling assertions:

```sh
python -m pip install numpy==2.5.5 scipy==1.18.1 sympy==1.14.0 matplotlib==3.11.2
python direct.py
python stress.py
python identities.py
python plot.py
```

The first evolves the detuned four-amplitude system and port loss directly. The second uses forward and reversed response equations, with three signed shapes and six intensity mixtures as additional checks. The third checks the pulse formulas and finite-time coefficient. The figure uses the response solver, not a noisy sample path. To typeset the note with Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
```

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions including supervision and computing resources. Original text and data [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); code [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Source excerpts belong to the cited authors.
