# Grit Table: references

Primary standards, technical reports, and peer-reviewed literature behind the
Grit Table. Each entry gives a full citation, an accessible URL, paywall status,
and one line on which Grit Table claim it supports.

Conventions: "Paywalled" means the full text costs money (ISO, JIS, ANSI, and
most journal articles). "Free" means an open PDF or open-access page exists. Where
a standard is paywalled but a vendor or distributor mirrors the numeric tables for
free, that free mirror is noted.

---

## 1. Particle-size metrology: a single number is not enough, a distribution is

These support the Grit Table particle-size spread model: abrasive grains are
irregular and non-spherical, so one size cannot describe a grain. A particle-size
distribution (and an explicit choice of equivalent diameter) is required.

- **Jillavenkatesa, A., Lum, L. S. H., Dapkunas, S. J. (2001).** NIST Recommended
  Practice Guide: Particle Size Characterization. NIST Special Publication 960-1,
  National Institute of Standards and Technology, Gaithersburg, MD.
  DOI: <https://doi.org/10.6028/NBS.SP.960-1>. Free PDF:
  <https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=850451>. **Free** (US
  government publication).
  Supports: the spread model. Introduces the equivalent (spherical) diameter
  precisely because real particles are non-spherical, and states that a measured
  particle-size distribution depends on the instrument and technique used. A key
  open-access reference for both particle-size distributions and measurement
  methods.

- **Allen, T. (1997). Particle Size Measurement, 5th ed.** Powder Technology
  Series, Chapman and Hall / Springer.
  Springer chapter "Particle size, shape and distribution":
  <https://link.springer.com/chapter/10.1007/978-94-009-0417-0_4>. Borrowable
  scan: <https://archive.org/details/particlesizemeas0000alle>. **Partly
  paywalled** (Springer chapter paid; Internet Archive copy borrowable free).
  Supports: the spread model and the methods catalogue. The canonical reference
  for equivalent-sphere diameters (sieve, Stokes, projected-area, volume) and the
  argument that no single number describes an irregular grain.

- **ISO 9276-6:2008. Representation of results of particle size analysis, Part 6:
  Descriptive and quantitative representation of particle shape and morphology.**
  <https://www.iso.org/standard/39389.html>. **Paywalled** (read-only preview at
  <https://www.iso.org/obp/ui/#iso:std:iso:9276:-6>).
  Supports: the spread model. The ISO standard that formalizes the shape and
  morphology descriptors needed beyond a single size for irregular particles.

- **ISO 9276-2:2014. Representation of results of particle size analysis, Part 2:
  Calculation of average particle sizes/diameters and moments from particle size
  distributions.** <https://www.iso.org/standard/57641.html>. **Paywalled.**
  Supports: the spread model. Defines how mean diameters are computed from a
  distribution, which makes the distribution (not a single value) the object of
  description.

## 2. Measurement methods, and why they disagree

These back the claim that grain size is measured by several distinct methods (test
sieving, sedimentation, laser diffraction, electrical sensing zone / Coulter, SEM
or optical image analysis), each reporting a different equivalent diameter, so the
methods do not agree on one number. Every ISO method standard below defines one of
those equivalent diameters.

- **ISO 3310-1:2016. Test sieves, Technical requirements and testing, Part 1: Test
  sieves of metal wire cloth.** <https://www.iso.org/standard/62410.html>.
  **Paywalled** (free sample:
  <https://cdn.standards.iteh.ai/samples/62410/f6efb7c750854abe814e36892220eac7/ISO-3310-1-2016.pdf>).
  Supports: test sieving (sieve diameter).

- **ISO 13317-1:2024. Determination of particle size distribution by gravitational
  liquid sedimentation methods, Part 1: General principles, requirements and
  guidance.** <https://www.iso.org/standard/78456.html>. **Paywalled.**
  Supports: sedimentation (Stokes / settling diameter). Microgrit abrasives are
  graded by sedimentation, so this is method-relevant to the fine end.

- **ISO 13320:2020. Particle size analysis, Laser diffraction methods.**
  <https://www.iso.org/standard/69111.html>. **Paywalled** (read-only preview:
  <https://www.iso.org/obp/ui/#iso:std:iso:13320:ed-2:v1:en>).
  Supports: laser diffraction (volume- or scattering-equivalent diameter).

- **ISO 13319-1:2021. Determination of particle size distribution, Electrical
  sensing zone method, Part 1: Aperture/orifice tube method** (the Coulter /
  electrozone principle). <https://www.iso.org/standard/72565.html>. **Paywalled**
  (free sample:
  <https://cdn.standards.iteh.ai/samples/72565/e1b500d07bbd413881198d98a2b46dd3/ISO-13319-1-2021.pdf>).
  Supports: electrical sensing zone / Coulter (volume-equivalent diameter from
  displaced electrolyte).

- **ISO 13322-1:2014. Particle size analysis, Image analysis methods, Part 1:
  Static image analysis methods** (microscopy and SEM image analysis).
  <https://www.iso.org/standard/51257.html>. **Paywalled.**
  Supports: SEM / optical image analysis (projected-area or equivalent-circle
  diameter).

- **Hyslip, J. P. comparison work and the soil-science method-comparison
  literature.** Representative open-access papers that quantify how methods
  disagree on the same sample:
  - "Determination of Particle Size Distribution: Comparison of Standard
    Hydrometer Method and Laser Diffraction Analysis." Forests 15(2):327 (2024).
    <https://www.mdpi.com/1999-4907/15/2/327>. **Free** (open access).
  - "Adequacy of laser diffraction for soil particle size analysis." PLoS ONE.
    <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5417517/>. **Free** (open
    access).
  Supports: methods disagree. Peer-reviewed evidence that sedimentation and laser
  diffraction report different size thresholds for the same sample because
  non-spherical particles are measured differently.

- **Microtrac, "Different Particle Analysis Techniques Compared."**
  <https://www.microtrac.com/applications/knowledge-base/different-particle-analysis-techniques-compared/>.
  **Free** (vendor knowledge base, not peer-reviewed).
  Supports: methods disagree. A clean worked demonstration that sieving, laser
  diffraction, and image analysis give different results for the same irregular
  powder. A practical worked illustration alongside the ISO standards above.

Note: the five measurement methods above are compiled from the five ISO method
standards and NIST 960-1 (which covers four of the five; the electrical sensing
zone is defined by ISO 13319). Allen's textbook covers all five in a single
reference.

## 3. Abrasive grit grading standards (the grit-to-micron definition)

These are the primary definitions behind the Grit Table standard-defined rows.
Each grit number is a label defined by one of these systems, and the systems
disagree at the fine end. ISO 8486 corresponds to FEPA-F (bonded), and ISO 6344
corresponds to FEPA-P (coated): ISO publishes the test method while FEPA
originated the grades.

- **ISO 8486-1:1996. Bonded abrasives, Determination and designation of grain size
  distribution, Part 1: Macrogrits F4 to F220.**
  <https://www.iso.org/standard/15695.html>. **Paywalled** (free sample:
  <https://cdn.standards.iteh.ai/samples/15695/29b79499a2604b2fa34f8d54326b2109/ISO-8486-1-1996.pdf>).
  Supports: the F-grade (FEPA-F) macrogrit number-to-size definition.

- **ISO 8486-2:2007. Bonded abrasives, Part 2: Microgrits F230 to F2000.**
  <https://www.iso.org/standard/42206.html>. **Paywalled** (free sample:
  <https://cdn.standards.iteh.ai/samples/42206/bffe1477016e471fa9a316226d730a92/ISO-8486-2-2007.pdf>).
  Supports: the fine F-grade microgrit definition (the waterstone-adjacent fine
  end).

- **ISO 6344-2:2021. Coated abrasives, Determination and designation of grain size
  distribution, Part 2: Macrogrit sizes P12 to P220.**
  <https://www.iso.org/standard/78220.html>. **Paywalled** (free sample:
  <https://cdn.standards.iteh.ai/samples/78220/10d7bfedff324a8094731385b32250d3/ISO-6344-2-2021.pdf>).
  Supports: the coarse P-grade (FEPA-P) sandpaper definition.

- **ISO 6344-3:2021. Coated abrasives, Part 3: Microgrit sizes P240 to P5000.**
  <https://www.iso.org/standard/78219.html>. **Paywalled.**
  Supports: the fine P-grade microgrit definition (the sandpaper fine end, the one
  that diverges most from the bonded and JIS systems). Predecessor covering P240
  to P2500: ISO 6344-3:2013, <https://www.iso.org/standard/56010.html>.

- **JIS R 6001:1998. Bonded abrasive grain sizes** (Japanese Industrial Standard;
  the JIS # system that waterstone grits are quoted in). Japanese Standards
  Association. Sold in English via ANSI Webstore:
  <https://webstore.ansi.org/standards/jis/jis60011998>. **Paywalled.** In 2017 the
  standard was split into JIS R 6001-1:2017 (macrogrits) and JIS R 6001-2:2017
  (microgrits), harmonized toward ISO 8486:
  <https://webstore.ansi.org/standards/jis/jis60012017>.
  Supports: the JIS # number-to-micron definition. Note that the 2017 harmonization
  means modern JIS # is close to but not identical with legacy JIS numbers.

- **ANSI/UAMA B74.18-2018. Grading of Certain Abrasive Grain on Coated Abrasive
  Material** (the CAMI grit system for US sandpaper). Unified Abrasives
  Manufacturers Association.
  <https://store.accuristech.com/standards/ansi-uama-b74-18-2018>. Publisher:
  <https://uama.org/publications/>. **Paywalled.**
  Supports: the CAMI coated-abrasive definition (the US "400 grit" near 22 microns,
  far finer than FEPA P400).

- **ANSI/UAMA B74.12-2018. Specifications for the Size of Abrasive Grain, Grinding
  Wheels, Polishing and General Industrial Uses** (CAMI bonded grain).
  <https://store.accuristech.com/standards/ansi-uama-b74-12-2018>. Publisher:
  <https://uama.org/publications/>. **Paywalled.**
  Supports: the CAMI bonded-abrasive grain-size definition.

- **FEPA Standards 42 (bonded, F-grit) and 43 (coated, P-grit).** Federation of
  European Producers of Abrasives. Standards index:
  <https://fepa-abrasives.org/abrasives/standards/>. Current editions are the 2006
  parts (42-1 and 42-2 macro/micro F4 to F2000; 43-1 and 43-2 macro/micro P12 to
  P2500). The FEPA index is **free**; the full controlled documents are
  **purchase only**. Free numeric mirrors of the FEPA-F microgrit D50 values:
  <https://gnpgraystar.com/wp-content/uploads/2020/05/FEPAFStandard.pdf> and
  <http://www.iabrasive.com/articles/microgrits-f230-f2000-specifications-fepa-42-2-2006>.
  Supports: the European F (bonded) and P (coated) definitions, and illustrate why
  "FEPA" alone is ambiguous because F and P are separate systems with different
  numbers.

- **Grit Size Conversion Chart, Metallographic and Materials Society
  (metallography.org).** <https://www.metallography.org/resources/grit-size-chart>.
  **Free.** Cites FEPA 43-GB, ANSI B74.18, and JIS R6010 as its basis.
  Supports: both the standards-define-the-mapping claim and the
  systems-disagree-at-the-fine-end claim. Lists ANSI/CAMI 400 at 22 microns, FEPA
  P400 at 35 microns, and JIS 400 at 32 microns, and notes that the systems
  diverge past roughly 240 grit.

## 4. Sharpening science (SEM edge studies and honing tribology)

- **Verhoeven, J. D. (2004). Experiments on Knife Sharpening.** Emeritus Professor,
  Department of Materials Science and Engineering, Iowa State University, Ames, IA.
  September 2004. PDF:
  <https://northarmknives.com/wp-content/uploads/2016/01/knifeshexps.pdf>.
  **Free.** A self-published technical report, not formally peer-reviewed, but a
  rigorous SEM study and the most-cited primary source in amateur sharpening
  metallurgy (Verhoeven co-authored the peer-reviewed Damascus-steel papers).
  Documents several key findings directly from SEM imaging:
  - A finer advertised grit does not guarantee a finer abrasive action. His 6000
    and 8000 grit Japanese waterstones produced essentially the same edge, and the
    grooves were "perhaps slightly finer on the supposedly coarser 6000 grit
    stone." His words: "an advertised finer grit in this 6000 to 8000 size range
    does not guarantee a finer abrasive action." Direct empirical evidence that
    fine-grit numbers alone do not reliably predict abrasive cut.
  - The stone or wheel sets the edge and leaves a burr; the final polish removes it.
    Of the three honing methods tested, the best was a leather strop loaded with
    chromium oxide or diamond compound, giving edge widths of 0.3 to 0.5 microns,
    matching razor-blade standards.
  - Particle sizes are stated for the compounds: 0.5 micron chromium oxide, and 1
    and 6 micron diamond aerosol sprays. The 1 micron diamond gave optimum edge
    widths near 0.3 microns; the 0.5 micron chromium oxide gave near 0.4 microns;
    little improvement was found going from chromium oxide to 1 micron diamond or
    from 6 to 1 micron diamond. Demonstrates that beyond a certain fineness,
    moving to smaller particles produces minimal further edge refinement.
  - A 1200 grit DMT diamond hone (diamond embedded in a nickel matrix on a steel
    plate) produced "surprisingly large surface abrasion marks," rougher than the
    waterstones. An important distinction for plated diamond hones: an
    electroplated diamond plate can cut coarser than its grit label suggests,
    unlike loose diamond paste.
  - Burr formation is an inherent feature of stone or wheel sharpening; finer media
    leave a smaller burr (around 0.5 microns off the waterstones, 1 to 1.5 microns
    off 1000 grit wheels, 2 to 4 microns off 200 grit wheels).

## 5. Japanese natural stones (the ~2 to 3 micron radiolarian-silica figure)

- **Science of Sharp, "JNAT Slurry, Part 2" (2016).**
  <https://scienceofsharp.com/2016/03/29/jnat-slurry-part-2/>. **Free** (a blog,
  but primary SEM/EDX work by the author). SEM and EDX of slurry from four Nakayama
  stones.
  Supports: both the particle-size figure and the composition. Direct observation:
  "silica particles of approximately 3 microns are visible, dimensions and shapes
  typical of Radiolaria silica." Identifies the silica (radiolarian) particles as
  the abrasive and the phyllosilicate clay as binder. The most defensible single
  combined anchor for the Japanese-natural claims, and primary (own imaging).

- **Science of Sharp, "Does J-nat Slurry Break Down?" (2014).**
  <https://scienceofsharp.com/2014/05/28/does-j-nat-slurry-break-down/>. **Free.**
  Earlier SEM/EDX work identifying the silica plus silicate phases. This is also
  the page that carries the "Masumura Tajiro 1979, 2 to 3 micron" attribution, in a
  reader comment (see the caveat below).

- **Mikami (Mikakami), T., Mukai, K., Tokura, N., Imoto, N. (2002). Relationships
  among quartz crystallinity index, grain size of quartz, and conodont color
  alteration index of bedded cherts in the Tamba Belt, Southwest Japan.** Journal
  of the Geological Society of Japan (Chishitsugaku Zasshi), 108(12), 806-812.
  DOI: <https://doi.org/10.5575/geosoc.108.12_806>. J-STAGE:
  <https://www.jstage.jst.go.jp/article/geosoc1893/108/12/108_12_806/_article>.
  **Free** (open access, Japanese with English abstract).
  Supports: the geology and the grain-size figure. Peer-reviewed measurement of
  quartz grain size in the Tamba belt bedded cherts, the exact geological formation
  the Kyoto and Tanba finishing stones come from, with quartz grain size in the
  low-single-digit micron range (correlated with thermal history). The closest
  peer-reviewed number to the "2 to 3 micron" claim, arrived at independently.

- **Matsuda, T., Isozaki, Y. (1991). Well-documented travel history of Mesozoic
  pelagic chert in Japan.** Tectonics, 10(2), 475.
  <https://ui.adsabs.harvard.edu/abs/1991Tecto..10..475M/abstract>. **Abstract
  free, full text paywalled.**
  Supports: the radiolarian origin. Establishes that the Mino-Tamba bedded cherts
  are Triassic to Jurassic pelagic radiolarian sediments, the geological basis for
  calling the abrasive "radiolarian silica."

- **Bernal Cutlery, "Natural Stone Primer."**
  <https://bernalcutlery.com/pages/natural-stone-primer>. **Free** (retailer, not
  peer-reviewed).
  Supports: the radiolarian-silica narrative in plain language. Plain-language
  framing of the radiolarian-silica account; for geological age, the peer-reviewed
  geology above dates the Tamba chert to Triassic to Jurassic (rather than
  Cretaceous).

---

## Methodological caveats and source limitations

- **"Masumura Tajiro 1979, 2 to 3 microns" is not a verified primary source.** It
  traces only to a reader comment on the Science of Sharp 2014 post, attributing
  the figure to a popular booklet ("The Charm of The Stones of Kyoto"), not a
  journal article. The romanized name does not resolve to any indexed author, and
  no library record or digitized copy was found. The commenter himself notes
  uncertainty about where the samples came from. Accordingly, the Grit Table cites
  Science of Sharp (2016, about 3 microns by SEM) and Mikami et al. (2002,
  peer-reviewed quartz grain size in the same geological formation) as primary
  evidence, rather than treating the 1979 attribution as a verified primary source.

- **The exact five-method enumeration** (sieving, sedimentation, laser diffraction,
  electrical sensing zone, image analysis) is assembled from the five ISO method
  standards rather than quoted from one peer-reviewed sentence. Allen's textbook is
  the closest single source that treats all five. Each method is backed by its
  respective ISO standard rather than a single paper.

- **The FEPA macrogrit-by-sieving versus microgrit-by-sedimentation split** is
  reported by FEPA summaries and vendor pages, not quoted here from the controlled
  standard text (the full FEPA documents are purchase only). Here it is summarized
  from FEPA public standard descriptions.

- **Verhoeven (2004)** is a self-published report, not formally peer-reviewed. It
  is cited here as a rigorous SEM technical study by an emeritus materials-science
  professor rather than as a peer-reviewed journal article.
