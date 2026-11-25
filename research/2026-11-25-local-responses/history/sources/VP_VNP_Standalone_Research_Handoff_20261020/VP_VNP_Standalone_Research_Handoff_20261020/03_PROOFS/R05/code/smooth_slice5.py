"""Exact finite parameter checks and frozen-source audit; does not execute Lean."""
from pathlib import Path
from math import comb
from fractions import Fraction
import json, hashlib, re, argparse
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--parameters-only',action='store_true',help='Run integer checks without re-fetching or re-verifying formal source text.')
parser.add_argument('--source-dir',type=Path,default=root/'sources'/'smooth_slice5')
args=parser.parse_args()
src=args.source_dir
declarations={
 'exists_effective_critical_bound':'Main.lean',
 'sectionSize_bounds':'Main.lean',
 'integralCoefficientFamily_homogeneous':'HomogeneousPadding.lean',
 'integralCoefficientFamily_specialize':'HomogeneousPadding.lean',
 'integralCoefficientFamily_complex':'HomogeneousPadding.lean',
 'nonzero_of_gradientDimension':'ConditionalBound.lean',
 'exists_complex_smooth_section_finite':'ConditionalBound.lean',
 'linearSection_eq_affineSubstitution':'ConditionalBound.lean',
 'selectorScalar_ne_zero':'AffineSelectors.lean',
 'exists_selector_affine_projection':'AffineSelectors.lean',
 'index_bounds':'ConditionalBound.lean',
 'affineSubstitution_permanent':'AffineSelectors.lean',
}
found={}
files=[]
if not args.parameters_only:
 for decl,filename in declarations.items():
  lines=(src/filename).read_text().splitlines()
  found[decl]={'file':filename,'line':next((i+1 for i,l in enumerate(lines) if re.search(r'\b(?:lemma|theorem)\s+(?:SliceParameters\.)?'+re.escape(decl)+r'\b',l)),None)}
 assert all(v['line'] for v in found.values())
 files=[p for p in src.glob('*.lean') if not p.name.startswith('upstream_')]
 for p in files:
  text=p.read_text()
  assert not re.search(r'\b(?:sorry|admit|axiom)\b',text),p.name
for k in range(128,1000001):
 q=(k-1)//3;r=k-2*q;D=comb(q+2,2)//18
 assert 2<=D<=k*k
 assert 330*(D-1)>=k*k
 assert 2<=r and 4*(r-1)>=k
 assert q<=k//2
for n in range(1936,200001):
 k=3*(n-2)//31;q=(k-1)//3;r=k-2*q;D=comb(q+2,2)//18
 assert 11*k-2*q<=n
 assert k>=128 and 11*k>=n
 assert 39930*D>=n*n
 assert 44*(r-1)>=n
out={
 'status':'pass',
 'lean_execution':False,
 'upstream_commit':'adc7f1241b42e322a6451854ab7e4b4c146bf78a',
 'source_lean_files':len(files),
 'source_lean_lines':sum(len(p.read_text().splitlines()) for p in files),
 'surface_placeholders_or_custom_axioms':None if args.parameters_only else False,
 'source_text_verified_in_this_run':not args.parameters_only,
 'declarations':found,
 'kappa_parameter_check_range':[128,1000000],
 'n_parameter_check_range':[1936,200000],
 'asymptotic_D_over_n_squared':str(Fraction(1,324)*Fraction(3,31)**2),
 'asymptotic_delta_over_n':str(Fraction(1,3)*Fraction(3,31)),
 'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)},
 'upstream_licenses':{'LICENSE':'Apache-2.0','lean/LICENSE':'Apache-2.0'},
 'upstream_toolchain':(src/'upstream_lean_lean-toolchain').read_text().strip() if (src/'upstream_lean_lean-toolchain').exists() else 'leanprover/lean4:v4.34.1',
 'auxiliary_sha256':{n:hashlib.sha256((src/n).read_bytes()).hexdigest() for n in ['manuscript.pdf','upstream_LICENSE','upstream_lean_LICENSE','upstream_lean_lean-toolchain','upstream_lean_lakefile.lean','upstream_lean_lake-manifest.json'] if (src/n).exists()},
 'notes':'Finite checks supplement symbolic proof. Source-text scan is not Lean executable verification.'
}
output_name='smooth_slice5_parameters.json' if args.parameters_only else 'smooth_slice5.json'
(root/'results'/output_name).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('source_sha256','declarations')},indent=2))
