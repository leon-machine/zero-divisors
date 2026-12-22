---
id: synthesis.which-displacements-of-masses-have-a-local-dressing-and-one-mass-dressed-on-a-ray
kind: claim
version: 1
title: 'Which displacements of masses have a local dressing, and one mass dressed on a ray'
status: proved
region: synthesis
subject: quantum-fields
tags: [quantum-gravity, gauge-fields, finite-models]
proposed_by:
  kind: ai
  session: 2026-12-22-helicity-three-halves
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.6
  role: proposal, proof and drafting
  source: run 2026-12-22-helicity-three-halves
review: draft
derivations:
- name: main
  uses: []
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_dressable_rearrangements_are_those_without_monopole_and_dipole
- kind: check
  ref: check.py::check_one_mass_moved_alone_is_dressed_on_a_ray
- kind: check
  ref: check.py::check_the_curvature_follows_the_ray
- kind: check
  ref: check.py::check_on_the_periodic_lattice_the_line_closes
- kind: check
  ref: check.py::check_a_recoil_partner_on_the_axis_makes_the_dressing_finite
- kind: check
  ref: check.py::check_the_dressed_detection_of_one_mass_is_an_observable
lineage:
  motivated_by:
  - synthesis.lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction
  - synthesis.two-dimensional-lattice-maxwell-coulomb-slaved-field-fails-and-string-dressed-detection-commutes
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed against the open item "one mass moved alone, which has no dressing of compact support whatever the
    free part is made of (the dipole obstruction), and its recoil partner (argued, not modelled)" of
    op.gravitational-field-at-null-momentum. The stored lattice result proves the necessity half: a field
    supported in a box, or with curvature confined to a box, cannot dress a rearrangement with a monopole or a
    dipole. What is added: the converse, so that the rearrangements with a finite dressing are known exactly;
    an explicit dressing of one mass moved alone, along one lattice path to infinity, or on one
    closed line of the periodic lattice of the stored result; and the explicit finite dressing with a recoil
    partner on the axis. The open item is not removed: the stored necessity stands and the ray cannot be
    shortened. What changes is its reading: the mass moved alone is in the position of a charge created
    alone, not of the charge moved in the stored lattice Maxwell model, which has a finite string. Kill
    conditions fixed before the computation: a ray field that fails the constraint, or whose curvature is not
    confined near the ray (neither fired); a result that only restates the stored clauses (did not fire: the
    converse, the ray and the partner are new to the store). The setting is self-contained and the stored
    result is not pinned. Prior art, not premises: W. Donnelly and S. B. Giddings 2016 (an operator with
    nonzero momentum, angular momentum or boost charge must be dressed to infinity; abstract read);
    S. B. Giddings and co-authors on line dressings (excerpt read); R. Beig and P. T. Chrusciel 2017 and
    A. Carlotto and R. Schoen 2016 (first-order fields and solutions confined to cones; the first abstract
    read, the second from memory). The lattice statement was not looked for. Ledger: transport-absent.
---

## formal
\emph{The lattice (self-contained).} The sites are $x \in \Z^{3}$ with unit steps $\epsilon_{1}, \epsilon_{2}, \epsilon_{3}$; $s_{i}\phi(x) = \phi(x + \epsilon_{i}) - \phi(x)$, $b_{i}\phi(x) = \phi(x) - \phi(x - \epsilon_{i})$, $\Delta_{i} = b_{i}s_{i}$. A field $h$ has rational components $h_{ii}$ on the sites and $h_{ij} = h_{ji}$ on the plaquettes: it is the first-order gravitational field in the gauge $h(e_{0}) = 0$ of Theorem \claimref{synthesis.lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction}, on the infinite lattice. The constraint source and the curvature of $h$ are
\[
Dh = 2\sum_{i<j}b_{i}b_{j}h_{ij} - \sum_{i}\sum_{k \neq i}\Delta_{k}h_{ii}, \qquad G[h]_{ii} = \tfrac12(\Delta_{k}h_{jj} + \Delta_{j}h_{kk}) - b_{j}b_{k}h_{jk}, \quad G[h]_{ij} = \tfrac12(-\Delta_{k}h_{ij} + s_{i}b_{k}h_{jk} + s_{j}b_{k}h_{ik} - s_{i}s_{j}h_{kk})
\]
for $i, j, k$ distinct. Matter at rest in one of two arrangements has mass densities $\rho^{1}$, $\rho^{2}$, functions of finite support, and $\sigma = \rho^{1} - \rho^{2}$. A \emph{dressing} of the pair of arrangements is a field $f$ with $Df = \sigma$. The operators are those of the stored model: $\Cl(1,1)$ with $v$, $w$, $P_{1} = vw$, $P_{2} = wv$, the Weyl operators $W(f)$ of the field's own variables, $C_{0}(x) = (Dh)(x) - g\,(\rho^{1}(x)P_{1} + \rho^{2}(x)P_{2})$, $X_{f} = v\,W(gf) - w\,W(-gf)$, $U_{f} = p + q\,X_{f}$ with $p^{2} + q^{2} = 1$, and the detection $O_{f} = U_{f}^{-1}P_{1}U_{f}$; $[h_{c}(x), W(f)] = f_{c}(x)\,W(f)$. The momentum constraints ask nothing of $W(f)$ for matter at rest.
\begin{enumerate}
\item[(i)] \emph{(The finite dressings; proved.)} The functions $Df$, $f$ of finite support, are exactly the functions $\sigma$ of finite support with
\[
\sum_{x}\sigma(x) = 0 \qquad\text{and}\qquad \sum_{x}x_{i}\,\sigma(x) = 0, \quad i = 1, 2, 3 .
\]
So two arrangements of masses at rest have a dressing of finite support if and only if they have the same total mass and the same centre of mass.
\item[(ii)] \emph{(One mass on a ray; proved.)} Let a unit mass be at $0$ in one arrangement and at $d\,\epsilon_{1}$, $d \geq 1$, in the other, $\sigma = \delta_{d\epsilon_{1}} - \delta_{0}$. With $\phi(n\epsilon_{1}) = -\min(n, d)$ for $n \geq 1$ and $\phi = 0$ elsewhere, the field $f_{11} = \tfrac12\phi$, $f_{22} = f_{33} = -\tfrac12\phi$ has $Df = \Delta_{1}\phi = \sigma$: a dressing supported on the ray of the sites $n\epsilon_{1}$, $n \geq 1$, constant beyond the new site. For $d = 1$ the field with $f_{12} = -\tfrac12$ at the sites $n\epsilon_{2}$, $n \geq 0$, and no other component is a dressing on a ray across the motion. More generally, along any lattice path from $0$ to infinity that visits each site finitely often there is a dressing of the displacement by one site supported within one step of the path, and every displacement of one mass has a dressing supported within one step of one such path together with a finite set of sites.
\item[(iii)] \emph{(The curvature runs along the ray; proved.)} For every field $f$ the curvature $G[f]$ vanishes at the sites $x$ for which no site within one step of $x$ along each axis, $x$ included, carries a component of $f$. For the axis field of (ii) it lies within one site of the ray, it is the same on every cross-section beyond the site $(d + 1)\epsilon_{1}$, where $15$ components are not zero, and it has no trace there. No dressing of $\sigma$ has curvature of finite support.
\item[(iv)] \emph{(The periodic lattice; proved, the count computed.)} On the periodic lattice of period $L$, for one mass moved by one site, $\phi(n\epsilon_{1}) = \tfrac1L\bigl((n - 1) \bmod L\bigr)$ on the closed line gives a dressing supported on that line. At $L = 9$, the $729$ sites of the stored model, its curvature is not zero on $158$ of the $4374$ components, all within one site of the line.
\item[(v)] \emph{(A recoil partner; proved.)} If masses $m_{1}$, $m_{2}$ on one axis move along it by $d_{1}$, $d_{2}$ sites with $m_{1}d_{1} + m_{2}d_{2} = 0$, there is a dressing supported on the sites of the axis between the outermost of the four positions. For $m_{1} = 1$ from $0$ to $2$ and $m_{2} = 2$ from $7$ to $6$ it has $\phi = -1$ at $\epsilon_{1}$ and $\phi = -2$ at the five sites from $2\epsilon_{1}$ to $6\epsilon_{1}$.
\item[(vi)] \emph{(The dressed detection; proved.)} For every dressing $f$, of finite support or not, $O_{f}$ commutes with every constraint, and
\[
[h_{c}(x), O_{f}] = g\,pq\,f_{c}(x)\,X_{f}, \qquad [G[h]_{c}(x), O_{f}] = g\,pq\,G[f]_{c}(x)\,X_{f} .
\]
So the detection of one mass moved alone, dressed on a ray, commutes with the curvature at every site further than one site from the ray, and for $g\,pq \neq 0$ fails to commute at sites beside the ray at every distance from the mass. (For infinite support the $W(f)$ are the elements of the group algebra of the additive group of all fields, on which a functional $\ell$ of $h$ with finitely many terms acts by $[\ell(h), W(f)] = \ell(f)W(f)$ and functionals of $\pi$ by zero; no representation by operators on states is claimed.)
\end{enumerate}
\emph{Reading (argued).} The stored result left one mass moved alone as the case without a localised dressing, beside a pair of masses that has one. By (i) that is the statement that mass and centre are what a finite field cannot hide, and nothing else is: they are the charges of the first-order theory for matter at rest. In the stored lattice Maxwell model (Theorem \claimref{synthesis.two-dimensional-lattice-maxwell-coulomb-slaved-field-fails-and-string-dressed-detection-commutes}) a charge moved from one site to another is dressed on the string between the two sites, which is finite. A mass moved from one site to another has no finite dressing, so for the same operation it is worse off than a charge. The constraint here is a double difference, and a move, which leaves the total charge of Gauss's law unchanged, changes the dipole. A mass moved alone stands where a charge created alone would stand (standard; no stored model treats that case): dressed on a string to infinity, of constant strength, proportional to the displacement. The string is a statement about the algebra. On the infinite lattice the pairing of $f$ with $G[f]$ is $d^{2}$ on every cross-section of the ray, so the energy of the ray's field is infinite, and in the vacuum representation of the free part $W(gf)$ for the whole ray is not an operator between states of finite energy (argued). On the periodic lattice of (iv) the closed line has finite energy. The direction of the string is a choice; two choices differ by a field with $D = 0$, a displacement plus a transverse trace-free part, the second belonging to the field's own variables. What the requirement of no signal outside the light cone then says of such a detection: with the field's own variables, a device coupled to the curvature away from the string has no effect on it at events outside the lattice's cone of the string, at every order, since a step of the field equations moves the support by at most one site; a device beside the string has an effect at any distance from the mass. That is not a signal from the mass's position, it is that the detection was defined with the string. With the recoil partner included, (v), as in any closed experiment, the string ends and the exception goes. The model has no momentum of matter: a partner that recoils is represented by its two positions only. On the continuum the string may be spread over a cone, with a field falling as the inverse square of the distance for a dipole (prior art, first order; not used).

## technical
The Hamiltonian constraint of the stored lattice model of first-order gravity is a double difference operator, so a field supported in a box produces only sources with no monopole and no dipole. This result proves the converse and draws the map. As an operator on fields of finite support, $D$ has as its image the square of the augmentation ideal of the group ring of the lattice, which is the set of functions of finite support whose sum and whose three first moments vanish; so two arrangements of masses at rest have a dressing of finite support exactly when they share mass and centre of mass.

For one mass moved alone the dipole is not zero, and a dressing must reach infinity. It need not spread: the field equal to a ramp between the two sites and constant beyond, on one lattice ray, satisfies the constraint exactly, and its curvature stays within one site of the ray, the same on every cross-section. A ray across the motion serves as well, through the off-diagonal component. On the periodic lattice the ray becomes a closed line with a constant slope. With a second mass on the axis that keeps the centre of mass fixed the string ends on the partner. The algebra of the dressed detection does not use the finiteness of the support: the detection commutes with every constraint, and its commutator with a curvature component is the curvature of the dressing there.

So one mass moved alone stands to the gravitational constraint as one charge created alone stands to Gauss's law, and not as one charge moved: dressed on a string of constant strength that cannot be shortened. The stored obstruction stands. Finite sums of Weyl operators with polynomial coefficients do not remove it, since each term would have to be a dressing by itself. Moving matter and orders beyond the first are outside the model. The infinite string carries infinite energy; it is an element of an abstract algebra and not an operator on states of finite energy (argued).

## lay
In a theory of gravity you cannot move a mass without adjusting the gravitational field around it. An earlier result showed, in an exact lattice model, that for two masses moved symmetrically the adjustment can be kept to a small region, while for a single mass moved on its own it cannot be kept to any region at all. This result says exactly which rearrangements can be handled locally: those that leave the total mass and the centre of mass where they were, and no others. It also shows what happens to the single mass. The adjustment has to run off to infinity, but it can do so along one thin line, along any path one likes, with nothing needed away from the line. A single electric charge created out of nothing would be attached to a line of electric field in the same way. A charge that is only moved is not: its line runs from the old place to the new one and stops. If the recoil of whatever pushed the mass is included, the centre of mass does not move and the line ends on the recoiling partner. So gravity is stricter than electricity here: moving a mass alone costs what creating a charge alone costs. The endless line also carries endless energy, so it is a device of the algebra and not something one could make. The model describes masses at rest, at the lowest order in the strength of gravity.

## one-liner
On the lattice of first-order gravity, arrangements of masses at rest have a finite dressing exactly when they share total mass and centre of mass; one mass moved alone is dressed near any one path to infinity, by a string of constant strength and infinite energy.
