# Decision log

We record here every choice that shapes the design. We do not rewrite an old decision. If we change our mind, we add a new dated entry that names the one it replaces.

---

## 2026-12-24

### Q1. Where does our design reasoning live?

**Decision.** This notebook is the single source of truth. Every design value used in simulation, CAD or firmware must trace back to an entry here. Measured site and panel facts are entered in our Google Sheet and exported to `data/raw/mist_site_panel.csv`, which the entries read.

**Alternatives rejected.** Keeping the reasoning in slides, chat or separate documents. Keeping it only in code comments.

**Why.** Scattered notes drift apart, and nobody can tell which number is current. One place with check scripts lets us notice when a value and its reasoning no longer agree.

**Affects.** All entries, and everything in `sim/`, `cad/` and `firmware/`.

### Q2. What is the Phase 1 target?

**Decision.** One 2 x 2 block of MIST Site A modules: two along the row and two up the slope, 10.33 m² of module area. A person places the robot and takes it away.

**Alternatives rejected.** A single module, which has no gap to cross. A full row or the whole roof, which adds distance and logistics before the basics work. Starting with UAV deployment.

**Why.** The 2 x 2 block is the smallest area that contains every basic difficulty: the gap along the row, the gap between upper and lower modules, all four outer edges, and the full slope length.

**Affects.** Coverage planning, battery and water sizing, the lab test rig, and our definition of "done" in `docs/00_project_brief.md`.

### Q3. Do we design for one panel or for many?

**Decision.** We design a parametric, adaptable system. Panel size, gap, tilt, frame height and brush width are inputs to our calculations, not fixed numbers inside them. The MIST panels are the first case, not the only case.

**Alternatives rejected.** A robot shaped only around the ASTRO N5 module. A universal robot meant to fit every site from the start.

**Why.** Several of our own site values are still NULL, so the design must be able to absorb a new number without starting again. It also lets us apply the work to other arrays. Trying to fit every site now would leave us without a clear target to test.

**Affects.** How every entry writes its equations, the CAD parameters, and the configuration of the firmware and simulation.

### Q4. How do we weigh the criteria for reference designs?

**Decision.** Fit to our case 0.30, evidence 0.25, buildability 0.20, scratch and fall safety 0.15, open material 0.10. **We can revise these weights** with a new dated entry.

**Alternatives rejected.** Equal weights, which would let open code count as much as working on our slope. Ranking by impression, without scores.

**Why.** An example that cannot work at 22.5 deg helps us little, so fit comes first. Evidence is next because much of the catalogue is marketing. Safety has a lower weight here only because few sources publish data on it. In the design itself, no scratches and no falls are requirements, not something we trade against other points.

**Affects.** Entry 00, `data/processed/reference_scores.csv` and the shortlists. In entry 00, moving 0.05 of weight between any two criteria never lets an outside example overtake a shortlisted one. In the servicing interface, two examples draw level in 2 of the 20 cases.
