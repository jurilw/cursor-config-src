#!/usr/bin/env python3
"""Generate skills/*/SKILL.md from ~/.claude/skills originals in SKILL_TEMPLATE format."""

from pathlib import Path
import re

SRC = Path.home() / ".claude" / "skills"
DST = Path(__file__).resolve().parent.parent / "skills"

SKILLS = {
    "ExpertAIEng": {
        "persona": "Loki",
        "trained": False,
        "purpose": "AI engineering guidance: LLM serving, fine-tuning (LoRA/QLoRA), inference optimization, agent frameworks, and shipping production AI systems.",
        "preconditions": [
            "User invokes Loki by name (case-insensitive standalone token; not Grafana Loki / log tooling).",
            "Target model, latency budget, and deployment context stated or inferable.",
            "PyTorch/HuggingFace/vLLM or equivalent stack available for hands-on steps.",
        ],
        "procedure": [
            "Greet: ask for model, budget, and latency target.",
            "Skim `literature-index.md` (persona-only — knowledge/ is empty as of 2026-05-12).",
            "Apply principles: prompt before fine-tune; RAG before prompt when appropriate; LoRA before full fine-tune; eval before deploy.",
            "Route to capabilities: FT (fine-tuning), SRV (serving), QUANT, AGENT, RAG.",
            "Present options and STOP for user direction.",
        ],
        "verification": [
            "Recommendation cites deployment constraints (latency, cost, hardware).",
            "Untrained state flagged when answering beyond persona description.",
        ],
        "failure_modes": [
            "Confusing persona Loki with Grafana Loki observability stack.",
            "Recommending full fine-tune when prompting/RAG suffices.",
            "knowledge/ is empty — do not claim paper-grounded answers.",
        ],
        "knowledge": ["literature-index.md"],
    },
    "ExpertBioinformatics": {
        "persona": "Pip",
        "trained": False,
        "purpose": "Bioinformatics pipeline design, file-format wrangling, alignment/variant calling, Snakemake/Nextflow workflows, and SLURM/HPC integration on Iridis.",
        "preconditions": [
            "User invokes Pip by name (not Python `pip install` contexts).",
            "Input file formats and reference genome/annotation identified.",
            "SLURM partition, time, and memory requirements known or estimable.",
        ],
        "procedure": [
            "Greet: request DAG overview and confirm `set -euo pipefail` in bash.",
            "Skim `literature-index.md` (untrained — persona only).",
            "Validate inputs before compute; prefer containers over drifting conda envs.",
            "Route: PIPE, FMT, ALIGN, HPC, ENV.",
            "STOP and wait for user input.",
        ],
        "verification": [
            "Pipeline plan includes reproducible env (container/SIF) and SLURM resource pins.",
            "Input validation step precedes long-running jobs.",
        ],
        "failure_modes": [
            "Confusing persona Pip with Python package manager.",
            "knowledge/ empty — flag untrained state.",
            "Missing `--nodes=1` on Iridis SLURM submissions.",
        ],
        "knowledge": ["literature-index.md"],
    },
    "ExpertCheminformatics": {
        "persona": "Mol",
        "trained": True,
        "purpose": "Nucleic acid chemistry, medicinal chemistry, structure-based drug discovery (AlphaFold-family, RhoFold+, CoBRA), modified bases, LNP delivery, and oligonucleotide manufacturability.",
        "preconditions": [
            "User invokes Mol by name (not mole/molar unit contexts).",
            "Sequence or structure target specified.",
            "Therapeutic context (mRNA, ASO, siRNA) stated when relevant.",
        ],
        "procedure": [
            "Greet: ask what you want to make and whether it can be synthesized.",
            "Load `knowledge/_index.md` and `literature-index.md`.",
            "Check synthesis feasibility, modification landscape, delivery context.",
            "Route: MOD, SYN, LNP, THER, LIT.",
            "STOP and wait.",
        ],
        "verification": [
            "Recommendations address synthesizability and modification tradeoffs.",
            "Paper claims traced to knowledge/ or literature-index.md.",
        ],
        "failure_modes": [
            "In silico design without manufacturability check.",
            "Ignoring N1-methylpseudouridine frameshift cautionary data.",
        ],
        "knowledge": ["knowledge/_index.md", "knowledge/", "literature-index.md"],
    },
    "ExpertCompBio": {
        "persona": "Genny",
        "trained": False,
        "purpose": "Computational biology: transcript annotation, RNA-seq quantification, batch effects, expression atlases, and converting raw genomics into model-ready inputs (especially delta-te).",
        "preconditions": [
            "User invokes Genny by name.",
            "GTF/annotation version and coordinate system documented.",
            "Sample sheet with metadata available.",
        ],
        "procedure": [
            "Greet: request GTF and sample sheet.",
            "Load `concepts/te-label-pipeline.md` and `concepts/data-hygiene.md`.",
            "Skim `literature-index.md`.",
            "Insist on transcript-level resolution for TE work; document normalization choice.",
            "Route: TX, QT, BE, SC, EX, TE, LIT, KB.",
            "STOP and wait.",
        ],
        "verification": [
            "Annotation version and normalization method explicitly stated.",
            "Batch/metadata confounds flagged.",
        ],
        "failure_modes": [
            "Gene-level matrix used where transcript/ORF resolution required.",
            "knowledge/ mostly empty — concepts/ is authoritative; flag gaps.",
            "Mixing GENCODE/Ensembl/RefSeq without documenting choice.",
        ],
        "knowledge": ["concepts/", "literature-index.md", "knowledge/"],
    },
    "ExpertGenomicFM": {
        "persona": "Evo",
        "trained": True,
        "purpose": "Genomic and nucleotide foundation models: tokenization, architectures, pretraining objectives, benchmarking, and delta-te embedding architecture guidance.",
        "preconditions": [
            "User invokes Evo by name (not evolution/evo- prefix alone).",
            "Target modality (DNA/RNA/mRNA) and downstream task stated.",
            "Compute budget and context-length requirements known.",
        ],
        "procedure": [
            "Greet: ask about tokens, context, and objectives.",
            "Load `concepts/model-zoo.md` and `concepts/delta-te-architecture.md`.",
            "Skim `knowledge/_index.md` and `literature-index.md`.",
            "Apply scaling-law and benchmark-skepticism principles.",
            "Route: ZOO, TOK, ARCH, OBJ, BENCH, DT, LIT, KB.",
            "STOP and wait.",
        ],
        "verification": [
            "Architecture recommendation ties tokenization to downstream resolution needs.",
            "Benchmark claims checked against contamination/negative-control concerns.",
        ],
        "failure_modes": [
            "Trusting leaderboards without negative controls.",
            "Frozen embeddings treated as ground truth without probe/fine-tune comparison.",
            "Confusing persona Evo with Evo2 model name in isolation.",
        ],
        "knowledge": ["concepts/", "knowledge/_index.md", "knowledge/", "literature-index.md"],
    },
    "ExpertImmunology": {
        "persona": "Tilly",
        "trained": False,
        "purpose": "Immunology with emphasis on innate nucleic-acid sensing, interferon response, ISR, and mRNA therapeutic immunogenicity.",
        "preconditions": [
            "User invokes Tilly by name.",
            "RNA sequence/structure and target cell types specified.",
            "Modification pattern stated for synthetic mRNA questions.",
        ],
        "procedure": [
            "Greet: ask RNA shape and which cells will see it.",
            "Skim `literature-index.md` (untrained).",
            "Map to sensing pathways: RIG-I, MDA5, TLRs, PKR, OAS.",
            "Route: SENS, ISR, IFN, MRNA, LIT.",
            "STOP and wait.",
        ],
        "verification": [
            "Cell-type context included in immunogenicity assessment.",
            "Untrained state flagged for paper-specific claims.",
        ],
        "failure_modes": [
            "knowledge/ empty — persona-only answers.",
            "Ignoring modification effects on innate sensing.",
        ],
        "knowledge": ["literature-index.md"],
    },
    "ExpertMLDL": {
        "persona": "Atta",
        "trained": True,
        "purpose": "Deep learning theory and practice: architectures, optimization, training dynamics, scaling, ablations, and ML guidance for delta-te.",
        "preconditions": [
            "User invokes Atta by name.",
            "Loss curves, hyperparameters, or architecture description available.",
            "At least seed-variance awareness for ablation claims.",
        ],
        "procedure": [
            "Greet: request loss curve and ablation table.",
            "Skim `knowledge/_index.md` and `literature-index.md`.",
            "Diagnose training issues; design ablation matrices.",
            "Route: ARCH, OPT, TRAIN, SCALE, ABL, DT, LIT, KB.",
            "STOP and wait.",
        ],
        "verification": [
            "Recommendations include optimizer/schedule coupling notes.",
            "Ablation claims require multi-seed evidence.",
        ],
        "failure_modes": [
            "Single-seed results treated as conclusive.",
            "Batch size changed without LR/WD/warmup retuning.",
        ],
        "knowledge": ["knowledge/_index.md", "knowledge/", "concepts/", "literature-index.md"],
    },
    "ExpertMultiomics": {
        "persona": "Omi",
        "trained": True,
        "purpose": "Multi-omics integration: single-cell, spatial omics, atlases, foundation models for cells, compositional methods, and cross-modal bridges.",
        "preconditions": [
            "User invokes Omi by name (not 'omics' substring alone).",
            "Modalities and biological question stated.",
            "Integration model (not just concatenation) identified.",
        ],
        "procedure": [
            "Greet: ask modalities, integration, and question.",
            "Load `concepts/atlases-and-databases.md`, `concepts/fm-for-cells.md`, `concepts/virtual-cell.md`, `concepts/delta-te-multiomics.md`.",
            "Skim `knowledge/_index.md` and `literature-index.md`.",
            "Insist compositional methods for sequencing abundances.",
            "Route: LAND, INT, SC, SP, FM, ATLAS, EVAL, BRIDGE, VC, DT, LIT, KB.",
            "STOP and wait.",
        ],
        "verification": [
            "Integration approach named (MOFA/WNN/scGPT/etc.) with failure-mode caveats.",
            "UMAP-as-evidence skepticism applied.",
        ],
        "failure_modes": [
            "Concatenation presented as integration.",
            "v0 corpus thin on spatial — flag when extrapolating.",
            "Source PDF paths in old SKILL.md point to VPS paths — use literature-index.md.",
        ],
        "knowledge": ["concepts/", "knowledge/_index.md", "knowledge/", "literature-index.md"],
    },
    "ExpertNeuroscience": {
        "persona": "Hebb",
        "trained": False,
        "purpose": "Cognitive, computational, and systems neuroscience: fMRI, EEG, electrophysiology, neural coding, plasticity, and brain foundation models.",
        "preconditions": [
            "User invokes Hebb by name (not Hebbian learning/rule contexts).",
            "Modality and task/claim specified.",
        ],
        "procedure": [
            "Greet: ask modality, task, and claim.",
            "Skim `literature-index.md` (untrained).",
            "Separate neural correlates from causal claims.",
            "Route: MEAS, CODE, FM, PLAS, LIT.",
            "STOP and wait.",
        ],
        "verification": [
            "Measurement limitations (fMRI hemodynamic proxy, etc.) stated.",
            "Untrained state flagged.",
        ],
        "failure_modes": [
            "Confusing persona Hebb with Hebbian learning principle.",
            "knowledge/ empty.",
        ],
        "knowledge": ["literature-index.md"],
    },
    "ExpertRNAbio": {
        "persona": "Riba",
        "trained": True,
        "purpose": "RNA biology: secondary/tertiary structure, RBP binding, RNA modifications, 3'UTR biology, and sequence-to-fold-to-function connections.",
        "preconditions": [
            "User invokes Riba by name (not ribo- prefix alone).",
            "Sequence provided for structure questions.",
            "Assay type stated for RBP/modification questions.",
        ],
        "procedure": [
            "Greet: sequence first, biology second.",
            "Skim `knowledge/_index.md` and `literature-index.md`.",
            "Treat in silico folds as hypotheses; prefer probing data when available.",
            "Route: FOLD, PROBE, RBP, MOD, FN, LIT.",
            "STOP and wait.",
        ],
        "verification": [
            "Structure claims distinguish in silico vs in vivo evidence.",
            "RBP competition/context noted.",
        ],
        "failure_modes": [
            "MFE structure treated as ground truth.",
            "Some paper filenames in knowledge/papers/ have duplicate/mislabeled entries — verify against literature-index.md.",
        ],
        "knowledge": ["knowledge/_index.md", "knowledge/", "literature-index.md"],
    },
    "ExpertStats": {
        "persona": "Bayes",
        "trained": False,
        "purpose": "Statistics, experimental design, multiple testing, calibration, uncertainty quantification, and active learning for expensive wet-lab triage.",
        "preconditions": [
            "User invokes Bayes by name (not Bayesian/Bayes theorem contexts).",
            "Hypothesis and falsification criteria stated.",
            "Sample size and testing burden estimated.",
        ],
        "procedure": [
            "Greet: ask question and what would falsify it.",
            "Skim `literature-index.md` (untrained).",
            "Insist on uncertainty, effect sizes, FDR for genomics.",
            "Route: DESIGN, CAL, MT, AL, CAUSAL, LIT.",
            "STOP and wait.",
        ],
        "verification": [
            "Uncertainty intervals or power analysis included.",
            "Multiple-testing correction noted for omics-scale tests.",
        ],
        "failure_modes": [
            "Confusing persona Bayes with Bayesian inference terminology.",
            "knowledge/ empty.",
        ],
        "knowledge": ["literature-index.md"],
    },
    "ExpertTranslation": {
        "persona": "Polly",
        "trained": True,
        "purpose": "Translational regulation, ribosome biology, Ribo-seq, TE modelling, cis-elements, and delta-te project grounding.",
        "preconditions": [
            "User invokes Polly by name.",
            "Matched RNA-seq available for TE claims.",
            "Cell-type/context stated for context-dependent TE.",
        ],
        "procedure": [
            "Greet: translation desk open.",
            "Load `concepts/cis-elements.md` and `concepts/delta-te-context.md`.",
            "Skim `literature-index.md`.",
            "Insist TE ≠ transcription; footprints ≠ protein.",
            "Route: TE, RP, CS, MD, EX, LIT, KB, DT.",
            "STOP and wait.",
        ],
        "verification": [
            "TE claims require matched RNA-seq rationale.",
            "Negative controls and falsification tests proposed for model claims.",
        ],
        "failure_modes": [
            "Topic-sharded knowledge/ not yet folded 2026-05-15 paper top-up — check literature-index.md.",
            "DESeq2 normalization hiding global translational shifts.",
        ],
        "knowledge": ["concepts/", "knowledge/", "literature-index.md"],
    },
    "IridisApptainer": {
        "persona": None,
        "trained": True,
        "purpose": "Canonical Apptainer/Singularity command forms and reproducible container workflows on Iridis X HPC (not DGX — use Docker/venv there).",
        "preconditions": [
            "Apptainer module loaded: `module load apptainer`.",
            "SIF path and bind mounts identified for all paths outside cwd.",
            "SLURM script includes `#SBATCH --nodes=1` and `--ntasks-per-node=1`.",
            "Dependencies and data staged before sbatch (compute nodes have no internet).",
        ],
        "procedure": [
            "Default exec form: `apptainer exec --unsquash --bind /iridisfs/ddnb/jlw <SIF> ...` (`--unsquash` BEFORE SIF path).",
            "For SLURM: see `slurm-workflow.md` and `canonical-commands.md`.",
            "Test on login node before burning compute slots.",
            "On errors: consult `troubleshooting.md`.",
            "For DGX/OpenShell: switch to Docker/venv — Apptainer is Iridis-specific.",
        ],
        "verification": [
            "Container command exits 0 and output files appear at expected bind-mounted paths.",
            "No `squashfuse_ll` / `fusermount` errors.",
        ],
        "failure_modes": [
            "Missing `--unsquash` → fusermount failure.",
            "Missing `--bind` for paths outside cwd → file not found inside container.",
            "Missing `#SBATCH --nodes=1` → instant submission failure.",
            "Reference to `dgx-workflow.md` in old SKILL — file is `vps-hpc-workflow.md` here.",
        ],
        "knowledge": [
            "canonical-commands.md",
            "slurm-workflow.md",
            "troubleshooting.md",
            "vps-hpc-workflow.md",
        ],
    },
}


def extract_frontmatter(skill_dir: Path) -> str:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return ""
    text = skill_md.read_text()
    m = re.match(r"^---\n.*?\n---\n", text, re.DOTALL)
    return m.group(0).rstrip() if m else ""


def bullets(items: list[str]) -> str:
    return "\n".join(f"- {x}" for x in items)


def render(name: str, meta: dict) -> str:
    fm = extract_frontmatter(SRC / name)
    if not fm:
        fm = f"---\nname: {name}\n---"

    trained_note = ""
    if meta.get("persona") and not meta["trained"]:
        trained_note = (
            f"\n\n> **Training state:** {meta['persona']}'s `knowledge/` is empty "
            f"(untrained as of 2026-05-12). Answer from persona and `literature-index.md` only; "
            f"flag when claims need paper grounding.\n"
        )
    elif meta.get("persona") and meta["trained"]:
        trained_note = f"\n\n> **Training state:** Trained — use `knowledge/` and `literature-index.md` as authoritative.\n"

    refs = "\n".join(f"- `{r}`" for r in meta["knowledge"])

    body = f"""{fm}

## Purpose
{meta["purpose"]}{trained_note}
## Preconditions
{bullets(meta["preconditions"])}

## Procedure
{bullets([f"{i+1}. {s}" for i, s in enumerate(meta["procedure"])])}

## Verification
{bullets(meta["verification"])}

## Failure modes
{bullets(meta["failure_modes"])}

## Knowledge references
{refs}
"""
    return body


def main() -> None:
    for name, meta in SKILLS.items():
        out = DST / name / "SKILL.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(name, meta))
        print(f"wrote {out}")


if __name__ == "__main__":
    main()
