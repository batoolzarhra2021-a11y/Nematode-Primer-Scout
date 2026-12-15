import re
import fitz

DNA = re.compile(r'(?<![A-Za-z])[ACGTRYSWKMBDHVN]{15,40}(?![A-Za-z])', re.I)
MARK = re.compile(r'primer|\bPCR\b|\b18S\b|\b28S\b|\bSSU\b|\bLSU\b|forward|reverse|oligonucleotide', re.I)
KNOWN = {'ACAAGTACCGTGAGGGAAAGT': ('D2A','28S','Forward'), 'TGCGAAGGAACCAGCTACTA': ('D3B','28S','Reverse')}

def extract(data, filename):
    rows, warnings = [], []
    with fitz.open(stream=data, filetype='pdf') as doc:
        if doc.needs_pass: raise ValueError('Password-protected PDF')
        for page in doc:
            lines = page.get_text(sort=True).splitlines()
            if not ''.join(lines).strip():
                warnings.append(f'{filename}: page {page.number+1} has no extractable text (OCR not supported).')
            seen = set()
            for i,line in enumerate(lines):
                context = '\n'.join(lines[max(0,i-4):i+5])
                for m in DNA.finditer(line):
                    seq=m.group().upper()
                    if len(set(seq)&set('ACGT')) < 3 or sum(c in 'ACGT' for c in seq)/len(seq)<.7: continue
                    if not MARK.search(context) and seq not in KNOWN: continue
                    if (seq,context) in seen: continue
                    seen.add((seq,context))
                    a=bool(re.search(r'\b18S\b|\bSSU\b|small subunit',context,re.I)); b=bool(re.search(r'\b28S\b|\bLSU\b|large subunit',context,re.I))
                    target='18S' if a and not b else '28S' if b and not a else 'Unclear'
                    prefix=line[:m.start()]
                    name_match=re.search(r'\b([A-Za-z][A-Za-z0-9_-]*\d[A-Za-z0-9_-]*)\s*[:(,\s-]*$',prefix)
                    name=name_match.group(1) if name_match else ''
                    f=bool(re.search(r'\bforward\b',line,re.I)); r=bool(re.search(r'\breverse\b',line,re.I))
                    direction='Forward' if f and not r else 'Reverse' if r and not f else 'Unclear'
                    if seq in KNOWN: name,target,direction=KNOWN[seq]
                    rows.append({'File':filename,'PDF page':page.number+1,'Primer name':name,'Sequence':seq,'Target':target,'Direction':direction,'Evidence':context,'Review':'Pending'})
    return rows,warnings
