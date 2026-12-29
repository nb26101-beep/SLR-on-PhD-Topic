"""Writes the counts used by the two TikZ drawings, so that no number is typed into them by hand.
Usage: python tikz_values.py OUTPUT_FOLDER   (the folder that holds Figure_1_framework.tex)"""
import sys
from pathlib import Path
import analysis as A

d = A.load("main"); N = A.numbers(d); P = A.prisma(d); c = lambda v, *k: int(d[v].isin(k).sum())
a = A.accuracy(set(d.id)); le = a[a.dataset == "Learners"].merge(d[["id", "split"]], on="id")
new, old = le[le.split == "separate"].accuracy.sort_values(), le[le.split != "separate"].accuracy
V = dict(nStudies=len(d), nScreened=P["screened"],
         inFace=c("modality", "Face"), inText=c("modality", "Text"), inBody=c("modality", "Physiological"), inOther=c("modality", "Audio", "Multimodal"),
         moCNN=c("family", "CNN"), moTime=c("family", "CNN + temporal"), moRec=c("family", "Recurrent"), moOther=c("family", "Transformer", "MLP"),
         laLearn=c("construct", "learning"), laMapped=c("construct", "mapped"), laBasic=c("construct", "basic"), laGeneral=c("construct", "polarity"),
         ouTeacher=c("recipient", "teacher"), ouBoth=c("recipient", "both"), ouOther=c("recipient", "learner", "system"), ouNone=c("recipient", "none"),
         deUsed=c("teaching", "used"), deTried=c("teaching", "usertest"), deClaimed=c("teaching", "claimed"), deNot=c("teaching", "no"),
         nAcc=len(le), nNew=len(new), nOld=len(old), accNewA=round(new.iloc[0]), accNewB=round(new.iloc[1]), accOld=round(old.median()),
         rtClaims=N["claims_clear"], rtNone=N["clear_no_speed"][0], xaiTested=N["xai"]["yes"][0], grpCompared=N["demog"].get("yes", [0])[0],
         recAll=N["recorded"], recNone=N["recorded_no_consent"][0])
for k in ("in", "mo", "la", "ou", "de"): assert sum(v for n, v in V.items() if n[:2] == k and n[2].isupper()) == len(d), k
out = Path(sys.argv[1]) / "values.tex"
out.write_text("% Written by tikz_values.py. Do not edit by hand.\n" + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in V.items())); print(out)
