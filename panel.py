#!/usr/bin/env python3
"""
Expanded anchor panel.

The primary outcome - comparator-induced fold-range and verdict reversal - is
computed without reference to ground truth, so the panel can be widened well
beyond the signals whose causal status is externally settled. Ground-truth
labels are retained where they exist and carried into the stratified analysis.

Labels:
  causal      established pharmacology: labelled warning, mandated monitoring,
              or randomised evidence of harm
  non-causal  arose in spontaneous reports and was subsequently not supported
              by randomised or large matched-cohort evidence
  contested   regulatory action taken but causality still disputed
"""
SGA = ["olanzapine", "risperidone", "quetiapine", "aripiprazole"]
SGA_NO_OLZ = ["risperidone", "quetiapine", "aripiprazole", "ziprasidone"]
SGA_NO_RIS = ["olanzapine", "quetiapine", "aripiprazole", "ziprasidone"]
SGA_NO_QUE = ["olanzapine", "risperidone", "aripiprazole", "ziprasidone"]
SGA_NO_ARI = ["olanzapine", "risperidone", "quetiapine", "ziprasidone"]
SGA_NO_ZIP = ["olanzapine", "risperidone", "quetiapine", "aripiprazole"]
SSRI = ["sertraline", "fluoxetine", "escitalopram", "citalopram"]
AD_MIX = ["sertraline", "fluoxetine", "escitalopram", "venlafaxine"]
AD_NO_VEN = ["sertraline", "fluoxetine", "escitalopram", "mirtazapine"]
AD_NO_PAR = ["sertraline", "fluoxetine", "escitalopram", "venlafaxine"]
AD_NO_BUP = ["sertraline", "fluoxetine", "venlafaxine", "mirtazapine"]
AD_NO_MIR = ["sertraline", "fluoxetine", "escitalopram", "venlafaxine"]
AD_NO_CIT = ["sertraline", "fluoxetine", "escitalopram", "venlafaxine"]
AD_NO_FLX = ["sertraline", "escitalopram", "venlafaxine", "mirtazapine"]
AD_NO_SER = ["fluoxetine", "escitalopram", "venlafaxine", "mirtazapine"]
AD_NO_DUL = ["sertraline", "fluoxetine", "escitalopram", "venlafaxine"]
AED = ["valproic acid", "lamotrigine", "carbamazepine", "levetiracetam"]
AED_NO_LAM = ["valproic acid", "carbamazepine", "levetiracetam", "topiramate"]
AED_NO_VPA = ["lamotrigine", "carbamazepine", "levetiracetam", "topiramate"]
AED_NO_CBZ = ["valproic acid", "lamotrigine", "levetiracetam", "topiramate"]
AED_NO_TOP = ["valproic acid", "lamotrigine", "carbamazepine", "levetiracetam"]
AED_NO_LEV = ["valproic acid", "lamotrigine", "carbamazepine", "topiramate"]
MOOD = ["valproic acid", "lamotrigine", "quetiapine", "carbamazepine"]
SMOKING = ["nicotine", "bupropion"]
GLP1_COMP = ["metformin", "empagliflozin", "sitagliptin", "insulin glargine"]
ACNE = ["doxycycline", "minocycline", "lymecycline"]
ASTHMA = ["fluticasone", "salmeterol", "budesonide", "formoterol"]
BPH = ["tamsulosin", "dutasteride", "alfuzosin"]
FLU = ["zanamivir", "amantadine", "rimantadine"]
ARV = ["dolutegravir", "raltegravir", "darunavir", "tenofovir"]
ADHD = ["methylphenidate", "lisdexamfetamine", "guanfacine"]
ADHD_NO_MPH = ["atomoxetine", "lisdexamfetamine", "guanfacine"]

SUICIDALITY = ("suicidal ideation", "suicide attempt", "completed suicide",
               "intentional self-injury", "suicidal behaviour")
DEPRESSION = ("depression", "depressed mood", "major depression")
NEUROPSYCH = SUICIDALITY + DEPRESSION + ("aggression", "psychotic disorder",
                                         "hostility", "abnormal behaviour")

PANEL = [
    # --- antipsychotics ------------------------------------------------
    ("clozapine -> agranulocytosis", "clozapine", SGA, ("agranulocytosis",), "causal"),
    ("clozapine -> myocarditis", "clozapine", SGA, ("myocarditis",), "causal"),
    ("clozapine -> seizure", "clozapine", SGA, ("seizure",), "causal"),
    ("clozapine -> ileus", "clozapine", SGA, ("ileus", "intestinal obstruction"), "causal"),
    ("olanzapine -> weight increased", "olanzapine", SGA_NO_OLZ, ("weight increased",), "causal"),
    ("olanzapine -> diabetes mellitus", "olanzapine", SGA_NO_OLZ, ("diabetes mellitus", "type 2 diabetes mellitus"), "causal"),
    ("risperidone -> hyperprolactinaemia", "risperidone", SGA_NO_RIS, ("hyperprolactinaemia", "blood prolactin increased"), "causal"),
    ("risperidone -> gynaecomastia", "risperidone", SGA_NO_RIS, ("gynaecomastia",), "causal"),
    ("quetiapine -> somnolence", "quetiapine", SGA_NO_QUE, ("somnolence", "sedation"), "causal"),
    ("ziprasidone -> QT prolonged", "ziprasidone", SGA_NO_ZIP, ("electrocardiogram qt prolonged", "torsade de pointes"), "causal"),
    ("aripiprazole -> impulse control", "aripiprazole", SGA_NO_ARI, ("gambling disorder", "impulse-control disorder", "compulsive shopping", "hypersexuality"), "causal"),
    ("haloperidol -> tardive dyskinesia", "haloperidol", SGA, ("tardive dyskinesia",), "causal"),
    ("haloperidol -> NMS", "haloperidol", SGA, ("neuroleptic malignant syndrome",), "causal"),
    # --- antidepressants -----------------------------------------------
    ("paroxetine -> withdrawal syndrome", "paroxetine", AD_NO_PAR, ("withdrawal syndrome", "drug withdrawal syndrome"), "causal"),
    ("venlafaxine -> hypertension", "venlafaxine", AD_NO_VEN, ("hypertension", "blood pressure increased"), "causal"),
    ("bupropion -> seizure", "bupropion", AD_NO_BUP, ("seizure",), "causal"),
    ("mirtazapine -> weight increased", "mirtazapine", AD_NO_MIR, ("weight increased",), "causal"),
    ("citalopram -> QT prolonged", "citalopram", AD_NO_CIT, ("electrocardiogram qt prolonged", "torsade de pointes"), "causal"),
    ("fluoxetine -> sexual dysfunction", "fluoxetine", AD_NO_FLX, ("sexual dysfunction", "libido decreased", "anorgasmia", "erectile dysfunction"), "causal"),
    ("sertraline -> hyponatraemia", "sertraline", AD_NO_SER, ("hyponatraemia", "blood sodium decreased"), "causal"),
    ("duloxetine -> hepatotoxicity", "duloxetine", AD_NO_DUL, ("hepatotoxicity", "drug-induced liver injury", "hepatic failure"), "contested"),
    ("sertraline -> serotonin syndrome", "sertraline", AD_NO_SER, ("serotonin syndrome",), "causal"),
    # --- mood stabilisers / anticonvulsants ----------------------------
    ("lithium -> nephrogenic DI", "lithium", MOOD, ("nephrogenic diabetes insipidus",), "causal"),
    ("lithium -> hypothyroidism", "lithium", MOOD, ("hypothyroidism",), "causal"),
    ("lamotrigine -> Stevens-Johnson", "lamotrigine", AED_NO_LAM, ("stevens-johnson syndrome", "toxic epidermal necrolysis"), "causal"),
    ("valproate -> pancreatitis", "valproic acid", AED_NO_VPA, ("pancreatitis", "pancreatitis acute"), "causal"),
    ("valproate -> hepatic failure", "valproic acid", AED_NO_VPA, ("hepatic failure",), "causal"),
    ("carbamazepine -> agranulocytosis", "carbamazepine", AED_NO_CBZ, ("agranulocytosis", "aplastic anaemia"), "causal"),
    ("topiramate -> nephrolithiasis", "topiramate", AED_NO_TOP, ("nephrolithiasis",), "causal"),
    ("levetiracetam -> aggression", "levetiracetam", AED_NO_LEV, ("aggression", "irritability", "abnormal behaviour"), "causal"),
    # --- signals with evidence against causation -----------------------
    ("varenicline -> neuropsychiatric", "varenicline", SMOKING, NEUROPSYCH, "non-causal"),
    ("varenicline -> suicidality", "varenicline", SMOKING, SUICIDALITY, "non-causal"),
    ("semaglutide -> suicidality", "semaglutide", GLP1_COMP, SUICIDALITY, "non-causal"),
    ("liraglutide -> suicidality", "liraglutide", GLP1_COMP, SUICIDALITY, "non-causal"),
    ("isotretinoin -> depression", "isotretinoin", ACNE, DEPRESSION, "non-causal"),
    ("isotretinoin -> suicidality", "isotretinoin", ACNE, SUICIDALITY, "non-causal"),
    # --- contested -----------------------------------------------------
    ("montelukast -> neuropsychiatric", "montelukast", ASTHMA, NEUROPSYCH, "contested"),
    ("montelukast -> suicidality", "montelukast", ASTHMA, SUICIDALITY, "contested"),
    ("finasteride -> depression", "finasteride", BPH, DEPRESSION, "contested"),
    ("finasteride -> suicidality", "finasteride", BPH, SUICIDALITY, "contested"),
    ("oseltamivir -> neuropsychiatric", "oseltamivir", FLU, NEUROPSYCH, "contested"),
    ("efavirenz -> psychiatric", "efavirenz", ARV, NEUROPSYCH, "causal"),
    ("atomoxetine -> suicidality", "atomoxetine", ADHD_NO_MPH, SUICIDALITY, "contested"),
    ("methylphenidate -> growth retardation", "methylphenidate", ADHD, ("growth retardation", "decreased appetite", "weight decreased"), "causal"),
]

if __name__ == "__main__":
    from pvsignal import count, reaction, drug, AND, HCP
    print(f"panel: {len(PANEL)} signals")
    bad = []
    for name, d, pool, pts, truth in PANEL:
        n = count(AND(HCP, drug(d), reaction(*pts)))
        tag = "ok " if n >= 3 else "LOW"
        if n < 3:
            bad.append(name)
        print(f"  {tag} n={n:>6}  {name}")
    print(f"\nsignals with fewer than 3 HCP cases: {len(bad)}")
    for b in bad:
        print("   -", b)
